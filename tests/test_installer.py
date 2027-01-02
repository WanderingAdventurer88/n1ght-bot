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
                 mock.patch.object(installer, "refresh_shortcuts", return_value=[]), \
                 mock.patch.object(installer, "ensure_versioned_icon", return_value=None), \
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

class ShortcutIconTests(unittest.TestCase):
    def test_versioned_icon_copy_busts_windows_cache(self):
        with tempfile.TemporaryDirectory() as d:
            source = Path(d) / "n1ght-bot.ico"
            source.write_bytes(b"ico-data")
            with mock.patch.object(installer, "bundled_icon_path",
                                   return_value=source):
                icon = installer.ensure_versioned_icon(Path(d), "1.7.4")
            self.assertEqual(icon, Path(d) / "n1ght-bot-1.7.4.ico")
            self.assertEqual(icon.read_bytes(), b"ico-data")

    def test_create_shortcuts_uses_known_folders_and_icon(self):
        target = Path("C:/N1GHT Bot/N1GHT-Bot.exe")
        icon = Path("C:/N1GHT Bot/n1ght-bot-1.7.4.ico")
        with mock.patch.object(installer, "_run_shortcut_ps",
                               return_value=[]) as run, \
                mock.patch.object(installer, "_notify_shell"):
            installer.create_shortcuts(target, icon)
        script = run.call_args.args[0]
        self.assertIn("GetFolderPath('Desktop')", script)
        self.assertIn("GetFolderPath('Programs')", script)
        self.assertIn("N1GHT_SHORTCUT_ICON", script)
        self.assertEqual(run.call_args.args[1:], (target, icon))

    def test_refresh_shortcuts_includes_pinned_taskbar(self):
        target = Path("C:/N1GHT Bot/N1GHT-Bot.exe")
        icon = Path("C:/N1GHT Bot/n1ght-bot-1.7.4.ico")
        with mock.patch.object(installer, "_run_shortcut_ps",
                               return_value=[]) as run, \
                mock.patch.object(installer, "_notify_shell"):
            installer.refresh_shortcuts(target, icon)
        script = run.call_args.args[0]
        self.assertIn("User Pinned\\TaskBar", script)
        self.assertIn("$targetName -ne 'N1GHT-Bot.exe'", script)
        self.assertIn("GetFolderPath('Desktop')", script)

    def test_refresh_on_startup_only_frozen_windows(self):
        with mock.patch.object(installer.os, "name", "posix"):
            self.assertEqual(installer.refresh_shortcut_icons("1.7.4"), [])
        target = Path("C:/N1GHT Bot/N1GHT-Bot.exe")
        icon = Path("C:/N1GHT Bot/n1ght-bot-1.7.4.ico")
        with mock.patch.object(installer.os, "name", "nt"), \
                mock.patch.object(installer, "is_frozen", return_value=True), \
                mock.patch.object(installer, "exe_path", return_value=target), \
                mock.patch.object(installer, "ensure_versioned_icon",
                                  return_value=icon), \
                mock.patch.object(installer, "refresh_shortcuts",
                                  return_value=[Path("x.lnk")]) as refresh:
            self.assertEqual(installer.refresh_shortcut_icons("1.7.4"),
                             [Path("x.lnk")])
        refresh.assert_called_once_with(target, icon)

    def test_spec_bundles_ico_as_data(self):
        spec = (Path(__file__).resolve().parent.parent
                / "n1ght-bot.spec").read_text(encoding="utf-8")
        self.assertIn('("n1ght-bot.ico", ".")', spec)
        self.assertIn('icon="n1ght-bot.ico"', spec)
