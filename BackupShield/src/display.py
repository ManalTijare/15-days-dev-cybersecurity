"""Simple presentation helpers."""

from pathlib import Path


def show_backups(backups: list[Path]) -> None:
    if not backups:
        print("No completed backups.")
    for number, backup in enumerate(backups, 1):
        # IDs are produced by the application; escape unexpected control text.
        name = "".join(char if char.isprintable() else repr(char)[1:-1]
                       for char in backup.name)
        print(f"{number}. {name}")
