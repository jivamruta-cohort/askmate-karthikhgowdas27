"""Task s3-2's official tests. They run on your pull request."""

from pipeline import build, load_cards, name_of


def test_a_name_comes_from_the_title_or_the_lines_under_the_price():
    assert name_of({"title": "AMAZE - OPC 109", "text": ""}) == "Amaze"
    assert name_of({"title": "PRI 101", "text": "₹ 2170\nPillar Cock"}) == "Pillar Cock"


def test_every_code_is_used_once_and_every_reject_says_why():
    products, rejects = build(load_cards())
    codes = [p["code"] for p in products]
    assert len(codes) == len(set(codes)) and len(products) >= 200
    assert rejects and all(r["why"] for r in rejects)
