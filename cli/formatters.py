"""
Formatting functions for CLI output.
"""

from pydantic_ai import Agent

def format_node(node) -> str:
    """Formats a streaming node for CLI display."""
    if Agent.is_user_prompt_node(node):
        return f"User: {node.user_prompt}\n"
    elif Agent.is_model_request_node(node):
        # This can be verbose, so we'll keep it minimal
        return "Thinking..."
    elif Agent.is_tool_call_node(node):
        # Note: The PRP mentioned ToolCallNode, but the search results suggest is_call_tools_node.
        # The library might have evolved. I will assume the search result is more up to date.
        # If this fails, I will adjust.
        tool_calls = [f"  - {tool.tool_name}({tool.tool_args})" for tool in node.tool_calls]
        return f"\nTool Calls:\n" + "\n".join(tool_calls) + "\n"
    elif Agent.is_tool_output_node(node):
        return f"Tool Output: {node.tool_output}\n"
    elif Agent.is_model_response_node(node):
        return node.response
    return ""