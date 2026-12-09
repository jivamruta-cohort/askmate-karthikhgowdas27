"""AI tools. A modern AI can ask your code to do something for it, like check stock, instead of guessing. You describe
the tool to the AI, and the AI answers with a request to use it. This file builds the description and reads the request.
"""


def stock_tool():
    """The description of the stock tool, in the shape every OpenAI-style AI understands."""
    return {}


def read_tool_call(data):
    """The tool the AI asked for, as {"name": ..., "args": {...}}, or None if it did not ask for one."""
    return None
