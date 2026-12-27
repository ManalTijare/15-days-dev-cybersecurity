"""Detect common email and phone patterns without logging their values."""

import re

# These are deliberately small, educational patterns, not exhaustive validators.
EMAIL_PATTERN = re.compile(
    r"(?<![\w.+-])[A-Za-z0-9]+(?:[._%+-][A-Za-z0-9]+)*"
    r"@(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+"
    r"[A-Za-z]{2,}(?![\w@-]|\.[\w.-])"
)
PHONE_PATTERN = re.compile(
    r"(?<![\w+])(?:\+91[ -]?|91[ -])?[0-9]{10}(?!\w)"
)


def detect_matches(text: str) -> list[tuple[int, int, str]]:
    """Return sorted (start, end, category) spans, not original values."""
    emails = [(m.start(), m.end(), "email")
              for m in EMAIL_PATTERN.finditer(text)]
    phones = []
    email_index = 0
    for match in PHONE_PATTERN.finditer(text):
        start, end = match.span()
        while email_index < len(emails) and emails[email_index][1] <= start:
            email_index += 1
        # An email address is counted once, even if its local part looks numeric.
        if email_index < len(emails) and emails[email_index][0] < end:
            continue
        phones.append((start, end, "phone"))
    return sorted(emails + phones)


def summarize(text: str) -> dict[str, int]:
    """Count occurrences and input dimensions without exposing matches."""
    result = {"email": 0, "phone": 0, "total": 0,
              "characters": len(text), "lines": len(text.splitlines())}
    for _, _, category in detect_matches(text):
        result[category] += 1
        result["total"] += 1
    return result
