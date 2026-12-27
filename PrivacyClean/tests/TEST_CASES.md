# Manual test cases

Run from the PrivacyClean directory with `python main.py`. These scenarios
are written for manual reproduction. Their verification statuses record the
actual local scripted CLI or module checks; they do not imply that every test
was manually executed. Use only fictional input. Fixture paths may differ on
your machine; create the described fixture and substitute its real local path.
Generated outputs can be removed after verification.

## TC-01: Single email detection

- **Preconditions:** Application running, no active document.
- **Input:** 'Contact: demo@example.com'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=1; phone=0; total=1. Masked text: 'Contact: [EMAIL_MASKED]'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-02: Multiple email detection

- **Preconditions:** Application running, no active document.
- **Input:** 'demo@example.com; hello@example.org'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=2; phone=0; total=2. Masked text: '[EMAIL_MASKED]; [EMAIL_MASKED]'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-03: Single phone detection

- **Preconditions:** Application running, no active document.
- **Input:** 'Phone: 0000000001'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=0; phone=1; total=1. Masked text: 'Phone: [PHONE_MASKED]'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-04: Multiple phone detection

- **Preconditions:** Application running, no active document.
- **Input:** '0000000001 and 0000000002'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=0; phone=2; total=2. Masked text: '[PHONE_MASKED] and [PHONE_MASKED]'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-05: Mixed information

- **Preconditions:** Application running, no active document.
- **Input:** 'demo@example.com 0000000001'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=1; phone=1; total=2. Masked text: '[EMAIL_MASKED] [PHONE_MASKED]'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-06: No sensitive information

- **Preconditions:** Application running, no active document.
- **Input:** 'Training note only.'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=0; phone=0; total=0. Masked text: 'Training note only.'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-07: Empty text

- **Preconditions:** App running
- **Input:** :done immediately
- **Execution steps:** Choose 1 then enter :done.
- **Expected output:** Error: Document is empty.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-08: Malformed email

- **Preconditions:** Application running, no active document.
- **Input:** 'bad@@example.com missing@domain'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=0; phone=0; total=0. Masked text: 'bad@@example.com missing@domain'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-09: Short numbers

- **Preconditions:** Application running, no active document.
- **Input:** 'Order 12345, year 2026.'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=0; phone=0; total=0. Masked text: 'Order 12345, year 2026.'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-10: Long numeric sequence

- **Preconditions:** Application running, no active document.
- **Input:** 'ID 123456789012345'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=0; phone=0; total=0. Masked text: 'ID 123456789012345'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-11: Indian country code

- **Preconditions:** Application running, no active document.
- **Input:** '+91 0000000001, +91-0000000002, 91 0000000003'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=0; phone=3; total=3. Masked text: '[PHONE_MASKED], [PHONE_MASKED], [PHONE_MASKED]'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-12: Repeated email

- **Preconditions:** Application running, no active document.
- **Input:** 'demo@example.com demo@example.com'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=2; phone=0; total=2. Masked text: '[EMAIL_MASKED] [EMAIL_MASKED]'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-13: Multiline text

- **Preconditions:** Application running, no active document.
- **Input:** 'First demo@example.com\nSecond 0000000001'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=1; phone=1; total=2. Masked text: 'First [EMAIL_MASKED]\nSecond [PHONE_MASKED]'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-14: Punctuation

- **Preconditions:** Application running, no active document.
- **Input:** '(demo@example.com), 0000000001.'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=1; phone=1; total=2. Masked text: '([EMAIL_MASKED]), [PHONE_MASKED].'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-15: Unicode text

- **Preconditions:** Application running, no active document.
- **Input:** 'नमस्ते demo@example.com; café'
- **Execution steps:** Choose 1, enter the input, then :done. Choose 3 and 4.
- **Expected output:** Email=1; phone=0; total=1. Masked text: 'नमस्ते [EMAIL_MASKED]; café'.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-16: Empty file

- **Preconditions:** Create specified fixture in a temporary folder.
- **Input:** blank.txt
- **Execution steps:** Choose 2, type the fixture path, then choose 7.
- **Expected output:** Error: Document is empty.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-17: Missing file

- **Preconditions:** Create specified fixture in a temporary folder.
- **Input:** missing.txt
- **Execution steps:** Choose 2, type the fixture path, then choose 7.
- **Expected output:** Error: File not found or not a regular file.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-18: Unsupported extension

- **Preconditions:** Create specified fixture in a temporary folder.
- **Input:** example.csv
- **Execution steps:** Choose 2, type the fixture path, then choose 7.
- **Expected output:** Error: Only .txt files are supported.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-19: Invalid menu

- **Preconditions:** App running
- **Input:** 99
- **Execution steps:** Enter 99 then 7.
- **Expected output:** Invalid menu choice. Enter a number from 1 to 7.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-20: Mask without input

