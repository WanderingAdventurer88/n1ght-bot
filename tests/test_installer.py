import tempfile, unittest
from pathlib import Path
from unittest import mock
from n1ght_stream_bot import installer

class InstallerTests(unittest.TestCase):
    def test_fresh_download_detection(self):
        with tempfile.TemporaryDirectory() as d:
            exe = Path(d) / "Downloads" / "N1GHT-Bot.exe"
            exe.parent.mkdir(); exe.touch()
            self.assertTrue(installer.looks_like_fresh_download(exe))
            (exe.parent / "config.json").touch()
            self.assertFalse(installer.looks_like_fresh_download(exe))

    def test_install_to_creates_folder_marker_uninstaller(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "N1GHT-Bot.exe"; src.write_bytes(b"exe")
            with mock.patch.object(installer, "exe_path", return_value=src), \
                 mock.patch.object(installer, "create_shortcuts", return_value=[]), \
                 mock.patch.object(installer, "register_uninstall"):
                target = installer.install_to(Path(d) / "D-disk", "1.5.0")
            self.assertEqual(target, Path(d) / "D-disk" / "N1GHT Bot" / "N1GHT-Bot.exe")
            self.assertTrue(target.exists())
            self.assertTrue((target.parent / installer.MARKER).exists())
            self.assertTrue(any(target.parent.glob("Odinštalovať*.bat")))

    def test_no_install_flags(self):
        self.assertFalse(installer.should_offer_install(["--no-install"]))
        self.assertFalse(installer.should_offer_install(["--server"]))

if __name__ == "__main__":
    unittest.main()
