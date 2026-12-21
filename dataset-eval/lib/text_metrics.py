"""Surface metrics of the generated email text (presentational axis).

These are plain counts of the rendered message. They quantify the message length
component of the presentational axis. No weighted difficulty
index is produced here, the raw counts are reported directly.
"""

import re

# Encoding of the token count. o200k_base is a byte pair encoding that current OpenAI
# models use. The count indicates the input length that a language model sees, other
# tokenizers give somewhat different counts.
TOKEN_ENCODING = "o200k_base"

# Control characters of the C0 block other than tab, line feed, and carriage return.
# An email holds one where the generator wrote a broken escape for a typographic
# character, for example U+0019 in place of the apostrophe U+2019.
_CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")

# A clock time written with a colon, such as 9:30 or 16:00.
_CLOCK = re.compile(r"(?<![\d:])(\d{1,2}):([0-5]\d)(?![\d:])")

_ENCODER = None


def count_tokens(text):
    """Number of ``TOKEN_ENCODING`` tokens of a text, counted with tiktoken."""
    global _ENCODER
    if _ENCODER is None:
        import tiktoken

        _ENCODER = tiktoken.get_encoding(TOKEN_ENCODING)
    # special token strings such as <|endoftext|> are counted as ordinary text
    return len(_ENCODER.encode(text, disallowed_special=()))


def message_metrics(text):
    """Length counts of one email.

    Returns chars, words, tokens, lines, sentences. Words are the whitespace
    separated strings, tokens are the ``TOKEN_ENCODING`` tokens of tiktoken. Lines
    counts newline-separated lines. Sentences counts terminal punctuation marks
    (. ! ?), a deliberately simple proxy.
    """
    if not isinstance(text, str):
        text = "" if text is None else str(text)
    chars = len(text)
    words = len(text.split())
    newlines = text.count("\n")
    lines = newlines + 1 if chars else 0
    sentences = sum(text.count(c) for c in ".!?") if chars else 0
    return {
        "chars": chars,
        "words": words,
        "tokens": count_tokens(text) if chars else 0,
        "lines": lines,
        "sentences": sentences,
    }


def has_control_characters(text):
    """True when the text holds a C0 control character other than tab and newline."""
    return bool(_CONTROL.search(text or ""))


def _clock_times(text):
    """Clock times written with a colon in a text, each as a zero-padded HH:MM string."""
    return {f"{int(h):02d}:{m}" for h, m in _CLOCK.findall(text or "") if int(h) < 24}


def off_target_times(text, gt):
    """Clock times of an email that are not a value of its ground truth.

    The times of the ground truth are the clock times found in any of its string
    leaves. Only times written with a colon are compared, in the 24 hour reading,
    so a time that the email writes with an AM or PM marker can count as off target.
    """
    target = set()

    def collect(node):
        if isinstance(node, dict):
            for value in node.values():
                collect(value)
        elif isinstance(node, list):
            for value in node:
                collect(value)
        elif isinstance(node, str):
            target.update(_clock_times(node))

    collect(gt)
    return _clock_times(text) - target
