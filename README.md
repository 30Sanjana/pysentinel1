# PySentinel

PySentinel is a small command-line system monitor written in Python. It reports disk usage and scans a folder to summarize its size and identify its five largest files.

## Features

- Shows total, used, and free disk space, plus the percentage of free space.
- Calculates folder size recursively.
- Lists up to five largest readable files in the scanned folder.
- Appends a timestamped summary to `health_log.txt`.
- Uses Python's standard library and requires no additional packages.

## Requirements

- Python 3.6 or later

## Run

Open a terminal in the project folder and run:

```powershell
python monitor.py
```

Enter a folder path when prompted. Press Enter to scan the current working directory.

For example, you can enter:

```text
C:\Users\you\Documents
```

## Report details

The report includes the time of the scan, disk capacity and free-space information for the drive containing the selected folder, the folder's total size, and the five largest readable files found there. The folder size is calculated by adding the sizes of files PySentinel can access.

After each scan, PySentinel appends the timestamp, free-space percentage, and folder size to `health_log.txt` in the directory where the program is run.
