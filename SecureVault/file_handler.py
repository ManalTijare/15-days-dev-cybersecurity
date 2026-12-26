"""Local paths, bounded reads and exclusive output creation."""

import os
from datetime import datetime
from pathlib import Path
from tempfile import NamedTemporaryFile

MAX_BYTES = 10 * 1024 * 1024


def local_path(value):
    """Accept a local filename, including spaces."""
    name = str(value).strip()
    if not name or "\0" in name or name.endswith(("/", "\\")):
        raise ValueError("Enter a file path including the file name.")
    if name.startswith(("//", "\\\\")) or "://" in name:
        raise ValueError("Use a local file path.")
    path = Path(name)
    if path.is_dir():
        raise ValueError("Select a file instead of a directory.")
    return path


def validate_file_path(value):
    """Require an existing regular file."""
    path = local_path(value)
    if not path.is_file():
        raise ValueError("File not found or inaccessible.")
    return path


def read_file(path, limit):
    """Bound the read even if the file grows during the operation."""
    with path.open("rb") as source:
        data = source.read(limit + 1)
    if len(data) > limit:
        raise ValueError("File too large. The content limit is 10 MB.")
    return data


def write_new(path, data):
    """Publish a complete file without replacing any existing name."""
    if os.path.lexists(path):
        raise FileExistsError
    # Temporary files start private (0600 on POSIX). A hard link makes
    # the complete output visible only if its name is still unused.
    temp = NamedTemporaryFile(dir=path.parent, delete=False)
    try:
        with temp:
            temp.write(data)
            temp.flush()
            os.fsync(temp.fileno())
        os.link(temp.name, path)
    finally:
        Path(temp.name).unlink(missing_ok=True)
    return path.absolute()


def generate_output_path(path, restoring=False):
    """Keep both the source and the result in the same directory."""
    if not restoring:
        return path.with_name(path.name + ".encrypted")
    if path.suffix.lower() != ".encrypted":
        raise ValueError("Choose a file ending in .encrypted.")
    if path.stem in (".", ".."):
        raise ValueError("Invalid encrypted filename.")
    original = path.with_name(path.stem)
    return original.with_name(original.stem + "_restored" + original.suffix)


def get_file_information(value):
    """Inspect metadata without opening the contents."""
    path = validate_file_path(value)
    info = path.stat()
    size = info.st_size
    readable = f"{size / 1024:.2f} KB"
    if size >= 1024 * 1024:
        readable = f"{size / (1024 * 1024):.2f} MB"
    return {
        "File name": path.name,
        "Extension": path.suffix or "(none)",
        "Size": f"{size:,} bytes ({readable})",
        "Last modified": datetime.fromtimestamp(info.st_mtime),
        "Location": path.absolute(),
        "Ends in .encrypted": "Yes" if path.suffix.lower() == ".encrypted"
        else "No",
    }
