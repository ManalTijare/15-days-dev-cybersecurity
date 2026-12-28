# Contributing to AccessAudit

Welcome to a read-only filesystem mode analyzer. Multiple meaningful contributions across features are
welcome, including original suggestions and improvements beyond the list.

## Existing scope

Scan direct children, inspect metadata, show review notices and display a summary. Do not add automatic permission changes without a separately reviewed design. Study [README.md](README.md) and the existing modules before
changing behavior.

## Setup and Git workflow

Fork [the domain repository](https://github.com/jitacm/15-days-dev-cybersecurity)
on GitHub, then clone your fork and enter the project directory:

```bash
git clone https://github.com/YOUR-USERNAME/15-days-dev-cybersecurity.git
cd 15-days-dev-cybersecurity/AccessAudit
python main.py
git switch -c feature/accessaudit-improvement
```

Use Python 3.10+. No external packages are needed. Branch prefixes such as
`feature/`, `fix/`, `docs/` and `test/` help communicate the change.

## Contribution opportunities

The following proposed features are not part of the existing application.

### 1. Recursive scanning

- **Difficulty:** Intermediate
- **Description:** Extend scanning to subdirectories with a controlled depth.
- **Suggested files:** src/auditor.py, main.py
- **Relevant concepts:** Path traversal and iterators
- **Acceptance criteria:** Reports nested files; no symlink following; handles inaccessible directories and depth limits.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 2. Platform-specific permissions

- **Difficulty:** Intermediate
- **Description:** Explore OS-specific permission interpretation, including Windows ACL limitations.
- **Suggested files:** src/auditor.py, README.md
- **Relevant concepts:** Platform checks and abstractions
- **Acceptance criteria:** Clearly distinguishes supported OS behavior; never claims mode bits equal effective access.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 3. Security recommendations

- **Difficulty:** Beginner
- **Description:** Attach useful remediation guidance to each observation without changing files.
- **Suggested files:** src/auditor.py, src/display.py
- **Relevant concepts:** Dictionaries and formatting
- **Acceptance criteria:** Recommendations are contextual, clear and non-destructive; no automatic chmod.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 4. Permission comparison

- **Difficulty:** Intermediate
- **Description:** Compare two scans of the same authorized directory.
- **Suggested files:** src/auditor.py, main.py
- **Relevant concepts:** Mappings and comparison
- **Acceptance criteria:** Identifies added, removed and changed entries; does not expose contents.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 5. Configurable rules

- **Difficulty:** Intermediate
- **Description:** Define explicit settings for which mode-bit observations are presented.
- **Suggested files:** src/auditor.py, main.py
- **Relevant concepts:** Configuration and validation
- **Acceptance criteria:** Rejects malformed settings; default rules remain unchanged.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 6. CSV report

- **Difficulty:** Beginner
- **Description:** Export aggregate and approved metadata into a local CSV.
- **Suggested files:** src/display.py, new report module
- **Relevant concepts:** csv and file I/O
- **Acceptance criteria:** Valid CSV, no unexpected overwrite, handles commas and formula-like filenames safely.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 7. JSON report

- **Difficulty:** Beginner
- **Description:** Export selected scan results to a structured JSON file.
- **Suggested files:** src/display.py, new report module
- **Relevant concepts:** json and serialization
- **Acceptance criteria:** Valid JSON; counts match; report path is validated.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 8. Risk classification

- **Difficulty:** Intermediate
- **Description:** Define explainable review tiers based on documented settings.
- **Suggested files:** src/auditor.py
- **Relevant concepts:** Conditional logic and tests
- **Acceptance criteria:** Warnings stay contextual; false positives documented; no claim of confirmed vulnerability.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 9. Interactive dashboard

- **Difficulty:** Intermediate
- **Description:** Build a local interactive summary viewer without sending metadata externally.
- **Suggested files:** main.py, src/display.py
- **Relevant concepts:** UI structure and local state
- **Acceptance criteria:** Readable counts and navigation; scan failure does not show stale data.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 10. Filename filtering

- **Difficulty:** Beginner
- **Description:** Allow users to narrow displayed results by file type or name pattern.
- **Suggested files:** main.py, src/display.py
- **Relevant concepts:** String matching and filtering
- **Acceptance criteria:** Distinguishes filtered display from totals; control characters remain escaped.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 11. Expanded regression tests

- **Difficulty:** Beginner
- **Description:** Add cases for inaccessible directories, special types and repeated scans.
- **Suggested files:** tests/test_auditor.py
- **Relevant concepts:** unittest and temporary fixtures
- **Acceptance criteria:** Tests use isolated fixtures; verify no permissions or file contents are changed.
- **Testing expectations:** Add a synthetic positive case, a negative case and an applicable edge case; rerun existing tests.

### 12. Documentation improvements

- **Difficulty:** Beginner
- **Description:** Add permission examples and clarify Windows/macOS/Linux behavior.
- **Suggested files:** README.md, CONTRIBUTING.md
- **Relevant concepts:** Technical writing
- **Acceptance criteria:** Examples are reproducible with synthetic files and explain contextual risks.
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
git add AccessAudit/
git status
git commit -m "feat(accessaudit): describe the improvement"
git push -u origin feature/accessaudit-improvement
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
