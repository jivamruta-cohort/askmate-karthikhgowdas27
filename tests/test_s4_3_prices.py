"""Task s4-3's official tests. They run on your pull request."""

from prices import apply_update

OLD = [{"code": "OPC 118", "name": "Glory", "category": "One piece toilet", "size": "", "features": "", "colour": "", "price": 14000}]


def test_the_newest_price_wins():
    assert apply_update(OLD, [{"code": "OPC 118", "name": "Glory", "category": "x", "price": "14500"}])[0]["price"] == 14500


def test_a_new_code_becomes_a_new_product_and_the_old_list_is_unchanged():
    new = apply_update(OLD, [{"code": "opc-190", "name": "Nova", "category": "One piece toilet", "price": "13500"}])
    assert [p["code"] for p in new] == ["OPC 118", "OPC 190"] and OLD[0]["price"] == 14000
