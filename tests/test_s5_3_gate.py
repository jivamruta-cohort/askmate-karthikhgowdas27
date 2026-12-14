"""Task s5-3's official tests. They run on your pull request. The last one is the gate itself."""

import json

from gate import BASELINE, current, verdict

GOOD = {"right_percent": 90, "honest_no_percent": 100, "confident_mistakes": 0}


def test_a_small_wobble_passes_and_a_real_drop_fails():
    assert verdict(GOOD, {**GOOD, "right_percent": 88}) == "pass"
    assert verdict(GOOD, {**GOOD, "right_percent": 85}) == "fail: right answers fell from 90% to 85%"
    assert verdict(GOOD, {**GOOD, "confident_mistakes": 1}) == "fail: confident mistakes rose from 0 to 1"


def test_this_change_does_not_make_askmate_worse():
    assert verdict(json.loads(BASELINE.read_text(encoding="utf-8")), current()) == "pass"
