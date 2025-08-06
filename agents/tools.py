"""
Tool implementations for Brave Search and Gmail API.
"""

import base64
from email.mime.text import MIMEText
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
import os

from .dependencies import GoogleSearchApi, GmailApi
from .models import EmailDraft, SearchResults, SearchResult

async def google_search_tool(search_api: GoogleSearchApi, query: str) -> str:
    """
    Performs a web search using the Google Custom Search API.
    """
    service = build("customsearch", "v1", developerKey=search_api.api_key)
    try:
        res = (
            service.cse()
            .list(
                q=query,
                cx=search_api.cse_id,
                num=5,  # Number of results to return
            )
            .execute()
        )
        
        items = res.get("items", [])
        
        search_results = [
            SearchResult(
                title=item.get("title", ""),
                url=item.get("link", ""),
                description=item.get("snippet", ""),
            )
            for item in items
        ]
        
        return SearchResults(results=search_results).model_dump_json(indent=2)

    except Exception as e:
        return f"An error occurred during Google Search: {e}"



def get_gmail_service(gmail_api: GmailApi):
    """Gets the Gmail API service."""
    creds = None
    if os.path.exists(gmail_api.token_path):
        creds = Credentials.from_authorized_user_file(gmail_api.token_path, ["https://www.googleapis.com/auth/gmail.send"])
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                gmail_api.credentials_path, ["https://www.googleapis.com/auth/gmail.send"]
            )
            creds = flow.run_local_server(port=0)
        with open(gmail_api.token_path, "w") as token:
            token.write(creds.to_json())
    return build("gmail", "v1", credentials=creds)


async def create_gmail_draft_tool(gmail_api: GmailApi, draft: EmailDraft) -> str:
    """
    Creates a draft in Gmail.
    """
    service = get_gmail_service(gmail_api)
    message = MIMEText(draft.body)
    message["to"] = draft.to
    message["subject"] = draft.subject
    raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
    draft_body = {"message": {"raw": raw_message}}
    
    try:
        created_draft = service.users().drafts().create(userId="me", body=draft_body).execute()
        return f"Draft created successfully. Draft ID: {created_draft['id']}"
    except Exception as e:
        return f"An error occurred: {e}"


async def send_gmail_email_tool(gmail_api: GmailApi, draft: EmailDraft) -> str:
    """
    Sends an email using Gmail.
    """
    service = get_gmail_service(gmail_api)
    message = MIMEText(draft.body)
    message["to"] = draft.to
    message["subject"] = draft.subject
    raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
    send_body = {"raw": raw_message}

    try:
        sent_message = service.users().messages().send(userId="me", body=send_body).execute()
        return f"Email sent successfully. Message ID: {sent_message['id']}"
    except Exception as e:
        return f"An error occurred: {e}"
