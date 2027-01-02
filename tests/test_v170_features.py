"""Testy verzie 1.7.0: Discord detail, Analytika, Logy, jedna inštalácia."""
import os
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path

from n1ght_stream_bot import analytics, discord_module, i18n, patch_notes
from n1ght_stream_bot.config import DEFAULT_CONFIG, ensure_app_folders
from n1ght_stream_bot.greetings import CommunityGreeter


class DiscordDetailTest(unittest.TestCase):
    def _module(self, settings, sent):
        cfg = {"discord": settings, "commands": [],
               "platforms": {"kick": {"channel": "kanal"}},
               "app": {"language": "sk", "bot_language": "same"}}
        os.environ["DISCORD_BOT_TOKEN"] = "test-token"
        module = discord_module.DiscordModule(lambda: cfg)

        def fake_http(method, url, headers=None, body=None, token=None):
            sent.append((method, url, body))
            if url.endswith("/users/@me/channels"):
                return 200, {"id": "555"}
            return 200, {"id": "999"}

        module._http = fake_http
        return module

    def test_welcome_embed_dm_and_auto_role(self):
        sent = []
        module = self._module({
            "enabled": True, "token": "test", "welcome_enabled": True,
            "welcome_channel_id": "111", "welcome_embed": True,
            "welcome_title": "Vitaj {username}",
            "welcome_message": "Ahoj {user} na {server}",
            "welcome_color": "#22c55e", "welcome_footer": "Footer",
            "welcome_dm_enabled": True,
            "welcome_dm_message": "DM {username}",
            "welcome_role_id": "222"}, sent)
        module._guilds["333"] = {"name": "Server", "channels": [],
                                 "roles": [], "member_count": 42}
        module.handle_event("GUILD_MEMBER_ADD", {
            "guild_id": "333",
            "user": {"id": "444", "username": "Novy"}})
        urls = [url for _, url, _ in sent]
        self.assertTrue(any("/roles/222" in u for u in urls))
        self.assertTrue(any(u.endswith("/users/@me/channels")
                            for u in urls))
        embeds = [body["embeds"][0] for _, _, body in sent
                  if body and body.get("embeds")]
        self.assertEqual(len(embeds), 1)
        self.assertEqual(embeds[0]["color"], 0x22C55E)
        self.assertIn("Novy", embeds[0]["title"])
        self.assertIn("<@444>", embeds[0]["description"])

    def test_goodbye_and_moderation_and_command_cooldown(self):
        sent = []
        module = self._module({
            "enabled": True, "token": "test", "goodbye_enabled": True,
            "goodbye_channel_id": "111",
            "goodbye_message": "{username} odišiel",
            "commands_enabled": True, "prefix": "!",
            "commands_cooldown_seconds": 60,
            "moderation_enabled": True,
            "moderation_banned_words": "spam",
            "moderation_warning": "{user} pozor"}, sent)
        module.handle_event("GUILD_MEMBER_REMOVE", {
            "guild_id": "333",
            "user": {"id": "444", "username": "Novy"}})
        self.assertTrue(any(body and "Novy odišiel" in
                            str(body.get("content", ""))
                            for _, _, body in sent))
        sent.clear()
        module.handle_event("MESSAGE_CREATE", {
            "id": "1", "channel_id": "111", "content": "toto je spam",
            "author": {"id": "444", "username": "Novy"}})
        methods = [m for m, _, _ in sent]
        self.assertIn("DELETE", methods)
        sent.clear()
        for _ in range(2):
            module.handle_event("MESSAGE_CREATE", {
                "id": "2", "channel_id": "111", "content": "!ping",
                "author": {"id": "444", "username": "Novy"}})
        replies = [b for _, _, b in sent if b and b.get("content")]
        self.assertEqual(len(replies), 1)
        self.assertIn("<@444>", replies[0]["content"])

    def test_live_embed_color_footer_and_parse_color(self):
        embed = discord_module.build_live_embed(
            "kick", "kanal", color="#123456", footer="Moja pätička")
        self.assertEqual(embed["color"], 0x123456)
        self.assertEqual(embed["footer"]["text"], "Moja pätička")
        self.assertEqual(discord_module.parse_color("zle"), 0xE11D48)


