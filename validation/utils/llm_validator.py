"""
LLM-based validation for elements the regex validator could not match.

Strategy: **Dual-pass consensus with structured decomposition**

1. PASS 1 — "Evidence extraction":  Ask the LLM to *locate and quote* the
   closest text in the email for the missing value — no judgement yet.

2. PASS 2 — "Judgement":  Give the LLM the pass-1 quote AS WELL AS the full
   email and ask whether the expected value is present (directly or by certain
   derivation).  The quote is only a pointer: passing the whole email lets the
   judge recover from an under-extracted quote (e.g. pass 1 returned only the
   first name of a full name that is in fact spelled out in the signature).

3. CONSENSUS:  Both passes must agree.  If pass 1 finds no evidence,
   the value is missing.  If pass 2 says it doesn't match, the value is missing.
   Only if both agree is it accepted.

Optional PASS 3 (tiebreaker):  If pass 1 says "found" but pass 2 says "no match",
a third call — also given the full email — re-derives the verdict from the source
with a balanced (non-acceptance-biased) prompt.

BOOLEANS take a dedicated path (`_judge_boolean`) instead of the generic P2/P3.
The generic judge asks "is EXPECTED_VALUE present?", which forces a double-negative
judgement on false booleans that small models routinely invert. The boolean judge
instead reports the condition's STATE (asserted / not_asserted / contradicted) from
the full email WITHOUT seeing the expected value, and Python maps that state to a
verdict (`_state_matches_expected`). Per-field meaning + signals are loaded from
configurations/boolean_semantics.toml; a `reference_date` grounds temporal conditions
(e.g. isOverdue) so the model never invents a "today". A rejected boolean gets one polarity-safe
recovery pass that can rescue a false rejection while re-confirming a real mismatch.

ENUMS take a dedicated path as well (`_judge_enum`). The rules never decide an enum,
because a single word of a value name occurs in many emails for other reasons. The
enum judge reads the full email and names the allowed value that the email states,
again WITHOUT seeing the expected value, and Python compares that value with the
expected one. It skips the evidence pass, which would show the expected value. The
meaning of every enum field and of each of its values is loaded from
configurations/enum_semantics.toml. A mismatch gets one recovery pass, as for booleans.

Each pass requests schema-enforced JSON (Ollama `format`) so an unparseable reply
becomes an explicit `error` (inconclusive) result rather than a silent rejection.
Thinking is configurable per pass: off for the verbatim pass-1 extraction, on for
the pass-2/3 reasoning steps.

Prompt templates live in the validation/ folder as .jinja files:
  - Validate_Evidence.jinja   (pass 1)
  - Validate_Judgement.jinja   (pass 2, non-boolean)
  - Validate_Tiebreaker.jinja  (pass 3, non-boolean)
  - Validate_Boolean.jinja     (boolean judge + recovery)
  - Validate_Enum.jinja        (enum judge + recovery)
"""

import inspect
import json
import re
try:
    import tomllib  # Python 3.11+
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib  # Python <= 3.10
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from jinja2 import Environment, FileSystemLoader


# ---------------------------------------------------------------------------
# Boolean field semantics
# ---------------------------------------------------------------------------
# The per-field meaning + true/false signals live in a config file, NOT in code:
#   configurations/boolean_semantics.toml  (one entry per boolean leaf field)
# This keeps the prose editable like the gt-generator / json-to-mail-generator
# configs. _load_boolean_semantics() reads it once at validator construction.

_DEFAULT_SEMANTICS_PATH = (
    Path(__file__).resolve().parent.parent / "configurations" / "boolean_semantics.toml"
)


def _load_boolean_semantics(path=None) -> Dict[str, str]:
    """Load the boolean-field semantics map from the TOML config.

    Returns the dict under the [boolean_semantics] table (keyed by leaf field
    name). Raises FileNotFoundError with a clear message if the config is missing
    so a misconfigured run fails fast rather than judging with no signals.
    """
    p = Path(path) if path else _DEFAULT_SEMANTICS_PATH
    if not p.exists():
        raise FileNotFoundError(
            f"Boolean semantics config not found: {p}. Expected a TOML file with a "
            f"[boolean_semantics] table (see configurations/boolean_semantics.toml)."
        )
    with open(p, "rb") as f:
        return tomllib.load(f).get("boolean_semantics", {})


_DEFAULT_ENUM_SEMANTICS_PATH = (
    Path(__file__).resolve().parent.parent / "configurations" / "enum_semantics.toml"
)


def load_enum_semantics(path=None) -> Dict[str, Dict[str, Any]]:
    """Load the enum-field semantics map from the TOML config.

    Returns the dict under the [enum_semantics] table, keyed by leaf field name.
    Every entry holds ``meaning`` (str) and ``values`` (value -> meaning). Raises
    FileNotFoundError when the config is missing, so a run never judges enums
    without the meaning of their values.
    """
    p = Path(path) if path else _DEFAULT_ENUM_SEMANTICS_PATH
    if not p.exists():
        raise FileNotFoundError(
            f"Enum semantics config not found: {p}. Expected a TOML file with an "
            f"[enum_semantics] table (see configurations/enum_semantics.toml)."
        )
    with open(p, "rb") as f:
        return tomllib.load(f).get("enum_semantics", {})


