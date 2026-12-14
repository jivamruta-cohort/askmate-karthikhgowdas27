"""Security: everything a stranger types is cleaned before AskMate reads it. answer.py runs clean_question first.

Strangers send odd things on purpose: invisible control characters that can hide words from a check, or a huge message
that slows everything down. A cleaned question is short, plain and safe to log.
"""

MAX = 300           # longer than any real question


def clean_question(text):
    """No invisible characters, single spaces, no spaces at the ends, and at most MAX characters."""
    kept = "".join(c if c.isprintable() else " " if c.isspace() else "" for c in text)
    return " ".join(kept.split())[:MAX]
