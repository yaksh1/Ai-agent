"""
Validates Gmail API OAuth2 setup.
"""

import os
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/gmail.compose", "https://www.googleapis.com/auth/gmail.modify"]
CREDENTIALS_PATH = "credentials/credentials.json"
TOKEN_PATH = "credentials/token.json"

def validate_gmail_oauth():
    """
    Validates the Gmail API OAuth2 setup by fetching labels.
    """
    creds = None
    if os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("Refreshing expired credentials...")
            creds.refresh(Request())
        else:
            if not os.path.exists(CREDENTIALS_PATH):
                print(f"Error: Credentials file not found at '{CREDENTIALS_PATH}'")
                print("Please download your credentials from the Google Cloud Console and place it in the 'credentials' directory.")
                return
            
            print("Running local server for authentication...")
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save the credentials for the next run
        with open(TOKEN_PATH, "w") as token:
            token.write(creds.to_json())
            print(f"Credentials saved to '{TOKEN_PATH}'")

    try:
        print("Building Gmail service...")
        service = build("gmail", "v1", credentials=creds)

        # Call the Gmail API
        print("Fetching labels from Gmail...")
        results = service.users().labels().list(userId="me").execute()
        labels = results.get("labels", [])

        if not labels:
            print("No labels found.")
        else:
            print("Gmail API access validated successfully! Found labels:")
            for label in labels:
                print(f"- {label['name']}")

    except Exception as e:
        print(f"An error occurred during Gmail API validation: {e}")

if __name__ == "__main__":
    validate_gmail_oauth()