# The answer of the enum judge when the email says nothing about the field.
ENUM_NOT_STATED = "not_stated"


# ---------------------------------------------------------------------------
# Result types
# ---------------------------------------------------------------------------

@dataclass
class LLMValidationResult:
    key: str
    expected_value: Any
    val_type: str
    # Pass 1
    evidence_found: bool
    evidence_quote: str
    # Pass 2
    judgement_valid: bool
    judgement_confidence: float  # 0–100
    judgement_reason: str
    # Final
    accepted: bool
    # Booleans only: the email's reported state of the condition that drove the
    # verdict — "asserted" (email asserts it), "not_asserted" (silent / future
    # promise → absence), or "contradicted" (email asserts the opposite). Lets the
    # report distinguish "accepted false because nothing was mentioned" from
    # "accepted false because the email confirmed the opposite". None for non-booleans.
    condition_state: Optional[str] = None
    # Enums only: the allowed value that the enum judge read from the email, first
    # in its first pass and then the value that drove the final verdict (the
    # recovery value when a recovery pass ran). "not_stated" when the email says
    # nothing about the field. None for other types.
    enum_first_choice: Optional[str] = None
    enum_choice: Optional[str] = None
    # Tiebreaker (if used)
    tiebreaker_used: bool = False
    tiebreaker_valid: Optional[bool] = None
    # True when a pass could not be evaluated (LLM call failed / unparseable /
    # empty email). The element is still treated as not-accepted, but this flag
    # lets the report separate "infra failure" from "confirmed generation error".
    error: bool = False
    # Timing / debug
    total_tokens: int = 0
    total_time: float = 0.0


# ---------------------------------------------------------------------------
# Validator class
# ---------------------------------------------------------------------------