- **Preconditions:** No active document
- **Input:** 3
- **Execution steps:** Choose 3 then 7.
- **Expected output:** Error: No active document.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-21: Save before masking

- **Preconditions:** Load valid manual text
- **Input:** demo@example.com
- **Execution steps:** Choose 1, finish input, then 5.
- **Expected output:** Error: Mask the active document before saving.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-22: Output generation

- **Preconditions:** Create a UTF-8 fixture with email, phone and CRLF line endings.
- **Input:** Example: demo@example.com; Training: 0000000001 (separate CRLF lines).
- **Execution steps:** Choose 2, enter path; choose 3 and 5; inspect new output.
- **Expected output:** New timestamped file contains placeholders and CRLF line endings, and CLI never prints original matches.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-23: Original file preservation

- **Preconditions:** Create original.txt with known bytes.
- **Input:** Original text fixture above.
- **Execution steps:** Record original bytes; load, mask and save; compare original bytes.
- **Expected output:** Original bytes remain identical.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-24: Summary accuracy

- **Preconditions:** App running
- **Input:** demo@example.com
0000000001
- **Execution steps:** Choose 1, provide the two lines, finish; choose 4.
- **Expected output:** 1 email, 1 phone, total 2, 27 characters, 2 lines; no raw values displayed.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-25: Sample document loading

- **Preconditions:** Samples included
- **Input:** Sample numbers 1–4
- **Execution steps:** Choose 6, select each sample in turn, choose 3 and 4.
- **Expected output:** Counts match sample table: 2/2, 20/20, 15/15, 15/15.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-26: Repeated masking

- **Preconditions:** Load sample text
- **Input:** demo@example.com
- **Execution steps:** Choose 3 twice.
- **Expected output:** Both previews identical, one placeholder per preview.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-27: Output filename collision

- **Preconditions:** Load and mask text; save twice within the same clock second (script fixes the clock).
- **Input:** Two distinct masked strings.
- **Execution steps:** Use Save twice during the same second or call save_masked twice with fixed timestamp; inspect paths.
- **Expected output:** Two unique files, both original output contents intact.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-28: Invalid file encoding

- **Preconditions:** Create specified fixture in a temporary folder.
- **Input:** invalid.txt
- **Execution steps:** Choose 2, type the fixture path, then choose 7.
- **Expected output:** Error: File is not valid UTF-8.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-29: Large file rejection

- **Preconditions:** Create specified fixture in a temporary folder.
- **Input:** large.txt
- **Execution steps:** Choose 2, type the fixture path, then choose 7.
- **Expected output:** Error: File exceeds the 1 MiB limit.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-30: Switching between documents

- **Preconditions:** Load and mask first text
- **Input:** demo@example.com, then ordinary note
- **Execution steps:** Choose 1, enter first text; choose 3; choose 1 again, enter second text; choose 5, then 4.
- **Expected output:** Prior masked result invalidated; save rejected; second summary has zero matches.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-31: Invalid sample number

- **Preconditions:** App running
- **Input:** 9
- **Execution steps:** Choose 6, enter 9.
- **Expected output:** Error: Invalid sample number.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-32: Failed load clears old state

- **Preconditions:** Load and mask valid text
- **Input:** demo@example.com, then missing .txt path
- **Execution steps:** Choose 1, enter first text and mask; choose 2, enter missing file; choose 5 and 4.
- **Expected output:** Save and summary both rejected.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-33: Numeric email local part

- **Preconditions:** App running
- **Input:** 0000000001@example.com
- **Execution steps:** Choose 1, enter text, finish, mask and summarize.
- **Expected output:** One email, zero phones and one email placeholder.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-34: Recreate missing output directory

- **Preconditions:** Remove empty output directory in an isolated project copy.
- **Input:** [PHONE_MASKED]
- **Execution steps:** Load a synthetic phone, mask, then save.
- **Expected output:** Output directory recreated and file written.
- **Actual verification status:** PASS — scripted execution/assertion verified.

## TC-35: Read permission denied

- **Preconditions:** On Linux, create a fictional TXT file, remove its read permissions with chmod 000 and use a non-root account.
- **Input:** Unreadable TXT file containing synthetic text.
- **Execution steps:** Choose 2 and enter its path. Restore permissions afterward.
- **Expected output:** Permission denied while reading; no content or path is echoed.
- **Actual verification status:** PASS — directly exercised load_text against an unreadable file under an unprivileged Linux user.

## TC-36: Write permission denied

- **Preconditions:** On Linux, load and mask fictional text; remove write permissions from output/ (chmod 500).
- **Input:** Current masked text.
- **Execution steps:** Choose 5; restore the directory permissions afterward.
- **Expected output:** Permission denied while saving; no original or masked document is overwritten.
- **Actual verification status:** PASS — directly exercised save_masked with the output directory set to read/execute only under an unprivileged Linux user.

## Additional verification limits

Windows/macOS terminal behavior was not tested on those platforms. Cross-platform instructions are provided; check them on the target system.
