"""Testy aktualizácií cez GitHub Releases (mock odpovede)."""
import unittest

from n1ght_stream_bot import updater


def fake_release(tag="v2026.12.31.2"):
    return {
        "tag_name": tag,
        "html_url": "https://github.com/WanderingAdventurer88/"
                    "n1ght-bot/releases/tag/" + tag,
        "body": "Nová verzia",
        "assets": [
            {"name": "N1GHT-Bot.exe",
             "browser_download_url": "https://example.com/N1GHT-Bot.exe",
             "size": 123,
             "digest": "sha256:" + "a" * 64},
            {"name": "N1GHT-Bot.exe.sha256",
             "browser_download_url": "https://example.com/sum"},
        ],
    }


class VersionTests(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(updater.parse_version("v2026.12.31.2"),
                         (2026, 12, 31, 2))
        self.assertEqual(updater.parse_version("2026.12.31"),
                         (2026, 12, 31))

    def test_is_newer(self):
        self.assertTrue(updater.is_newer("2026.12.31.2",
                                         "2026.12.31.1"))
        self.assertTrue(updater.is_newer("2027.1.1.1",
                                         "2026.12.31.9"))
        self.assertFalse(updater.is_newer("2026.12.31.1",
                                          "2026.12.31.1"))
        self.assertFalse(updater.is_newer("2026.12.30.9",
                                          "2026.12.31.1"))
        self.assertTrue(updater.is_newer("2026.12.31.1",
                                         "2026.12.31"))


class CheckTests(unittest.TestCase):
    def setUp(self):
        updater._state.update({"latest": None,
                               "update_available": False,
                               "error": None})
        updater._release_cache = None

    def test_newer_release_sets_banner_state(self):
        state = updater.check_for_update(
            fetch=lambda url: fake_release("v2999.1.1.1"))
        self.assertTrue(state["update_available"])
        self.assertEqual(state["latest"], "2999.1.1.1")
        self.assertIn("releases/tag", state["release_url"])

    def test_same_version_no_banner(self):
        from n1ght_stream_bot import __version__
        state = updater.check_for_update(
            fetch=lambda url: fake_release("v" + __version__))
        self.assertFalse(state["update_available"])

    def test_offline_keeps_app_running(self):
        def boom(url):
            raise OSError("offline")
        state = updater.check_for_update(fetch=boom)
        self.assertFalse(state["update_available"])
        self.assertIn("zlyhala", state["error"])

    def test_parse_release_assets(self):
        release = updater.parse_release(fake_release())
        self.assertEqual(release["version"], "2026.12.31.2")
        self.assertEqual(release["digest"], "a" * 64)
        self.assertTrue(release["checksum_url"].endswith("/sum"))

    def test_apply_requires_frozen_app(self):
        ok, message = updater.apply_update()
        self.assertFalse(ok)
        self.assertIn("N1GHT-Bot.exe", message)


if __name__ == "__main__":
    unittest.main()
