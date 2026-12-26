"""Generate and load local Fernet keys without printing their contents."""

import base64

from cryptography.fernet import Fernet

from file_handler import local_path, validate_file_path, write_new

WARNING = (
    "Keep the key private. Anyone with it can decrypt your files.\n"
    "Keep a protected backup separately. Losing all copies may make\n"
    "your encrypted files unrecoverable."
)


def generate_key():
    """Create a fresh secret with the library's random key generator."""
    return Fernet.generate_key()


def save_key(destination):
    """Generate a key only when explicitly requested."""
    path = local_path(destination)
    if not path.suffix:
        path = path.with_name(path.name + ".key")
    if path.suffix.lower() != ".key":
        raise ValueError("Use a .key filename.")
    return write_new(path, generate_key())


def validate_key(data):
    """Check the exact encoded form and let Fernet validate the key."""
    try:
        if len(data) != 44:
            raise ValueError
        raw = base64.urlsafe_b64decode(data)
        if base64.urlsafe_b64encode(raw) != data:
            raise ValueError
        return Fernet(data)
    except ValueError:
        raise ValueError("Invalid Fernet key format.") from None


def load_key(value):
    """Load an existing key. Never replace a missing key."""
    path = validate_file_path(value)
    with path.open("rb") as source:
        return validate_key(source.read(45))
