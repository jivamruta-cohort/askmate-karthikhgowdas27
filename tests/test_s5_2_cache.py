"""Task s5-2's official tests. They run on your pull request."""

import cache


def test_the_same_question_typed_differently_has_one_key():
    assert cache.key_for("Do you have Glory?") == cache.key_for("  do you have   GLORY ") == "do you have glory"


def test_a_saved_sentence_is_used_for_an_hour_then_written_fresh():
    assert cache.fresh(1000, 1000 + 3599) and not cache.fresh(1000, 1000 + 3600)
    cache.put(("k",), "saved")
    assert cache.get(("k",)) == "saved"
