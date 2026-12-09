"""Task s3-4's official tests. They run on your pull request."""

from pathlib import Path

from eval_full import NEXT, PLACEHOLDER, group_misses


def test_misses_are_grouped_by_what_was_wanted():
    results = [{"want": {"action": "refuse"}, "right": False}, {"want": {"action": "refuse"}, "right": False},
               {"want": {"action": "answer"}, "right": False}, {"want": {"action": "ask"}, "right": True}]
    assert group_misses(results) == {"answer": 1, "ask": 0, "refuse": 2}


def test_your_results_are_committed_with_what_you_would_fix_next():
    text = Path("results.md").read_text(encoding="utf-8")
    assert "Right answers:" in text and NEXT in text
    yours = text.split(NEXT, 1)[1]
    assert PLACEHOLDER not in yours and len(yours.split()) >= 15, "write two sentences of your own under What I would fix next"
