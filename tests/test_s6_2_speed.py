"""Task s6-2's official tests. They run on your pull request."""

from speed import percentile


def test_p50_and_p95():
    values = list(range(1, 101))
    assert percentile(values, 50) == 50 and percentile(values, 95) == 95


def test_the_order_does_not_matter_and_one_slow_reply_shows_in_p95():
    assert percentile([300, 100, 200, 5000], 50) == 200
    assert percentile([300, 100, 200, 5000], 95) == 5000
