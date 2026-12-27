"""Read local text safely and write new sanitized files."""

from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"
OUTPUT = ROOT / "output"
MAX_BYTES = 1024 * 1024
SAMPLE_NAMES = ("sample_text.txt", "customer_records.txt",
                "employee_records.txt", "support_tickets.txt")


class DocumentError(Exception):
    """A safe, user-facing document handling error."""


def load_text(path: Path) -> str:
    """Read up to 1 MiB of UTF-8 text; never modify the source."""
    if path.suffix.lower() != ".txt":
        raise DocumentError("Only .txt files are supported.")
    try:
        if not path.is_file():
            raise DocumentError("File not found or not a regular file.")
        with path.open("rb") as source:
            data = source.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise DocumentError("File exceeds the 1 MiB limit.")
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise DocumentError("File is not valid UTF-8.") from None
    except PermissionError:
        raise DocumentError("Permission denied while reading.") from None
    except (OSError, ValueError):
        raise DocumentError("Unable to read the selected file.") from None
    if not text.strip():
        raise DocumentError("Document is empty.")
    return text


def load_sample(selection: int) -> str:
    """Load one of the four provided fictional sample documents."""
    if not 1 <= selection <= len(SAMPLE_NAMES):
        raise DocumentError("Invalid sample number.")
    return load_text(SAMPLES / SAMPLE_NAMES[selection - 1])


def save_masked(text: str) -> Path:
    """Save a new UTF-8 file in output/ with exclusive creation."""
    try:
        OUTPUT.mkdir(exist_ok=True)
        if OUTPUT.is_symlink() or OUTPUT.resolve() != ROOT / "output":
            raise DocumentError("Output directory is not a safe project directory.")
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        suffix = 0
        while True:
            extra = f"_{suffix}" if suffix else ""
            target = OUTPUT / f"masked_{stamp}{extra}.txt"
            try:
                with target.open("x", encoding="utf-8", newline="") as output:
                    output.write(text)
                return target
            except FileExistsError:
                suffix += 1
    except PermissionError:
        raise DocumentError("Permission denied while saving.") from None
    except (OSError, ValueError):
        raise DocumentError("Unable to save masked text.") from None
