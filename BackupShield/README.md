![BackupShield — Local Backup Management System](assets/banner.svg)

# BackupShield — Secure Backup Management System

`Python 3.10+` · `Cybersecurity` · `Standard Library`

## Overview and problem statement

Accidental file deletion, corruption and unwanted changes can disrupt work and
make recovery difficult. BackupShield demonstrates a local copy-based backup
and restoration workflow. Users can preserve a selected file or folder as a
timestamped snapshot, list completed backups, and restore a copy into a new
location without overwriting their original files.

The current implementation is a learning foundation. Backups are plain
unencrypted copies, not an enterprise backup service.

## Objectives and learning outcomes

- Understand recovery, availability and basic backup concepts.
- Use local filesystem operations responsibly.
- Avoid overwriting source files and completed backups.
- Learn timestamped naming, input validation, directory traversal and
  exception handling.
- Understand why integrity checks, access controls, encryption and independent
  backup locations are important future improvements.

## Technology stack

| Module | Purpose |
|---|---|
| Python 3.10+ | Core runtime |
| pathlib | Filesystem paths |
| shutil | File and directory copying |
| os / stat | Preflight filesystem traversal and type checks |
| datetime | Timestamped snapshot names |
| tempfile | Unique snapshot and restoration directories |
| unittest | Regression tests |

No external dependencies, cloud services or paid APIs are required.

## Current functionality

| Menu | Purpose |
|---|---|
| 1 | Back up a specified regular file or folder. |
| 2 | Create a backup of the included synthetic sample folder. |
| 3 | List completed backups. |
| 4 | Select a backup and restore a new copy in restored/. |
| 5 | Exit. |

Each backup uses a timestamp plus a random suffix, such as
`backup_20261228_093000_a1b2c3d4`. Copying first occurs in a temporary pending
directory. A completed snapshot appears in the list only after copying finishes.
Restoring creates its own unique directory rather than writing over a source,
backup or earlier restoration.

## Core cybersecurity concepts

| Concept | Application |
|---|---|
| Availability | A separate copy helps recovery after some accidental data-loss events. |
| Integrity | Future checks can verify a backup has not changed; they are not yet implemented. |
| Confidentiality | Backup copies can contain sensitive material and must be protected. |
| Recovery | Restore into a distinct location, inspect the copy, then decide how to use it. |
| Defense in depth | A local copy alone does not protect against device failure, ransomware or theft. |

## Architecture

```mermaid
flowchart TD
    A[Choose source] --> B[Validate source and storage]
    B --> C[Reject unsupported file types]
    C --> D[Copy into pending directory]
    D --> E[Finalize unique snapshot]
    E --> F[List completed backups]
    F --> G[Select snapshot]
    G --> H[Copy to new restore folder]
```

```text
BackupShield/
├── assets/banner.svg
├── src/
│   ├── __init__.py
│   ├── backup.py
│   └── display.py
├── samples/
│   ├── notes.txt
│   └── documents/
│       ├── checklist.txt
│       └── tasks.csv
├── backups/.gitkeep
├── restored/.gitkeep
├── tests/test_backup.py
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
└── CONTRIBUTING.md
```

| File | Responsibility |
|---|---|
| main.py | Menu and user input |
| src/backup.py | Validation, storage setup, copy, listing and restore |
| src/display.py | Numbered list presentation |
| samples/ | Fictional training documents |
| backups/ | Local completed snapshots |
| restored/ | User-requested restoration copies |
| tests/test_backup.py | Core safety and functionality regression tests |

## Installation and running

Install Python 3.10 or newer. To use the domain repository:

```bash
git clone https://github.com/jitacm/15-days-dev-cybersecurity.git
cd 15-days-dev-cybersecurity/BackupShield
python --version
python main.py
```

If already cloned, enter `BackupShield` from the repository root. On
Linux/macOS try `python3 main.py` and on Windows try `py main.py` if needed.
There is nothing to install from requirements.txt.

## Complete usage example

1. Run the application and choose 2 to back up the synthetic practice folder.
2. Choose 3. Note the unique backup ID.
3. Choose 4 and enter the number corresponding to that backup.
4. Open the new folder in `restored/` and compare its contents with the
   sample folder. The original sample and backup should remain unchanged.
5. Choose 1 to experiment with a fictional local file or another authorized
   training folder.
6. Choose 5 to exit.

Storage is relative to the application directory, while user-entered relative
source paths are interpreted from the current working directory. The tool
rejects sources that would include or reside in its storage directories.
## Safe Backup and Restore Practices

Backups should be treated as sensitive copies of the original data.

### Before creating a backup
- Back up only files and folders you are authorized to copy.
- Check available disk space before copying large folders.
- Keep backup storage in a trusted location.
- Remember that this project creates unencrypted local copies.

### Before restoring
- Always restore into a new location.
- Never assume a restored copy is identical without checking it.
- Inspect the restored files before using them.
- Keep the original source and completed backup unchanged until recovery is verified.

### Important limitations
- A backup on the same device may be lost if that device fails.
- Local backups do not independently protect against ransomware, theft or physical damage.
- Anyone with access to the backup storage may be able to read its contents.
- This educational tool does not provide encryption, integrity verification or automatic retention.

## Test the project

```bash
python -m compileall src main.py
python -m unittest discover -s tests -v
```

Tests use isolated temporary directories. Check single-file backup, nested
folder backup, repeated backup and restore, missing paths, symbolic links,
invalid backup IDs, special file types and source/storage overlap.

## Security and limitations

- Use only files you are authorized to copy. Sample data is fictional.
- Backups and restored copies are unencrypted and local; keep the application
  on a trusted filesystem and do not commit generated data. Git ignores these
  folders.
- Symlinks and special files are rejected during preflight. The tool assumes
  source and project storage are not modified concurrently by untrusted
  processes. It is not hardened against filesystem race conditions or
  platform-specific reparse-point behavior.
- Copies are not point-in-time snapshots and can be inconsistent if source
  files change during backup. Some ACLs, ownership and extended metadata may
  not be preserved.
- There is no integrity verification, compression, scheduling, encryption,
  retention or automatic deletion. No guarantee of recovery or compliance.
- Very large copies may consume available disk space; check capacity first.

## Open contribution opportunities

Incremental backups, scheduled backups, encryption design, integrity hashing,
duplication detection, retention policies, selective restoration, storage
analytics, activity reports and stronger testing are available for
contributions. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Troubleshooting

- **Storage directory invalid:** use a normal, writable project directory.
- **Backup failed:** check source availability, permissions and disk space.
- **Source cannot contain storage:** choose an individual file or a folder
  outside backups/ and restored/ that does not contain either location.
- **Backup not found:** refresh the list and select a current entry.

## Learning resources

- [Python shutil](https://docs.python.org/3/library/shutil.html)
- [Python pathlib](https://docs.python.org/3/library/pathlib.html)
- [Python tempfile](https://docs.python.org/3/library/tempfile.html)
- [Python unittest](https://docs.python.org/3/library/unittest.html)

Developed for the JIT ACM 15 Days Dev Challenge 2026. This is an educational
defensive cybersecurity tool, not a production backup solution.
