"""The cache: remember the AI's sentences. When a second customer asks the same thing, they get the saved sentence at
once, and your free AI calls are kept for new questions. answer.py asks get() before calling the AI, and put() after.
"""

import time

TTL = 3600                 # a saved sentence is used for one hour, then the AI writes a fresh one
_saved = {}


def key_for(question):
    """The same question, however it is typed, gives the same key: 'Do you have Glory?' and 'do you have glory' match."""
    text = question.lower()
    for ch in "?!.,":
        text = text.replace(ch, " ")
    return " ".join(text.split())


def fresh(saved_at, now, ttl=TTL):
    """True while a saved sentence is younger than ttl seconds."""
    return now - saved_at < ttl


def get(key):
    saved = _saved.get(key)
    return saved[0] if saved and fresh(saved[1], time.time()) else None


def put(key, text):
    _saved[key] = (text, time.time())
