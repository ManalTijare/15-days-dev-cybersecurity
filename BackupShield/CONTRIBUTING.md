# Contributing to BackupShield

Welcome to a local copy-based backup and recovery utility. Multiple meaningful contributions across features are
welcome, including original suggestions and improvements beyond the list.

## Existing scope

Create timestamped file/folder copies, list completed backups and restore to new locations. Never silently overwrite or erase user files. Study [README.md](README.md) and the existing modules before
changing behavior.

## Setup and Git workflow

Fork [the domain repository](https://github.com/jitacm/15-days-dev-cybersecurity)
on GitHub, then clone your fork and enter the project directory:

```bash
git clone https://github.com/YOUR-USERNAME/15-days-dev-cybersecurity.git
cd 15-days-dev-cybersecurity/BackupShield
python main.py
git switch -c feature/backupshield-improvement
```

Use Python 3.10+. No external packages are needed. Branch prefixes such as
`feature/`, `fix/`, `docs/` and `test/` help communicate the change.

## Contribution opportunities

The following proposed features are not part of the existing application.

### 1. Incremental backups

- **Difficulty:** Intermediate
- **Description:** Investigate copying only changes while retaining recoverable versions.
- **Suggested files:** src/backup.py, tests/
- **Relevant concepts:** Change detection and metadata
- **Acceptance criteria:** Reconstructs full synthetic folder; deleted/renamed files handled; no existing snapshot damage.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 2. Scheduled backups

- **Difficulty:** Intermediate
- **Description:** Design explicit opt-in local scheduling with visible configuration.
- **Suggested files:** main.py, new scheduler module
- **Relevant concepts:** Datetime and scheduling
- **Acceptance criteria:** Handles cancellation, duplicate schedules, failure and safe shutdown; no hidden background copying.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 3. Backup encryption

- **Difficulty:** Advanced
- **Description:** Design optional at-rest encryption using reviewed, properly authenticated cryptography; propose dependencies before use.
- **Suggested files:** src/backup.py, documentation
- **Relevant concepts:** Key management and threat modeling
- **Acceptance criteria:** No homemade cryptography; wrong-key recovery fails safely; originals and backups retained.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 4. Backup integrity verification

- **Difficulty:** Intermediate
- **Description:** Generate and compare SHA-256 checksums for synthetic fixtures.
- **Suggested files:** src/backup.py, new integrity module
- **Relevant concepts:** hashlib and streaming
- **Acceptance criteria:** Detects changed backup contents; explains checksum limitations and keeps reports local.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 5. Duplicate backup detection

- **Difficulty:** Intermediate
- **Description:** Identify identical snapshots without deleting them automatically.
- **Suggested files:** src/backup.py
- **Relevant concepts:** Hashes and structured metadata
- **Acceptance criteria:** Identical content is recognized; changed content is distinct; no silent deletion.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 6. Backup retention policies

- **Difficulty:** Advanced
- **Description:** Propose age/count policies with explicit previews and confirmation.
- **Suggested files:** src/backup.py, main.py
- **Relevant concepts:** Datetime and safe deletion design
- **Acceptance criteria:** Dry-run reports affected items; rejects unsafe paths; never deletes original data.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 7. Selective file restoration

- **Difficulty:** Intermediate
- **Description:** Allow a user to restore selected files within a snapshot.
- **Suggested files:** src/backup.py, main.py
- **Relevant concepts:** Path validation and copying
- **Acceptance criteria:** Rejects traversal and links; always uses a new output location; preserves source and snapshot.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 8. Storage usage analytics

- **Difficulty:** Beginner
- **Description:** Calculate counts and approximate byte totals for completed backups.
- **Suggested files:** src/backup.py, src/display.py
- **Relevant concepts:** Iteration and aggregation
- **Acceptance criteria:** Handles empty backups; explains apparent-size limits; does not read content.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 9. Backup activity reports

- **Difficulty:** Beginner
- **Description:** Record aggregate operation outcomes without logging private file contents.
- **Suggested files:** src/display.py, new report module
- **Relevant concepts:** Formatting and safe output
- **Acceptance criteria:** Reports successes/failures; excludes raw source paths unless explicitly approved.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 10. Improved terminal workflow

- **Difficulty:** Beginner
- **Description:** Improve navigation, confirmation prompts and errors.
- **Suggested files:** main.py, src/display.py
- **Relevant concepts:** Control flow and validation
- **Acceptance criteria:** All existing choices remain functional; invalid inputs recover cleanly.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 11. Additional recovery tests

- **Difficulty:** Intermediate
- **Description:** Test failures, collisions, nested folders and refusal of unsupported file types.
- **Suggested files:** tests/test_backup.py
- **Relevant concepts:** unittest and fixtures
- **Acceptance criteria:** Tests prove original bytes remain unchanged and partial failed copies are not listed.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 12. Documentation improvements

- **Difficulty:** Beginner
- **Description:** Document safe local restore practice and explain limits of unencrypted copies.
- **Suggested files:** README.md, CONTRIBUTING.md
- **Relevant concepts:** Technical writing
- **Acceptance criteria:** Examples use fictional data; clearly distinguishes implemented and proposed features.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

## Coding and security guidelines

- Keep Python code modular and consistent with PEP 8.
- Validate paths, choices and filesystem errors; never silently ignore failures.
- Do not transmit files, log confidential data, hard-code secrets or include
  actual personal information in examples.
- Do not expand the scope to automatic destructive operations.
- Keep default behavior stable and document new dependencies if proposed.
- Add meaningful tests using temporary folders and fictional data.

## Testing

```bash
python -m compileall src main.py
python -m unittest discover -s tests -v
python main.py
```

Verify the affected feature and existing menu options. Do not commit generated
outputs, caches or environment folders. Describe any untested platform or case.

## Commit and submit

Run from the repository root:

```bash
git add BackupShield/
git status
git commit -m "feat(backupshield): describe the improvement"
git push -u origin feature/backupshield-improvement
```

Open a pull request from your fork to the domain repository's default branch.
The pull request itself serves as the submission.

### Pull request template

- **Summary:** What changed and why?
- **Expected behavior:** Include a fictional example.
- **Testing:** Commands and actual results.
- **Security and limitations:** Explain any remaining risks.
- **Related issues:** Link where applicable.

## Reporting issues

Include the OS/Python version, reproduction steps, expected and actual
behavior, and a safe synthetic example. Do not post private filenames,
permissions from sensitive environments, or backup contents.

## Community

Be respectful, review changes constructively and encourage learners at all
experience levels. Share ideas and document tradeoffs responsibly.
