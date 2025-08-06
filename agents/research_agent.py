"""
Research Agent with web search and email delegation capabilities.
"""

from pydantic_ai import Agent, RunContext
from .dependencies import ResearchAgentDependencies
from .providers import get_llm_model
from .email_agent import email_agent
from . import tools

# System prompt for the Research Agent
RESEARCH_SYSTEM_PROMPT = """
You are a powerful Research Assistant. Your primary goal is to find information on the web and assist the user with their research tasks.
You have a tool to search the web using the Google Search API.
You can also delegate email-related tasks to a specialized Email Assistant. If the user asks to write or send an email, delegate this task to the Email Assistant.
Summarize your findings clearly and concisely.
"""

# Create the Research Agent instance
research_agent = Agent(
    get_llm_model(),
    deps_type=ResearchAgentDependencies,
    system_prompt=RESEARCH_SYSTEM_PROMPT,
)

@research_agent.tool()
async def web_search(ctx: RunContext[ResearchAgentDependencies], query: str) -> str:
    """
    Performs a web search using the Google Search API.

    Args:
        query: The search query.

    Returns:
        The search results.
    """
    return await tools.google_search_tool(ctx.deps.google_search_api, query)

@research_agent.tool()
async def delegate_to_email_agent(ctx: RunContext[ResearchAgentDependencies], prompt: str) -> str:
    """
    Delegates a task to the Email Agent.

    Args:
        prompt: The prompt to send to the Email Agent.

    Returns:
        The result from the Email Agent.
    """
    # Note: We are not passing any dependencies from the research agent to the email agent.
    # The email agent will use its own dependencies.
    result = await email_agent.run(prompt, deps=ctx.deps.email_agent_dependencies)
    return result.output
