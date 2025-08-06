

"""
Command-line interface for the Research & Email Multi-Agent System.
"""

import argparse
import asyncio
from agents.dependencies import ResearchAgentDependencies, GoogleSearchApi, EmailAgentDependencies, GmailApi
from agents.settings import settings
from .streaming import stream_agent_response

def main():
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        description="Research & Email Multi-Agent System"
    )
    parser.add_argument(
        "prompt",
        type=str,
        help="The prompt for the research agent."
    )
    args = parser.parse_args()

    # Instantiate dependencies
    google_search_api = GoogleSearchApi(
        api_key=settings.google_api_key,
        cse_id=settings.google_cse_id
    )
    gmail_api = GmailApi(
        credentials_path=settings.gmail_credentials_path,
        token_path=settings.gmail_token_path
    )
    email_agent_dependencies = EmailAgentDependencies(gmail_api=gmail_api)
    dependencies = ResearchAgentDependencies(google_search_api=google_search_api, email_agent_dependencies=email_agent_dependencies)

    # Run the agent
    try:
        asyncio.run(stream_agent_response(args.prompt, dependencies))
    except KeyboardInterrupt:
        print("\nExiting...")

if __name__ == "__main__":
    main()
