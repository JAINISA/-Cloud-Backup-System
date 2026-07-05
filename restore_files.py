import os
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
import io

SCOPES = ['https://www.googleapis.com/auth/drive.file']

creds = Credentials.from_authorized_user_file("token.json", SCOPES)

if creds.expired and creds.refresh_token:
    creds.refresh(Request())

service = build("drive", "v3", credentials=creds)

DRIVE_FOLDER_ID = "1l2dgjEDNqZR79DbA0-y0R3I5iSpxWL70"

RESTORE_FOLDER = "restored_files"

os.makedirs(RESTORE_FOLDER, exist_ok=True)

results = service.files().list(
    q=f"'{DRIVE_FOLDER_ID}' in parents and trashed=false",
    fields="files(id, name)"
).execute()

files = results.get("files", [])

for file in files:
    request = service.files().get_media(fileId=file["id"])

    filepath = os.path.join(RESTORE_FOLDER, file["name"])

    with io.FileIO(filepath, "wb") as f:
        downloader = MediaIoBaseDownload(f, request)

        done = False
        while not done:
            status, done = downloader.next_chunk()

    print(f"Restored {file['name']}")