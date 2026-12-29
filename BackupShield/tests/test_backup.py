"""Starter regression tests using isolated storage and synthetic content."""

import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.backup import BackupError, create_backup, list_backups, restore_backup


class BackupTests(unittest.TestCase):
    def setUp(self):
        self.workspace = tempfile.TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        root = Path(self.workspace.name)
        self.source = root / "source"
        self.source.mkdir()
        self.file = self.source / "note.txt"
        self.file.write_bytes(b"fictional training note")
        self.backups = root / "backups"
        self.restored = root / "restored"
        mocks = patch.multiple("src.backup", BACKUPS=self.backups,
                               RESTORED=self.restored)
        mocks.start()
        self.addCleanup(mocks.stop)

    def test_single_file_backup_and_restore(self):
        backup = create_backup(self.file)
        self.assertEqual((backup / self.file.name).read_bytes(), self.file.read_bytes())
        restored = restore_backup(backup.name)
        self.assertEqual((restored / self.file.name).read_bytes(), self.file.read_bytes())

    def test_nested_folder_and_unique_copies(self):
        nested = self.source / "nested"
        nested.mkdir()
        (nested / "data.txt").write_text("sample")
        first = create_backup(self.source)
        second = create_backup(self.source)
        self.assertNotEqual(first, second)
        self.assertEqual(len(list_backups()), 2)
        self.assertEqual((first / self.source.name / "nested/data.txt").read_text(), "sample")
        a = restore_backup(first.name)
        b = restore_backup(first.name)
        self.assertNotEqual(a, b)
        self.assertEqual((a / self.source.name / "nested/data.txt").read_text(), "sample")

    def test_missing_path(self):
        with self.assertRaises(BackupError):
            create_backup(self.source / "missing")

    def test_storage_overlap(self):
        create_backup(self.file)
        with self.assertRaises(BackupError):
            create_backup(self.backups)
        with self.assertRaises(BackupError):
            create_backup(self.source.parent)

    def test_invalid_restore_selection(self):
        with self.assertRaises(BackupError):
            restore_backup("../source")

    @unittest.skipUnless(os.name == "posix", "Needs local symlink support")
    def test_refuse_link_in_source(self):
        (self.source / "link.txt").symlink_to(self.file)
        with self.assertRaises(BackupError):
            create_backup(self.source)
        self.assertEqual(list_backups(), [])


if __name__ == "__main__":
    unittest.main()
