"""Testy verzie 1.6.0: podpora, feedback, TikTok, zvuky, YouTube štatistiky."""
import tempfile
import unittest
from pathlib import Path

from n1ght_stream_bot import extras, overview, patch_notes
from n1ght_stream_bot.config import DEFAULT_CONFIG
from n1ght_stream_bot.sound_alerts import (
    custom_sound_list, delete_custom_sound, save_custom_sound)
from n1ght_stream_bot.youtube_module import YouTubeModule


class SupportTest(unittest.TestCase):
    def test_default_off_without_account(self):
        self.assertFalse(DEFAULT_CONFIG["support"]["enabled"])
        self.assertEqual(extras.support_links(DEFAULT_CONFIG), [])

    def test_valid_links_only(self):
        cfg = {"support": {"enabled": True,
                           "kofi_url": "https://ko-fi.com/tester",
                           "patreon_url": "https://evil.example/x"}}
        links = extras.support_links(cfg)
        self.assertEqual([l["name"] for l in links], ["Ko-fi"])

    def test_enabled_without_link_turns_off(self):
        out = extras.normalize_support({"enabled": True})
        self.assertFalse(out["enabled"])


class FeedbackTest(unittest.TestCase):
    def test_export_redacts_secrets(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "logs").mkdir()
            (base / "logs" / "n1ght-bot.log").write_text(
                "start\ntoken=abc123secret\npassword: heslo123\nok\n",
                encoding="utf-8")
            data = extras.feedback_export(base).decode()
            self.assertNotIn("abc123secret", data)
            self.assertNotIn("heslo123", data)
            self.assertIn("1.6.0", data)


class TikTokTest(unittest.TestCase):
    def test_status_honest_limits(self):
        status = extras.tiktok_status(
            {"tiktok": {"enabled": True, "username": "@jaynight98"}})
        self.assertEqual(status["username"], "jaynight98")
        self.assertFalse(status["connected"])
        self.assertIn("nemá oficiálne", status["detail"])
        self.assertTrue(status["live_url"].endswith("/live"))

    def test_invalid_username(self):
        out = extras.normalize_tiktok(
            {"enabled": True, "username": "zlé meno!"})
        self.assertEqual(out["username"], "")
        self.assertFalse(out["enabled"])


class CustomSoundTest(unittest.TestCase):
    def test_upload_list_delete(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            ok, _, name = save_custom_sound(
                "Moj Zvuk.mp3", b"fake-audio", folder)
            self.assertTrue(ok)
            self.assertEqual(name, "moj-zvuk")
            self.assertEqual(
                [s["name"] for s in custom_sound_list(folder)],
                ["moj-zvuk"])
            ok, _ = delete_custom_sound("moj-zvuk", folder)
            self.assertTrue(ok)
            self.assertEqual(custom_sound_list(folder), [])

    def test_rejects_bad_extension_and_builtin(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.assertFalse(save_custom_sound(
                "x.exe", b"data", folder)[0])
            self.assertFalse(save_custom_sound(
                "fanfara.mp3", b"data", folder)[0])
            self.assertFalse(save_custom_sound(
                "../evil.mp3", b"", folder)[0])


class YouTubeStatsTest(unittest.TestCase):
    def test_empty_state(self):
        stats = YouTubeModule().overview_stats()
        self.assertFalse(stats["has_data"])
        self.assertEqual(stats["videos"], [])

    def test_overview_includes_youtube(self):
        class FakeBot:
            youtube_module = YouTubeModule()
            interactive = None
            outro = None
        data = overview.build_overview(FakeBot(), days=30)
        self.assertIn("youtube", data)
        self.assertFalse(data["youtube"]["has_data"])


class PatchNotes160Test(unittest.TestCase):
    def test_version_and_notes(self):
        self.assertEqual(patch_notes.PATCH_NOTES[0]["version"],
                         "1.6.0")
        text = " ".join(patch_notes.PATCH_NOTES[0]["added"])
        self.assertIn("TikTok", text)
        self.assertIn("Ko-fi", text)


if __name__ == "__main__":
    unittest.main()


class MsixDataDirTest(unittest.TestCase):
    def test_data_dir_override_and_msix_flag(self):
        import os
        from unittest import mock
        from n1ght_stream_bot import config
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.dict(os.environ,
                                 {"N1GHT_DATA_DIR": tmp}):
                self.assertEqual(config.app_dir(), Path(tmp))
            with mock.patch.dict(os.environ, {"N1GHT_MSIX": "1"}):
                self.assertTrue(config.is_msix_install())
