"""HomeShine's whole catalogue: from the PDF's product cards to clean products AskMate can search.

data/cards.json holds every product card cut out of data/catalogue.pdf, with its text exactly as the PDF gives it: lost
letters, prices in different places, two models on one card. Each card becomes one clean product, or a reason why not.
Run it:  python pipeline.py
"""

import json
import re
from pathlib import Path

from catalogue import clean_code

CARDS = Path(__file__).parent / "data" / "cards.json"
CODE = re.compile(r"\b([A-Z]{2,6}) ?-? ?(\d{3,4})\b")
PRICE = re.compile(r"₹ ?([\d,]+)")
SIZE = re.compile(r"Size: ?([0-9][0-9x. ]*(?:mm|inch)?)", re.IGNORECASE)
UNIT = re.compile(r"(\d)(mm|inch)\b")
COLOURS = ("White", "Ivory", "Black", "Grey", "Chrome", "Beige", "Blue", "Pink", "Peach")
LOST = "\x00"      # the PDF shows this where it lost letters
# Mostly the PDF lost "ti" (Collec?on is Collection). These words lost something else.
FIXES = {"ma" + LOST: "matt", "so" + LOST: "soft", "bu" + LOST + "on": "button", "a" + LOST + "achment": "attachment",
         "fi" + LOST + "ngs": "fittings", "me" + LOST + "alic": "metallic", "5.5x2.5" + LOST: "5.5x2.5ft", "6x3" + LOST: "6x3ft"}


def load_cards(path=CARDS):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def fix_text(text):
    """Put back the letters the PDF lost: a word in FIXES becomes its fixed word, and any other lost letters are 'ti'."""
    return " ".join(FIXES.get(word.lower(), word.replace(LOST, "ti")) for word in text.split())

def code_of(card):
    """The product's code, like 'OPC 109': from the title if it has one, otherwise from the card's text. '' if none."""
    match = CODE.search(card["title"]) or CODE.search(card.get("text", ""))
    if not match:
        return ""
    return clean_code(match.group(1) + " " + match.group(2))


def price_of(card):
    """The first price on the card, in rupees, like 11500. 0 if the card shows no price."""
    match = PRICE.search(card["title"] + " " + card.get("text", ""))
    if not match:
        return 0
    digits = match.group(1).replace(",", "")
    return int(digits) if digits else 0


def name_of(card):
    """'AMAZE - OPC 109' gives 'Amaze'. A title that is only a code, like a tap's 'PRI 101', has its name in the lines
    under the price instead: 'Pillar Cock'. A line that is only a number is a page number, not part of the name."""
    title = card["title"].split(" - ")[0].replace("Model No.", "").strip()
    if CODE.fullmatch(title):
        lines = [line.strip() for line in card.get("text", "").split("\n")]
        title = " ".join(line for line in lines
                         if line and "₹" not in line and not line.isdigit() and line != "Price")
    return fix_text(title).title()


def to_product(card):
    """(a clean product, '') or (None, why the card was rejected). A tap's card names its collection, like Prime.
    The features leave out the card's price and size: those have their own fields, and a price can change later."""
    code, price = code_of(card), price_of(card)
    if not code:
        return None, "no product code"
    if not price:
        return None, "no price"
    text, section = fix_text(card["text"]), fix_text(card["section"])
    text = UNIT.sub(r"\1 \2", text)          # 16x12x6inch becomes 16x12x6 inch, so a customer's 16 x 12 finds it
    size = SIZE.search(text)
    name, category = name_of(card), section.capitalize()
    if "faucet" in section.lower():
        name, category = section.lower().split(" faucet")[0].title() + " " + name, "Tap"
    elif "bathtub" in section.lower():         # a bathtub's card has only its code and sizes: it is named by its section
        name = section.title()
    colour = next((c for c in COLOURS if c.lower() in text.lower()), "")
    return {"code": code, "name": name, "category": category, "size": size.group(1).strip() if size else "",
            "features": " ".join(f"{SIZE.sub('', PRICE.sub('', text))} {section}".split()), "colour": colour, "price": price}, ""


def build(cards):
    """(products, rejects). A code seen before is a repeat: the first card wins, and the repeat is rejected with a reason."""
    products = [p for p, _why in map(to_product, cards) if p]
    products, rejects, seen = [], [], {}
    for card in cards:
        product, why = to_product(card)
        if product and product["code"] in seen:
            product, why = None, "same code as " + seen[product["code"]]
        if product is None:
            rejects.append({"card": card["id"], "title": card["title"], "why": why})
        else:
            seen[product["code"]] = product["name"]
            products.append(product)
    return products, rejects


def main():
    products, rejects = build(load_cards())
    print(f"{len(products)} products, {len(rejects)} cards rejected")
    for r in rejects:
        print(f"  {r['card']} {r['title']!r}: {r['why']}")


if __name__ == "__main__":
    main()


def load_all():
    """Every product the pipeline builds from the cards. The Customer Line uses it, so a broken step shows at once."""
    return build(load_cards())[0]
