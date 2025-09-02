import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

def authenticate(credentials_path, token_path="token.json"):
    """
    Authenticate with the Google Sheets API and return a service object.
    """
    creds = None
    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(token_path, "w") as token:
            token.write(creds.to_json())

    try:
        service = build("sheets", "v4", credentials=creds)
        return service
    except HttpError as err:
        print(err)
        return None


def delete_sheet(service, spreadsheet_id, sheet_id):
    """
    Deletes a sheet from the specified workbook.
    """
    try:
        body = {
            'requests': [{
                'deleteSheet': {
                    'sheetId': sheet_id,
                }
            }]
        }
        response = service.spreadsheets().batchUpdate(
            spreadsheetId=spreadsheet_id,
            body=body
        ).execute()
        return response
    except HttpError as err:
        print(err)
        return None

def create_workbook(service, title):
    """
    Create a new Google Sheets workbook and return the spreadsheet ID.
    """
    try:
        spreadsheet = {"properties": {"title": title}}
        spreadsheet = (
            service.spreadsheets()
            .create(body=spreadsheet, fields="spreadsheetId")
            .execute()
        )
        print(f"Spreadsheet ID: {spreadsheet.get('spreadsheetId')}")
        return spreadsheet.get("spreadsheetId")
    except HttpError as err:
        print(err)
        return None

def add_sheet(service, spreadsheet_id, sheet_title):
    """
    Adds a new sheet to the specified workbook.
    """
    try:
        body = {
            'requests': [{
                'addSheet': {
                    'properties': {
                        'title': sheet_title,
                    }
                }
            }]
        }
        response = service.spreadsheets().batchUpdate(
            spreadsheetId=spreadsheet_id,
            body=body
        ).execute()
        return response
    except HttpError as err:
        print(err)
        return None


def write_data(service, spreadsheet_id, range_name, values):
    """
    Write data to a specific sheet within the workbook.
    """
    try:
        body = {"values": values}
        result = (
            service.spreadsheets()
            .values()
            .append(
                spreadsheetId=spreadsheet_id,
                range=range_name,
                valueInputOption="RAW",
                body=body,
            )
            .execute()
        )
        print(f"{result.get('updates').get('updatedCells')} cells updated.")
        return result
    except HttpError as err:
        print(err)
        return None
