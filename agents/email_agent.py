"""
Email Agent with Gmail integration capabilities.
"""

from pydantic_ai import Agent, RunContext
from .dependencies import EmailAgentDependencies
from .models import EmailDraft
from .providers import get_llm_model
from . import tools

# System prompt for the Email Agent
EMAIL_SYSTEM_PROMPT = """
You are a professional Email Assistant. Your task is to help users create and send emails.
You have tools to create drafts and send emails directly using the Gmail API.
When asked to create an email, use the provided information to generate a well-formatted, professional email draft.
Confirm with the user before sending any emails.
"""

# Create the Email Agent instance
email_agent = Agent(
    get_llm_model(),
    deps_type=EmailAgentDependencies,
    system_prompt=EMAIL_SYSTEM_PROMPT,
)

@email_agent.tool()
async def create_gmail_draft(ctx: RunContext[EmailAgentDependencies], draft: EmailDraft) -> str:
    """
    Creates a draft in Gmail.

    Args:
        draft: The email draft to create.

    Returns:
        A confirmation message.
    """
    return await tools.create_gmail_draft_tool(ctx.deps.gmail_api, draft)

@email_agent.tool()
async def send_gmail_email(ctx: RunContext[EmailAgentDependencies], draft: EmailDraft) -> str:
    """
    Sends an email using Gmail.

    Args:
        draft: The email to send.

    Returns:
        A confirmation message.
    """
    return await tools.send_gmail_email_tool(ctx.deps.gmail_api, draft)