class LLMValidator:
    """
    Dual-pass LLM validation with optional tiebreaker.

    Parameters
    ----------
    llm_fn : callable
        A function with signature:
            llm_fn(prompt: str) -> dict
        Must return a dict with at least:
            {"result": <dict or str>, "time": float, "token": int}
        Compatible with the LiteLlmApi.completion() return format.

    template_dir : str | Path
        Directory containing the Jinja prompt templates.
        Defaults to  ./validation  relative to this file.

    use_tiebreaker : bool
        If True, run a third pass when pass1=found but pass2=invalid.

    model : str
        Model identifier (for logging; not used in calls directly).
    """

    # Template file names (relative to template_dir)
    _TPL_EVIDENCE   = "Validate_Evidence.jinja"
    _TPL_JUDGEMENT   = "Validate_Judgement.jinja"
    _TPL_TIEBREAKER  = "Validate_Tiebreaker.jinja"
    _TPL_BOOLEAN     = "Validate_Boolean.jinja"
    _TPL_ENUM        = "Validate_Enum.jinja"

    # JSON schemas passed to Ollama's `format` so each pass returns guaranteed
    # parseable structured output (kills the "unparseable response -> reject"
    # failure mode). Only passed if the llm_fn accepts a `schema` kwarg.
    _SCHEMA_EVIDENCE = {
        "type": "object",
        "properties": {
            "found": {"type": "boolean"},
            "quote": {"type": "string"},
            "location": {"type": "string"},
        },
        "required": ["found", "quote"],
    }
    _SCHEMA_VERDICT = {
        "type": "object",
        "properties": {
            "valid": {"type": "boolean"},
            "confidence": {"type": "number"},
            "reason": {"type": "string"},
        },
        "required": ["valid", "confidence", "reason"],
    }
    # Boolean judge schema. The model reports the email's STATE of the condition;
    # it never sees the expected value, so it cannot reason about (and invert) the
    # true/false polarity. Python maps the state to a verdict (_state_matches_expected).
    _SCHEMA_BOOLEAN = {
        "type": "object",
        "properties": {
            "condition_state": {
                "type": "string",
                "enum": ["asserted", "not_asserted", "contradicted"],
            },
            "confidence": {"type": "number"},
            "reason": {"type": "string"},
        },
        "required": ["condition_state", "confidence", "reason"],
    }

    def __init__(
        self,
        llm_fn,
        template_dir: Optional[str] = None,
        use_tiebreaker: bool = True,
        model: str = "phi4:latest",
        log_fn=None,
        think_evidence: bool = False,
        think_judgement: bool = True,
        think_tiebreaker: bool = True,
        reference_date: Optional[str] = None,
        boolean_semantics_path: Optional[str] = None,
        enum_semantics_path: Optional[str] = None,
    ):
        self.llm_fn = llm_fn
        self.use_tiebreaker = use_tiebreaker
        self.model = model
        self._log = log_fn  # callable(msg, level="info") or None
        # The dataset's "today" (DD.MM.YYYY), used to ground temporal boolean
        # judgements (e.g. isOverdue) so the model never invents a current date.
        # Must match gt-generator/configurations/general.yaml base_date.
        self.reference_date = reference_date
        # Per-field boolean meanings/signals, loaded from configurations/
        # boolean_semantics.toml (override the path for tests/alt configs).
        self._boolean_semantics_map = _load_boolean_semantics(boolean_semantics_path)
        # Per-field enum meanings and value meanings, loaded from configurations/
        # enum_semantics.toml.
        self._enum_semantics_map = load_enum_semantics(enum_semantics_path)

        # Per-pass thinking. Pass 1 is a copy-paste extraction task where a
        # reasoning model tends to paraphrase rather than quote verbatim, so it
        # defaults OFF. Passes 2 and 3 are genuine judgement tasks (counting
        # people, deriving names, format equivalence) and benefit from thinking.
        self.think_evidence = think_evidence
        self.think_judgement = think_judgement
        self.think_tiebreaker = think_tiebreaker

        # Detect which optional kwargs the provided llm_fn accepts so we stay
        # compatible with simple mocks like `def mock_llm(prompt): ...`.
        self._llm_kwargs = self._supported_kwargs(llm_fn, ("schema", "think"))

        # Resolve template directory
        if template_dir is None:
            template_dir = Path(__file__).resolve().parent / "validation"
        else:
            template_dir = Path(template_dir)

        self._env = Environment(
            loader=FileSystemLoader(str(template_dir)),
            keep_trailing_newline=True,
        )

        # Pre-load templates at init so missing files fail fast
        self._tpl_evidence  = self._env.get_template(self._TPL_EVIDENCE)
        self._tpl_judgement  = self._env.get_template(self._TPL_JUDGEMENT)
        self._tpl_tiebreaker = self._env.get_template(self._TPL_TIEBREAKER)
        self._tpl_boolean    = self._env.get_template(self._TPL_BOOLEAN)
        self._tpl_enum       = self._env.get_template(self._TPL_ENUM)

    # ------------------------------------------------------------------
    # LLM interaction
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_llm_response(response: dict) -> Tuple[Optional[Dict], float, int]:
        """Extract (parsed_result, time, tokens) from the llm_fn return value."""
        result = response.get("result")
        time_s = response.get("time", 0.0)
        tokens = response.get("token", 0)

        if result is None:
            return None, time_s, tokens

        # Already a dict (schema-enforced output)
        if isinstance(result, dict):
            return result, time_s, tokens

        # String -> try JSON parse
        if isinstance(result, str):
            cleaned = result.strip()
            m = re.search(r'```json\s*(.*?)\s*```', cleaned, re.DOTALL)
            if m:
                cleaned = m.group(1)
            cleaned = re.sub(r'<think>.*?</think>', '', cleaned, flags=re.DOTALL).strip()
            try:
                return json.loads(cleaned), time_s, tokens
            except json.JSONDecodeError:
                return None, time_s, tokens

        return None, time_s, tokens

    @staticmethod
    def _supported_kwargs(fn, candidates) -> set:
        """Return the subset of `candidates` the callable accepts as kwargs."""
        try:
            params = inspect.signature(fn).parameters.values()
        except (TypeError, ValueError):
            return set()
        if any(p.kind == p.VAR_KEYWORD for p in params):
            return set(candidates)
        names = {p.name for p in params}
        return {c for c in candidates if c in names}

    def _call_llm(
        self, prompt: str, schema: Optional[Dict] = None, think: bool = True,
    ) -> Tuple[Optional[Dict], float, int]:
        """Call the LLM and return (parsed_result, time, tokens)."""
        kwargs: Dict[str, Any] = {}
        if "schema" in self._llm_kwargs:
            kwargs["schema"] = schema
        if "think" in self._llm_kwargs:
            kwargs["think"] = think
        response = self.llm_fn(prompt, **kwargs)
        return self._parse_llm_response(response)

    # ------------------------------------------------------------------
    # Prompt rendering (delegates to Jinja templates)
    # ------------------------------------------------------------------

    @staticmethod
    def _leaf_field_name(key: str) -> str:
        """'summits[0].virtual_attendance' -> 'virtual_attendance'."""
        tail = str(key).split(".")[-1]
        return re.sub(r"\[\d+\]$", "", tail)

    def _format_parent_context(self, key: str, parent_context: Optional[Dict]) -> str:
        """
        Render the identifying attributes of the array entry a flagged field
        belongs to, so the LLM can anchor its judgement to the RIGHT entry when
        an email describes several (e.g. two summits). Returns "" when there is
        no array context to add.

        The field under review is dropped from the listed siblings so its own
        expected value is never leaked back into the prompt as a hint.
        """
        if not parent_context:
            return ""
        total = int(parent_context.get("total", 1))
        # The "which entry?" ambiguity only exists when the email may describe
        # several entries. A single-entry array needs no disambiguation, so we
        # skip the section to avoid padding the prompt with irrelevant context.
        if total < 2:
            return ""
        fields = parent_context.get("fields", {}) or {}
        leaf = self._leaf_field_name(key)
        items = [(k, v) for k, v in fields.items() if k != leaf]
        if not items:
            return ""

        array_name = parent_context.get("array_name", "this list")
        idx = int(parent_context.get("index", 0))
        lines = "\n".join(f"  - {k}: {v}" for k, v in items)
        plural = "entry" if total == 1 else "entries"
        return (
            f'This field belongs to ONE specific entry in the "{array_name}" list '
            f'(entry #{idx + 1} of {total}). The email may describe {total} {plural} '
            f'with DIFFERENT values, so language about the other entries does NOT '
            f'apply here.\n'
            f'Identify the right entry by these attributes, then judge the field '
            f'ONLY for it:\n'
            f'{lines}'
        )

    def _render_evidence(self, key: str, val_type: str,
                         expected_value: str, email_text: str,
                         enum_options: str = "",
                         parent_context: str = "") -> str:
        return self._tpl_evidence.render(
            SUSPECTED_MISSING_KEY=key,
            VALUE_TYPE=val_type,
            EXPECTED_VALUE=expected_value,
            EMAIL_TEXT=email_text,
            ENUM_OPTIONS=enum_options,
            PARENT_CONTEXT=parent_context,
        )

    def _render_judgement(self, key: str, val_type: str,
                          expected_value: str, evidence_quote: str,
                          email_text: str = "",
                          enum_options: str = "",
                          parent_context: str = "") -> str:
        return self._tpl_judgement.render(
            SUSPECTED_MISSING_KEY=key,
            VALUE_TYPE=val_type,
            EXPECTED_VALUE=expected_value,
            EVIDENCE_QUOTE=evidence_quote,
            EMAIL_TEXT=email_text,
            ENUM_OPTIONS=enum_options,
            PARENT_CONTEXT=parent_context,
        )

    def _render_tiebreaker(self, key: str, val_type: str,
                            expected_value: str, evidence_quote: str,
                            judgement_reason: str,
                            email_text: str = "",
                            enum_options: str = "",
                            parent_context: str = "") -> str:
        return self._tpl_tiebreaker.render(
            SUSPECTED_MISSING_KEY=key,
            VALUE_TYPE=val_type,
            EXPECTED_VALUE=expected_value,
            EVIDENCE_QUOTE=evidence_quote,
            JUDGEMENT_REASON=judgement_reason,
            EMAIL_TEXT=email_text,
            ENUM_OPTIONS=enum_options,
            PARENT_CONTEXT=parent_context,
        )

    def _render_boolean(self, key: str, email_text: str,
                        semantics: str = "", evidence_quote: str = "",
                        parent_context: str = "", recheck: bool = False) -> str:
        """Render the neutral boolean-condition prompt.

        The expected value is deliberately NOT passed in: the model only reports
        the email's STATE of the condition (asserted / not_asserted / contradicted),
        and Python compares that to the expected value. This removes the polarity
        (double-negative) reasoning that small models get wrong on false booleans.
        """
        return self._tpl_boolean.render(
            CONDITION_KEY=self._leaf_field_name(key),
            CONDITION_SEMANTICS=semantics,
            EVIDENCE_QUOTE=evidence_quote,
            EMAIL_TEXT=email_text,
            PARENT_CONTEXT=parent_context,
            REFERENCE_DATE=self.reference_date or "",
            RECHECK=recheck,
        )

    def _enum_values(self, key: str, enum_options: str) -> List[Tuple[str, str]]:
        """(value, meaning) of every allowed value of an enum field, in config order.

        The allowed values come from the validation config (``enum_options``); the
        meanings come from enum_semantics.toml. A value without a meaning keeps an
        empty one, but check_config_alignment aborts a run before that can happen.
        """
        allowed = [v.strip() for v in str(enum_options or "").split(",") if v.strip()]
        meanings = (self._enum_semantics_map.get(self._leaf_field_name(key), {}) or {}).get("values", {}) or {}
        return [(v, str(meanings.get(v, "")).strip()) for v in allowed]

    def _render_enum(self, key: str, email_text: str, values: List[Tuple[str, str]],
                     parent_context: str = "", recheck: bool = False) -> str:
        """Render the neutral enum prompt. The expected value is never passed in."""
        leaf = self._leaf_field_name(key)
        return self._tpl_enum.render(
            FIELD_KEY=leaf,
            FIELD_MEANING=str((self._enum_semantics_map.get(leaf, {}) or {}).get("meaning", "")).strip(),
            VALUES=values,
            EMAIL_TEXT=email_text,
            PARENT_CONTEXT=parent_context,
            RECHECK=recheck,
        )

    @staticmethod
    def _enum_schema(values: List[Tuple[str, str]]) -> Dict:
        """Answer schema of the enum judge, restricted to the allowed values."""
        return {
            "type": "object",
            "properties": {
                "value": {"type": "string", "enum": [v for v, _ in values] + [ENUM_NOT_STATED]},
                "confidence": {"type": "number"},
                "reason": {"type": "string"},
            },
            "required": ["value", "confidence", "reason"],
        }

    @staticmethod
    def _expected_bool_true(expected_value: Any) -> bool:
        """True if the expected boolean value represents truthiness."""
        return str(expected_value).strip().lower() in ("true", "1", "yes")

    @classmethod
    def _state_matches_expected(cls, state: str, expected_value: Any) -> bool:
        """Map a reported condition_state to a verdict for the expected value.

        expected true  -> valid only when the email asserts the condition.
        expected false -> valid when the email does NOT assert it (silent / future
                          promise) or explicitly contradicts it.
        """
        state = (state or "").strip().lower()
        if cls._expected_bool_true(expected_value):
            return state == "asserted"
        return state in ("not_asserted", "contradicted")

    def _boolean_semantics(self, key: str) -> str:
        """Return the use-case-specific meaning of a boolean field."""
        leaf = self._leaf_field_name(key)

        # isOverdue exists in two use cases with different semantics.
        if leaf == "isOverdue":
            if str(key).startswith("invoices["):
                return self._boolean_semantics_map.get(
                    "invoice_isOverdue",
                    self._boolean_semantics_map.get("isOverdue", ""),
                )

            return self._boolean_semantics_map.get(
                "borrowed_item_isOverdue",
                self._boolean_semantics_map.get("isOverdue", ""),
            )

        return self._boolean_semantics_map.get(leaf, "")
    # ------------------------------------------------------------------
    # Validation logic
    # ------------------------------------------------------------------

    def validate_element(
        self,
        key: str,
        expected_value: Any,
        val_type: str,
        email_text: str,
        gt_json: Optional[Dict] = None,
        enum_options: str = "",
        parent_context: Optional[Dict] = None,
    ) -> LLMValidationResult:
        """Run dual-pass validation for a single missing element."""
        total_tokens = 0
        total_time = 0.0
        ev_str = str(expected_value)

        # Identity of the array entry this field belongs to (e.g. which summit),
        # so every pass anchors to the right entry when several are described.
        ctx_str = self._format_parent_context(key, parent_context)

        email_len = len(email_text) if email_text else 0
        if self._log:
            extra = f" enum_options='{enum_options}'" if enum_options else ""
            if ctx_str:
                extra += " +parent_ctx"
            self._log(f"        LLM P1 → key={key} type={val_type} expected='{ev_str}' email_chars={email_len}{extra}")

        if email_len == 0:
            if self._log:
                self._log(f"        LLM P1 → SKIP: empty email text", level="error")
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type=val_type,
                evidence_found=False, evidence_quote="",
                judgement_valid=False, judgement_confidence=0,
                judgement_reason="Empty email text provided to LLM",
                accepted=False, error=True,
            )

        # ---- Enums take a dedicated, blind path without the evidence pass ----
        # The evidence pass shows the expected value, so the enum judge replaces it
        # and reads the whole email itself.
        if val_type == "enum":
            return self._judge_enum(
                key=key, expected_value=expected_value, email_text=email_text,
                enum_options=enum_options, parent_context=ctx_str,
            )

        # ---- PASS 1: Evidence extraction ----
        p1_prompt = self._render_evidence(
            key, val_type, ev_str, email_text,
            enum_options=enum_options, parent_context=ctx_str,
        )

        if self._log:
            self._log(f"        LLM P1 → prompt length: {len(p1_prompt)} chars, sending to {self.model}...")

        p1_result, p1_time, p1_tokens = self._call_llm(
            p1_prompt, schema=self._SCHEMA_EVIDENCE, think=self.think_evidence,
        )
        total_tokens += p1_tokens
        total_time += p1_time

        if p1_result is None:
            if self._log:
                self._log(f"        LLM P1 → FAILED: no parseable response (time={p1_time:.1f}s)", level="error")
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type=val_type,
                evidence_found=False, evidence_quote="",
                judgement_valid=False, judgement_confidence=0,
                judgement_reason="Pass 1 LLM call failed",
                accepted=False, error=True,
                total_tokens=total_tokens, total_time=total_time,
            )

        evidence_found = bool(p1_result.get("found", False))
        evidence_quote = str(p1_result.get("quote", "NONE")).strip()

        if self._log:
            self._log(f"        LLM P1 → found={evidence_found} quote='{evidence_quote[:60]}' ({p1_time:.1f}s, {p1_tokens}tok)")

        # ---- Booleans take a dedicated, polarity-safe path ----
        # The generic P2/P3 judge asks "is EXPECTED_VALUE present?", which forces a
        # double-negative judgement on false booleans that small models routinely
        # invert. The boolean judge instead reports the condition's STATE and Python
        # decides the verdict, which also covers the correct-absence case
        # (expected false + no asserting language).
        if val_type == "boolean":
            return self._judge_boolean(
                key=key, expected_value=expected_value, email_text=email_text,
                evidence_found=evidence_found, evidence_quote=evidence_quote,
                parent_context=ctx_str, base_tokens=total_tokens, base_time=total_time,
            )

        if not evidence_found or evidence_quote.upper() == "NONE" or not evidence_quote:
            if self._log:
                self._log(f"        LLM P1 → no evidence, skipping P2", level="warn")
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type=val_type,
                evidence_found=False, evidence_quote=evidence_quote,
                judgement_valid=False, judgement_confidence=0,
                judgement_reason="No evidence found in email text",
                accepted=False, total_tokens=total_tokens, total_time=total_time,
            )

        # ---- PASS 2: Judgement ----
        # Pass the FULL email (not just the P1 quote) so the judge can verify the
        # expected value against the source and recover from an under-extracted
        # quote (e.g. P1 returned only the first name of a full name).
        p2_prompt = self._render_judgement(
            key, val_type, ev_str, evidence_quote,
            email_text=email_text, enum_options=enum_options,
            parent_context=ctx_str,
        )
        p2_result, p2_time, p2_tokens = self._call_llm(
            p2_prompt, schema=self._SCHEMA_VERDICT, think=self.think_judgement,
        )
        total_tokens += p2_tokens
        total_time += p2_time

        if p2_result is None:
            if self._log:
                self._log(f"        LLM P2 → FAILED: no parseable response (time={p2_time:.1f}s)", level="error")
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type=val_type,
                evidence_found=True, evidence_quote=evidence_quote,
                judgement_valid=False, judgement_confidence=0,
                judgement_reason="Pass 2 LLM call failed",
                accepted=False, error=True,
                total_tokens=total_tokens, total_time=total_time,
            )

        judgement_valid = bool(p2_result.get("valid", False))
        judgement_confidence = float(p2_result.get("confidence", 0))
        judgement_reason = str(p2_result.get("reason", ""))

        if self._log:
            v = "VALID" if judgement_valid else "INVALID"
            self._log(f"        LLM P2 → {v} conf={judgement_confidence:.0f}% reason='{judgement_reason[:80]}' ({p2_time:.1f}s)")

        # ---- Consensus: both must agree ----
        if evidence_found and judgement_valid:
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type=val_type,
                evidence_found=True, evidence_quote=evidence_quote,
                judgement_valid=True, judgement_confidence=judgement_confidence,
                judgement_reason=judgement_reason,
                accepted=True, total_tokens=total_tokens, total_time=total_time,
            )

        # ---- Optional PASS 3: Tiebreaker ----
        # Booleans never reach here — they return early via _judge_boolean(), which
        # runs its own polarity-safe recovery pass. The `val_type != "boolean"`
        # guard is kept as a defensive no-op for non-boolean types only.
        if (
            self.use_tiebreaker
            and evidence_found
            and not judgement_valid
            and val_type != "boolean"
        ):
            if self._log:
                self._log(f"        LLM P3 → tiebreaker (P1=found, P2=rejected)...")

            # The tiebreaker also gets the full email so it can re-derive the
            # value from the source rather than re-judging P1's (possibly partial)
            # quote — the quote that made P2 reject may simply be truncated.
            p3_prompt = self._render_tiebreaker(
                key, val_type, ev_str, evidence_quote, judgement_reason,
                email_text=email_text, enum_options=enum_options,
                parent_context=ctx_str,
            )
            p3_result, p3_time, p3_tokens = self._call_llm(
                p3_prompt, schema=self._SCHEMA_VERDICT, think=self.think_tiebreaker,
            )
            total_tokens += p3_tokens
            total_time += p3_time

            # A failed tiebreaker call is inconclusive, not a confirmed error.
            p3_failed = p3_result is None
            tiebreaker_valid = False
            if not p3_failed:
                tiebreaker_valid = bool(p3_result.get("valid", False))

            if self._log:
                tb = "FAILED" if p3_failed else ("VALID" if tiebreaker_valid else "INVALID")
                self._log(f"        LLM P3 → {tb} ({p3_time:.1f}s)")

            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type=val_type,
                evidence_found=True, evidence_quote=evidence_quote,
                judgement_valid=judgement_valid,
                judgement_confidence=judgement_confidence,
                judgement_reason=judgement_reason,
                accepted=tiebreaker_valid,
                tiebreaker_used=True,
                tiebreaker_valid=None if p3_failed else tiebreaker_valid,
                error=p3_failed,
                total_tokens=total_tokens, total_time=total_time,
            )

        # No consensus, not accepted
        return LLMValidationResult(
            key=key, expected_value=expected_value, val_type=val_type,
            evidence_found=evidence_found, evidence_quote=evidence_quote,
            judgement_valid=judgement_valid,
            judgement_confidence=judgement_confidence,
            judgement_reason=judgement_reason,
            accepted=False, total_tokens=total_tokens, total_time=total_time,
        )

    def _judge_boolean(
        self,
        key: str,
        expected_value: Any,
        email_text: str,
        evidence_found: bool,
        evidence_quote: str,
        parent_context: str,
        base_tokens: int,
        base_time: float,
    ) -> LLMValidationResult:
        """Polarity-safe boolean validation.

        Flow:
          1. Fast path — expected false AND P1 found no asserting language → ACCEPT
             (correct absence), no extra LLM call.
          2. Boolean judge — the model reports the condition's STATE (asserted /
             not_asserted / contradicted) from the FULL email; Python maps that to a
             verdict. Because the model never sees the expected value, it cannot
             invert the true/false polarity. Seeing the whole email also lets it
             find signals P1 missed (e.g. a Zoom link → isVirtual asserted).
          3. Recovery — if the judge's verdict would reject, a second 'second
             opinion' pass re-derives the state; a corrected state can rescue a
             false rejection. A genuine mismatch is re-confirmed and stays rejected.
        """
        total_tokens = base_tokens
        total_time = base_time
        exp_true = self._expected_bool_true(expected_value)
        no_evidence = (not evidence_found) or evidence_quote.upper() == "NONE" or not evidence_quote
        semantics = self._boolean_semantics(key)

        # 1) Correct-absence fast path (expected false, nothing asserted in P1).
        if (not exp_true) and no_evidence:
            if self._log:
                self._log("        BOOL → no asserting language for expected-false → ACCEPTED (correct absence)")
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type="boolean",
                evidence_found=False, evidence_quote="",
                judgement_valid=True, judgement_confidence=100,
                judgement_reason="No asserting language found — correct for boolean=false",
                accepted=True, condition_state="not_asserted",
                total_tokens=total_tokens, total_time=total_time,
            )

        # 2) Boolean judge (neutral state report).
        p2_prompt = self._render_boolean(
            key, email_text, semantics=semantics, evidence_quote=evidence_quote,
            parent_context=parent_context, recheck=False,
        )
        p2_result, p2_time, p2_tokens = self._call_llm(
            p2_prompt, schema=self._SCHEMA_BOOLEAN, think=self.think_judgement,
        )
        total_tokens += p2_tokens
        total_time += p2_time

        if p2_result is None:
            if self._log:
                self._log(f"        BOOL judge → FAILED: no parseable response (time={p2_time:.1f}s)", level="error")
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type="boolean",
                evidence_found=evidence_found, evidence_quote=evidence_quote,
                judgement_valid=False, judgement_confidence=0,
                judgement_reason="Boolean judge LLM call failed",
                accepted=False, error=True,
                total_tokens=total_tokens, total_time=total_time,
            )

        state = str(p2_result.get("condition_state", "")).strip().lower()
        confidence = float(p2_result.get("confidence", 0))
        reason = str(p2_result.get("reason", ""))
        valid = self._state_matches_expected(state, expected_value)

        if self._log:
            self._log(f"        BOOL judge → state={state} → {'VALID' if valid else 'INVALID'} "
                      f"conf={confidence:.0f}% ({p2_time:.1f}s)")

        if valid:
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type="boolean",
                evidence_found=evidence_found, evidence_quote=evidence_quote,
                judgement_valid=True, judgement_confidence=confidence,
                judgement_reason=reason,
                accepted=True, condition_state=state,
                total_tokens=total_tokens, total_time=total_time,
            )

        # 3) Recovery / second opinion (booleans now DO get a recovery pass).
        if not self.use_tiebreaker:
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type="boolean",
                evidence_found=evidence_found, evidence_quote=evidence_quote,
                judgement_valid=False, judgement_confidence=confidence,
                judgement_reason=reason,
                accepted=False, condition_state=state,
                total_tokens=total_tokens, total_time=total_time,
            )

        if self._log:
            self._log(f"        BOOL → recovery (judge state={state} rejects expected={expected_value})...")

        p3_prompt = self._render_boolean(
            key, email_text, semantics=semantics, evidence_quote=evidence_quote,
            parent_context=parent_context, recheck=True,
        )
        p3_result, p3_time, p3_tokens = self._call_llm(
            p3_prompt, schema=self._SCHEMA_BOOLEAN, think=self.think_tiebreaker,
        )
        total_tokens += p3_tokens
        total_time += p3_time

        p3_failed = p3_result is None
        if p3_failed:
            if self._log:
                self._log(f"        BOOL recovery → FAILED ({p3_time:.1f}s)", level="error")
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type="boolean",
                evidence_found=evidence_found, evidence_quote=evidence_quote,
                judgement_valid=False, judgement_confidence=confidence,
                judgement_reason=reason,
                accepted=False, condition_state=state,
                tiebreaker_used=True, tiebreaker_valid=None,
                error=True, total_tokens=total_tokens, total_time=total_time,
            )

        state3 = str(p3_result.get("condition_state", "")).strip().lower()
        reason3 = str(p3_result.get("reason", ""))
        valid3 = self._state_matches_expected(state3, expected_value)

        if self._log:
            self._log(f"        BOOL recovery → state={state3} → {'VALID (rescued)' if valid3 else 'INVALID (upheld)'} ({p3_time:.1f}s)")

        return LLMValidationResult(
            key=key, expected_value=expected_value, val_type="boolean",
            evidence_found=evidence_found, evidence_quote=evidence_quote,
            judgement_valid=valid,  # the first judge's verdict
            judgement_confidence=confidence,
            judgement_reason=(reason3 or reason),
            accepted=valid3,
            condition_state=state3,  # the recovery state that drove the final verdict
            tiebreaker_used=True, tiebreaker_valid=valid3,
            total_tokens=total_tokens, total_time=total_time,
        )

    def _judge_enum(
        self,
        key: str,
        expected_value: Any,
        email_text: str,
        enum_options: str,
        parent_context: str,
    ) -> LLMValidationResult:
        """Blind enum validation.

        Flow:
          1. Enum judge: the model names the allowed value that the full email
             states, or "not_stated", without seeing the expected value. Python
             accepts when that value equals the expected value.
          2. Recovery: when the first value differs, a second, independent pass
             re-derives the value. The element is accepted only when the recovery
             value equals the expected value.

        ``evidence_found`` is False only when the final answer is "not_stated", so
        that clean.py nulls an enum only when the email omits it and never when it
        states a different value.
        """
        values = self._enum_values(key, enum_options)
        expected = str(expected_value).strip()
        if not values:
            if self._log:
                self._log(f"        ENUM → no allowed values configured for {key}", level="error")
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type="enum",
                evidence_found=False, evidence_quote="",
                judgement_valid=False, judgement_confidence=0,
                judgement_reason="No allowed enum values configured",
                accepted=False, error=True,
            )
        schema = self._enum_schema(values)

        def ask(recheck: bool):
            prompt = self._render_enum(key, email_text, values, parent_context=parent_context, recheck=recheck)
            think = self.think_tiebreaker if recheck else self.think_judgement
            result, t, tok = self._call_llm(prompt, schema=schema, think=think)
            if result is None:
                return None, 0.0, "", t, tok
            return (str(result.get("value", "")).strip(), float(result.get("confidence", 0) or 0),
                    str(result.get("reason", "")), t, tok)

        choice1, conf1, reason1, t1, k1 = ask(recheck=False)
        total_time, total_tokens = t1, k1
        if choice1 is None:
            if self._log:
                self._log(f"        ENUM judge → FAILED: no parseable response (time={t1:.1f}s)", level="error")
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type="enum",
                evidence_found=False, evidence_quote="",
                judgement_valid=False, judgement_confidence=0,
                judgement_reason="Enum judge LLM call failed",
                accepted=False, error=True, total_tokens=total_tokens, total_time=total_time,
            )
        valid1 = choice1 == expected
        if self._log:
            self._log(f"        ENUM judge → value={choice1} → {'VALID' if valid1 else 'INVALID'} "
                      f"conf={conf1:.0f}% ({t1:.1f}s)")
        if valid1 or not self.use_tiebreaker:
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type="enum",
                evidence_found=choice1 != ENUM_NOT_STATED, evidence_quote="",
                judgement_valid=valid1, judgement_confidence=conf1, judgement_reason=reason1,
                accepted=valid1, enum_first_choice=choice1, enum_choice=choice1,
                total_tokens=total_tokens, total_time=total_time,
            )

        if self._log:
            self._log(f"        ENUM → recovery (judge value={choice1} differs from expected={expected})...")
        choice2, conf2, reason2, t2, k2 = ask(recheck=True)
        total_time += t2
        total_tokens += k2
        if choice2 is None:
            if self._log:
                self._log(f"        ENUM recovery → FAILED ({t2:.1f}s)", level="error")
            return LLMValidationResult(
                key=key, expected_value=expected_value, val_type="enum",
                evidence_found=choice1 != ENUM_NOT_STATED, evidence_quote="",
                judgement_valid=False, judgement_confidence=conf1, judgement_reason=reason1,
                accepted=False, enum_first_choice=choice1, enum_choice=choice1,
                tiebreaker_used=True, tiebreaker_valid=None, error=True,
                total_tokens=total_tokens, total_time=total_time,
            )
        valid2 = choice2 == expected
        if self._log:
            self._log(f"        ENUM recovery → value={choice2} → {'VALID (rescued)' if valid2 else 'INVALID (upheld)'} ({t2:.1f}s)")
        return LLMValidationResult(
            key=key, expected_value=expected_value, val_type="enum",
            evidence_found=choice2 != ENUM_NOT_STATED, evidence_quote="",
            judgement_valid=False, judgement_confidence=conf1,
            judgement_reason=(reason2 or reason1),
            accepted=valid2, enum_first_choice=choice1, enum_choice=choice2,
            tiebreaker_used=True, tiebreaker_valid=valid2,
            total_tokens=total_tokens, total_time=total_time,
        )

    def validate_all(
        self,
        missing_elements: list,
        email_text: str,
        gt_json: Optional[Dict] = None,
        enum_resolver=None,
    ) -> List[LLMValidationResult]:
        """
        Validate all MissingElement objects from the regex validator.

        Parameters
        ----------
        enum_resolver : callable or None
            If provided, called as enum_resolver(leaf_key) -> str or None.
            Returns comma-separated allowed enum values for that key,
            e.g. "bank_transfer, payment_portal, both".
        """
        if self._log:
            self._log(
                f"      LLM validate_all: {len(missing_elements)} elements, "
                f"email={len(email_text)} chars"
            )
        results = []
        for idx, elem in enumerate(missing_elements):
            if self._log:
                self._log(f"      [{idx+1}/{len(missing_elements)}] {elem.type}: {elem.key} = '{elem.value}'")

            # Resolve enum options if this is an enum field
            enum_options = ""
            if elem.type == "enum" and enum_resolver is not None:
                resolved = enum_resolver(elem.key)
                if resolved:
                    enum_options = resolved

            r = self.validate_element(
                key=elem.key,
                expected_value=elem.value,
                val_type=elem.type,
                email_text=email_text,
                gt_json=gt_json,
                enum_options=enum_options,
                parent_context=getattr(elem, "parent_context", None),
            )
            results.append(r)
        return results