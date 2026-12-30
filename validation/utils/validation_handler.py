import re
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class MissingElement:
    case_id: int
    key: str
    value: Any
    type: str
    # Identity of the array entry this leaf belongs to (e.g. which "summit"),
    # so the LLM can anchor a flagged field to the RIGHT entry when an email
    # describes several. None for top-level / non-array-nested leaves.
    parent_context: Optional[dict] = None


@dataclass
class MatchRecord:
    key: str
    val_type: str
    span: Optional[Tuple[int, int]]
    pattern: str


@dataclass
class TransformRule:
    """Describes one legitimate way a GT value can appear in generated text."""
    name: str                          # human-readable label, e.g. "date_eu_short"
    pattern: re.Pattern                # compiled regex that finds this variant
    raw: str                           # un-compiled pattern string (for debug/logging)
    priority: int = 0                  # higher = check first (exact > normalised > loose)


# ---------------------------------------------------------------------------
# Month maps (for German + English date generation)
# ---------------------------------------------------------------------------

_MONTH_ABBR_DE = {
    1: "Jan", 2: "Feb", 3: "Mär", 4: "Apr", 5: "Mai", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep", 10: "Okt", 11: "Nov", 12: "Dez",
}
_MONTH_FULL_DE = {
    1: "Januar", 2: "Februar", 3: "März", 4: "April",
    5: "Mai", 6: "Juni", 7: "Juli", 8: "August",
    9: "September", 10: "Oktober", 11: "November", 12: "Dezember",
}


