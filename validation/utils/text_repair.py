"""Repair control characters that the mail generator left in an email.

The generator returns its emails as JSON. For a typographic character it sometimes
wrote a broken escape, for example ``\\u0019`` where ``\\u2019`` (the typographic
apostrophe) was meant. The JSON parser turns such an escape into a control character,
so the email reads ``doctor\\x19s note``. The rules below put the intended character
back. They only ever touch a control character and, where the broken escape swallowed
them, the hex digits right after it. No other text is changed.

Every rule was checked against the emails of the released dataset. Where a repaired
value is a value of the ground truth (a name or a shift time), the repair restores
exactly that value.
"""

import re
from typing import Dict, List, Tuple

# C0 control characters without tab, line feed, and carriage return, plus DEL and C1.
CONTROL_CHARS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]")

_TIME_BEFORE = r"(?<=\d:\d\d)"

# (name, pattern, replacement). The order matters, the specific rules come first.
_RULES: List[Tuple[str, "re.Pattern[str]", object]] = [
    # "\u0000fc" for "\u00fc": two extra zeros, the two hex digits follow as text.
    ("latin1_letter", re.compile(r"\x00([0-9a-fA-F]{2})"),
     lambda m: chr(int(m.group(1), 16))),
    # "\u00015b" for "\u015b": one extra zero, the last two hex digits follow as text.
    ("latin_extended_letter", re.compile(r"\x01([0-9a-fA-F]{2})"),
     lambda m: chr(0x100 + int(m.group(1), 16))),
    # "\u0015b" for "\u015b": the escape lost its last digit to the text.
    ("latin_extended_letter", re.compile(r"\x15b"), "\u015b"),
    # "09:00\u00167:00" and "08:00\u00116:00" for "09:00-17:00" and "08:00-16:00" with an
    # en dash: the broken escape also swallowed the leading 1 of the end hour.
    ("time_range_dash_and_hour", re.compile(_TIME_BEFORE + r"[\x11\x16](?=\d:\d\d)"), "\u20131"),
    # "10:00\u000718:00" and "10:00\u001818:00" for "10:00-18:00" with an en dash.
    ("time_range_dash", re.compile(_TIME_BEFORE + r"[\x07\x18](?=\d\d:\d\d)"), "\u2013"),
    # "\u0019" for "\u2019" and so on: the code point lost its leading "20".
    ("apostrophe", re.compile(r"[\x19\x7f]"), "\u2019"),
    ("en_dash", re.compile(r"\x13"), "\u2013"),
    ("em_dash", re.compile(r"\x14"), "\u2014"),
    ("left_quote", re.compile(r"\x1c"), "\u201c"),
    ("right_quote", re.compile(r"\x1d"), "\u201d"),
]


def has_control_chars(text: str) -> bool:
    return bool(CONTROL_CHARS.search(text or ""))


def repair_text(text: str) -> Tuple[str, List[Dict[str, str]]]:
    """Return the repaired text and one record per replacement.

    A record holds the rule, the replaced string, and its replacement. A control
    character that no rule covers stays in the text, so the caller can detect it
    with ``has_control_chars`` and stop instead of guessing.
    """
    edits: List[Dict[str, str]] = []
    if not has_control_chars(text):
        return text, edits
    for name, pattern, replacement in _RULES:
        def _sub(m, name=name, replacement=replacement):
            new = replacement(m) if callable(replacement) else replacement
            edits.append({"rule": name, "old": m.group(0), "new": new})
            return new
        text = pattern.sub(_sub, text)
    return text, edits