class AnalyticsInsightsTest(unittest.TestCase):
    def test_insights_previous_hourly_weekday_platforms(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = analytics.AnalyticsStore(
                Path(tmp) / "analytics-events.jsonl")
            now = datetime(2027, 1, 15, 20, 0).astimezone()
            store.record_chat_message(
                "twitch", "a", timestamp=now - timedelta(days=10))
            for _ in range(4):
                store.record_chat_message("twitch", "a", timestamp=now)
            store.record_chat_message("kick", "b", timestamp=now)
            store.record_command("twitch", "a", "discord",
                                 timestamp=now)
            store.record_followers("twitch", 100,
                                   timestamp=now - timedelta(days=2))
            store.record_followers("twitch", 110, timestamp=now)
            store.record_viewers("twitch", 30, timestamp=now)
            summary = store.summary(days=7, now=now)
            ins = summary["insights"]
            self.assertTrue(ins["has_data"])
            self.assertEqual(ins["previous"]["chat_messages"], 1)
            self.assertEqual(ins["change_percent"]["chat_messages"],
                             400.0)
            self.assertEqual(ins["hourly"][20]["chat_messages"], 5)
            self.assertEqual(
                ins["followers_delta_by_platform"]["twitch"], 10)
            self.assertEqual(ins["platforms"][0]["platform"],
                             "twitch")
            self.assertEqual(ins["viewers_max"], 30)


class LogsLanguageTest(unittest.TestCase):
    def test_logs_translated_with_timestamp_and_prefix(self):
        line = "12:00:01 [twitch] follow shoutout odoslaný"
        self.assertEqual(i18n.translate_log_line(line, "en"),
                         "12:00:01 [twitch] follow shoutout sent")
        self.assertEqual(i18n.translate_log_line(line, "sk"), line)
        # Meno diváka sa neprekladá.
        self.assertIn("NovyDivak", i18n.translate_log_line(
            "12:00:01 [kick] uvítaný nový divák NovyDivak", "en"))


class FollowThanksTest(unittest.TestCase):
    def test_follow_only_thanks_no_channel_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            greeter = CommunityGreeter(
                welcomed_path=Path(tmp) / "welcomed.json")
            settings = dict(DEFAULT_CONFIG["shoutout"])
            settings["cooldown_seconds"] = 0
            settings["user_cooldown_seconds"] = 0
            text = greeter.follow_shoutout(
                "kick", "channel.followed",
                {"follower": {"username": "Novy", "slug": "novy"}},
                settings)
            self.assertIn("Ďakujeme za follow, @Novy!", text)
            self.assertNotIn("kick.com", text)
            # Aj starý uložený predvolený text sa nahradí novým.
            settings["follow_message"] = (
                "💜 Ďakujeme za follow, @{user}! Choďte ho "
                "podporiť: {url}")
            text = greeter.follow_shoutout(
                "twitch", "channel.follow",
                {"user_login": "novy", "user_name": "Novy"},
                settings, now=10_000.0)
            self.assertNotIn("twitch.tv", text)


class OneInstallTest(unittest.TestCase):
    def test_folders_created_in_bot_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = ensure_app_folders(Path(tmp))
            for name in ("spotify-widget", "sounds", "backgrounds",
                         "backups", "logs"):
                self.assertTrue((root / name).is_dir(), name)

    def test_version_and_patch_notes(self):
        self.assertEqual(patch_notes.PATCH_NOTES[0]["version"],
                         "1.7.0")
        text = " ".join(patch_notes.PATCH_NOTES[0]["added"]
                        + patch_notes.PATCH_NOTES[0]["changed"])
        for expected in ("Discord", "Analytika", "Logy", "Spotify",
                         "follow", "Prehľad"):
            self.assertIn(expected, text)


if __name__ == "__main__":
    unittest.main()
