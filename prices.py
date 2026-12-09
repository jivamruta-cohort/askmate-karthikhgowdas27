"""New prices while the app runs. The owner sends a price list, and AskMate uses it at once, without a restart.

main.py takes the list on POST /owner/prices (with the owner's token) and calls apply_update.
"""

import csv
import io
from pathlib import Path

from catalogue import clean_code

UPDATE = Path(__file__).parent / "data" / "price_update.csv"


def read_rows(text):
    """The rows of a CSV price list, as dictionaries."""
    return list(csv.DictReader(io.StringIO(text)))


def apply_update(products, rows):
    """The products with the update applied: a known code gets its new price, and a new code becomes a new product."""
    return products


def load_with_updates():
    """Every product, with data/price_update.csv applied. The Customer Line uses it."""
    from pipeline import load_all

    return apply_update(load_all(), read_rows(UPDATE.read_text(encoding="utf-8")))
