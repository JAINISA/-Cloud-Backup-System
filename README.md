# Cloud-Based File Backup & Sync System

## Project Description

This project is a cloud-based file backup and sync system developed in Python. It backs up files from a local folder to Google Drive using the Google Drive API. It also supports restoring files, maintaining backup logs, and synchronizing files between the local folder and cloud storage.

## Features

- Backup files from a local folder
- Restore files from Google Drive
- Skip files that are already backed up
- Upload newly added files
- Delete files from Google Drive if they are deleted locally
- Backup log with date and time

## Technologies Used

- Python
- Google Drive API
- OAuth 2.0

## Project Files

- `backup_folder.py` – Backs up and syncs files
- `restore_files.py` – Restores files from Google Drive
- `backups/` – Local folder containing files to back up
- `restored_files/` – Folder where restored files are downloaded
- `requirements.txt` – Required Python libraries

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the backup program:

```bash
python3 backup_folder.py
```

Run the restore program:

```bash
python3 restore_files.py
```