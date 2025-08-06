# Research & Email Multi-Agent System

This project is a multi-agent system that automates the process of researching a topic and then drafting an email based on the findings.

## Overview

The system uses a primary Research Agent to search the web using the Google Search API. Once the research is complete, it delegates the task of writing an email to a secondary Email Agent, which uses the Gmail API to create a draft.

The entire process is accessible through a command-line interface (CLI) that provides real-time streaming responses.

## Features

- **Automated Research**: Conducts web research using natural language queries.
- **Email Generation**: Automatically generates professional email drafts from research.
- **Gmail Integration**: Creates drafts directly in your Gmail account.
- **Real-Time Streaming**: View the agent's progress in real-time through the CLI.
- **Agent Delegation**: Demonstrates a multi-agent workflow for complex tasks.

## Technology Stack

- **PydanticAI**: For building the AI agents and managing workflows.
- **Google Search API**: For web research.
- **Gmail API**: For email drafting.
- **Python**: The core programming language.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd <your-repository-directory>
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up environment variables:**

    Copy the example environment file:
    ```bash
    cp .env.example .env
    ```

    Open the `.env` file and add your API keys for your LLM provider (e.g., OpenAI) and Google Search.

4.  **Set up Gmail API Credentials:**

    a.  Follow the Google Cloud documentation to create OAuth 2.0 credentials for a desktop application.
    b.  Download the `credentials.json` file.
    c.  Place the `credentials.json` file in the `credentials/` directory in the root of the project.
    d.  Run the validation script to authorize the application and generate a `token.json` file:
        ```bash
        python scripts/validate_gmail_oauth.py
        ```

## Usage

To run the research and email agent system, use the following command:

```bash
python -m cli.main "<your research query>"
```

Replace `<your research query>` with the topic you want to research.
