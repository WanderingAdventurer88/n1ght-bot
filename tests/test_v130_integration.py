"""Integrácia 1.3.0: shoutout doladenie, akcent, nové kategórie."""
import unittest
from pathlib import Path

from n1ght_stream_bot.config import DEFAULT_CONFIG
from n1ght_stream_bot.engine import ChatMessage
from n1ght_stream_bot.greetings import CommunityGreeter

ROOT = Path(__file__).resolve().parent.parent


class GreetingsTuningTest(unittest.TestCase):
    def _greeter(self, tmp):
        return CommunityGreeter(welcomed_path=Path(tmp) / "w.json")

    def test_raid_min_viewers_and_cooldown(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            g = self._greeter(tmp)
            payload = {"from_broadcaster_user_login": "raider",
                       "from_broadcaster_user_name": "Raider",
                       "viewers": 2}
            settings = {"enabled": True, "min_viewers": 5,
                        "cooldown_seconds": 300}
            self.assertIsNone(g.raid_shoutout(
                "twitch", "channel.raid", payload, settings, now=100))
            payload["viewers"] = 50
            self.assertIn("Raider", g.raid_shoutout(
                "twitch", "channel.raid", payload, settings, now=200))
            # Ten istý raider v cooldown okne znova neprejde.
            self.assertIsNone(g.raid_shoutout(
                "twitch", "channel.raid", payload, settings, now=300))

    def test_welcome_quiet_after_raid(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            g = self._greeter(tmp)
            payload = {"from_broadcaster_user_login": "raider",
                       "from_broadcaster_user_name": "Raider",
                       "viewers": 50}
            g.raid_shoutout("twitch", "channel.raid", payload,
                            {"enabled": True}, now=1000)
            msg = ChatMessage(platform="twitch", user="novy",
                              text="ahoj")
            settings = {"enabled": True, "cooldown_seconds": 0,
                        "raid_quiet_seconds": 120}
            self.assertIsNone(g.welcome_for(msg, settings, now=1010))


class ConfigDefaultsTest(unittest.TestCase):
    def test_new_defaults(self):
        self.assertEqual(DEFAULT_CONFIG["app"]["accent_color"], "")
        self.assertTrue(DEFAULT_CONFIG["analytics"]["enabled"])
        self.assertTrue(DEFAULT_CONFIG["scheduler"]["enabled"])
        self.assertEqual(
            DEFAULT_CONFIG["scheduler"]["announce_offsets_minutes"],
            [60, 15])
        self.assertEqual(
            DEFAULT_CONFIG["welcome"]["raid_quiet_seconds"], 120)


class DashboardUiTest(unittest.TestCase):
    def test_new_panels_and_actions(self):
        html = (ROOT / "static" / "index.html").read_text(
            encoding="utf-8")
        for marker in ("panel-analytika", "panel-planovac",
                       "mobile-quick", "demoTest", "exportBackup",
                       "accent-color", "loadHealth",
                       'value="pl"', 'value="hu"'):
            self.assertIn(marker, html)


if __name__ == "__main__":
    unittest.main()
