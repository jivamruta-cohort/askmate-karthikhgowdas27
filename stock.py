"""Stock at HomeShine's six branches. Customers ask: "Is Glory in stock in Madurai?"

answer.py uses this when a question names one product and one branch. quantity() reads data/stock.csv for you.
"""

import csv
from pathlib import Path

STOCK = Path(__file__).parent / "data" / "stock.csv"
BRANCHES = ["Coimbatore", "Salem", "Trichy", "Madurai", "Karur", "Tirunelveli"]


def quantity(code, branch):
    """How many of this product the branch has, from data/stock.csv. 0 if the file does not list it."""
    with open(STOCK, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row["code"] == code and row["branch"] == branch:
                return int(row["quantity"])
    return 0


def branch_in(question):
    """The branch the question names, written the way BRANCHES writes it, like 'Madurai'. '' if it names none."""
    q = question.lower()
    for branch in BRANCHES:
        if branch.lower() in q:
            return branch
    return ""


def stock_line(name, branch, qty):
    """The sentence a customer reads about stock."""
    if qty > 0:
        return f"Yes, {name} is in stock at our {branch} branch: {qty} left."
    return f"Sorry, {name} is out of stock at our {branch} branch right now."
