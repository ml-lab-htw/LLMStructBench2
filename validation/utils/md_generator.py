from __future__ import annotations

import json
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional


@dataclass
class FileReport:
    """Validation results for a single output JSON file."""
    file: str
    scenario: str
    flavour: str
    total_cases: int
    case_results: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class MarkdownValidationReport:
    """
    Generates a Markdown report from validation run data.

    Structure:
      1. Summary table (model, run, totals, pass rate)
      2. Error heatmap — keys sorted by error count, grouped by scenario,
         so you can immediately see which GT fields break most often.
      3. Per-scenario sections (parent groups) with:
         - Per-flavour subsections (child groups) containing:
           - Per-case: either "Passed" or full error timeline
             (regex pattern that failed → P1 evidence → P2 judgement → P3 tiebreaker)
    """

    run_id: str
    model: str
    timestamp: str
    total_cases: int
    total_flagged: int
    total_errors: int
    file_reports: List[FileReport]

    # ---------------------------
    # Construction
    # ---------------------------

    @classmethod
    def from_run(
        cls,
        run_id: str,
        model: str,
        total_cases: int,
        total_flagged: int,
        total_errors: int,
        file_reports: List[Dict[str, Any]],
    ) -> "MarkdownValidationReport":
        parsed = []
        for entry in file_reports:
            parsed.append(FileReport(
                file=entry["file"],
                scenario=entry["scenario"],
                flavour=entry["flavour"],
                total_cases=entry["total_cases"],
                case_results=entry.get("case_results", []),
            ))

        return cls(
            run_id=run_id,
            model=model,
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            total_cases=total_cases,
            total_flagged=total_flagged,
            total_errors=total_errors,
            file_reports=parsed,
        )

    # ---------------------------
    # Public API
    # ---------------------------

    def save(self, output_dir: str | Path, filename: Optional[str] = None) -> Path:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        if filename is None:
            filename = f"{self.run_id}.md"
        if not filename.lower().endswith(".md"):
            filename += ".md"
        out_path = output_dir / filename
        out_path.write_text(self.render_markdown(), encoding="utf-8")
        return out_path

    def render_markdown(self) -> str:
        md: List[str] = []

        md.append(f"# Validation Report — {self._e(self.run_id)}")
        md.append("")
        md.append(self._render_summary_table())
        md.append("")

        # ---- Error heatmap ----
        md.append(self._render_error_heatmap())
        md.append("")

        # ---- Scenario → flavour → case hierarchy ----
        scenarios = self._group_by_scenario()
        for scenario_name in sorted(scenarios.keys()):
            flavours = scenarios[scenario_name]
            md.append(self._render_scenario_section(scenario_name, flavours))
            md.append("")

        return "\n".join(md)

    # ==================================================================
    # 1. Summary table
    # ==================================================================

    def _pass_rate(self) -> float:
        if self.total_cases == 0:
            return 0.0
        clean = self.total_cases - self.total_errors
        return (clean / self.total_cases) * 100

    def _render_summary_table(self) -> str:
        total_accepted = self.total_flagged - self.total_errors
        tb_count = sum(
            1 for fr in self.file_reports
            for cr in fr.case_results
            for m in cr.get("missing", [])
            if m.get("tiebreaker_used")
        )
        implicit_count = sum(
            1 for fr in self.file_reports
            for cr in fr.case_results
            for m in cr.get("missing", [])
            if m.get("implicit_count")
        )
        # Inconclusive = LLM call failed / unparseable. These are counted within
        # total_errors (conservatively treated as rejections) but called out
        # separately so they are not read as confirmed generation errors.
        inconclusive_count = sum(
            1 for fr in self.file_reports
            for cr in fr.case_results
            for m in cr.get("missing", [])
            if m.get("inconclusive")
        )
        confirmed_errors = self.total_errors - inconclusive_count

        # Boolean decision states — how false/true verdicts were reached:
        # asserted (→true), not_asserted (absence→false), contradicted (opposite→false).
        bool_states: Dict[str, int] = defaultdict(int)
        for fr in self.file_reports:
            for cr in fr.case_results:
                for m in cr.get("missing", []):
                    if m.get("type") == "boolean":
                        bool_states[m.get("condition_state") or "unknown"] += 1

        rows = [
            "| Metric | Value |",
            "|--------|-------|",
            f"| Generated | {self.timestamp} |",
            f"| Model | `{self._e(self.model)}` |",
            f"| Run | `{self._e(self.run_id)}` |",
            f"| Files processed | {len(self.file_reports)} |",
            f"| Total cases | {self.total_cases} |",
            f"| Regex → flagged for LLM | {self.total_flagged} |",
            f"| LLM → accepted | {total_accepted} |",
            f"| LLM → rejected | **{self.total_errors}** |",
            f"| ↳ confirmed missing | {confirmed_errors} |",
            f"| ↳ inconclusive (LLM call failed) | {inconclusive_count} |",
            f"| Tiebreaker invoked | {tb_count} |",
            f"| Pass rate | **{self._pass_rate():.1f}%** |",
        ]
        if bool_states:
            total_bool = sum(bool_states.values())
            rows.append(f"| Boolean decisions | {total_bool} |")
            for st in ("asserted", "not_asserted", "contradicted", "unknown"):
                if bool_states.get(st):
                    rows.append(f"| ↳ {st} | {bool_states[st]} |")
        return "\n".join(rows)

    # ==================================================================
    # 2. Error heatmap — which keys fail most, across all scenarios
    # ==================================================================

    def _render_error_heatmap(self) -> str:
        md: List[str] = []
        md.append("## Error Heatmap")
        md.append("")
        md.append("Keys with the highest error accumulation across all files, sorted by count.")
        md.append("Use this to identify systematic generation pipeline issues.")
        md.append("")

        # Collect: (leaf_key, type) → { scenario → error_count }
        key_errors: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
        key_types: Dict[str, str] = {}

        for fr in self.file_reports:
            for cr in fr.case_results:
                for m in cr.get("missing", []):
                    if not m.get("accepted", False):
                        leaf = self._leaf_key(m.get("key", ""))
                        key_errors[leaf][fr.scenario] += 1
                        key_types[leaf] = m.get("type", "")

        if not key_errors:
            md.append("_No errors detected._")
            return "\n".join(md)

        # Sort by total errors descending
        sorted_keys = sorted(
            key_errors.items(),
            key=lambda kv: sum(kv[1].values()),
            reverse=True,
        )

        # Only show keys with at least 2 errors (filter noise)
        sorted_keys = [(k, sc) for k, sc in sorted_keys if sum(sc.values()) >= 2]

        if not sorted_keys:
            md.append("_No recurring errors (all errors are single occurrences)._")
            return "\n".join(md)

        md.append("| Key | Type | Total | Scenarios affected |")
        md.append("|-----|------|-------|--------------------|")
        for leaf, scenario_counts in sorted_keys:
            total = sum(scenario_counts.values())
            vtype = key_types.get(leaf, "")
            affected = ", ".join(
                f"{s} ({c})" for s, c in
                sorted(scenario_counts.items(), key=lambda x: -x[1])
            )
            md.append(f"| `{self._e(leaf)}` | {vtype} | **{total}** | {affected} |")

        md.append("")
        return "\n".join(md)

    # ==================================================================
    # 3. Scenario → flavour → case hierarchy
    # ==================================================================

    def _group_by_scenario(self) -> Dict[str, List[FileReport]]:
        groups: Dict[str, List[FileReport]] = defaultdict(list)
        for fr in self.file_reports:
            groups[fr.scenario].append(fr)
        return groups

    def _render_scenario_section(self, scenario: str, flavours: List[FileReport]) -> str:
        md: List[str] = []

        # Scenario-level stats
        total_cases = sum(fr.total_cases for fr in flavours)
        total_errors = sum(
            1 for fr in flavours
            for cr in fr.case_results
            for m in cr.get("missing", [])
            if not m.get("accepted", False)
        )
        total_flagged = sum(
            len(cr.get("missing", []))
            for fr in flavours
            for cr in fr.case_results
        )

        md.append(f"## {self._e(scenario)}")
        md.append("")
        md.append(
            f"**{total_cases} cases** across {len(flavours)} flavour(s) — "
            f"**{total_flagged} flagged**, **{total_errors} errors**"
        )
        md.append("")

        for fr in sorted(flavours, key=lambda f: f.flavour):
            md.append(self._render_flavour_section(fr))
            md.append("")

        return "\n".join(md)

    def _render_flavour_section(self, fr: FileReport) -> str:
        md: List[str] = []

        total_matched = sum(cr.get("matched", 0) for cr in fr.case_results)
        total_missing = sum(len(cr.get("missing", [])) for cr in fr.case_results)
        errors = sum(
            1 for cr in fr.case_results
            for m in cr.get("missing", [])
            if not m.get("accepted", False)
        )

        status = "✅" if errors == 0 else f"❌ {errors} errors"
        md.append(f"### {self._e(fr.flavour)} — {status}")
        md.append("")
        md.append(f"`{self._e(fr.file)}`  ")
        md.append(
            f"Cases: {fr.total_cases} — "
            f"Matched: {total_matched} — "
            f"Flagged: {total_missing}"
        )
        md.append("")

        for cr in fr.case_results:
            missing = cr.get("missing", [])
            case_id = cr.get("case_id", "?")
            matched = cr.get("matched", 0)

            has_errors = any(not m.get("accepted", False) for m in missing)

            if not missing:
                md.append(f"**Case {case_id}:** Passed ✅ ({matched} fields)  ")
                continue

            if not has_errors:
                # All flagged items accepted by the LLM — log each decision in
                # short form (collapsed) so accepted verdicts + reasons are recorded.
                md.append(f"<details>")
                md.append(
                    f"<summary><strong>Case {case_id}:</strong> Passed ✅ "
                    f"({matched} matched, {len(missing)} resolved by LLM)</summary>"
                )
                md.append("")
                for m in missing:
                    md.append(self._render_decision_short(m))
                md.append("")
                md.append("</details>")
                md.append("")
                continue

            # Has real errors — show full timeline in collapsible
            error_count = sum(1 for m in missing if not m.get("accepted", False))
            md.append(f"<details>")
            md.append(
                f"<summary><strong>Case {case_id}:</strong> "
                f"❌ {error_count} error(s) — {matched} matched, {len(missing)} flagged</summary>"
            )
            md.append("")

            for m in missing:
                md.append(self._render_error_timeline(m))
                md.append("")

            md.append("</details>")
            md.append("")

        return "\n".join(md)

    # ==================================================================
    # Short-form decision log (one line per accepted LLM verdict)
    # ==================================================================

    def _render_decision_short(self, m: Dict[str, Any]) -> str:
        """One-line decision entry: verdict + (boolean state) + truncated reason."""
        key = m.get("key", "")
        value = str(m.get("value", ""))
        vtype = m.get("type", "")
        accepted = m.get("accepted", False)
        icon = "✅" if accepted else ("⚠️" if m.get("inconclusive") else "❌")
        parts = [f"- {icon} `{self._e(key)}` = `{self._e(value)}` ({vtype})"]
        cs = m.get("condition_state")
        if vtype == "boolean" and cs:
            parts.append(f"[{self._e(cs)}]")
        if m.get("tiebreaker_used"):
            parts.append("(recovery)")
        reason = (m.get("judgement_reason") or "").strip()
        if reason:
            parts.append(f"— {self._e(reason[:100])}")
        return " ".join(parts)

    # ==================================================================
    # Error timeline for a single flagged item
    # ==================================================================

    def _render_error_timeline(self, m: Dict[str, Any]) -> str:
        """Full trace: regex miss → P1 → P2 → P3 → final verdict."""
        lines: List[str] = []

        key = m.get("key", "")
        value = str(m.get("value", ""))
        vtype = m.get("type", "")
        accepted = m.get("accepted", False)

        icon = "✅" if accepted else "❌"
        lines.append(f"**{icon} `{self._e(key)}` = `{self._e(value)}` ({vtype})**")
        lines.append("")

        # Step 1: regex
        regex_info = m.get("regex_patterns_tried", "")
        lines.append(f"1. **Regex:** no match found in email text")
        if regex_info:
            lines.append(f"   Patterns tried: `{self._e(regex_info[:120])}`")

        # Step 2: P1 evidence
        if m.get("evidence_found"):
            quote = m.get("evidence_quote", "")
            lines.append(f"2. **P1 Evidence:** found → `{self._e(quote[:80])}`")
        else:
            lines.append(f"2. **P1 Evidence:** ❌ no evidence found in email")

        # Step 3: P2 judgement
        if m.get("evidence_found"):
            if m.get("judgement_valid"):
                lines.append(
                    f"3. **P2 Judgement:** ✅ valid "
                    f"({m.get('judgement_confidence', 0):.0f}%) — "
                    f"{self._e(m.get('judgement_reason', ''))}"
                )
            else:
                lines.append(
                    f"3. **P2 Judgement:** ❌ invalid "
                    f"({m.get('judgement_confidence', 0):.0f}%) — "
                    f"{self._e(m.get('judgement_reason', ''))}"
                )
        else:
            lines.append(f"3. **P2 Judgement:** — (skipped, no evidence)")

        # Boolean condition state: distinguishes absence (no mention) from a
        # confirmed opposite, so a false verdict's basis is explicit.
        cs = m.get("condition_state")
        if m.get("type") == "boolean" and cs:
            meaning = {
                "asserted": "email asserts the condition (→ true)",
                "not_asserted": "no mention / future promise — absence (→ false)",
                "contradicted": "email asserts the opposite (→ false)",
            }.get(cs, "")
            lines.append(f"   Condition state: **{self._e(cs)}** — {meaning}")

        # Step 4: P3 tiebreaker
        if m.get("tiebreaker_used"):
            if m.get("tiebreaker_valid"):
                lines.append(f"4. **P3 Tiebreaker:** ✅ accepted")
            else:
                lines.append(f"4. **P3 Tiebreaker:** ❌ rejected")
        else:
            lines.append(f"4. **P3 Tiebreaker:** — (not needed)")

        # Final
        if accepted:
            lines.append(f"5. **Result:** ✅ Accepted")
        elif m.get("inconclusive"):
            lines.append(
                f"5. **Result:** ⚠️ **Inconclusive — LLM call failed; "
                f"treated as a rejection (not a confirmed generation error)**"
            )
        else:
            lines.append(f"5. **Result:** ❌ **Value missing from generated email**")

        return "\n".join(lines)

    # ==================================================================
    # Helpers
    # ==================================================================

    @staticmethod
    def _leaf_key(key_path: str) -> str:
        """'borrowedItems[0].quantity' → 'quantity'"""
        import re
        if not key_path:
            return key_path
        s = key_path.split(".")[-1]
        return re.sub(r"\[\d+\]$", "", s)

    @staticmethod
    def _e(s: str) -> str:
        """Escape for markdown tables."""
        s = s.replace("\\", "\\\\")
        s = s.replace("|", "\\|")
        s = s.replace("`", "\\`")
        return s