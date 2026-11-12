from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple, Optional


@dataclass
class MarkdownDatasetReport:
    """
    Generates a Markdown report from a JSON dataset structured like:
      {
        "cases": [{"emailText": "...", "groundTruth": {...}}, ...],
        "configs": {"gt": {...}, "json_message": {...}}
      }

    Output:
      - Config tables for configs.gt and configs.json_message
      - Collapsible sections for each case with:
          - Pretty JSON groundTruth
          - Email text in a framed block
    """

    data: Dict[str, Any]

    # ---------------------------
    # Construction helpers
    # ---------------------------
    @classmethod
    def from_file(cls, json_path: str | Path) -> "MarkdownDatasetReport":
        json_path = Path(json_path)
        with json_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        return cls(data=data)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "MarkdownDatasetReport":
        """
        Initialize directly from an in-memory Python object (dict),
        without loading from disk.
        """
        if not isinstance(data, dict):
            raise TypeError("data must be a dict")

        return cls(data=data)

    # ---------------------------
    # Public API
    # ---------------------------
    def save(self, output_dir: str | Path, filename: Optional[str] = None) -> Path:
        """
        Render markdown and save it to output_dir/filename.

        If filename is None, a timestamped name is used.
        Returns the created Path.
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        if filename is None:
            filename = f"dataset_report_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.md"
        if not filename.lower().endswith(".md"):
            filename += ".md"

        out_path = output_dir / filename
        out_path.write_text(self.render_markdown(), encoding="utf-8")
        return out_path

    def render_markdown(self, max_cases_if_no_html: int = 3) -> str:
        """
        Create the full markdown string.

        Uses HTML <details> to emulate tabs/collapsibles.
        If your renderer strips HTML, you can switch by setting `use_html_details=False`
        below (or adapt for your target platform).
        """
        cases = self._get_cases()
        configs = self._get_configs()

        gt_cfg = configs.get("gt", {})
        jm_cfg = configs.get("json_message", {})

        md: List[str] = []
        md.append("# Dataset Report")
        md.append("")
        md.append(f"- Cases: **{len(cases)}**")
        md.append("")

        # ---------------------------
        # Config tables
        # ---------------------------
        md.append("## Configuration")
        md.append("")
        md.append("### Ground truth object generation (`configs.gt`)")
        md.append("")
        md.append(self._render_config_tables(gt_cfg))
        md.append("")
        md.append("### JSON-to-email message generation (`configs.json_message`)")
        md.append("")
        md.append(self._render_config_tables(jm_cfg))
        md.append("")

        # ---------------------------
        # Cases
        # ---------------------------
        md.append("## Cases")

        # Use collapsibles for all cases.
        for idx, case in enumerate(cases, start=1):
            title = f"Example Case {idx}"
            md.append(f"<details {'open' if idx == 1 else ''}>")
            md.append(f"<summary><strong>{self._escape_html(title)}</strong></summary>")
            md.append("")
            md.append(self._render_case(case, idx))
            md.append("")
            md.append("</details>")
            md.append("")
            if idx != len(cases):
                md.append("---")
                md.append("")

        return "\n".join(md)

    # ---------------------------
    # Internals: structure access
    # ---------------------------
    def _get_cases(self) -> List[Dict[str, Any]]:
        cases = self.data.get("cases")
        if not isinstance(cases, list):
            raise ValueError("Expected top-level key 'cases' to be a list.")
        return cases

    def _get_configs(self) -> Dict[str, Any]:
        configs = self.data.get("configs")
        if configs is None:
            return {}
        if not isinstance(configs, dict):
            raise ValueError("Expected top-level key 'configs' to be a dict.")
        return configs

    # ---------------------------
    # Internals: rendering
    # ---------------------------
    def _render_config_tables(self, cfg: Dict[str, Any]) -> str:
        """
        Renders a single markdown table per config (gt / json_message),
        with subgroup separator rows (e.g. 'general', 'scenario').
        """
        if not isinstance(cfg, dict) or not cfg:
            return "_No configuration found._"

        rows: List[str] = [
            "| Key | Value |",
            "|---|---|",
        ]

        for group_name, group_cfg in cfg.items():
            # separator / headline row
            rows.append(f"| **{self._md_escape(group_name)}** | |")

            if not isinstance(group_cfg, dict):
                rows.append(
                    f"| `{self._md_escape(group_name)}` | {self._format_table_value(group_cfg)} |"
                )
                continue

            for key, value in group_cfg.items():
                rows.append(
                    f"| `{self._md_escape(key)}` | {self._format_table_value(value)} |"
                )

        return "\n".join(rows)

    def _render_kv_table(self, items: Iterable[Tuple[str, Any]]) -> str:
        rows: List[str] = ["| Key | Value |", "|---|---|"]
        for k, v in items:
            rows.append(f"| `{self._md_escape(str(k))}` | {self._format_table_value(v)} |")
        return "\n".join(rows)

    def _normalize_text(self, text: Any) -> str:
        text = text if isinstance(text, str) else str(text)
        return text.replace("\r\n", "\n").replace("\r", "\n")

    def _render_case(self, case: Dict[str, Any], idx: int) -> str:
        gt = case.get("groundTruth", {})
        email = case.get("emailText", "")

        json_html = self._render_json_html(gt)
        email_html = self._render_email_box_html(email)

        return "\n".join([
            '<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">',

            # Email (left)
            '<div style="flex:1 1 480px; min-width:320px;">',
            '<h4>Email message</h4>',
            email_html,
            '</div>',

            # JSON (right)
            '<div style="flex:1 1 520px; min-width:320px;">',
            '<h4>Ground truth (JSON)</h4>',
            json_html,
            '</div>',

            '</div>',
        ])

    def _render_email_box_html(self, text: str) -> str:
        """ Renders the email as a boxed HTML panel. Uses <pre> so line breaks are preserved. """

        text = text if isinstance(text, str) else str(text)
        text = text.replace("\r\n", "\n").replace("\r", "\n").rstrip()
        escaped = self._escape_html(text)
        return ('<div style="border:1px solid rgba(127,127,127,0.35); '
                'border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);">'
                '<pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, '
                'Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">'
                f"{escaped}"
                "</pre></div>")

    def _render_json_html(self, obj: Any) -> str:
        json_str = json.dumps(obj, indent=2, ensure_ascii=False)
        escaped = self._escape_html(json_str)

        # Very safe regex-based coloring (no structural changes)
        escaped = re.sub(
            r'(&quot;.*?&quot;)(\s*:)',
            r'<span style="color:#9cdcfe;">\1</span>\2',
            escaped,
        )  # keys

        escaped = re.sub(
            r'(:\s*)(&quot;.*?&quot;)',
            r'\1<span style="color:#ce9178;">\2</span>',
            escaped,
        )  # strings

        escaped = re.sub(
            r'\b(true|false|null)\b',
            r'<span style="color:#dcdcaa;">\1</span>',
            escaped,
        )  # booleans / null

        escaped = re.sub(
            r'\b(-?\d+(\.\d+)?)\b',
            r'<span style="color:#b5cea8;">\1</span>',
            escaped,
        )  # numbers

        return (
            '<div style="border:1px solid rgba(127,127,127,0.35); '
            'border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);">'
            '<pre style="margin:0; overflow:auto; white-space:pre; '
            'font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, '
            'Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">'
            f"{escaped}"
            '</pre></div>'
        )

    def _html_code_block(self, text: str, language: str = "text") -> str:
        """
        Safe code block for inside markdown tables.
        Avoids fenced blocks (```), which often break tables.
        Some renderers will highlight based on language-* class.
        """
        text = self._normalize_text(text).rstrip("\n")
        escaped = self._escape_html(text)

        return (
            f'<pre><code class="language-{self._escape_html(language)}">'
            f"{escaped}"
            "</code></pre>"
        )

    # ---------------------------
    # Internals: formatting helpers
    # ---------------------------
    def _flatten_dict(self, d: Dict[str, Any], prefix: str = "") -> List[Tuple[str, Any]]:
        """
        Flattens nested dict into dotted keys:
          {"a": {"b": 1}} -> [("a.b", 1)]
        """
        items: List[Tuple[str, Any]] = []
        for k, v in d.items():
            key = f"{prefix}.{k}" if prefix else str(k)
            if isinstance(v, dict):
                items.extend(self._flatten_dict(v, key))
            else:
                items.append((key, v))
        return items

    def _format_table_value(self, v: Any) -> str:
        if v is None:
            return "`null`"
        if isinstance(v, bool):
            return "`true`" if v else "`false`"
        if isinstance(v, (int, float)):
            return f"`{v}`"
        if isinstance(v, str):
            # keep short strings inline; escape pipes
            s = self._md_escape(v)
            # wrap in backticks for a consistent "config-ish" look
            return f"`{s}`"
        # fallback: JSON stringify
        return f"`{self._md_escape(json.dumps(v, ensure_ascii=False))}`"

    def _pretty_json(self, obj: Any) -> str:
        return json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=False)

    def _md_escape(self, s: str) -> str:
        # escape pipes for tables, and backticks to avoid breaking inline code
        s = s.replace("\\", "\\\\")
        s = s.replace("|", "\\|")
        s = s.replace("`", "\\`")
        return s

    def _escape_html(self, s: str) -> str:
        # minimal HTML escaping for <summary> content
        return (
            s.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
            .replace("'", "&#39;")
        )

if __name__ == "__main__":
    input_json_path = "../output/borrowed_item_reminder/old/Item_reminder_long_well_formatted.json"

    report = MarkdownDatasetReport.from_file(input_json_path)

    # Write to output folder (create if missing)
    out = report.save(output_dir="../output/borrowed_item_reminder", filename="2026-01-12--23-12.md")
    print(f"Wrote: {out.resolve()}")