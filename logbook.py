"""The log: every reply AskMate gives is written down, so the owner can see how it is used and how fast it is.
answer.py calls entry() and record() after every reply. The owner reads summary() on /owner.
"""

_entries = []


def entry(question, reply, ms, at):
    """One line of the log, as a dictionary."""
    return {
        "question": question[:100],
        "action": reply.get("action"),
        "model": reply.get("model"),
        "resting": reply.get("resting", False),
        "ms": ms,
        "at": at,
    }


def record(item):
    if item:
        _entries.append(item)
        del _entries[:-1000]        # the newest 1000 are enough, and memory stays small


def read_all():
    return list(_entries)


def summary(entries):
    """Four numbers for the owner: questions, how many a real AI wrote, how many while it rested, and the average time."""
    total = len(entries)
    real_ai = sum(1 for e in entries if e.get("model") not in ("fake", "none", "cache", None))
    resting = sum(1 for e in entries if e.get("resting"))
    avg_ms = round(sum(e.get("ms", 0) for e in entries) / total) if total else 0
    return {"questions": total, "real_ai": real_ai, "resting": resting, "avg_ms": avg_ms}