"""Find the products a customer means. Code decides this, never the AI, so an answer can always be checked.

Right now AskMate only understands exact product codes, like OPC 109. Real customers say "rimless toilet" or "18 by 14
basin", so in Sprint 1 you teach it to understand words.
"""

import re

from catalogue import clean_code

STOPWORDS = {"a", "an", "the", "do", "does", "you", "have", "has", "is", "are", "there", "any", "for", "with", "i", "me",
             "my", "want", "need", "please", "show", "what", "which", "of", "in", "to", "and", "or", "sell", "price",
             "cost", "how", "much", "it", "your", "get", "can", "available"}
SYNONYMS = {"commode": "toilet", "commodes": "toilet", "wc": "toilet", "toilets": "toilet", "faucet": "tap", "faucets": "tap", "taps": "tap", "basins": "basin", "sinks": "sink"}
CODE = re.compile(r"\b([A-Za-z]{2,5})\s*-?\s*(\d{3})\b")


def words(text):
    """The words in a question or a product, ready to compare."""
    text = text.lower()
    for bit in [" by ", " x "]:
        text = text.replace(bit, "x")
    for ch in "?!.,()":
        text = text.replace(ch, " ")
    return [w for w in text.split() if w not in STOPWORDS]


def meaning(word):
    """The word the product list uses for what the customer said."""
    return SYNONYMS.get(word, word)


def product_words(product):
    """Every word that describes a product: its name, type, features, size and colour."""
    text = " ".join(product[k] for k in ("name", "category", "features", "size", "colour"))
    found = set(words(text))
    for w in list(found):
        parts = w.split("x")
        if len(parts) == 3 and all(p.isdigit() for p in parts):
            found.add(parts[0] + "x" + parts[1])        # 18x14x7 also matches a customer who says 18x14
    return found


def score(asked, product):
    """How many of the customer's words describe this product."""
    return len(set(asked) & product_words(product))


def codes_in(question):
    """Product codes typed in a question, cleaned the same way as the list: 'opc-180' gives ['OPC 180']."""
    return [clean_code(letters + " " + digits) for letters, digits in CODE.findall(question)]

def budget(asked):
    """The number after 'under' or 'below', like 6000 in 'toilet under 6000'. None if there is no budget."""
    for i, word in enumerate(asked[:-1]):
        if word in ("under", "below") and asked[i + 1].isdigit():
            return int(asked[i + 1])
    return None

def find(question, products):
    """The codes of the products the customer means, cheapest first. Right now: only exact product codes."""
    from typos import fix_typos, vocabulary
    wanted = codes_in(question)
    if wanted:
        return [p["code"] for p in products if p["code"] in wanted]
    asked = fix_typos([meaning(w) for w in words(question)], vocabulary(products))
    limit = budget(asked)
    asked = [w for w in asked if w not in ("under", "below") and not w.isdigit()]
    best = max((score(asked, p) for p in products), default=0)
    if best == 0:
        return []
    matches = [p for p in products if score(asked, p) == best]
    matches.sort(key=lambda p: p["price"])
    codes = [p["code"] for p in matches]
    if "cheapest" in asked:
        codes = codes[:1]
    return codes


def decide(found):
    """What to do. Nothing found: say no. One product: answer. More than one: ask which one."""
    if not found:
        return "refuse"
    if len(found) == 1:
        return "answer"
    return "ask"
