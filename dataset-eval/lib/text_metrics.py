"""Surface metrics of the generated email text (presentational axis).

These are plain counts of the rendered message. They quantify the message length
component of the presentational axis. No weighted difficulty
index is produced here, the raw counts are reported directly.
"""

import re

_WORD_RE = re.compile(r"\b\w+\b", flags=re.UNICODE)


def message_metrics(text):
    """Length counts of one email.

    Returns chars, words, lines, sentences. Lines counts newline-separated lines.
    Sentences counts terminal punctuation marks (. ! ?), a deliberately simple
    proxy.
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
        "lines": lines,
        "sentences": sentences,
    }


def tokenize(text):
    """Lower-cased word tokens for n-gram based diversity metrics."""
    return _WORD_RE.findall(text.lower())


def ngrams(tokens, n):
    """List of n-gram tuples from a token list."""
    if len(tokens) < n:
        return []
    return [tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]
