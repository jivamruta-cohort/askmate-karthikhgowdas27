"""Task s4-4's official tests. They run on your pull request."""

from tools import read_tool_call, stock_tool


def test_the_tool_describes_check_stock_with_its_two_inputs():
    tool = stock_tool()
    assert tool["type"] == "function" and tool["function"]["name"] == "check_stock"
    assert tool["function"]["parameters"]["required"] == ["code", "branch"]


def test_a_tool_request_is_read_and_a_plain_answer_is_none():
    asked = {"choices": [{"message": {"tool_calls": [{"function": {"name": "check_stock", "arguments": "{\"code\": \"OPC 118\", \"branch\": \"Salem\"}"}}]}}]}
    assert read_tool_call(asked) == {"name": "check_stock", "args": {"code": "OPC 118", "branch": "Salem"}}
    assert read_tool_call({"choices": [{"message": {"content": "Hello"}}]}) is None
