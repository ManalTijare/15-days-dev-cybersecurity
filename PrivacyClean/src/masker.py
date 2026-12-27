"""Replace supported spans without changing unrelated text."""

from src.detector import detect_matches

PLACEHOLDERS = {"email": "[EMAIL_MASKED]", "phone": "[PHONE_MASKED]"}


def mask_text(text: str) -> str:
    """Return a new string with supported matches replaced completely."""
    parts = []
    position = 0
    for start, end, category in detect_matches(text):
        parts.extend((text[position:start], PLACEHOLDERS[category]))
        position = end
    parts.append(text[position:])
    return "".join(parts)
