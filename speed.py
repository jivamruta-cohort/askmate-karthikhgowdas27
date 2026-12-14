"""How fast is AskMate? Averages hide the slow replies, so engineers use percentiles: p50 is the time half the replies
beat, and p95 is the time 95 out of 100 replies beat. speedtest.py measures AskMate and uses percentile from here.
"""

import math


def percentile(values, p):
    """The p-th percentile of the values: the smallest value that at least p percent of them are less than or equal to."""
    if not values:
        return 0
    ordered = sorted(values)
    rank = max(1, math.ceil(p / 100 * len(ordered)))
    return ordered[rank - 1]