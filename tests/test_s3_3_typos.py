"""Task s3-3's official tests. They run on your pull request."""

from pipeline import load_all
from search import find
from typos import fix_typos

PRODUCTS = load_all()


def test_a_typo_becomes_the_closest_real_word():
    assert fix_typos(["glanzza", "toilet"], {"glanza", "toilet", "glory"}) == ["glanza", "toilet"]
    assert fix_typos(["cheapest", "6000", "zzzz"], {"glanza"}) == ["cheapest", "6000", "zzzz"]


def test_askmate_finds_products_typed_wrongly():
    assert find("glanzza toilet", PRODUCTS) == ["OPC 186"]


def test_a_budget_is_not_an_under_counter_basin():
    found = find("toilet under 6000", PRODUCTS)
    assert "WPAN 130" in found and not any(code.startswith("UCB") for code in found)
