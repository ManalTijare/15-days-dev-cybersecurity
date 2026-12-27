"""Small terminal helpers used by the application."""

from src.file_handler import MAX_BYTES, DocumentError


def read_multiline() -> str:
    """Read lines until a standalone :done, with a bounded input size."""
    print("Enter text below. Type :done on its own line to finish.")
    lines = []
    size = 0
    while True:
        line = input()
        if line == ":done":
            break
        size += len(line.encode("utf-8")) + 1
        if size > MAX_BYTES:
            # Drain the remaining input to avoid interpreting it as menu choices.
            while input() != ":done":
                pass
            raise DocumentError("Input exceeds the 1 MiB limit.")
        lines.append(line)
    text = "\n".join(lines)
    if not text.strip():
        raise DocumentError("Document is empty.")
    return text


def print_summary(summary: dict[str, int]) -> None:
    """Display counts only."""
    print("\nDetection Summary")
    print("-" * 35)
    for label, key in (
        ("Email Addresses Detected", "email"),
        ("Phone Numbers Detected", "phone"),
        ("Total Sensitive Matches", "total"),
        ("Characters Processed", "characters"),
        ("Lines Processed", "lines"),
    ):
        print(f"{label:<26}: {summary[key]}")


def safe_preview(text: str) -> str:
    """Keep readable newlines/tabs, escape other terminal control characters."""
    return "".join(char if char in "\n\t" or char.isprintable()
                   else f"\\u{ord(char):04x}" for char in text)
