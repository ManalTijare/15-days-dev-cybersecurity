"""Protect or restore one explicitly selected file."""

import base64

from cryptography.fernet import InvalidToken

from file_handler import (MAX_BYTES, generate_output_path, read_file,
                          validate_file_path, write_new)
from key_manager import load_key

# Allow for Fernet metadata, padding and Base64 expansion.
TOKEN_LIMIT = 4 * ((MAX_BYTES + 73 + 2) // 3)


def encrypt_file(filename, key_name):
    """Encrypt the selected bytes and retain the original."""
    source = validate_file_path(filename)
    key_path = validate_file_path(key_name)
    if source.samefile(key_path):
        raise ValueError("Cannot encrypt the selected key file.")
    cipher = load_key(key_path)
    data = read_file(source, MAX_BYTES)
    return write_new(generate_output_path(source), cipher.encrypt(data))


def decrypt_file(filename, key_name):
    """Authenticate the entire token before creating any restored file."""
    source = validate_file_path(filename)
    output = generate_output_path(source, restoring=True)
    cipher = load_key(key_name)
    token = read_file(source, TOKEN_LIMIT)
    try:
        # Reject extra bytes that a permissive Base64 reader could ignore.
        if base64.urlsafe_b64encode(base64.urlsafe_b64decode(token)) != token:
            raise InvalidToken
        data = cipher.decrypt(token)
    except (InvalidToken, ValueError):
        raise ValueError(
            "Decryption failed. Incorrect key or damaged encrypted file."
        ) from None
    if len(data) > MAX_BYTES:
        raise ValueError("Restored content exceeds 10 MB.")
    return write_new(output, data)
