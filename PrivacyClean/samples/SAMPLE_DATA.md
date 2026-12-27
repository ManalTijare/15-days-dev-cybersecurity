# Synthetic sample documents

All records are invented for learning and contain reserved example domains
(`example.com`, `example.org`, `example.net`) and deliberately artificial,
zero-prefixed digit sequences. Phone strings are pattern fixtures, not verified
telephone numbers: do not dial them. Names, cities, messages and identifiers
are fictional; never replace these with actual personal records in contributions.

| File | Purpose and format | Records | Emails | Phones | Total |
|---|---|---:|---:|---:|---:|
| `sample_text.txt` | Multi-paragraph training message with short and long reference numbers | 1 | 2 | 2 | 4 |
| `customer_records.txt` | Pipe-separated ID, name, email, phone and city | 20 | 20 | 20 | 40 |
| `employee_records.txt` | Pipe-separated ID, name, department, email, phone and designation | 15 | 15 | 15 | 30 |
| `support_tickets.txt` | Labeled, multi-line ticket transcripts with variable indentation | 15 | 15 | 15 | 30 |

Counts were verified against the current detector. The sample loader recognizes
these four files in the shown order. Load one through menu option 6, compare
the counts against the table, then mask through option 3. The IDs, names,
department names, city names, complaint text and other unsupported information
should stay identical. Export with option 5 and compare the original file
against its saved contents to confirm it was not changed.

## Supported patterns and limitations

- Common ASCII-style email addresses with a dotted domain.
- Ten contiguous ASCII digits, optionally prefixed by `+91` with an optional
  space or hyphen, or by `91` followed by a space or hyphen.
- Matches are occurrences: repeated addresses are counted separately.
- Dates, names, IDs, addresses and many other formats are not recognized;
  a ten-digit ID can resemble a phone number. International phone formats,
  unusual email syntax and obfuscated values may be missed.

Try duplicate values, punctuation, a line with no matches, and multiple sample
switches. Test files with a bad encoding and blank content separately.
