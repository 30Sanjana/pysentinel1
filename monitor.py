
import os
import shutil
from datetime import datetime


# 1. Convert bytes into readable size
def human_size(num_bytes):

    if num_bytes < 1024:
        return f"{num_bytes} Bytes"

    elif num_bytes < 1024 ** 2:
        return f"{num_bytes / 1024:.2f} KB"

    elif num_bytes < 1024 ** 3:
        return f"{num_bytes / (1024 ** 2):.2f} MB"

    else:
        return f"{num_bytes / (1024 ** 3):.2f} GB"


# 2. Check disk usage
def disk_usage(path):

    usage = shutil.disk_usage(path)

    total = usage.total / (1024 ** 3)
    used = usage.used / (1024 ** 3)
    free = usage.free / (1024 ** 3)

    return total, used, free


# 3. Calculate folder size
def folder_size(path):

    total_size = 0

    for root, folders, files in os.walk(path):

        for name in files:

            file_path = os.path.join(root, name)

            try:
                total_size += os.path.getsize(file_path)

            except (PermissionError, OSError):
                continue

    return total_size


# 4. Find largest files
def largest_files(path, n=5):

    all_files = []

    for root, folders, files in os.walk(path):

        for name in files:

            file_path = os.path.join(root, name)

            try:
                size = os.path.getsize(file_path)

                all_files.append((size, file_path))

            except (PermissionError, OSError):
                continue

    all_files.sort(reverse=True)

    return all_files[:n]


# 5. Main function
def main():

    print("\n===================================")
    print("       PySentinel System Monitor")
    print("===================================")

    path = input("\nEnter folder path to scan (press Enter for current folder): ").strip()

    if not path:
        path = os.getcwd()

    path = os.path.abspath(os.path.expanduser(path))

    if not os.path.isdir(path):

        print("\nError: Folder does not exist!")
        print("Please enter a valid folder path.")
        return

    try:
        total, used, free = disk_usage(path)

    except OSError as error:
        print("Unable to check disk usage:", error)
        return

    size = folder_size(path)

    biggest = largest_files(path, 5)

    now = datetime.now()

    free_percent = (free / total * 100) if total else 0

    print("\n========== HEALTH REPORT ==========")

    print("Date and Time:", now.strftime("%d-%m-%Y %H:%M:%S"))

    print("\n--- Disk Usage ---")
    print(f"Total Storage : {total:.2f} GB")
    print(f"Used Storage  : {used:.2f} GB")
    print(f"Free Storage  : {free:.2f} GB")
    print(f"Free Space    : {free_percent:.2f}%")

    print("\n--- Folder Information ---")
    print("Scanned Folder:", path)
    print("Folder Size:", human_size(size))

    print("\n--- Top 5 Largest Files ---")

    if biggest:

        for index, (file_size, file_path) in enumerate(biggest, start=1):

            print(f"{index}. {os.path.basename(file_path)}")
            print(f"   Size: {human_size(file_size)}")

    else:
        print("No readable files found.")

    print("\n===================================")
    print("       Health Check Completed")
    print("===================================")

    # 6. Save report to log file
    log_line = (
        f"{now.strftime('%Y-%m-%d %H:%M:%S')} | "
        f"Free Disk: {free_percent:.2f}% | "
        f"Folder Size: {human_size(size)}\n"
    )

    try:
        with open("health_log.txt", "a", encoding="utf-8") as file:
            file.write(log_line)

        print("\nHealth report saved to health_log.txt")

    except OSError as error:
        print("\nCould not save log:", error)


if __name__ == "__main__":
    main()
