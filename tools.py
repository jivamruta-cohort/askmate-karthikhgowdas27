"""AI tools. A modern AI can ask your code to do something for it, like check stock, instead of guessing. You describe
the tool to the AI, and the AI answers with a request to use it. This file builds the description and reads the request.
"""

import json
def stock_tool():
    """The description of the stock tool, in the shape every OpenAI-style AI understands."""
    return {
        "type": "function",
        "function": {
            "name": "check_stock",
            "description": "How many of a product a HomeShine branch has in stock.",
            "parameters": {
                "type": "object",
                "properties": {
                    "code": {"type": "string"},
                    "branch": {"type": "string"},
                },
                "required": ["code", "branch"],
            },
        },
    }


def read_tool_call(data):
    """The tool the AI asked for, as {"name": ..., "args": {...}}, or None if it did not ask for one."""
    message = data["choices"][0]["message"]
    calls = message.get("tool_calls")
    if not calls:
        return None
    function = calls[0]["function"]
    args = function.get("arguments") or "{}"
    return {"name": function["name"], "args": json.loads(args) if isinstance(args, str) else args}
