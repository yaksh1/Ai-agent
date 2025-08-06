"""
Streaming and real-time display for the agent's responses.
"""

import asyncio
from rich.console import Console
from agents.research_agent import research_agent, Agent
from agents.dependencies import ResearchAgentDependencies
from .formatters import format_node

console = Console()

async def stream_agent_response(prompt: str, dependencies: ResearchAgentDependencies):
    """
    Streams the agent's response to the console.
    """
    print(f"User: {prompt}\n")
    
    try:
        async with research_agent.iter(prompt, deps=dependencies) as run:
            async for node in run:
                if Agent.is_model_request_node(node):
                    console.print("[bold blue]Assistant:[/bold blue] ", end="")
                    response_text = ""
                    async with node.stream(run.ctx) as request_stream:
                        async for event in request_stream:
                            event_type = type(event).__name__
                            if event_type == "PartDeltaEvent":
                                if hasattr(event, 'delta') and hasattr(event.delta, 'content_delta'):
                                    delta_text = event.delta.content_delta
                                    if delta_text:
                                        console.print(delta_text, end="")
                                        response_text += delta_text
                            elif event_type == "FinalResultEvent":
                                console.print()
                elif Agent.is_call_tools_node(node):
                    async with node.stream(run.ctx) as tool_stream:
                        async for event in tool_stream:
                            event_type = type(event).__name__
                            if event_type == "FunctionToolCallEvent":
                                tool_name = "Unknown Tool"
                                args = None
                                if hasattr(event, 'part'):
                                    part = event.part
                                    if hasattr(part, 'tool_name'):
                                        tool_name = part.tool_name
                                    elif hasattr(part, 'function_name'):
                                        tool_name = part.function_name
                                    elif hasattr(part, 'name'):
                                        tool_name = part.name
                                    if hasattr(part, 'args'):
                                        args = part.args
                                    elif hasattr(part, 'arguments'):
                                        args = part.arguments
                                console.print(f"  [cyan]Calling tool:[/cyan] [bold]{tool_name}[/bold]")
                                if args and isinstance(args, dict):
                                    arg_preview = []
                                    for key, value in list(args.items())[:3]:
                                        val_str = str(value)
                                        if len(val_str) > 50:
                                            val_str = val_str[:47] + "..."
                                        arg_preview.append(f"{key}={val_str}")
                                    console.print(f"    [dim]Args: {', '.join(arg_preview)}[/dim]")
                                elif args:
                                    args_str = str(args)
                                    if len(args_str) > 100:
                                        args_str = args_str[:97] + "..."
                                    console.print(f"    [dim]Args: {args_str}[/dim]")
                            elif event_type == "FunctionToolResultEvent":
                                result = str(event.tool_return) if hasattr(event, 'tool_return') else "No result"
                                if len(result) > 100:
                                    result = result[:97] + "..."
                                console.print(f"  [green]Tool result:[/green] [dim]{result}[/dim]")
                elif not Agent.is_user_prompt_node(node) and not Agent.is_end_node(node):
                    formatted_node = format_node(node)
                    if formatted_node:
                        print(formatted_node, end="", flush=True)
            
            print("\n\n--- Final Result ---")
            final_result = run.result
            final_output = final_result.output if hasattr(final_result, 'output') else str(final_result)
            print(final_output)
            print("\n--- Usage Stats ---")
            print(run.usage)

    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
