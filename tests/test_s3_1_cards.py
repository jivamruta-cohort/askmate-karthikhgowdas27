"""Task s3-1's official tests. They run on your pull request."""

from pipeline import code_of, fix_text, price_of

LOST = "\x00"


def test_lost_letters_are_put_back():
    assert fix_text("Collec" + LOST + "on") == "Collection"
    assert fix_text("Bu" + LOST + "on") == "button"
    assert fix_text("Size:   650mm  White") == "Size: 650mm White"


def test_a_code_comes_from_the_title_or_else_the_text():
    assert code_of({"title": "AMAZE - OPC 109", "text": ""}) == "OPC 109"
    assert code_of({"title": "PLATO", "text": "Model No. SSKS 129 Price"}) == "SSKS 129"
    assert code_of({"title": "NEW TITANIC", "text": "Size: 600x360x120mm"}) == ""


def test_the_first_rupee_price_is_the_price():
    assert price_of({"title": "LEO PAN - ORP 123", "text": "3950\nP Trap 295\nTotal ₹ 4245"}) == 4245
    assert price_of({"title": "PRI 108", "text": "₹ 6,080"}) == 6080
    assert price_of({"title": "ICON", "text": "Total : 4350"}) == 0