class ValidationHandler:
    """
    GT → email validator with explicit transformation-rule modelling.

    Key changes vs. original:
    1.  Every type has a *named set* of TransformRules rather than a flat list
        of patterns.  Each rule corresponds to one legitimate format change
        the generation prompt allows. This makes the validator auditable:
        you can see *which* transform matched and whether it is appropriate.

    2.  Small-number / single-digit matching uses *structural exclusion zones*:
        before checking count/number patterns the validator masks out regions
        already claimed by higher-priority types (dates, times, prices, emails).
        This prevents "1" from matching the "1" inside "21.02".

    3.  Two-phase find-then-mask (unchanged from original design).
    """

    # Check order: more-structured types first so their spans are reserved
    # before simpler types (count, text) run.
    TYPE_PRIORITY = [
        "enum", "name", "mail", "date", "time", "price", "number", "count",
        "boolean", "currency", "iban", "text",
    ]

    # Types that the rules never decide. Their leaves always go to the LLM stage,
    # which has a blind judge for each (see utils/llm_validator.py).
    MODEL_DECIDED_TYPES = {"boolean", "enum"}

    # Regions that "own" characters and block simpler types from matching inside
    STRUCTURED_TYPES = {"date", "time", "price", "mail", "name"}

    def __init__(self, scenario_config: Dict[str, Any]):
        self.config = scenario_config or {}
        self.enums = self._parse_enums(self.config.get("enum"))
        self.key_type_map = self._build_key_type_map(raise_on_ambiguous=True)

        # Per-run state
        self.missing_elements: List[MissingElement] = []
        self.matches: List[MatchRecord] = []
        self._rule_cache: Dict[Tuple[str, Optional[str], str], List[TransformRule]] = {}

        # Spans occupied by structured types — rebuilt per validate_recursive call
        self._occupied_spans: List[Tuple[int, int]] = []

    # ==================================================================
    # Config parsing
    # ==================================================================

    def _parse_enums(self, enum_cfg: Any) -> Dict[str, List[Any]]:
        out: Dict[str, List[Any]] = {}
        if isinstance(enum_cfg, list):
            for item in enum_cfg:
                if isinstance(item, dict):
                    for k, v in item.items():
                        out[k] = list(v) if isinstance(v, (list, tuple)) else [v]
        elif isinstance(enum_cfg, dict):
            for k, v in enum_cfg.items():
                out[k] = list(v) if isinstance(v, (list, tuple)) else [v]
        return out

    def _build_key_type_map(self, raise_on_ambiguous: bool = True) -> Dict[str, str]:
        occ: Dict[str, List[str]] = {}
        for enum_key in self.enums:
            occ.setdefault(enum_key, []).append("enum")
        for type_group, keys in self.config.items():
            if type_group == "enum":
                continue
            if not isinstance(keys, list):
                continue
            for k in keys:
                occ.setdefault(k, []).append(type_group)

        ambiguous = {k: v for k, v in occ.items() if len(set(v)) > 1}
        if ambiguous and raise_on_ambiguous:
            raise ValueError(
                "Ambiguous key types in scenario_config:\n"
                + "\n".join(f"  {k}: {sorted(set(v))}" for k, v in ambiguous.items())
            )

        def pick(types):
            uniq = list(dict.fromkeys(types))
            for t in self.TYPE_PRIORITY:
                if t in uniq:
                    return t
            return uniq[0] if uniq else "text"

        return {k: pick(v) for k, v in occ.items()}

    def get_key_type(self, key: str) -> str:
        return self.key_type_map.get(key, "text")

    # ==================================================================
    # Helpers
    # ==================================================================

    @staticmethod
    def _space_flex(escaped: str) -> str:
        """Allow any whitespace (incl. NBSP) where literal spaces appear."""
        return re.sub(r"(\\ )+", r"\\s+", escaped)

    @staticmethod
    def _ordinal(n: int) -> str:
        if 11 <= n % 100 <= 13:
            return f"{n}th"
        return f"{n}" + {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")

    def _span_is_free(self, start: int, end: int) -> bool:
        """True if [start, end) does not overlap any occupied span."""
        for os, oe in self._occupied_spans:
            if not (end <= os or start >= oe):
                return False
        return True

    def _occupy(self, start: int, end: int) -> None:
        self._occupied_spans.append((start, end))

    # ==================================================================
    # Transform-rule builders  (one per type)
    #
    # Each builder returns List[TransformRule] sorted by priority desc.
    # The *name* on each rule documents the allowed transformation.
    # ==================================================================

    def _rules_for_date(self, date_str: Any) -> List[TransformRule]:
        """
        Allowed transforms (matching generation prompts):
          - separator swap  (. / -)
          - day/month reorder with named months (EN + DE)
          - ordinal day ("15th", "1st")
          - "of" insertion ("15th of August")
          - short year ("26" for 2026)
          - year omission
        """
        try:
            dt = datetime.strptime(str(date_str).strip(), "%d.%m.%Y")
        except (ValueError, TypeError):
            s = str(date_str).strip()
            if not s:
                return []
            return [TransformRule("date_literal", re.compile(re.escape(s), re.I), re.escape(s), 10)]

        d, m, y = dt.day, dt.month, dt.year
        y2 = str(y)[2:]
        m_short_en = dt.strftime("%b")
        m_long_en = dt.strftime("%B")
        m_short_de = _MONTH_ABBR_DE[m]
        m_long_de = _MONTH_FULL_DE[m]
        ord_d = self._ordinal(d)

        rules: List[TransformRule] = []

        def _add(name: str, pat_str: str, prio: int = 5):
            # Wrap in digit-boundary guards
            guarded = rf"(?<!\d){pat_str}(?!\d)"
            rules.append(TransformRule(name, re.compile(guarded, re.I), guarded, prio))

        # --- Exact numeric formats (highest priority) ---
        for sep in (".", "/", "-"):
            _add(f"dd{sep}mm{sep}yyyy", rf"{d:02d}\{sep}{m:02d}\{sep}{y}", 10)
            _add(f"d{sep}m{sep}yyyy",   rf"{d}\{sep}{m}\{sep}{y}", 10)
            _add(f"dd{sep}mm{sep}yy",   rf"{d:02d}\{sep}{m:02d}\{sep}{y2}", 9)
            # Without year
            _add(f"dd{sep}mm",          rf"{d:02d}\{sep}{m:02d}", 7)
            _add(f"d{sep}m",            rf"{d}\{sep}{m}", 6)

        # --- Named-month formats (EN + DE) ---
        day_strs = [str(d), f"{d:02d}", ord_d, f"{ord_d}"]
        month_strs = [m_short_en, m_long_en, m_short_de, m_long_de]
        # Also allow abbreviated with trailing dot: "Dez.", "Jan."
        month_strs_dotted = [f"{ms}\\." for ms in [m_short_en, m_short_de]]

        all_month_pats = [re.escape(ms) for ms in month_strs] + month_strs_dotted

        for dv in day_strs:
            dv_e = re.escape(dv)
            for mv in all_month_pats:
                # "15 August", "August 15", "15. August", "15th of August"
                _add("d_month",        rf"{dv_e}\.?\s+{mv}", 8)
                _add("month_d",        rf"{mv}\s+{dv_e}", 8)
                _add("d_of_month",     rf"{dv_e}\.?\s+of\s+{mv}", 8)
                # With full year
                _add("d_month_yyyy",   rf"{dv_e}\.?\s+{mv}\s+{y}", 9)
                _add("month_d_yyyy",   rf"{mv}\s+{dv_e},?\s+{y}", 9)
                _add("d_of_month_y",   rf"{dv_e}\.?\s+of\s+{mv}\s+{y}", 9)
                # Short year
                _add("d_month_yy",     rf"{dv_e}\.?\s+{mv}\s+{y2}", 8)
                _add("month_d_yy",     rf"{mv}\s+{dv_e},?\s+{y2}", 8)

        # de-duplicate by pattern string
        seen = set()
        deduped = []
        for r in rules:
            if r.raw not in seen:
                seen.add(r.raw)
                deduped.append(r)

        deduped.sort(key=lambda r: -r.priority)
        return deduped

    def _rules_for_time(self, time_str: Any) -> List[TransformRule]:
        """
        Allowed transforms:
          - colon ↔ dot separator
          - optional "Uhr" suffix (German)
          - leading-zero toggle
          - AM/PM for 12h conversion
        """
        s = str(time_str).strip()
        if not s:
            return []
        match = re.match(r"^(\d{1,2})[:.](\d{2})$", s)
        if not match:
            return [TransformRule("time_literal", re.compile(rf"(?<!\d){re.escape(s)}(?!\d)", re.I), re.escape(s), 10)]

        h = int(match.group(1))
        mm = match.group(2)
        rules: List[TransformRule] = []

        def _add(name, pat, prio=5):
            g = rf"(?<!\d){pat}(?!\d)"
            rules.append(TransformRule(name, re.compile(g, re.I), g, prio))

        for sep in (":", r"\."):
            _add(f"h{sep}mm",       rf"{h}{sep}{mm}", 8)
            _add(f"hh{sep}mm",      rf"{h:02d}{sep}{mm}", 8)
            _add(f"h{sep}mm_uhr",   rf"{h}{sep}{mm}\s*Uhr", 9)
            _add(f"hh{sep}mm_uhr",  rf"{h:02d}{sep}{mm}\s*Uhr", 9)

        # 12-hour AM/PM
        if h == 0:
            h12, ampm = 12, "AM"
        elif h < 12:
            h12, ampm = h, "AM"
        elif h == 12:
            h12, ampm = 12, "PM"
        else:
            h12, ampm = h - 12, "PM"
        _add("12h_ampm", rf"{h12}:{mm}\s*{ampm}", 7)
        _add("12h_ampm_dot", rf"{h12}\.{mm}\s*{ampm}", 7)

        return rules

    def _rules_for_number(self, num_value: Any, is_price: bool = False) -> List[TransformRule]:
        """
        Allowed transforms:
          - decimal comma ↔ dot
          - thousands separator (comma / dot / space)
          - trailing decimals (.00)
          - currency prefix/suffix (for price)
        """
        if not isinstance(num_value, (int, float)):
            s = str(num_value).strip()
            if not s:
                return []
            return [TransformRule("num_literal", re.compile(rf"(?<!\d){re.escape(s)}(?!\d)", re.I), re.escape(s), 10)]

        num = float(num_value)
        rules: List[TransformRule] = []

        def _guard(pat: str) -> str:
            """Wrap pattern with numeric boundary guards."""
            return rf"(?<!\d)(?<!\d[.,]){pat}(?!\d)(?![.,]\d)"

        def _add(name, pat, prio=5):
            g = _guard(pat)
            rules.append(TransformRule(name, re.compile(g, re.I), g, prio))

        raw = f"{num:g}"
        fixed2 = f"{num:.2f}"

        # Build inner (un-guarded) numeric patterns for reuse in currency combos
        inner_pats: List[Tuple[str, str]] = []  # (label, escaped_pattern)

        for v, label in [
            (raw, "raw"), (fixed2, "fixed2"),
            (raw.replace(".", ","), "raw_eu"), (fixed2.replace(".", ","), "fixed2_eu"),
        ]:
            esc = re.escape(v)
            inner_pats.append((label, esc))
            _add(f"num_{label}", esc, 8)

        # Thousands-separated
        us2 = f"{num:,.2f}"
        eu2 = us2.replace(",", "TEMP").replace(".", ",").replace("TEMP", ".")
        us0 = f"{num:,.0f}"
        eu0 = us0.replace(",", ".")
        for v, label in [(us2, "us2"), (eu2, "eu2"), (us0, "us0"), (eu0, "eu0")]:
            esc = re.escape(v)
            inner_pats.append((label, esc))
            _add(f"num_{label}", esc, 7)

        # Space as thousands separator
        space_sep = f"{num:,.2f}".replace(",", " ")
        esc_sp = re.escape(space_sep)
        inner_pats.append(("space_sep", esc_sp))
        _add("num_space_sep", esc_sp, 6)

        if is_price:
            currencies = [r"\$", r"€", r"EUR", r"USD", r"GBP", r"£"]
            for _, inner in inner_pats:
                for c in currencies:
                    # Currency before number: $1,190.00
                    full_pre = rf"{c}\s*{inner}"
                    g_pre = _guard(full_pre)
                    rules.append(TransformRule(f"price_{c}_pre", re.compile(g_pre, re.I), g_pre, 9))
                    # Currency after number: 1,190.00 EUR
                    full_post = rf"{inner}\s*{c}"
                    g_post = _guard(full_post)
                    rules.append(TransformRule(f"price_{c}_post", re.compile(g_post, re.I), g_post, 9))

        return rules

    def _rules_for_count(self, value: Any) -> List[TransformRule]:
        """
        Count values (small integers like quantity).

        KEY FIX: uses *structural context boundaries* — the pattern requires
        the number NOT to appear adjacent to date/time separators, currency
        symbols, or other digits that would indicate it's part of a compound
        value.  This prevents "1" matching inside "21.02.2025" or "€210".

        The actual span-level exclusion happens in _find_leaf via _span_is_free.
        The regex here adds additional structural guards as a first line of defence.
        """
        rules: List[TransformRule] = []
        if isinstance(value, (int, float)):
            n = int(value)
            ns = str(n)
            # The number must NOT be immediately preceded/followed by:
            #   - another digit
            #   - a date/time separator (. / - :) when adjacent to a digit
            #   - a currency symbol
            # Negative lookbehind: no digit, no (digit + separator)
            # Negative lookahead:  no digit, no (separator + digit)
            pat = (
                rf"(?<!\d)"             # no digit before
                rf"(?<!\d[./:,\-])"     # no digit+separator before (e.g. "21." → blocks "1")
                rf"{re.escape(ns)}"
                rf"(?!\d)"              # no digit after
                rf"(?![./:,\-]\d)"      # no separator+digit after  (e.g. ".02" → blocks "1")
            )
            rules.append(TransformRule("count_exact", re.compile(pat), pat, 10))

            # Also allow spelled-out small numbers
            _WORD_MAP = {
                0: "zero", 1: "one", 2: "two", 3: "three", 4: "four",
                5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine",
                10: "ten", 11: "eleven", 12: "twelve",
            }
            if n in _WORD_MAP:
                word = _WORD_MAP[n]
                wpat = rf"(?<!\w){re.escape(word)}(?!\w)"
                rules.append(TransformRule("count_word", re.compile(wpat, re.I), wpat, 6))
        else:
            s = str(value).strip()
            if s:
                rules.append(TransformRule("count_literal", re.compile(re.escape(s), re.I), re.escape(s), 10))
        return rules

    def _rules_for_name(self, name_str: Any) -> List[TransformRule]:
        """
        Allowed transforms:
          - title removal (Dr., Prof., Mr., Mrs., Ms.)
          - first.last, first_last, first+initial, reversed order
        """
        s = str(name_str).strip()
        if not s:
            return []
        s_no_title = re.sub(r"^(mr|mrs|ms|dr|prof)\.?\s+", "", s, flags=re.IGNORECASE)
        # Use title-stripped version for first/last extraction
        parts = re.split(r"\s+", s_no_title.lower())
        if len(parts) < 2:
            pat = rf"(?<!\w){re.escape(s)}(?!\w)"
            return [TransformRule("name_exact", re.compile(pat, re.I), pat, 10)]

        first, last = parts[0], parts[-1]
        variants = {
            s, s_no_title,
            f"{first}.{last}", f"{first}_{last}", f"{first[0]}.{last}",
            f"{first}{last}", f"{last}.{first}",
        }

        rules = []
        for v in variants:
            if not v:
                continue
            esc = self._space_flex(re.escape(v))
            # As email local part
            email_pat = rf"(?<!\w){esc}@[a-zA-Z0-9.\-]+\.[a-zA-Z]{{2,}}"
            rules.append(TransformRule(f"name_email_{v}", re.compile(email_pat, re.I), email_pat, 9))
            # Standalone
            standalone = rf"(?<!\w){esc}(?!\w)"
            rules.append(TransformRule(f"name_standalone_{v}", re.compile(standalone, re.I), standalone, 8))

        return rules

    def _rules_for_mail(self, value: Any) -> List[TransformRule]:
        s = str(value).strip()
        if not s:
            return []
        rules = []
        if "@" in s:
            pat = re.escape(s)
            rules.append(TransformRule("mail_exact", re.compile(pat, re.I), pat, 10))
        else:
            for var in [s] + [v for v in [
                s.replace(" ", "."), s.replace(" ", "_"),
            ] if v != s]:
                esc = re.escape(var)
                email_pat = rf"(?<![\w.]){esc}@[a-zA-Z0-9.\-]+\.[a-zA-Z]{{2,}}"
                rules.append(TransformRule(f"mail_local_{var}", re.compile(email_pat, re.I), email_pat, 9))
        return rules

    def _rules_for_enum(self, value: Any) -> List[TransformRule]:
        """
        Allowed transforms:
          - underscore → space  ("bank_transfer" → "bank transfer")
          - compound splits    ("banktransfer" → "bank transfer")
          - individual tokens present as whole words
        """
        gt = str(value).strip()
        if not gt:
            return []
        rules = []

        # Full value as-is (exact)
        full_esc = re.escape(gt)
        rules.append(TransformRule("enum_exact", re.compile(rf"(?<!\w){full_esc}(?!\w)", re.I), full_esc, 10))

        # Space-separated version
        spaced = gt.replace("_", " ")
        if spaced != gt:
            sp_esc = re.escape(spaced)
            rules.append(TransformRule("enum_spaced", re.compile(rf"(?<!\w){sp_esc}(?!\w)", re.I), sp_esc, 9))

        # Token-level: each underscore-separated token must appear
        tokens = [t.lower() for t in gt.split("_") if t.strip()]

        # Known compound tokens
        _COMPOUND_SPLITS = {
            "banktransfer": ["bank", "transfer"],
            "wiretransfer": ["wire", "transfer"],
            "creditcard": ["credit", "card"],
        }
        expanded_tokens = []
        for tok in tokens:
            if tok in _COMPOUND_SPLITS:
                expanded_tokens.extend(_COMPOUND_SPLITS[tok])
            else:
                expanded_tokens.append(tok)

        # Each token as standalone word
        for tok in expanded_tokens:
            p = re.escape(tok)
            pat = rf"(?<!\w){p}(?!\w)"
            rules.append(TransformRule(f"enum_token_{tok}", re.compile(pat, re.I), pat, 5))

        return rules

    # Currency codes that commonly render as a distinct symbol in emails.
    _CURRENCY_SYMBOLS = {"EUR": "€", "USD": r"\$", "GBP": "£", "JPY": "¥"}

    def _rules_for_currency(self, value: Any) -> List[TransformRule]:
        """
        Currency code (EUR/USD/...) that may render as its symbol in the email:
          - the code itself ("EUR")
          - the matching symbol ("€")
        """
        s = str(value).strip()
        if not s:
            return []
        code = rf"(?<!\w){re.escape(s)}(?!\w)"
        rules = [TransformRule("currency_code", re.compile(code, re.I), code, 10)]
        sym = self._CURRENCY_SYMBOLS.get(s.upper())
        if sym is not None:
            rules.append(TransformRule("currency_symbol", re.compile(sym, re.I), sym, 9))
        return rules

    def _rules_for_iban(self, value: Any) -> List[TransformRule]:
        """
        IBAN: matches the stored compact form and 4-character-grouped renderings
        (e.g. "DE89 3704 0044 ..."). Optional single whitespace between fixed
        4-char groups — no nested quantifiers, so no catastrophic backtracking.
        """
        s = str(value).strip()
        if not s:
            return []
        exact = rf"(?<!\w){re.escape(s)}(?!\w)"
        rules = [TransformRule("iban_exact", re.compile(exact, re.I), exact, 10)]
        compact = s.replace(" ", "")
        if re.fullmatch(r"[A-Za-z]{2}\d{2}[A-Za-z0-9]{10,30}", compact):
            groups = [compact[i:i + 4] for i in range(0, len(compact), 4)]
            grouped = r"\s?".join(re.escape(g) for g in groups)
            guarded = rf"(?<!\w){grouped}(?!\w)"
            rules.append(TransformRule("iban_grouped", re.compile(guarded, re.I), guarded, 9))
        return rules

    def _rules_for_text(self, value: Any) -> List[TransformRule]:
        s = str(value).strip()
        if not s:
            return []
        rules = []
        tokens = re.split(r"\s+", s)
        if len(tokens) > 1:
            flex = r"\s+".join(re.escape(t) for t in tokens if t)
            rules.append(TransformRule("text_flex_ws", re.compile(flex, re.I), flex, 8))
        else:
            rules.append(TransformRule("text_exact", re.compile(re.escape(s), re.I), re.escape(s), 10))
        return rules

    # ==================================================================
    # Unified rule dispatcher
    # ==================================================================

    def _get_rules(self, val_type: str, value: Any, key: Optional[str] = None) -> List[TransformRule]:
        cache_key = (val_type, key, str(value))
        if cache_key in self._rule_cache:
            return self._rule_cache[cache_key]

        if val_type == "date":
            rules = self._rules_for_date(value)
        elif val_type == "time":
            rules = self._rules_for_time(value)
        elif val_type == "price":
            rules = self._rules_for_number(value, is_price=True)
        elif val_type == "number":
            rules = self._rules_for_number(value, is_price=False)
        elif val_type == "count":
            rules = self._rules_for_count(value)
        elif val_type == "name":
            rules = self._rules_for_name(value)
        elif val_type == "mail":
            rules = self._rules_for_mail(value)
        elif val_type == "enum":
            rules = self._rules_for_enum(value)
        elif val_type == "currency":
            rules = self._rules_for_currency(value)
        elif val_type == "iban":
            rules = self._rules_for_iban(value)
        else:
            rules = self._rules_for_text(value)

        self._rule_cache[cache_key] = rules
        return rules

    # ==================================================================
    # Leaf collection
    # ==================================================================

    def _format_path(self, parts: List[str]) -> str:
        if not parts:
            return ""
        out = ""
        for p in parts:
            if p.startswith("["):
                out += p
            else:
                out += ("" if out == "" else ".") + p
        return out

    def _leaf_name_from_path(self, key_path: str) -> str:
        if not key_path:
            return key_path
        s = key_path.split(".")[-1]
        return re.sub(r"\[\d+\]$", "", s)

    def _array_item_context(
        self, array_name: str, index: int, total: int, item: Dict[str, Any],
    ) -> dict:
        """
        Identity of one array entry, used to disambiguate which entry a flagged
        field belongs to when an email describes several (e.g. two summits).

        Carries the entry's *identifying* scalar siblings (name, city, dates,
        counts). Booleans are excluded: they are themselves semantic judgements
        the LLM derives from the email, so listing them would leak/bias the
        verdict rather than help locate the entry.
        """
        fields: Dict[str, Any] = {}
        for k, v in item.items():
            if isinstance(v, (dict, list)) or v is None:
                continue
            if self.get_key_type(str(k)) == "boolean":
                continue
            fields[str(k)] = v
        return {
            "array_name": array_name,
            "index": index,
            "total": total,
            "fields": fields,
        }

    def _collect_leaves(
        self, node: Any, out: List[Tuple[str, Any, str, Optional[dict]]],
        path_parts: Optional[List[str]] = None,
        parent_ctx: Optional[dict] = None,
    ) -> None:
        if path_parts is None:
            path_parts = []

        if isinstance(node, dict):
            for k, v in node.items():
                next_path = path_parts + [str(k)]
                if isinstance(v, (dict, list)):
                    # Plain nested dicts/lists keep whatever array context they
                    # already sit inside (rebuilt below when we enter a list).
                    self._collect_leaves(v, out, next_path, parent_ctx)
                else:
                    full_path = self._format_path(next_path)
                    out.append((full_path, v, self.get_key_type(str(k)), parent_ctx))
        elif isinstance(node, list):
            # Scalar items inherit the type of their owning array field (e.g.
            # "attendees" -> name) so config can drive list-item matching.
            # Falls back to "text" when the array field is not typed in config.
            owner = path_parts[-1] if path_parts else ""
            owner_type = self.get_key_type(owner)
            total = len(node)
            for idx, item in enumerate(node):
                next_path = path_parts + [f"[{idx}]"]
                if isinstance(item, dict):
                    # Entering an array entry: build its identity context so the
                    # leaves underneath know which entry they describe.
                    child_ctx = self._array_item_context(owner, idx, total, item)
                    self._collect_leaves(item, out, next_path, child_ctx)
                elif isinstance(item, list):
                    self._collect_leaves(item, out, next_path, parent_ctx)
                else:
                    full_path = self._format_path(next_path)
                    out.append((full_path, item, owner_type, parent_ctx))

    # ==================================================================
    # Core matching
    # ==================================================================

    def _find_leaf(self, key: str, value: Any, val_type: str, message: str) -> bool:
        """
        Try every TransformRule for this leaf.  For 'count' and 'number'
        types, additionally verify the matched span doesn't overlap a
        structured-type span (date, time, price, email).
        """
        leaf_key = self._leaf_name_from_path(key)
        rules = self._get_rules(val_type, value, key=leaf_key)
        needs_span_check = val_type in ("count", "number", "text")

        for rule in rules:
            for m in rule.pattern.finditer(message):
                if needs_span_check and not self._span_is_free(m.start(), m.end()):
                    continue  # this occurrence is inside a date/time/etc — skip

                self.matches.append(MatchRecord(key, val_type, m.span(), rule.raw))

                # Structured types claim their span
                if val_type in self.STRUCTURED_TYPES:
                    self._occupy(m.start(), m.end())

                return True

        return False

    # ==================================================================
    # Public API
    # ==================================================================

    def validate_recursive(self, data, message, case_id=None, mask_output=True) -> str:
        """
        Validate all GT leaf values against the email message.

        Phase 1: structured types (date, time, price, mail, name) — claims spans.
        Phase 2: simple types (number, text) — respects spans. Booleans and enums
                 are not matched; they are flagged for the LLM judges.
        Phase 3: counts (deferred to last) — resolved against their sibling item.
                 A count only matches a digit that sits next to the item it belongs
                 to (e.g. "2 oscilloscopes"), not just any digit in the email. When
                 the item is named with no quantity, count=1 is implied
                 ("a ThinkPad" ≡ quantity 1). Counts run last so the sibling item
                 names (text) already have spans to anchor against.
        """
        self.missing_elements.clear()
        self.matches.clear()
        self._occupied_spans.clear()
        self.current_case_id = case_id

        leaves: List[Tuple[str, Any, str, Optional[dict]]] = []
        self._collect_leaves(data, leaves)

        # Sort leaves so structured types go first
        def _type_order(val_type: str) -> int:
            try:
                return self.TYPE_PRIORITY.index(val_type)
            except ValueError:
                return len(self.TYPE_PRIORITY)

        leaves.sort(key=lambda x: _type_order(x[2]))

        # Phase 1+2: everything except counts (counts are deferred to Phase 3 so
        # the item names they anchor against are already matched).
        count_leaves: List[Tuple[str, Any, str, Optional[dict]]] = []
        for key, value, val_type, parent_ctx in leaves:
            if value is None:
                continue

            # Booleans can't be regex-matched (no literal "true"/"false" in emails).
            # They are expressed through presence/absence of semantic content
            # (e.g. "a late fee applies" for lateFeeApplies=true).
            # Enums are not decided by the rules either: a single word of a value
            # name ("on" of rsvp_on_invite, "payment" of payment_portal) occurs in
            # many emails for other reasons, so a regex hit is no evidence of the
            # value. Both skip the regex and go directly to the LLM judges.
            if val_type in self.MODEL_DECIDED_TYPES:
                self.missing_elements.append(
                    MissingElement(
                        case_id=self.current_case_id,
                        key=key,
                        value=value,
                        type=val_type,
                        parent_context=parent_ctx,
                    )
                )
                continue

            if val_type == "count":
                count_leaves.append((key, value, val_type, parent_ctx))
                continue

            ok = self._find_leaf(key, value, val_type, message)
            if not ok:
                self.missing_elements.append(
                    MissingElement(
                        case_id=self.current_case_id,
                        key=key,
                        value=value,
                        type=val_type,
                        parent_context=parent_ctx,
                    )
                )

        # Phase 3: item-aware count resolution
        for key, value, val_type, parent_ctx in count_leaves:
            if not self._resolve_count(key, value, message):
                self.missing_elements.append(
                    MissingElement(
                        case_id=self.current_case_id,
                        key=key,
                        value=value,
                        type=val_type,
                        parent_context=parent_ctx,
                    )
                )

        if not mask_output:
            return message
        return self._mask_message(message, self.matches)

    # ==================================================================
    # Count resolution (item-aware)
    # ==================================================================

    # A count digit only "belongs" to an item if it sits within this many
    # characters of the item's name AND only quantity connectors lie between them.
    _COUNT_LINK_WINDOW = 25
    # Characters/words allowed between a quantity and its item name, e.g.
    # "2 oscilloscopes", "2 x Widget", "oscilloscope x2", "qty: 2 radios".
    _COUNT_CONNECTOR_RE = re.compile(
        r"^(?:[\s\-:#()×@]|x|of|qty\.?|pcs?\.?|pieces?|units?|items?|no\.?|nr\.?)*$",
        re.I,
    )

    def _resolve_count(self, key: str, value: Any, message: str) -> bool:
        """
        Resolve one count leaf against the email, anchored to its sibling item.

        Strategy:
          1. If the count has sibling item-name matches (a list item like
             borrowedItems[i]), only accept a number that sits right next to one
             of those names. If no such number exists but the item IS named and
             value==1, the quantity is implied (count=1). Otherwise -> missing.
          2. If the count has no sibling item (a top-level count like
             participants_count), fall back to the first free standalone number.
        In all cases the matched span is occupied so two counts can't claim the
        same digit.
        """
        leaf_key = self._leaf_name_from_path(key)
        rules = self._get_rules("count", value, key=leaf_key)

        # Free (not inside a date/time/price/etc) candidate spans for this number.
        candidates: List[Tuple[int, int]] = []
        for rule in rules:
            for m in rule.pattern.finditer(message):
                if self._span_is_free(m.start(), m.end()):
                    candidates.append(m.span())

        anchors = self._count_anchor_spans(key)
        is_nested = key.rfind(".") >= 0

        if is_nested:
            # List-item count (e.g. borrowedItems[i].quantity). It must be
            # anchored to its own item, never to a stray digit elsewhere.
            if not anchors:
                # The item itself was not matched in the email, so there is
                # nothing to anchor the quantity to. Don't let it grab a random
                # digit — flag it for the LLM alongside the (also missing) item.
                return False
            # The number must sit right next to one of the item's name matches.
            linked = [
                sp for sp in candidates
                if any(self._count_is_linked(message, sp, a) for a in anchors)
            ]
            if linked:
                # Prefer the candidate closest to any anchor.
                best = min(linked, key=lambda sp: self._span_gap_to_any(sp, anchors))
                self.matches.append(MatchRecord(key, "count", best, "count_near_item"))
                self._occupy(*best)
                return True
            # No adjacent number, but the item is named: natural language omits
            # "1" for a single item ("a ThinkPad" implies quantity 1).
            if isinstance(value, (int, float)) and int(value) == 1:
                self.matches.append(MatchRecord(
                    key, "count", None, "implicit_count_1_via_sibling"
                ))
                return True
            return False

        # Genuine top-level count (e.g. participants_count) — no item to anchor
        # against. Keep the original behaviour (first free standalone number),
        # but occupy it now so two top-level counts can't claim the same digit.
        if candidates:
            sp = candidates[0]
            self.matches.append(MatchRecord(key, "count", sp, "count_standalone"))
            self._occupy(*sp)
            return True
        return False

    def _count_anchor_spans(self, count_key: str) -> List[Tuple[int, int]]:
        """Spans of matched sibling item-identifier fields (text/name) for a count."""
        dot_pos = count_key.rfind(".")
        if dot_pos < 0:
            return []  # top-level count: no item sibling
        parent = count_key[:dot_pos]
        spans: List[Tuple[int, int]] = []
        for mr in self.matches:
            if mr.span is None or mr.key == count_key:
                continue
            if mr.key.startswith(parent + ".") and mr.val_type in ("text", "name"):
                spans.append(mr.span)
        return spans

    @staticmethod
    def _span_gap_to_any(span: Tuple[int, int], anchors: List[Tuple[int, int]]) -> int:
        s, e = span
        return min(max(a_s - e, s - a_e, 0) for a_s, a_e in anchors)

    def _count_is_linked(
        self, message: str, num_span: Tuple[int, int], item_span: Tuple[int, int]
    ) -> bool:
        """True if num_span sits next to item_span with only quantity connectors between."""
        ns, ne = num_span
        is_, ie = item_span
        if ne <= is_:
            between = message[ne:is_]          # number before item: "2 oscilloscopes"
        elif ie <= ns:
            between = message[ie:ns]            # item before number: "oscilloscope x2"
        else:
            return True                          # overlapping (shouldn't happen)
        if len(between) > self._COUNT_LINK_WINDOW:
            return False
        return bool(self._COUNT_CONNECTOR_RE.match(between))

    # ==================================================================
    # Debug masking
    # ==================================================================

    def _mask_message(self, message: str, matches: List[MatchRecord]) -> str:
        spans = [(mr.span, mr.key) for mr in matches if mr.span is not None]
        if not spans:
            return message

        spans_sorted = sorted(spans, key=lambda x: (-(x[0][1] - x[0][0]), x[0][0]))

        chosen: List[Tuple[Tuple[int, int], str]] = []
        occupied: List[Tuple[int, int]] = []

        def overlaps(a, b):
            return not (a[1] <= b[0] or b[1] <= a[0])

        for sp, key in spans_sorted:
            if any(overlaps(sp, occ) for occ in occupied):
                continue
            chosen.append((sp, key))
            occupied.append(sp)

        chosen.sort(key=lambda x: x[0][0], reverse=True)
        out = message
        for (a, b), key in chosen:
            out = out[:a] + f" [MATCH_{key.upper()}] " + out[b:]
        return out