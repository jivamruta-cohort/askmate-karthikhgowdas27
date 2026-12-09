"""Task s5-1's official tests. They run on your pull request."""

from logbook import entry, summary


def test_an_entry_keeps_the_question_the_decision_and_the_time():
    e = entry("x" * 300, {"action": "answer", "model": "fake", "resting": False, "answer": "hi"}, 12, 1700000000.0)
    assert e == {"question": "x" * 100, "action": "answer", "model": "fake", "resting": False, "ms": 12, "at": 1700000000.0}


def test_the_summary_counts_real_ai_resting_and_the_average_time():
    rows = [{"model": "openai/gpt-oss-20b", "resting": False, "ms": 300}, {"model": "fake", "resting": True, "ms": 100}]
    assert summary(rows) == {"questions": 2, "real_ai": 1, "resting": 1, "avg_ms": 200}
    assert summary([]) == {"questions": 0, "real_ai": 0, "resting": 0, "avg_ms": 0}
