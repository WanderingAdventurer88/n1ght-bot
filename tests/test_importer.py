"""Testy importu nastavení zo starého priečinka."""
import tempfile
import unittest
from pathlib import Path

from n1ght_stream_bot import importer


class ImporterTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.src = Path(self.tmp.name) / "stary"
        self.dest = Path(self.tmp.name) / "novy"
        self.src.mkdir()
        self.dest.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_copies_known_files_only(self):
        (self.src / ".env").write_text("KICK_CLIENT_ID=x\n")
        (self.src / "config.json").write_text("{}")
        (self.src / "points.json").write_text("{}")
        (self.src / "tajne.txt").write_text("nie")
        ok, message, copied = importer.import_from(
            str(self.src), dest=self.dest)
        self.assertTrue(ok)
        self.assertEqual(sorted(copied),
                         [".env", "config.json", "points.json"])
        self.assertTrue((self.dest / ".env").exists())
        self.assertFalse((self.dest / "tajne.txt").exists())

    def test_backs_up_existing(self):
        (self.src / ".env").write_text("nove")
        (self.dest / ".env").write_text("stare")
        ok, _, _ = importer.import_from(str(self.src), dest=self.dest)
        self.assertTrue(ok)
        backups = list(self.dest.glob("zaloha-pred-importom-*/.env"))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_text(), "stare")

    def test_rejects_empty_and_same_folder(self):
        ok, _, copied = importer.import_from(str(self.src),
                                             dest=self.dest)
        self.assertFalse(ok)
        self.assertEqual(copied, [])
        ok, _, _ = importer.import_from(str(self.dest), dest=self.dest)
        self.assertFalse(ok)
        ok, _, _ = importer.import_from("", dest=self.dest)
        self.assertFalse(ok)
        ok, _, _ = importer.import_from("/neexistuje/xyz",
                                        dest=self.dest)
        self.assertFalse(ok)


if __name__ == "__main__":
    unittest.main()
