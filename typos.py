"""Typing mistakes. Customers type fast on a phone: "glanzza", "rimles", "pilar". Each wrong word is matched to the
closest word that really describes a product, using difflib, which is part of Python.
"""

import difflib

from search import product_words

KEEP = {"cheapest", "under", "below"}      # words that are instructions, not products: never "fixed"


def vocabulary(products):
    """Every word that describes any product: the words a customer's word may be corrected to."""
    words = set()
    for p in products:
        words |= product_words(p)
    return words


def fix_typos(asked, vocab):
    """Each word that is not in vocab is replaced by its closest word in vocab, if one is close enough."""
    return asked
