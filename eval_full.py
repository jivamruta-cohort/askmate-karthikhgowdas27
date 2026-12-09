"""Measure AskMate on the whole catalogue, with 40 test questions about real products, typos and things HomeShine
does not sell. It writes results.md, which your mentor reads. Commit it.

Run it:  python eval_full.py
"""

import json
from pathlib import Path

from eval import run, scorecard

HERE = Path(__file__).parent
GOLD = HERE / "data" / "gold_full.json"
RESULTS = HERE / "results.md"
NEXT = "## What I would fix next"
PLACEHOLDER = "(Write two sentences here: which miss matters most to a customer, and how you would fix it.)"


def group_misses(results):
    """How many test questions AskMate missed, by what each one wanted, like {"answer": 1, "ask": 0, "refuse": 4}."""
    groups = {"answer": 0, "ask": 0, "refuse": 0}
    for r in results:
        if not r["right"]:
            groups[r["want"]["action"]] += 1
    return groups


def _your_words(path):
    """What you wrote under NEXT last time, so running again never loses it."""
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    return text.split(NEXT, 1)[1].strip() if NEXT in text else PLACEHOLDER


def write_results(card, groups, misses, path=RESULTS):
    lines = ["# AskMate on the whole catalogue", "", f"Right answers: {card['right_percent']}%", f"Honest no: {card['honest_no_percent']}%",
             f"Confident mistakes: {card['confident_mistakes']}", "", "## Missed, by what was wanted"]
    lines += [f"- {action}: {n}" for action, n in groups.items()]
    lines += ["", "## Every miss"]
    lines += [f"- {r['want']['q']!r} wanted {r['want']['action']}, AskMate did {r['reply']['action']} {r['reply']['products'][:3]}" for r in misses]
    lines += ["", NEXT, "", _your_words(path), ""]
    path.write_text("\n".join(lines), encoding="utf-8")


def main():
    results = run(json.loads(GOLD.read_text(encoding="utf-8")))
    misses = [r for r in results if not r["right"]]
    write_results(scorecard(results), group_misses(results), misses)
    print(RESULTS.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
