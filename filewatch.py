import hashlib
import json
import sys
import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
TEST_FOLDER = BASE_DIR / "test_folder"
BASELINE_FILE = BASE_DIR / "baseline.json"


# Calculate SHA-256 hash
def hash_file(path):
    sha256 = hashlib.sha256()

    with open(path, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()


# Scan all files, including subfolders
def scan_folder(folder):
    snapshot = {}

    if not folder.is_dir():
        raise FileNotFoundError(f"Folder not found: {folder}")

    def handle_error(error):
        raise error

    for root, dirs, files in os.walk(
        folder, onerror=handle_error
    ):
        for name in files:
            path = Path(root) / name

            if path.is_symlink():
                continue

            relative_path = path.relative_to(folder).as_posix()
            snapshot[relative_path] = hash_file(path)

    return snapshot


# Save baseline to JSON
def save_baseline(folder, baseline_file):
    snapshot = scan_folder(folder)

    with open(baseline_file, "w") as file:
        json.dump(snapshot, file, indent=4)

    return snapshot


# Load existing baseline
def load_baseline(baseline_file):
    with open(baseline_file, "r") as file:
        return json.load(file)


# Compare old and new snapshots
def compare_snapshots(old, new):
    added = sorted(new.keys() - old.keys())

    deleted = sorted(old.keys() - new.keys())

    modified = sorted(
        path for path in old.keys() & new.keys()
        if old[path] != new[path]
    )

    return added, modified, deleted


# Display change report
def print_report(added, modified, deleted):
    print("\nADDED FILES:")
    for path in added:
        print(path)
    if not added:
        print("None")

    print("\nMODIFIED FILES:")
    for path in modified:
        print(path)
    if not modified:
        print("None")

    print("\nDELETED FILES:")
    for path in deleted:
        print(path)
    if not deleted:
        print("None")

    print("\nSUMMARY:")
    print("Added    :", len(added))
    print("Modified :", len(modified))
    print("Deleted  :", len(deleted))

    if not added and not modified and not deleted:
        print("\nNo changes detected.")


# Main program
def main():
    print("FileWatch - File Integrity Monitor")

    if len(sys.argv) != 2:
        print("Usage:")
        print("python filewatch.py baseline")
        print("python filewatch.py check")
        return

    command = sys.argv[1]

    try:
        if command == "baseline":
            snapshot = save_baseline(
                TEST_FOLDER, BASELINE_FILE
            )

            print("\nBaseline created successfully.")
            print("Files scanned:", len(snapshot))
            print("Saved to baseline.json")

        elif command == "check":
            old = load_baseline(BASELINE_FILE)
            new = scan_folder(TEST_FOLDER)

            added, modified, deleted = compare_snapshots(
                old, new
            )

            print_report(added, modified, deleted)

        else:
            print("Invalid command. Use baseline or check.")

    except (OSError, ValueError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()