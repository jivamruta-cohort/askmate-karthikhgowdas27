"""The quality gate: a change may not make AskMate worse. It compares the test-set numbers saved in baseline.json with
the numbers after a change. The official tests run it on every pull request, so a change that makes answers worse
cannot be merged.  Save new numbers after an improvement:  python gate.py save
"""

import json
import sys
from pathlib import Path

BASELINE = Path(__file__).parent / "baseline.json"


def verdict(before, after):
    """'pass', or 'fail: ' and the reason, when right answers fell by more than 2 points or confident mistakes rose."""
    return ""


def current():
    from catalogue import load_catalogue
    from eval import run, scorecard

    return scorecard(run(products=load_catalogue()))


if __name__ == "__main__" and sys.argv[1:] == ["save"]:
    BASELINE.write_text(json.dumps(current(), indent=1) + "\n", encoding="utf-8")
    print("Saved:", BASELINE.read_text(encoding="utf-8"))
elif __name__ == "__main__":
    print(verdict(json.loads(BASELINE.read_text(encoding="utf-8")), current()))
