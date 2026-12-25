"""Read local security logs without changing the source file."""

from pathlib import Path

import pandas as pd

SAMPLE = Path(__file__).parent / "data" / "sample_logs.csv"
COLUMNS = [
    "log_id", "timestamp", "username", "ip_address", "event_type",
    "status", "device", "operating_system", "location", "description",
]


def validate_columns(logs):
    """Report all missing headers together."""
    missing = [name for name in COLUMNS if name not in logs.columns]
    if missing:
        raise ValueError("Missing columns: " + ", ".join(missing))


def load_logs(filename=""):
    """Read the sample or a user-selected local CSV as text."""
    if filename.startswith(("//", "\\\\")) or "://" in filename:
        raise ValueError("Choose a local file.")
    path = Path(filename) if filename else SAMPLE
    if path.suffix.lower() != ".csv":
        raise ValueError("Choose a .csv file.")
    if not path.is_file():
        raise ValueError("File not found. Check the local path.")

    try:
        with path.open(encoding="utf-8-sig", newline="") as source:
            logs = pd.read_csv(source, dtype=str, keep_default_na=False,
                               engine="python")
    except pd.errors.EmptyDataError:
        raise ValueError("Empty file. Include the CSV header.") from None
    except (UnicodeError, pd.errors.ParserError):
        raise ValueError("Invalid CSV. Check UTF-8 and row format.") from None

    validate_columns(logs)
    if not isinstance(logs.index, pd.RangeIndex):
        raise ValueError("Extra fields found. Check the CSV header.")
    return logs[COLUMNS]
