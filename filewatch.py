
import hashlib
from pathlib import Path


def hash_file(path):
    sha256 = hashlib.sha256()

    try:
        with open(path, "rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except OSError as e:
        print(f"Error reading {path}: {e}")
        return None


def main():
    folder = Path(__file__).resolve().parent / "test_folder"

    print("=" * 75)
    print("       FILEWATCH - FILE INTEGRITY MONITOR")
    print("       SkillMe Cybersecurity Internship - Week 1")
    print("=" * 75)

    if not folder.is_dir():
        print("Error: test_folder not found.")
        return

    try:
        for path in sorted(folder.iterdir()):
            if path.is_file() and not path.is_symlink():
                file_hash = hash_file(path)

                if file_hash is not None:
                    print(f"\nFile   : {path.name}")
                    print(f"SHA-256: {file_hash}")

    except OSError as e:
        print(f"Error accessing folder: {e}")

    print("\n" + "=" * 75)
    print("File hashing completed.")
    print("=" * 75)


if __name__ == "__main__":
    main()
