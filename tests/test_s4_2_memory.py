"""Task s4-2's official tests. They run on your pull request."""

from memory import follow_up

PRODUCTS = [{"code": "A", "price": 1350}, {"code": "B", "price": 1250}]


def test_the_cheaper_one_is_the_cheapest_from_before():
    assert follow_up("the cheaper one", ["X"], ["A", "B"], PRODUCTS) == ["B"]


def test_it_means_the_products_from_before():
    assert follow_up("is it in stock in Salem?", [], ["A"], PRODUCTS) == ["A"]


def test_a_new_question_is_about_its_own_products():
    assert follow_up("Glory toilet", ["C"], ["A", "B"], PRODUCTS) == ["C"]
