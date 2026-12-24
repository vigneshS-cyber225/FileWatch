# FileWatch - File Integrity Monitor

## Project Overview

FileWatch is a Python-based file integrity checking tool developed during Week 1 of my SkillMe Cybersecurity Internship.

It uses the SHA-256 hashing algorithm to identify changes in file contents.

## Features

- SHA-256 hash generation
- File integrity checking through hash comparison
- Memory-efficient 4096-byte chunk reading
- Missing and unreadable file handling
- Support for different file types

## Technologies Used

- Python 3
- hashlib
- pathlib
- Visual Studio Code

## How to Run

Open the project folder in a terminal and execute:

```bash
python filewatch.py
```

## Testing Results

Five sample text files were used to test the program.

The content of file1.txt was changed from "Hello World" to "hello World".

Results:

| File | Hash Status |
|---|---|
| file1.txt | Changed |
| file2.txt | Unchanged |
| file3.txt | Unchanged |
| file4.txt | Unchanged |
| file5.txt | Unchanged |

The results demonstrate that even a single-character modification produces a different SHA-256 hash.

## Screenshots

### Before Modification

![Before Modification](screenshots/before.png)

### After Modification

![After Modification](screenshots/after.png)

## Legal and Ethical Note

Scanning or attacking systems without ownership or explicit written permission is unauthorized and may be illegal.

This tool is intended strictly for educational purposes and monitors only my own test folder. It must not be used on unauthorized systems or files.

## Author

Vignesh

SkillMe Cybersecurity Internship - Week 1

---

## Week 2 - Baseline and Change Detection

### Objective

Extend FileWatch to automatically detect added, modified
and deleted files using SHA-256 hashes and JSON baselines.

### Features Implemented

- SHA-256 file hashing
- Recursive folder and subfolder scanning
- JSON baseline creation and loading
- Relative file path storage
- Added, modified and deleted file detection
- Unchanged folder detection
- Error handling
- Automated testing using pytest

### Technologies Used

- Python
- hashlib
- pathlib
- os
- json
- sys
- pytest
- Visual Studio Code

### How to Run

Install pytest:

```bash
python -m pip install pytest
```

Create a baseline:

```bash
python filewatch.py baseline
```

Check for changes:

```bash
python filewatch.py check
```

Run automated tests:

```bash
python -m pytest -v
```

### Change Detection Results

| File | Operation | Result |
|---|---|---|
| file6.txt | Added | Detected |
| file1.txt | Modified | Detected |
| file3.txt | Deleted | Detected |
| Remaining files | Unchanged | No changes |

### Automated Test Results

| Test | Status |
|---|---|
| SHA-256 Hashing | Passed |
| Added File Detection | Passed |
| Modified File Detection | Passed |
| Deleted File Detection | Passed |
| Unchanged Folder Detection | Passed |
| Subfolder Scanning | Passed |
| JSON Baseline | Passed |

- Total Tests: 7
- Passed: 7
- Failed: 0

### Screenshots

#### 1. JSON Baseline

![Baseline](screenshots/week2_baseline.png)

#### 2. Change Detection

![Change Detection](screenshots/week2_changes.png)

#### 3. Automated Testing

![Automated Testing](screenshots/week2_tests.png)

### Important Note

The existing baseline.json stores the original file hashes
before the demonstration changes.

Run the check command directly to reproduce the change
detection results.

Creating a new baseline will overwrite the existing baseline.

The Week 1 screenshots are retained for documentation.
The current program uses the baseline and check commands.

### Legal and Ethical Note

This project is developed for educational purposes.
Only monitor files and directories that you own or have
explicit permission to monitor.

### Conclusion

FileWatch successfully detects added, modified and deleted
files using SHA-256 hashing and JSON baseline comparison.

All seven automated tests passed successfully.

Developed as part of the SkillMe Cybersecurity Internship
- Week 2.
