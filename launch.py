"""Launch day checks: your chat page shows three questions a new visitor can tap, and AskMate answers each of them."""

from answer import load_products, profile, reply


def problems():
    """What is still missing for launch, in plain words. An empty list means you are ready."""
    suggestions = profile().get("suggestions", [])
    if len(suggestions) != 3:
        return ["add exactly 3 questions to \"suggestions\" in askmate.json"]
    products, out = load_products(), []
    for q in suggestions:
        action = reply(q, products)["action"]
        if action not in ("answer", "ask", "stock"):
            out.append(f"AskMate does not answer {q!r} (it did {action}): choose a question it answers well")
    return out
