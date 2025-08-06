"""
Dataclasses for agent dependencies.
"""

from dataclasses import dataclass

@dataclass
class GoogleSearchApi:
    """Dependencies for Google Custom Search API."""
    api_key: str
    cse_id: str

@dataclass
class GmailApi:
    """Dependencies for Gmail API."""
    credentials_path: str
    token_path: str

@dataclass
class EmailAgentDependencies:
    """Dependencies for the Email Agent."""
    gmail_api: GmailApi

@dataclass
class ResearchAgentDependencies:
    """Dependencies for the Research Agent."""
    google_search_api: GoogleSearchApi
    email_agent_dependencies: EmailAgentDependencies
