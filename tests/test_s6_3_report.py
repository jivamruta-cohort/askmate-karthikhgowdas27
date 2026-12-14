"""Task s6-3's official tests. They run on your pull request."""

from reportcheck import problems


def test_the_report_is_written_with_real_numbers():
    assert problems("REPORT.md") == []
