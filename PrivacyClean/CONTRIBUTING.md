# Contributing to PrivacyClean

Welcome! PrivacyClean is a defensive cybersecurity learning project. Help improve
its detection, masking, file handling, privacy, experience, reliability, tests
and documentation. Multiple meaningful contributions across different features
are welcome. Original proposals and improvements beyond the opportunities below
are encouraged.

## Development environment setup and GitHub workflow

1. Fork [the domain repository](https://github.com/jitacm/15-days-dev-cybersecurity)
   using GitHub's Fork button.
2. Clone your fork (replace YOUR-USERNAME with your GitHub username):

   ```bash
   git clone https://github.com/YOUR-USERNAME/15-days-dev-cybersecurity.git
   cd 15-days-dev-cybersecurity/PrivacyClean
   git remote add upstream https://github.com/jitacm/15-days-dev-cybersecurity.git
   python --version
   python main.py
   ```

   The `cd` command enters PrivacyClean inside the cloned repository. If you
   already cloned the repository, start at its root and use `cd PrivacyClean`.
   Python 3.10+ is required; no dependency installation is necessary.
3. Synchronize and create a descriptive branch from the repository's default
   branch (shown here as main; substitute the repository default if different):

   ```bash
   git switch main
   git pull upstream main
   git switch -c feature/privacyclean-csv-support
   ```

   Branch examples: `feature/privacyclean-partial-masking`,
   `feature/privacyclean-custom-rules`, `fix/privacyclean-email-validation`,
   `docs/privacyclean-usage-guide`, `test/privacyclean-masking-tests`.

## Understanding the codebase

- `main.py`: input workflow and current-document state.
- `src/detector.py`: compiled patterns and span/count calculations.
- `src/masker.py`: full placeholder replacement.
- `src/file_handler.py`: bounded file reads and output safety.
- `src/utils.py`: CLI input and formatting.
- `samples/` and `tests/TEST_CASES.md`: fictional fixtures and test scenarios.

Review the [README](README.md) before changing functionality. The opportunities
below are proposals and do not imply that a feature already exists.

## Contribution opportunities

### Beginner contributions

#### 1. Custom masking characters

- **Difficulty:** Beginner
- **Category:** Data masking / User experience
- **Description:** Allow users to choose a visible character used to obscure supported matches.
- **Expected functionality:** An explicit selection changes the mask while the default placeholder mode still works.
- **Suggested approach:** Introduce a constrained configuration and pass it into the masking function.
- **Suggested files:** src/masker.py, src/utils.py, main.py
- **Relevant Python concepts:** Strings; validation; default arguments
- **Acceptance criteria:** Valid choices mask all matches; invalid choices are rejected; default behavior is unchanged.
- **Edge cases:** Empty, multi-character, whitespace and control-character choices.
- **Privacy considerations:** Do not use characters that expose original data or terminal controls.

#### 2. Partial email masking

- **Difficulty:** Beginner
- **Category:** Data masking
- **Description:** Add an optional email mode that reveals a limited prefix and replaces the rest.
- **Expected functionality:** learner@example.com could become l******@example.com when explicitly selected.
- **Suggested approach:** Design a local-part policy and keep full masking as the default.
- **Suggested files:** src/masker.py, main.py
- **Relevant Python concepts:** String splitting; slicing; conditionals
- **Acceptance criteria:** Preserves non-email text; handles repeated emails; full masking still works.
- **Edge cases:** One-character local parts, plus tags, multiple dots.
- **Privacy considerations:** Partial masks reveal domain and character clues; explain that risk.

#### 3. Partial phone masking

- **Difficulty:** Beginner
- **Category:** Data masking
- **Description:** Offer an optional mode retaining a small suffix of a phone fixture.
- **Expected functionality:** A fictional number can show only its final two digits while all other digits are hidden.
- **Suggested approach:** Use a deliberate suffix policy over recognized phone spans.
- **Suggested files:** src/masker.py, main.py
- **Relevant Python concepts:** Slicing; iteration; input validation
- **Acceptance criteria:** Default stays full; prefix is handled consistently; selected suffix length is validated.
- **Edge cases:** Indian prefixes, repeated values and short configured suffixes.
- **Privacy considerations:** Even a suffix can identify people when combined with context.

#### 4. International phone number support

- **Difficulty:** Beginner
- **Category:** Data detection
- **Description:** Explore a documented additional international format with synthetic fixtures.
- **Expected functionality:** The selected new format is detected and fully masked without breaking existing formats.
- **Suggested approach:** Compare pattern alternatives and boundaries; add examples before changing code.
- **Suggested files:** src/detector.py, samples/SAMPLE_DATA.md, tests/TEST_CASES.md
- **Relevant Python concepts:** Regex alternatives; quantifiers; strings
- **Acceptance criteria:** New supported format is documented and tested; long IDs still do not match.
- **Edge cases:** Country prefix variants, spaces, punctuation.
- **Privacy considerations:** Do not claim universal support or dial sample numbers.

#### 5. Improved email pattern detection

- **Difficulty:** Beginner
- **Category:** Data detection
- **Description:** Expand recognition of common valid local-part syntax while rejecting obvious malformed addresses.
- **Expected functionality:** Supported unusual but common fixtures are masked once.
- **Suggested approach:** Review character classes and boundary expressions using positive and negative examples.
- **Suggested files:** src/detector.py, tests/TEST_CASES.md
- **Relevant Python concepts:** Regex groups; character classes; lookarounds
- **Acceptance criteria:** Existing examples and new documented formats pass; malformed examples have explicit outcomes.
- **Edge cases:** Leading dots, repeated dots, plus tags, domain hyphens.
- **Privacy considerations:** No mailbox probing or external validation.

#### 6. Additional sample documents

- **Difficulty:** Beginner
- **Category:** Testing / Documentation
- **Description:** Provide a new synthetic document for a useful privacy scenario.
- **Expected functionality:** The new document has varied text and documented expected matches.
- **Suggested approach:** Design a fictional format and calculate counts using current detector.
- **Suggested files:** samples/, samples/SAMPLE_DATA.md
- **Relevant Python concepts:** Text formatting; fixtures; counting
- **Acceptance criteria:** All examples are synthetic; actual and expected counts agree; format described.
- **Edge cases:** Repeated values, non-sensitive numbers, Unicode text.
- **Privacy considerations:** Reserved domains and artificial test values only.

#### 7. Improved terminal interface

- **Difficulty:** Beginner
- **Category:** User experience
- **Description:** Make navigation and result display clearer without adding unsupported menu options.
- **Expected functionality:** A user can identify active actions and recover from mistakes.
- **Suggested approach:** Reorganize prompts and headings; preserve the existing workflow.
- **Suggested files:** main.py, src/utils.py
- **Relevant Python concepts:** Functions; formatting; control flow
- **Acceptance criteria:** Each implemented menu function still works; prompt wording is clear.
- **Edge cases:** Narrow terminals, long input, invalid selection.
- **Privacy considerations:** Never print raw detected values in menus or summaries.

#### 8. Colored terminal output

- **Difficulty:** Beginner
- **Category:** User experience
- **Description:** Add optional color with a readable plain-text fallback.
- **Expected functionality:** Status and errors are distinguishable without relying on color alone.
- **Suggested approach:** Separate optional terminal styling from message content.
- **Suggested files:** src/utils.py, main.py
- **Relevant Python concepts:** Strings; terminal escape sequences; conditionals
- **Acceptance criteria:** Works with color disabled; no broken output when redirected; no unsafe escape injection.
- **Edge cases:** Unsupported terminals, redirected output, accessibility.
- **Privacy considerations:** Escape untrusted control content; do not colorize raw matches.

#### 9. Word count functionality

- **Difficulty:** Beginner
- **Category:** User experience
- **Description:** Include a meaningful word-count statistic for the active document.
- **Expected functionality:** Summary provides a documented whitespace-based or defined token count.
- **Suggested approach:** Choose a consistent word definition and test it separately.
- **Suggested files:** src/detector.py, src/utils.py
- **Relevant Python concepts:** split; aggregation; dictionaries
- **Acceptance criteria:** Count is correct for the documented definition; existing counts remain unchanged.
- **Edge cases:** Blank lines, tabs, punctuation and multilingual text.
- **Privacy considerations:** Report aggregates only, not individual words.

#### 10. Character count comparison

- **Difficulty:** Beginner
- **Category:** User experience
- **Description:** Compare original and masked character totals.
- **Expected functionality:** After masking, show both lengths and the difference.
- **Suggested approach:** Capture derived lengths without retaining an additional original copy.
- **Suggested files:** src/utils.py, main.py
- **Relevant Python concepts:** len; arithmetic; state management
- **Acceptance criteria:** Comparison reflects current document; resets on new input; zero-match behavior correct.
- **Edge cases:** Long replacements, empty input, Unicode code points.
- **Privacy considerations:** Do not expose raw strings; counts themselves may reveal information.

#### 11. Clear current document

- **Difficulty:** Beginner
- **Category:** Privacy improvements
- **Description:** Add an explicit command that discards current document state.
- **Expected functionality:** After confirmation, mask, summary and save actions require fresh input.
- **Suggested approach:** Centralize state clearing and call it from the new menu path.
- **Suggested files:** main.py
- **Relevant Python concepts:** None; state; conditionals
- **Acceptance criteria:** All derived results disappear; no previous output can be saved accidentally.
- **Edge cases:** Clearing when empty, repeated clear, cancelled confirmation.
- **Privacy considerations:** Reference clearing is not secure memory erasure.

#### 12. Additional input validation

- **Difficulty:** Beginner
- **Category:** Code quality
- **Description:** Identify ways to reject ambiguous input more predictably.
- **Expected functionality:** Invalid path or option feedback is specific but safe.
- **Suggested approach:** Define validation rules and test before extending helpers.
- **Suggested files:** src/utils.py, src/file_handler.py, main.py
- **Relevant Python concepts:** Exceptions; strings; conditionals
- **Acceptance criteria:** Valid existing workflows still work; each new rejected input has a clear reason.
- **Edge cases:** Whitespace, quoted paths, control characters, missing values.
- **Privacy considerations:** Never echo sensitive content or arbitrary input in error messages.

#### 13. Improved error messages

- **Difficulty:** Beginner
- **Category:** User experience
- **Description:** Make recovery instructions clearer for likely failures.
- **Expected functionality:** A failed read or write explains an appropriate next action.
- **Suggested approach:** Map expected exceptions to static, actionable messages.
- **Suggested files:** src/file_handler.py, main.py
- **Relevant Python concepts:** Exception handling; user-facing strings
- **Acceptance criteria:** Messages do not expose paths; workflow remains usable after errors.
- **Edge cases:** Permission errors, encoding failures, invalid samples.
- **Privacy considerations:** Avoid exception traces that reveal personal file paths.

#### 14. Custom output filenames

- **Difficulty:** Beginner
- **Category:** File handling
- **Description:** Allow an optional filename within the output directory.
- **Expected functionality:** User can save a masked copy with a safe .txt basename.
- **Suggested approach:** Validate basename, reject path traversal and preserve exclusive creation.
- **Suggested files:** src/file_handler.py, main.py
- **Relevant Python concepts:** Pathlib; validation; exceptions
- **Acceptance criteria:** Blocks absolute paths, separators and existing names; default still works.
- **Edge cases:** Reserved Windows names, dot names, unicode, collisions.
- **Privacy considerations:** Keep output confined and do not use personal data in filenames.

#### 15. Duplicate sensitive value counting

- **Difficulty:** Beginner
- **Category:** Data detection / Privacy improvements
- **Description:** Distinguish unique matched values from occurrences.
- **Expected functionality:** Summary can report unique counts without displaying values.
- **Suggested approach:** Define normalization carefully and keep temporary unique tracking local.
- **Suggested files:** src/detector.py, src/utils.py
- **Relevant Python concepts:** Sets; normalization; dictionaries
- **Acceptance criteria:** Repeated values are counted once in unique count; occurrence total unchanged.
- **Edge cases:** Case differences, phone prefix variants, mixed types.
- **Privacy considerations:** Do not serialize raw values or stable identifiers.

### Intermediate contributions

#### 16. CSV file support

- **Difficulty:** Intermediate
- **Category:** File handling
- **Description:** Support reading and writing delimited records while preserving columns.
- **Expected functionality:** A synthetic CSV is sanitized and exported separately with valid structure.
- **Suggested approach:** Study standard-library CSV parsing and define handling for headers and cells.
- **Suggested files:** src/file_handler.py, src/masker.py, main.py
- **Relevant Python concepts:** csv; iterators; encoding
- **Acceptance criteria:** Quoting survives; row and column counts remain consistent; TXT unaffected.
- **Edge cases:** Quoted commas, multiline cells, missing columns.
- **Privacy considerations:** Never commit real CSV customer exports; avoid spreadsheet formula risks.

#### 17. JSON file support

- **Difficulty:** Intermediate
- **Category:** File handling
- **Description:** Process string values in structured JSON while preserving nesting.
- **Expected functionality:** A valid synthetic JSON document produces valid masked JSON.
- **Suggested approach:** Explore standard-library JSON parsing and traversal by type.
- **Suggested files:** src/file_handler.py, src/masker.py, main.py
- **Relevant Python concepts:** json; recursion; types
- **Acceptance criteria:** Nested arrays and objects preserve structure; invalid JSON handled; non-string values unchanged under chosen policy.
- **Edge cases:** Null, key names, malformed JSON and depth.
- **Privacy considerations:** Document whether keys are masked; avoid raw data errors.

#### 18. Batch document processing

- **Difficulty:** Intermediate
- **Category:** File handling
- **Description:** Process several explicitly selected local documents safely.
- **Expected functionality:** Each input gets its own masked output and status.
- **Suggested approach:** Add validated traversal over user-selected inputs and isolate errors.
- **Suggested files:** src/file_handler.py, main.py
- **Relevant Python concepts:** Loops; pathlib; error handling
- **Acceptance criteria:** No input overwrite; one failure does not corrupt other outputs; counts are per file.
- **Edge cases:** Duplicates, missing files, mixed extensions.
- **Privacy considerations:** Avoid automatically sweeping unrelated directories.

#### 19. Custom regular expression rules

- **Difficulty:** Intermediate
- **Category:** Data detection
- **Description:** Support locally configured, named patterns with validation.
- **Expected functionality:** A valid rule can detect new synthetic identifiers; invalid rules are rejected.
- **Suggested approach:** Define a constrained configuration format and validate/compile expressions.
- **Suggested files:** src/detector.py, main.py
- **Relevant Python concepts:** Regex compilation; exceptions; configuration
- **Acceptance criteria:** Built-in patterns remain stable; invalid rules fail safely; collisions documented.
- **Edge cases:** Empty regex, overlapping spans, slow patterns.
- **Privacy considerations:** Warn about expensive patterns, avoid arbitrary code execution and raw-value logs.

#### 20. Configurable masking policies

- **Difficulty:** Intermediate
- **Category:** Data masking
- **Description:** Enable explicit per-category replacement rules.
- **Expected functionality:** User-selected rules govern each supported category, with safe defaults.
- **Suggested approach:** Separate policy representation from matching and replacement.
- **Suggested files:** src/masker.py, main.py
- **Relevant Python concepts:** Dictionaries; default values; validation
- **Acceptance criteria:** Full masking default; invalid policy rejected; deterministic outputs.
- **Edge cases:** Unknown category, missing value, unsafe placeholder.
- **Privacy considerations:** Partial policies must clearly warn about residual information.

#### 21. Synthetic identification number masking

- **Difficulty:** Intermediate
- **Category:** Data detection
- **Description:** Recognize a documented fictional ID pattern.
- **Expected functionality:** A synthetic labeled identifier is masked separately from phones.
- **Suggested approach:** Use context and boundaries with positive/negative examples.
- **Suggested files:** src/detector.py, src/masker.py, tests/TEST_CASES.md
- **Relevant Python concepts:** Regex groups; spans; categories
- **Acceptance criteria:** Fictional supported pattern works; ordinary IDs outside scope stay as specified.
- **Edge cases:** Long sequences, embedded digits, overlap.
- **Privacy considerations:** Do not use actual government identifiers or imply verification.

#### 22. Payment card pattern masking using test data

- **Difficulty:** Intermediate
- **Category:** Data detection
- **Description:** Recognize documented test-only card-shaped fixtures.
- **Expected functionality:** Supported synthetic patterns receive a full placeholder.
- **Suggested approach:** Define narrow patterns with documented test data and overlap rules.
- **Suggested files:** src/detector.py, src/masker.py, tests/TEST_CASES.md
- **Relevant Python concepts:** Regex; validation; classification
- **Acceptance criteria:** Synthetic card-shaped matches are masked once; phone results remain correct.
- **Edge cases:** Spaces, hyphens, long numbers, false positives.
- **Privacy considerations:** Never use real payment data; no validity or compliance claims.

#### 23. IP address masking

- **Difficulty:** Intermediate
- **Category:** Data detection
- **Description:** Mask selected IP address formats using documentation-range examples.
- **Expected functionality:** Supported IPv4 fixtures receive a category-specific placeholder.
- **Suggested approach:** Explore pattern boundaries and standard-library address parsing.
- **Suggested files:** src/detector.py, src/masker.py
- **Relevant Python concepts:** Regex; split; ipaddress
- **Acceptance criteria:** Valid selected formats mask; invalid ranges and version numbers have defined behavior.
- **Edge cases:** Leading zeros, ports, IPv6, punctuation.
- **Privacy considerations:** Use reserved documentation networks, not real infrastructure.

#### 24. Date of birth pattern masking

- **Difficulty:** Intermediate
- **Category:** Data detection
- **Description:** Recognize selected date patterns when explicitly labeled as birth dates.
- **Expected functionality:** A synthetic DOB label triggers masking of the associated date.
- **Suggested approach:** Use context labels and validate supported calendar formats.
- **Suggested files:** src/detector.py, src/masker.py
- **Relevant Python concepts:** Regex; datetime; parsing
- **Acceptance criteria:** Labeled valid dates recognized; unrelated dates not automatically masked.
- **Edge cases:** Leap dates, ambiguous day/month, missing label.
- **Privacy considerations:** Dates can be identifying; use fictional values and minimize output clues.

#### 25. URL masking

- **Difficulty:** Intermediate
- **Category:** Data detection
- **Description:** Recognize selected web URL patterns as a new category.
- **Expected functionality:** Supported example URLs become a URL placeholder.
- **Suggested approach:** Define allowed scheme and boundaries around trailing punctuation.
- **Suggested files:** src/detector.py, src/masker.py
- **Relevant Python concepts:** Regex; URL parsing; strings
- **Acceptance criteria:** Common example URLs mask; punctuation stays; email behavior unaffected.
- **Edge cases:** Query strings, parentheses, Unicode domains.
- **Privacy considerations:** Do not visit URLs; query strings can contain sensitive tokens.

#### 26. Selective masking categories

- **Difficulty:** Intermediate
- **Category:** Data masking / User experience
- **Description:** Let users explicitly select which supported categories to mask.
- **Expected functionality:** Only selected categories change; full masking remains default.
- **Suggested approach:** Pass a category selection into the replacement workflow and display policy.
- **Suggested files:** src/masker.py, main.py, src/utils.py
- **Relevant Python concepts:** Sets; conditionals; state
- **Acceptance criteria:** Valid selections honored; no stale result after selection changes.
- **Edge cases:** No selection, all categories, unknown category.
- **Privacy considerations:** Warn unselected categories remain visible.

#### 27. Masking configuration using JSON

- **Difficulty:** Intermediate
- **Category:** Data masking
- **Description:** Read local JSON settings for allowed masking options.
- **Expected functionality:** Validated settings consistently configure a session.
- **Suggested approach:** Define a schema with permitted keys and safe defaults; reject invalid input.
- **Suggested files:** src/file_handler.py, src/masker.py, main.py
- **Relevant Python concepts:** json; dictionaries; exceptions
- **Acceptance criteria:** Invalid syntax and unknown settings handled; settings reload safely.
- **Edge cases:** Missing file, wrong types, excessive size.
- **Privacy considerations:** Configuration must not contain real matched values or secrets.

#### 28. Detection statistics export

- **Difficulty:** Intermediate
- **Category:** Privacy improvements
- **Description:** Save counts-only statistics in a separate report.
- **Expected functionality:** A report lists categories, totals and documented metadata without input text.
- **Suggested approach:** Design a minimal structured format and use safe output creation.
- **Suggested files:** src/utils.py, src/file_handler.py, main.py
- **Relevant Python concepts:** Serialization; formatting; pathlib
- **Acceptance criteria:** Counts match latest summary; no raw values; no overwrite.
- **Edge cases:** Zero matches, repeated exports, stale state.
- **Privacy considerations:** Counts and filenames can also reveal information; avoid source paths.

#### 29. Privacy summary report generation

- **Difficulty:** Intermediate
- **Category:** Privacy improvements
- **Description:** Provide a human-readable processing summary with limitations.
- **Expected functionality:** Report states what categories were checked and masked, not personal values.
- **Suggested approach:** Generate text from aggregate information and static caveats.
- **Suggested files:** src/utils.py, src/file_handler.py, main.py
- **Relevant Python concepts:** String formatting; dictionaries
- **Acceptance criteria:** Current-session counts correct; report explains limitations; separate file safe.
- **Edge cases:** Unknown category, no masked result, zero matches.
- **Privacy considerations:** No document contents, raw matches or compliance claims.

#### 30. Sensitive information category filtering

- **Difficulty:** Intermediate
- **Category:** User experience / Data detection
- **Description:** Filter displayed detection statistics by category without changing underlying matches.
- **Expected functionality:** Selected categories show consistent counts while full summary remains available.
- **Suggested approach:** Separate display filtering from detector and mask policies.
- **Suggested files:** src/utils.py, main.py
- **Relevant Python concepts:** Dictionaries; sets; control flow
- **Acceptance criteria:** Filters do not alter total data or silently change masking.
- **Edge cases:** All/none, unknown categories, zero count.
- **Privacy considerations:** Never add a filter that reveals actual matched strings.

### Advanced and additional contributions

#### 31. Large file processing

- **Difficulty:** Advanced
- **Category:** Performance optimization
- **Description:** Explore a deliberately bounded approach for files larger than the starter limit.
- **Expected functionality:** An explicitly supported larger file is processed without large memory spikes.
- **Suggested approach:** Design chunking, boundary carryover and safe partial-output cleanup.
- **Suggested files:** src/file_handler.py, src/detector.py, src/masker.py
- **Relevant Python concepts:** Generators; buffering; spans
- **Acceptance criteria:** Results agree with reference for smaller files; cross-chunk matches correct.
- **Edge cases:** Split email, invalid UTF-8 near chunk boundary, interrupted save.
- **Privacy considerations:** Preserve private local processing and remove unsafe partial outputs.

#### 32. Line-by-line document processing

- **Difficulty:** Advanced
- **Category:** Performance optimization
- **Description:** Offer streaming for line-oriented text when matching rules permit.
- **Expected functionality:** Large line-oriented documents can be transformed incrementally.
- **Suggested approach:** Use iterator-based line processing and clearly define cross-line limitations.
- **Suggested files:** src/file_handler.py, src/masker.py
- **Relevant Python concepts:** Iterators; file streams; newline handling
- **Acceptance criteria:** Output and counts match ordinary line-oriented results; errors handled safely.
- **Edge cases:** No final newline, CRLF, blank lines, very long line.
- **Privacy considerations:** Avoid storing original lines in persistent logs.

#### 33. Overlapping pattern management

- **Difficulty:** Advanced
- **Category:** Data detection / Code quality
- **Description:** Define deterministic resolution when expanded rules detect intersecting matches.
- **Expected functionality:** Every covered span is masked safely and counted according to documented precedence.
- **Suggested approach:** Design a stable interval policy and test nested/overlapping cases.
- **Suggested files:** src/detector.py, src/masker.py
- **Relevant Python concepts:** Intervals; sorting; precedence
- **Acceptance criteria:** No sensitive overlap leaks; repeated runs produce identical output.
- **Edge cases:** Nested rules, equal starts, adjacent spans.
- **Privacy considerations:** Prefer protective behavior and do not reveal overlapped values.

#### 34. False positive reduction

- **Difficulty:** Advanced
- **Category:** Data detection
- **Description:** Reduce context-free matches that mistake record IDs for phones.
- **Expected functionality:** Documented synthetic lookalikes stay unchanged when context permits.
- **Suggested approach:** Build a labeled fixture set, compare precision/recall and adjust boundaries.
- **Suggested files:** src/detector.py, tests/TEST_CASES.md
- **Relevant Python concepts:** Regex; test design; evaluation
- **Acceptance criteria:** Improvement measured on synthetic fixtures; known false negatives documented.
- **Edge cases:** IDs exactly ten digits, ambiguous context.
- **Privacy considerations:** Do not tune using actual personal records or sacrifice coverage silently.

#### 35. Multilingual text handling

- **Difficulty:** Advanced
- **Category:** Data detection / User experience
- **Description:** Improve behavior around Unicode scripts and varied punctuation.
- **Expected functionality:** Supported matches embedded in multilingual synthetic prose work without altering other characters.
- **Suggested approach:** Study Unicode boundaries and normalizations; avoid modifying unmatched text.
- **Suggested files:** src/detector.py, src/utils.py, tests/TEST_CASES.md
- **Relevant Python concepts:** Unicode; regex boundaries; encoding
- **Acceptance criteria:** Supported examples mask; text and newline structure preserved.
- **Edge cases:** Combining marks, RTL controls, mixed scripts.
- **Privacy considerations:** Explain any normalization and avoid leaking original text in diagnostics.

#### 36. Before and after document statistics

- **Difficulty:** Advanced
- **Category:** User experience / Privacy improvements
- **Description:** Summarize changes made by masking in aggregate form.
- **Expected functionality:** Display before/after selected counts and size metrics reliably.
- **Suggested approach:** Compute metrics for current original and masked states with clearly defined semantics.
- **Suggested files:** src/detector.py, src/utils.py, main.py
- **Relevant Python concepts:** Aggregation; state; derived values
- **Acceptance criteria:** Stats agree with both versions; reset on document switch.
- **Edge cases:** No matches, zero-length categories, replacement text.
- **Privacy considerations:** Do not show original text as a comparison.

#### 37. Privacy-preserving processing history

- **Difficulty:** Advanced
- **Category:** Privacy improvements
- **Description:** Design optional session history that avoids original and masked documents.
- **Expected functionality:** History contains only explicitly approved aggregate metadata.
- **Suggested approach:** Choose retention controls and minimal schema; consider opt-in and clear function.
- **Suggested files:** main.py, src/utils.py, src/file_handler.py
- **Relevant Python concepts:** Lists; timestamps; lifecycle
- **Acceptance criteria:** No text, matched values or source paths recorded; clearing works.
- **Edge cases:** Disabled history, repeated sessions, errors.
- **Privacy considerations:** Even times and counts can be sensitive; avoid persistent storage by default.

#### 38. Automated unit testing

- **Difficulty:** Advanced
- **Category:** Testing
- **Description:** Create reproducible automated tests for detection, masking and file handling.
- **Expected functionality:** Tests can run using the standard-library unittest module.
- **Suggested approach:** Use temporary fixtures, isolated directories and assertions for success/failure.
- **Suggested files:** tests/, src/detector.py, src/masker.py, src/file_handler.py
- **Relevant Python concepts:** unittest; assertions; fixtures
- **Acceptance criteria:** Tests assert exact masked output, counts and safe errors; no source changes.
- **Edge cases:** Overlap, collisions, invalid encoding, stale state.
- **Privacy considerations:** Fixtures must remain fictional and failures must not expose real values.

#### 39. Performance optimization

- **Difficulty:** Advanced
- **Category:** Performance optimization / Code quality
- **Description:** Measure detection and replacement costs and improve proven bottlenecks.
- **Expected functionality:** Benchmarks show reproducible improvements without changed behavior.
- **Suggested approach:** Use synthetic inputs across sizes; compare algorithms and profile carefully.
- **Suggested files:** src/detector.py, src/masker.py, tests/
- **Relevant Python concepts:** Complexity; timing; sorting
- **Acceptance criteria:** Correctness tests pass; document environment and measured results.
- **Edge cases:** Many matches, long non-matching sequences, adversarial strings.
- **Privacy considerations:** No real datasets or raw content in reports.

#### 40. Documentation improvements

- **Difficulty:** Advanced
- **Category:** Documentation / Code quality
- **Description:** Make setup, workflow, examples and limitations more accurate and accessible.
- **Expected functionality:** Instructions match actual code and new contributors can reproduce them.
- **Suggested approach:** Review relative links, examples and cross-platform commands against behavior.
- **Suggested files:** README.md, CONTRIBUTING.md, samples/SAMPLE_DATA.md, tests/TEST_CASES.md
- **Relevant Python concepts:** Markdown; diagrams; technical writing
- **Acceptance criteria:** Commands work; examples match outputs; links and claims are correct.
- **Edge cases:** Platform differences, old screenshots, confusing terminology.
- **Privacy considerations:** Use fictional data and never overpromise privacy protection.

## Coding standards and secure development

- Follow PEP 8: four-space indentation, readable line lengths, meaningful
  snake_case function/variable names, UPPER_CASE constants and useful docstrings.
- Keep functions focused; preserve module responsibilities. Prefer small,
  reviewable changes and clear type hints. Avoid unnecessary dependencies.
- Explain regex patterns, use explicit boundaries and include positive and
  negative examples. Avoid patterns that can cause excessive backtracking.
- Never send document contents over a network, record unmasked inputs or
  include real PII in commits, logs, issue screenshots or tests.
- Validate file extensions, encoding, paths and sizes. Open source files read-only;
  use exclusive output creation and constrain generated files to output/.
- Catch expected exceptions, return safe messages, and avoid raw path/value
  disclosure. Protect all current-document transitions against stale results.
- Update README, workflow notes and limitations as behavior changes.

## Testing requirements

Run from PrivacyClean:

```bash
python -m compileall src main.py
python main.py
```

Repeat relevant [manual tests](tests/TEST_CASES.md) and record actual outcomes.
Include positive, negative, boundary, duplicate, Unicode and privacy checks when
applicable. Check original-file preservation and output collision handling for
file changes. Where you add automated tests, document how to run them.

## Commit and pull request process

Stage only your project's relevant files. From the repository root:

```bash
git add PrivacyClean/
git status
git commit -m "feat(privacyclean): support sanitized CSV export"
git push -u origin feature/privacyclean-csv-support
```

Other commit examples: `fix(privacyclean): improve email boundaries`,
`docs(privacyclean): explain privacy limitations`,
`test(privacyclean): cover repeated masking`.

Open GitHub, go to your fork, select Compare & pull request, and check that the
base repository is jitacm/15-days-dev-cybersecurity and the base branch is its
default branch. Review your diff and submit the pull request. The pull request
itself serves as the submission.

### Pull request description template

```markdown
## Summary
Describe the improvement and motivation.

## Behavior
Explain previous and new behavior using synthetic examples.

## Testing
List commands, fixtures and actual outcomes.

## Privacy
Explain remaining exposure risks and safeguards.

## Related issues
Link relevant issue numbers, if applicable.
```

### Review checklist

- [ ] Functional behavior matches description.
- [ ] Relevant edge cases and regression scenarios tested.
- [ ] Existing masking and save workflows still work.
- [ ] No actual personal information or secrets in diff or examples.
- [ ] No generated output, environment folders or caches committed.
- [ ] Documentation and limitations updated.
- [ ] No source document is overwritten.

## Issue reporting guidelines

Search existing issues for related work. Report observations using synthetic
fixtures, exact steps and actual output or counts, not real personal details.

### Bug report template

```markdown
## Problem
## Environment (OS and Python version)
## Synthetic input / steps to reproduce
## Expected result
## Actual result
## Privacy implications
```

### Feature request template

```markdown
## Use case
## Proposed functionality
## Expected behavior with synthetic examples
## Acceptance criteria
## Privacy considerations and alternatives
```

## Community guidelines

Be respectful, give constructive feedback and welcome different experience
levels. Discuss privacy risks openly without disclosing sensitive information.
Collaborate, ask questions, suggest original improvements and document your
decisions. Thank you for helping improve PrivacyClean.
