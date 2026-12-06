import os.path
import base64
import json
import re
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# If modifying these SCOPES, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def authenticate_gmail():
    """
    Shows basic usage of the Gmail API.
    Lists the user's Gmail labels.
    """
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    
    return creds

def get_messages(service, user_id='me'):
    """List all Messages of the user's mailbox matching the query."""
    try:
        response = service.users().messages().list(userId=user_id).execute()
        messages = []
        if 'messages' in response:
            messages.extend(response['messages'])
        
        return messages
    except Exception as e:
        print(f'An error occurred: {e}')
        return None

def get_message(service, msg_id, user_id='me'):
    """Get a Message with given ID."""
    try:
        message = service.users().messages().get(userId=user_id, id=msg_id, format='full').execute()
        return message
    except Exception as e:
        print(f'An error occurred: {e}')
        return None

def extract_body(message):
    """Extract the body from the email message."""
    try:
        if 'payload' in message and 'parts' in message['payload']:
            for part in message['payload']['parts']:
                if part['mimeType'] == 'text/plain':
                    return base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                elif part['mimeType'] == 'text/html':
                    html_data = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                    return re.sub('<[^<]+?>', '', html_data)  # Remove HTML tags
        return None
    except Exception as e:
        print(f'An error occurred: {e}')
        return None

def main():
    creds = authenticate_gmail()
    service = build('gmail', 'v1', credentials=creds)
    
    messages = get_messages(service)
    if not messages:
        print('No messages found.')
        return
    
    for msg in messages:
        msg_id = msg['id']
        message = get_message(service, msg_id)
        if message:
            body = extract_body(message)
            print(f'Message ID: {msg_id}')
            print('Body:', body)

if __name__ == '__main__':
    main()
