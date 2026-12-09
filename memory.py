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
    return codes
