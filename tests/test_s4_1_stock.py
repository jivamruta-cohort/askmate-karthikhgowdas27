"""Task s4-1's official tests. They run on your pull request."""

from stock import branch_in, stock_line


def test_a_branch_is_found_however_it_is_typed():
    assert branch_in("Is Glory in stock in MADURAI?") == "Madurai"
    assert branch_in("do you have it") == ""


def test_the_stock_sentence_says_how_many_or_out_of_stock():
    assert stock_line("Glory", "Madurai", 5) == "Yes, Glory is in stock at our Madurai branch: 5 left."
    assert stock_line("Glory", "Salem", 0) == "Sorry, Glory is out of stock at our Salem branch right now."
