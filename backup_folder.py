import os
from datetime import datetime 
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ['https://www.googleapis.com/auth/drive.file']

creds = Credentials.from_authorized_user_file("token.json", SCOPES)

if creds.expired and creds.refresh_token:
    creds.refresh(Request())

service = build("drive", "v3", credentials=creds)

# Folder to backup
LOCAL_FOLDER = "backups"

# Google Drive Folder ID
DRIVE_FOLDER_ID = "1l2dgjEDNqZR79DbA0-y0R3I5iSpxWL70"
# Get all existing file names from the Google Drive folder
results = service.files().list(
    q=f"'{DRIVE_FOLDER_ID}' in parents and trashed=false",
    fields="files(id, name)"
).execute()

drive_files = results.get("files", [])

existing_files = {
    file["name"]: file["id"]
    for file in drive_files
}
for filename in os.listdir(LOCAL_FOLDER):
    filepath = os.path.join(LOCAL_FOLDER, filename)

    if os.path.isfile(filepath) and not filename.startswith("."):
        if filename in existing_files:
            print(f"Skipped {filename} (already backed up)")
            continue
        
        metadata = {
            "name": filename,
            "parents": [DRIVE_FOLDER_ID]
        }

        media = MediaFileUpload(filepath, resumable=True)

        service.files().create(
            body=metadata,
            media_body=media,
            fields="id"
        ).execute()

        print(f"Uploaded {filename}")

        with open("backup_log.txt", "a") as log:
         log.write(f"{datetime.now()} - Uploaded {filename}\n")

        # Get all local file names
local_files = [

    f for f in os.listdir(LOCAL_FOLDER)

    if os.path.isfile(os.path.join(LOCAL_FOLDER, f))

]

# Delete files from Google Drive if they no longer exist locally
for filename, file_id in existing_files.items():
    if filename not in local_files:
        service.files().delete(fileId=file_id).execute()
        print(f"Deleted {filename} from Google Drive")