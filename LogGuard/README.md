# LogGuard – Security Log Analysis System

## Project Overview

LogGuard is an offline Python console application for exploring security logs. It is part of the JIT ACM 15 Days Dev Challenge 2026. Start with the simulated records, inspect individual events, and compare login outcomes across the file.

## Problem Statement

A successful file access and a successful login can carry the same status. Counting every successful event as a login gives a misleading picture of authentication activity. How can a reviewer separate login attempts from other activity while keeping the original records available for inspection?

## Project Objectives

- Read a local CSV without changing it.
- Separate login outcomes from other events.
- Make summary counts easy to check against individual rows.

## Existing Features

Load the sample or a custom CSV, view all events, inspect successful or failed logins separately, and generate a summary. A failed import leaves the previous dataset available.

## Technology Stack

Python 3.10+, pandas, and the standard library's pathlib and datetime modules. The application uses local files and runs offline after installation.

## Cybersecurity Concepts Covered

Authentication outcomes, audit trails, account lock events, and the difference between accounts and network addresses. Several users may share an address, and a single user can appear under several addresses.

## Dataset Description

`data/sample_logs.csv` contains 659 simulated security events for educational analysis. Usernames are fictional and addresses come from the documentation ranges 192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24. Locations are simulated.

The file includes repeated failures, duplicate rows, blank optional fields, varied capitalization and several timestamp formats. Each row counts as one event, including duplicates. The application retains the original timestamp text.

## Dataset Column Explanation

Custom files need a UTF-8 comma-separated header with all ten names below. Column order may vary. Device, operating system, location and description values can be blank.

| Column | Purpose |
| --- | --- |
| log_id | Source identifier. Duplicate rows may repeat an ID. |
| timestamp | Date and time recorded by the source. |
| username | Account associated with the event. |
| ip_address | Source network address. |
| event_type | Action such as LOGIN, LOGOUT, PASSWORD_CHANGE, ACCOUNT_LOCK or FILE_ACCESS. |
| status | Outcome of the action, such as SUCCESS or FAILED. |
| device | Device category, such as laptop or mobile. |
| operating_system | Platform used by the device. |
| location | City associated with the event. |
| description | Short account of what happened. |

## Project Structure

```text
LogGuard/
├── main.py                 Menu and input
├── log_reader.py           Local CSV loading and header checks
├── analyzer.py             Tables, filters and summary
├── data/
│   └── sample_logs.csv     Simulated events
├── requirements.txt        Python dependency
└── README.md
```

## Installation Instructions

Prerequisites are Python 3.10 or above and pip. From the LogGuard directory, install the dependency.

```sh
pip install -r requirements.txt
```

## How to Run the Application

```sh
python main.py
```

On Linux or macOS, use the following command.

```sh
python3 main.py
```

## Application Workflow

1. Choose **1** and press Enter at the path prompt for the sample. Alternatively, enter a local CSV path without quotes.
2. Choose **2** for the full table. A wide terminal helps with the ten columns.
3. Choose **3** or **4** to review successful or failed login rows.
4. Choose **5** for the summary. Choose **1** again to replace the current dataset or **6** to exit.

The filters ignore case and surrounding spaces in event type and status. Both rates use successful plus failed LOGIN rows as the denominator. All remaining rows count as other events. With no recognized attempts, both rates display 0.00% and a message explains why. Unique counts use distinct nonempty values across all events.

## Sample Console Output

For a small example with three successful logins, one failed login and two logouts, the summary reads as follows.

```text
==============================================
               Security summary
==============================================
Total security events     : 6
Successful logins         : 3
Failed logins             : 1
Other events              : 2
Unique users              : 2
Unique IP addresses       : 3
Login success rate        : 75.00%
Login failure rate        : 25.00%
```

## Current Limitations

LogGuard checks headers but does not verify individual IP addresses or dates. It loads the entire file into memory and prints every matching row. A failure count alone cannot establish whether an incident occurred.

## Future Enhancements

Potential directions include data quality reports, date and account filters, activity charts, configurable alerts, report exports and local history in SQLite.

## Contribution Opportunities

| Experience | Suggested issue | How to check the change |
| --- | --- | --- |
| Beginner | Add a username search in analyzer.py. | Show matching rows and a clear empty result for an unknown account. |
| Beginner | Write tests for login rates. | Include a logout with SUCCESS and a file with no login rows. |
| Intermediate | Add a timestamp parser in log_reader.py. | Support the sample formats and preserve the original text. |
| Intermediate | Add pagination in main.py. | Check that the final partial page shows every remaining row once. |
| Advanced | Group repeated failures within a configurable time window. | Use simulated events just inside and outside the window and keep accounts separate. |
| Advanced | Process large files in chunks. | Compare counts and distinct addresses against the in-memory summary. |

## Contribution Guidelines

1. Check existing issues and describe the change you want to work on.
2. Create a focused branch and keep unrelated changes separate.
3. Use small functions and fictional test data. Keep the supplied CSV unchanged.
4. Run the menu with the sample and a relevant edge case.
5. Open a pull request linking the issue. Explain what changed, how you verified it and any remaining limitations.

## Ethical Usage Guidelines

Use only synthetic logs or local records you have permission to review. Keep personal data, credentials and tokens out of issues, screenshots and pull requests. Treat all imported fields as untrusted text. Never run commands from logs, contact recorded addresses or attempt sign-ins. Run the application as a regular user.
