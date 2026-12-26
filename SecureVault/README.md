# SecureVault – File Encryption and Decryption Utility

## Project Overview

SecureVault is an offline Python console project for the JIT ACM 15 Days Dev Challenge 2026. Protect one local file, restore a separate copy and check that the bytes match. Start with the fictional workshop notes or the 60 registration records in the samples folder.

## Problem Statement

A student wants to keep a private copy of a document on removable storage. How can they protect the contents, check that the protected copy is authentic and avoid losing the only readable version if something goes wrong?

## Project Objectives

- Learn to handle a secret key without printing it.
- Protect text and binary files through the same workflow.
- Preserve each input and reject occupied output names.
- Check authenticity before writing restored data.

## Existing Features

| Menu | Action | Result |
| --- | --- | --- |
| 1 | Generate Encryption Key | A new local .key file |
| 2 | Encrypt a File | A separate .encrypted copy |
| 3 | Decrypt a File | A restored copy with _restored before the final extension |
| 4 | Display File Information | Name, extension, size, modification time, location and suffix check |
| 5 | Help and Instructions | A short guide and key safety reminders |
| 6 | Exit Application | End the session |

## Technology Stack

Python 3.10+, pathlib, standard file handling and the [cryptography Fernet library](https://cryptography.io/en/latest/fernet/). All operations run locally after installation.

## Cybersecurity Concepts Covered

| Concept | Meaning in SecureVault |
| --- | --- |
| Data confidentiality | The encrypted copy keeps its contents private while the key stays secret. |
| Symmetric encryption | The same secret unlocks what it locks. |
| Authenticated encryption | Fernet checks the protected message before returning any readable data. |
| Encryption key | A random secret stored in a file. Its filename is only a way to locate it. |
| File integrity | A change to the protected message can cause authentication to fail. |
| Binary file handling | Reading bytes preserves images, line endings and text encodings. |
| Secure key storage | Restrict access to the key and protect a separate backup. |
| Exception handling | The menu catches expected errors and lets you try again. |
| Data privacy | Original names, sizes and readable copies may still reveal information. |

## How File Encryption Works

Select a file and a key. SecureVault checks that they are different files, reads the data as bytes and asks Fernet to create an authenticated message called a token. It saves the token beside the source with an added `.encrypted` suffix. Original files remain unchanged and readable.

## How File Decryption Works

Select the encrypted copy and its original key. Fernet verifies the message before releasing the bytes. A wrong key or damaged token stops the operation before any restored file is written. A valid result is written to a private temporary file, then linked to a new name. If that name already exists, the existing file stays untouched.

## Encryption Key Management

Anyone with the key can decrypt corresponding files and create valid encrypted messages. The key file itself is unencrypted. Store it in a private local folder outside the project and away from the encrypted copy.

Make a separate backup on protected offline storage. Verify the backup by restoring a sample with it, then disconnect the backup device. Losing every copy of the key may make the files unrecoverable. Generating another key cannot recover them.

## Project Structure

```text
SecureVault/
├── main.py             Menu, prompts and help
├── encryption.py       Single-file Fernet operations
├── key_manager.py      Key generation and validation
├── file_handler.py     Paths, metadata and safe writes
├── samples/
│   ├── sample.txt      Fictional workshop notes
│   └── sample.csv      Fictional registrations
├── requirements.txt
└── README.md
```

## Installation Instructions

Prerequisites are Python 3.10 or above and pip. Open a terminal in the SecureVault directory and install the dependency.

```sh
pip install -r requirements.txt
```

## How to Run the Application

```sh
python main.py
```

On Linux or macOS, run the following command.

```sh
python3 main.py
```

## Application Workflow

1. Choose **1**. Enter a new filename such as `workshop.key` using the full path to an existing private folder outside the project. Enter paths without quotes, even when they contain spaces.
2. Choose **2**. Enter `samples/sample.txt`, then the saved key path. The new file is `samples/sample.txt.encrypted`.
3. Choose **4** and enter the encrypted path to inspect its metadata. The suffix alone cannot establish that the file is encrypted.
4. Choose **3**. Enter `samples/sample.txt.encrypted` and the same key path. Look for `samples/sample_restored.txt`.
5. Choose **6**. Open both text files to compare the notes. For an exact byte comparison, run the following command from the project folder. Use `python3` where needed.

```sh
python -c "from pathlib import Path; print(Path('samples/sample.txt').read_bytes() == Path('samples/sample_restored.txt').read_bytes())"
```

A result of `True` means the contents match. Try the CSV with the backup key during restoration. If an output already exists, keep it safe and use a fresh copy of the sample with a different name.

## Sample Console Output

Example paths on a Linux computer follow.

```text
Enter your choice: 2
====================================================
                   Encrypt a File
====================================================
File to encrypt: samples/sample.txt
Existing key path: /home/student/private/workshop.key
Encrypted file: /home/student/SecureVault/samples/sample.txt.encrypted
Success. Source file preserved.
```

## Supported File Types

Regular local files, including text, CSV, images, PDFs, empty files and extensionless binary data, are supported. For restoration, select an unmodified SecureVault token ending in `.encrypted`.

## Security Guidelines

- Work in a trusted local folder with restricted access. Avoid shared, synced and network drives.
- Keep keys, readable documents and test outputs out of commits, screenshots and issue reports.
- On POSIX systems, new files start with owner-only access. On Windows, check the access permissions of the containing folder.
- Protect the original and restored copies separately. The encrypted file still reveals its name and approximate size. Fernet also exposes the token creation time.

## Current Limitations

One explicitly selected file per operation. The in-memory limit is **10 MB (10,485,760 bytes)** of original or restored data. The encrypted representation can be larger because of encoding and authentication overhead. Metadata inspection does not load the file contents.

The output folder must support hard links, as on typical NTFS or ext4 volumes. Writes fail on filesystems without this feature. The utility restores contents only. File timestamps and permissions can differ from the original.

## Future Enhancements

Possible directions include accessible graphical selection, protected key storage, backup verification and larger files using a vetted streaming authenticated encryption library.

## Contribution Opportunities

| Experience | Module | Suggested task and acceptance check |
| --- | --- | --- |
| Beginner | main.py | Improve help for paths with spaces and check the example in a fresh folder. |
| Beginner | Documentation | Add platform-specific troubleshooting for read-only output folders. |
| Intermediate | file_handler.py | Test collision handling with temporary files and confirm existing bytes survive. |
| Intermediate | Interface | Add a single-file picker that returns safely to the menu on cancellation. |
| Advanced | key_manager.py | Explore an OS keychain adapter that handles denied access without exposing secrets. |
| Advanced | encryption.py | Design streaming support with a vetted library and verify interrupted restores never publish incomplete data. |

## Contribution Guidelines

1. Check existing issues and describe the user problem and expected outcome.
2. Work on one change in a focused branch. Preserve explicit selection and the original files.
3. Exercise the change with fictional data and temporary keys. Include both a successful operation and a failure case.
4. Review the changed files for secrets. Open a pull request linking the issue, explaining the change and listing verification steps.

## Ethical Usage Disclaimer

SecureVault is for education and authorized file protection. Use it only on files you own or have explicit permission to process. Never use it to deny another person access to their data.
