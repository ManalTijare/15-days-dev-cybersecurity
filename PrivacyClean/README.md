![PrivacyClean — Sensitive Information Masking Tool](assets/banner.svg)

# PrivacyClean
**Sensitive Information Masking Tool**

`Python 3.10+` · `Cybersecurity` . `Standard Library` · `Windows / Linux / macOS`

## Table of Contents

- [Project Overview](#project-overview)
- [Problem Statement](#problem-statement)
- [Project Objectives](#project-objectives)
- [Real-World Applications](#real-world-applications)
- [Learning Outcomes](#learning-outcomes)
- [Cybersecurity Concepts](#cybersecurity-concepts)
- [Technology Stack](#technology-stack)
- [Understanding Regular Expressions](#understanding-regular-expressions)
- [System Architecture](#system-architecture)
- [Application Workflow](#application-workflow)
- [Project Folder Structure](#project-folder-structure)
- [File-by-File Explanation](#file-by-file-explanation)
- [Existing Features](#existing-features)
- [Supported Sensitive Information Types](#supported-sensitive-information-types)
- [Installation Guide](#installation-guide)
- [How to Run](#how-to-run)
- [Complete Usage Guide](#complete-usage-guide)
- [Sample Input and Output](#sample-input-and-output)
- [Detection Logic](#detection-logic)
- [Masking Logic](#masking-logic)
- [Important Functions](#important-functions)
- [Sample Documents](#sample-documents)
- [Error Handling](#error-handling)
- [Privacy and Security Considerations](#privacy-and-security-considerations)
- [Testing Instructions](#testing-instructions)
- [Performance and Complexity Analysis](#performance-and-complexity-analysis)
- [Contribution Opportunities](#contribution-opportunities)
- [Future Enhancements](#future-enhancements)
- [Known Limitations](#known-limitations)
- [Troubleshooting](#troubleshooting)
- [Frequently Asked Questions](#frequently-asked-questions)
- [Contributing](#contributing)
- [Learning Resources](#learning-resources)
- [Educational Disclaimer](#educational-disclaimer)
- [Acknowledgements](#acknowledgements)

## Project Overview

PrivacyClean is an offline Python command-line tool that finds common email
addresses and phone-number patterns in text, replaces them with recognizable
placeholders, and saves a separate masked document. It demonstrates defensive
cybersecurity techniques in a transparent, modular application. It is a learning
foundation for developers interested in data privacy, text processing and
responsible software design.

## Problem Statement

Documents can contain personally identifiable information (PII) even when their
main purpose is unrelated to personal data. Sharing a customer support message or
a log excerpt without reviewing it can expose contact details. Manual review is
important but repetitive. Build on this pattern-based approach to assist review
without sending content to third-party services. A sanitized copy must remain
distinct from the original, and unsupported information still needs inspection.

## Project Objectives

- Recognize selected PII patterns using regular expressions.
- Count occurrences without printing the original matches in summaries.
- Replace supported data while preserving surrounding text and formatting.
- Read local UTF-8 documents safely and create separate output files.
- Understand local processing, privacy risks, pattern limitations and modularity.
- Practice validation, testing and responsible open-source development.

## Real-World Applications

| Context | Why masking helps |
|---|---|
| Customer support | Share example ticket text for troubleshooting without common contact details. |
| Employee records | Prepare fictional learning datasets and understand exposure risks. |
| Educational datasets | Teach text processing using synthetic examples. |
| Application logs | Study possible accidental contact-information exposure. |
| Document sharing | Assist human review before distributing a text excerpt. |
| Sample data preparation | Generate redacted practice material for testing. |

These are educational scenarios, not a claim that the tool is suitable for actual
sensitive records or production deployments.

## Learning Outcomes

After exploring the code, you should be able to build a bounded input workflow,
explain regex matching and span indexes, transform strings without mutating
source files, separate Python modules by responsibility, test edge cases and
communicate privacy limitations clearly.

## Cybersecurity Concepts

| Concept | Meaning |
|---|---|
| Data privacy | Appropriate handling, access and disclosure of personal information. |
| PII | Information that identifies or can reasonably help identify an individual, alone or in context. |
| Data exposure | Information becoming accessible to unintended recipients. |
| Data masking | Replacing or obscuring selected values while leaving useful context. |
| Redaction | Removing or obscuring information from the shared representation. |
| Data minimization | Collecting and retaining only information needed for a purpose. |
| Secure file handling | Validating inputs, restricting outputs and not overwriting originals. |
| Anonymization | Broader removal of identifying potential, including indirect and combined identifiers; simple masking does not guarantee it. |

## Technology Stack

No packages need to be installed.

| Standard library | Role |
|---|---|
| Python 3.10+ | Runtime, strings, exceptions, control flow and type hints |
| `re` | Compiled regex patterns and match spans |
| `pathlib` | Portable project paths and local file operations |
| `datetime` | Timestamp-based filenames |

## Understanding Regular Expressions

A regular expression describes a pattern rather than a known value. Character
classes such as `[0-9]` specify allowed characters; quantifiers such as `{10}`
require a particular count, while `+` means one or more occurrences.
Word boundaries (`\b`) and lookarounds can constrain where a match begins or
ends. The implementation uses lookarounds so digits inside ordinary attached
identifiers are less likely to be treated as independent phone numbers.

The email pattern recognizes common ASCII local parts, an @ symbol, a dotted
domain and a letter-only final suffix. The phone pattern recognizes ten
contiguous ASCII digits with selected optional India prefixes. Neither pattern
can establish whether a mailbox, phone number or person really exists.

<details>
<summary>Why does regex sometimes fail?</summary>

Regex can match text with a similar shape but a different meaning (false
positive), and can miss valid unusual syntax or differently formatted values
(false negative). Context, international formats and indirect identifiers
require broader analysis.
</details>

## System Architecture

| Component | Responsibility |
|---|---|
| Main application | Menu and current document state |
| Detection module | Compiled patterns, spans and aggregate counts |
| Masking module | Replace detected spans in a new string |
| File handling module | Bounded UTF-8 reading, samples and safe output |
| Utility module | Multi-line input, count display and terminal-safe preview |

## Application Workflow

```mermaid
flowchart TD
    A[User Input] --> B[Input Validation]
    B --> C{Valid document?}
    C -->|No| D[Show safe error]
    C -->|Yes| E[Sensitive Information Detection]
    E --> F[Pattern Matching]
    F --> G[Detection Summary]
    F --> H[Data Masking]
    H --> I[Sanitized Preview]
    I -->|Save requested| J[Output File Generation]
```

## Project Folder Structure

```text
PrivacyClean/
├── assets/banner.svg
├── src/
│   ├── __init__.py
│   ├── detector.py
│   ├── masker.py
│   ├── file_handler.py
│   └── utils.py
├── samples/
│   ├── sample_text.txt
│   ├── customer_records.txt
│   ├── employee_records.txt
│   ├── support_tickets.txt
│   └── SAMPLE_DATA.md
├── output/.gitkeep
├── tests/TEST_CASES.md
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
└── CONTRIBUTING.md
```

## File-by-File Explanation

- [main.py](main.py): entry point, menu and in-memory document state.
- [src/__init__.py](src/__init__.py): identifies the source package.
- [src/detector.py](src/detector.py): detection and non-sensitive counts.
- [src/masker.py](src/masker.py): span-based replacement, preserving text.
- [src/file_handler.py](src/file_handler.py): validation, input and output.
- [src/utils.py](src/utils.py): terminal helpers and multi-line input.
- [samples/](samples/): synthetic test documents and expected results.
- [output/](output/): generated sanitized copies; ignored by Git.
- [tests/TEST_CASES.md](tests/TEST_CASES.md): reproducible manual test scenarios.
- [assets/banner.svg](assets/banner.svg): original vector project artwork.
- `requirements.txt`: declares the standard-library-only dependency policy.
- `.gitignore`: excludes caches, output files and local environment files.
- [CONTRIBUTING.md](CONTRIBUTING.md): feature opportunities and contribution process.

## Existing Features

- Seven menu options, manual multi-line input and local text file loading.
- Detection of common emails and selected phone formats.
- Count summary, full placeholders and masked preview.
- Four synthetic documents, timestamped output with collision handling.
- Validation for empty inputs, extensions, encoding, file sizes and state.
- No external requests or persistent original-input logs.

## Supported Sensitive Information Types

| Information type | Example input | Masked output | Status |
|---|---|---|---|
| Email | learner@example.com | `[EMAIL_MASKED]` | Common patterns supported |
| Ten-digit phone fixture | 0000000001 | `[PHONE_MASKED]` | Supported |
| Indian prefix fixture | +91 0000000002 | `[PHONE_MASKED]` | Selected formats supported |
| Name | Alex Vale | Alex Vale | Not supported |
| Long ID | 123456789012 | 123456789012 | Not supported |
| IP address | 192.0.2.1 | 192.0.2.1 | Not supported |
| Other personal data | Fictional street address | Unchanged | Not supported |

A ten-digit ID can match the phone pattern. Support is based on shape, not
medical, financial, legal or identity validation.

## Installation Guide

Install Python 3.10 or newer from [python.org](https://www.python.org/downloads/)
and Git. Check your runtime:

```bash
python --version
git --version
```

If your platform uses `python3`, run `python3 --version`.

Clone the domain repository and enter the actual project directory:

```bash
git clone https://github.com/jitacm/15-days-dev-cybersecurity.git
cd 15-days-dev-cybersecurity/PrivacyClean
```

If you already have the repository, navigate directly to its `PrivacyClean`
folder (the folder containing `main.py`). A virtual environment is optional.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell prevents activation, run `.\.venv\Scripts\python.exe main.py`
directly instead.

**Linux / macOS (bash or zsh)**

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

No external packages are required; the pip command is optional.

## How to Run

From the directory containing `main.py`:

```bash
python main.py
```

Or on systems where Python 3 uses a separate command:

```bash
python3 main.py
```

## Complete Usage Guide

| Menu | Action |
|---:|---|
| 1 | Enter several lines; type `:done` on a separate line to finish. |
| 2 | Enter the path to a local UTF-8 `.txt` file, relative to the working directory or absolute. |
| 3 | Generate and view masked text; review unsupported information. |
| 4 | Display the detection summary (counts only). |
| 5 | Save the latest masked result in the project-local `output/` directory. |
| 6 | Select a provided sample from the numbered list. |
| 7 | Exit. |

Options 1, 2 and 6 analyze text immediately and invalidate the previous document
and masked result even when the new load fails. After a successful load, choose
3, then 5 to export. Do not copy the preview or share output before reviewing
unsupported content. EOF or Ctrl+C exits without automatic saving.

## Sample Input and Output

Use synthetic values only. The following input can be entered through option 1:

```text
Hello, my name is Alex Sharma.
Contact alex@example.com or support@example.org.
Training phone: 0000000001.
:done
```

Option 3 displays:

```text
Hello, my name is Alex Sharma.
Contact [EMAIL_MASKED] or [EMAIL_MASKED].
Training phone: [PHONE_MASKED].
```

The summary counts are email 2, phone 1, total 3. The name remains unchanged.

For `No contact details in this practice note.`, the output text is unchanged
and both counts are zero. For `Demo: +91 0000000002; backup@example.net.`,
both values are masked while the punctuation stays. Entering `:done` without
content shows `Error: Document is empty.`; a new document must then be loaded.

## Detection Logic

The detector compiles two expressions. Email matching uses common ASCII segments
and dotted domains. Phone matching uses `[0-9]{10}` and optional `+91` (space or
hyphen optional) or `91` (space or hyphen required). Negative lookarounds avoid
matches inside contiguous longer sequences or attached word characters. Numeric
email local parts remain email matches rather than separate phone matches.
Results are sorted by starting position and carry no detected value.
The detector counts repeated occurrences individually. It does not validate
deliverability, correctly distinguish every ID from a phone, or cover every
valid email or phone format.

## Masking Logic

The masker walks matched spans in order and constructs a new string from
unchanged slices and full placeholders. No global replacement of similar-looking
substrings is performed. Punctuation and whitespace outside matched spans are
preserved. Input files remain untouched; output is created in exclusive mode so
an existing filename is never overwritten. Preview escapes non-printable
terminal control characters; saved text retains its original non-matched
formatting.

## Important Functions

| Function | Parameters | Return | Responsibility |
|---|---|---|---|
| `detect_matches` | text: str | list of (start, end, category) | Find ordered spans |
| `summarize` | text: str | dict of counts | Count matches, code points and lines |
| `mask_text` | text: str | str | Create masked copy |
| `load_text` | path: Path | str | Read validated UTF-8 text |
| `load_sample` | selection: int | str | Read provided sample |
| `save_masked` | text: str | Path | Write caller-provided masked content to new file |
| `read_multiline` | none | str | Collect bounded terminal input |
| `print_summary` | summary: dict | None | Print only counts |
| `safe_preview` | text: str | str | Escape terminal controls |
| `main` | none | None | Manage menu and document state |

## Sample Documents

| Sample | Records | Expected emails | Expected phones |
|---|---:|---:|---:|
| sample_text.txt | 1 | 2 | 2 |
| customer_records.txt | 20 | 20 | 20 |
| employee_records.txt | 15 | 15 | 15 |
| support_tickets.txt | 15 | 15 | 15 |

See [sample data documentation](samples/SAMPLE_DATA.md) for format,
limitations and suggested experiments.

## Error Handling

| Condition | Response |
|---|---|
| Invalid menu or sample choice | Clear error; menu remains available |
| Blank document | Rejected |
| Missing / non-regular file | Rejected |
| Non-.txt extension | Rejected |
| Invalid UTF-8 | Safe encoding error |
| Permission failure | Safe read or write error |
| File over 1 MiB | Rejected using bounded reading |
| Missing output folder | Recreated when saving |
| No document / no masked result | Action rejected until appropriate state exists |

Errors intentionally do not echo paths or imported sensitive values.

## Privacy and Security Considerations

Processing is fully local. No internet requests, original document autosave,
detected-value logging, or document execution occurs. The application discards
references to a preceding document before loading a replacement; this is not
guaranteed secure memory erasure. Shell history, terminal scrollback, filesystem
permissions and other processes remain outside tool control. Output is kept
under the project directory, and generated files are Git-ignored.
Manual input is visible in the terminal as you type. Unsupported sensitive
content can remain in both preview and saved output. Use only fictional records
and review all outputs carefully. Do not commit personal data.

## Testing Instructions

```bash
python -m compileall src main.py
python main.py
```

Follow the detailed [manual test cases](tests/TEST_CASES.md) with fictional
fixtures. Recheck sample counts, multiple matches, non-matches, state changes
and output filenames. Record actual results, not assumptions. Automated unit
test expansion is a contribution opportunity.

## Performance and Complexity Analysis

For input length n and k total matches, the detector scans the string with two
compiled regular expressions, then sorts the collected spans (O(k log k)).
The overlap check advances monotonically through email spans, taking O(k)
additional operations. Typical simple text is processed approximately linearly
during scanning, but Python's backtracking regex engine does not promise a
strict O(n) worst case for these patterns. Masking joins pieces in time
proportional to input and output lengths plus detection costs. Memory use is
O(n + k + output length); the tool is not a streaming processor.
File reading is capped at 1 MiB; manual input is similarly bounded, including
line separators.

## Contribution Opportunities

The contribution guide includes 40 meaningful opportunities: improve detection,
customize masking, extend file formats, refine privacy controls, improve UX,
measure performance, expand tests and write documentation. Multiple meaningful
contributions and original extensions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md)
for detailed expectations and edge cases.

## Future Enhancements

Potential directions include CSV/JSON support, configurable detection policies,
additional PII categories, batch processing, international patterns, safe reports
and improved test coverage. These are proposed features, not current support.

## Known Limitations

- No inference about names, addresses, genuine phone validity or identity.
- Common ASCII email formats only; uncommon, Unicode or obfuscated syntax may fail.
- No general international or separated-digit telephone support.
- Pattern lookalikes can produce false positives.
- Whole text is held in memory; no streaming or batch mode.
- No GUI, regulatory compliance claim or guaranteed anonymization.
- A masked file may still contain unsupported personal data.

## Troubleshooting

| Symptom | Action |
|---|---|
| Python command unavailable | Install Python 3.10+ and try python3 or the Windows py launcher. |
| main.py not found | Run from PrivacyClean, not the parent domain repository. |
| Import error | Keep src and main.py in their documented structure. |
| Document rejected | Check .txt extension, UTF-8, size and permissions. |
| No active document | Load new text or a sample. |
| Saving unavailable | Mask the current document first. |
| Output not found | Look in PrivacyClean/output; confirm directory permissions. |
| Missed or unexpected match | Compare against supported pattern rules and report a synthetic example. |

## Frequently Asked Questions

**Does this upload my text?** No. All processing takes place locally.

**Does a zero count mean a file is safe to share?** No. Unsupported identifiers
and false negatives may remain.

**Can I process PDF, Word, CSV or JSON files?** Not in this version; only TXT.

**Why are identical addresses counted more than once?** The summary measures
occurrences, not unique values.

**Will masking change my source file?** No. Saving creates a new output file.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) for setup, feature ideas, issue reporting
and pull request guidance. The pull request itself serves as the submission.

## Learning Resources

- [Official Python documentation](https://docs.python.org/3/)
- [Python re documentation](https://docs.python.org/3/library/re.html)
- [Python pathlib documentation](https://docs.python.org/3/library/pathlib.html)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

## Educational Disclaimer

This application illustrates basic defensive privacy practices. It is not a
production privacy control, a compliance certification, or a guarantee of
anonymity. Use synthetic data and evaluate any output before sharing.

## Acknowledgements

Developed for the JIT ACM 15 Days Dev Challenge 2026, with acknowledgement to
the JIT ACM Student Chapter and open-source contributors.
