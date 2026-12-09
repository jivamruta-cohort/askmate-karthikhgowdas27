"""Follow-up questions. Customers talk like people: "18 by 14 basin", then "the cheaper one". The second question only
makes sense with the first. answer.py remembers each conversation's last products, and asks follow_up what to use.
"""

FOLLOW_UPS = ["cheaper one", "cheapest one", "is it", "how much is it", "that one", "this one", "it in stock"]
_last = {}


def remember(session, codes):
    if codes:
        _last[session] = list(codes)


def last(session):
    return _last.get(session, [])


def follow_up(question, codes, before, products):
    """The products this question is about: the ones found in it, or, for a follow-up, the ones from before."""
    q = question.lower()
    if not before or not any(phrase in q for phrase in FOLLOW_UPS):
        return codes
    if "cheaper" in q or "cheapest" in q:
        price = {p["code"]: p["price"] for p in products}
        return [min(before, key=lambda c: price.get(c, float("inf")))]
    return before
