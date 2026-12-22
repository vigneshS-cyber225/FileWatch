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