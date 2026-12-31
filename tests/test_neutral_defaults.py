"""Čerstvá inštalácia: neutrálne predvolené hodnoty bez osobných
kanálov/odkazov autora, aby appku mohol používať hocikto."""
import json
import unittest

from n1ght_stream_bot.config import DEFAULT_CONFIG


class NeutralDefaultsTest(unittest.TestCase):
    def test_no_personal_channels_or_links(self):
        blob = json.dumps(DEFAULT_CONFIG, ensure_ascii=False).lower()
        for personal in ("jaynight98", "rzsdxwze58", "legwarmer",
                         "discord.gg/"):
            self.assertNotIn(personal, blob)

    def test_channels_and_handle_empty(self):
        for platform in ("kick", "twitch", "youtube"):
            self.assertEqual(
                DEFAULT_CONFIG["platforms"][platform]["channel"], "")
            self.assertFalse(
                DEFAULT_CONFIG["platforms"][platform]["enabled"])
        self.assertEqual(
            DEFAULT_CONFIG["socials_widget"]["handle"], "")


if __name__ == "__main__":
    unittest.main()
