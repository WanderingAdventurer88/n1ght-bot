"""Testy uvítania nových divákov a shoutoutu pri raide."""
import copy
import tempfile
import unittest
from collections import deque
from pathlib import Path
from unittest import mock

from n1ght_stream_bot import bot as bot_module
from n1ght_stream_bot.config import DEFAULT_CONFIG
from n1ght_stream_bot.engine import ChatMessage
from n1ght_stream_bot.greetings import CommunityGreeter, parse_raid


def make_greeter(tmp):
    return CommunityGreeter(Path(tmp) / "welcomed-users.json")


def msg(user="NovyDivak", platform="kick", roles=None, text="ahoj"):
    return ChatMessage(platform=platform, user=user, text=text,
                       roles=roles or [])


class WelcomeTest(unittest.TestCase):
    def test_first_message_welcomed_once_and_remembered(self):
        with tempfile.TemporaryDirectory() as tmp:
            greeter = make_greeter(tmp)
            settings = {"enabled": True, "cooldown_seconds": 0}
            text = greeter.welcome_for(msg(), settings,
                                       exempt_users=["jaynight98"])
            self.assertEqual(
                text, "Vitaj v N1GHT komunite, @NovyDivak! 🌙")
            self.assertIsNone(greeter.welcome_for(msg(), settings))
            # Po reštarte (nová inštancia, ten istý súbor) znova nie.
            restarted = make_greeter(tmp)
            self.assertIsNone(restarted.welcome_for(
                msg(user="novydivak"), settings))
            # Iná platforma = iný účet, uvítanie znova.
            self.assertIsNotNone(restarted.welcome_for(
                msg(platform="twitch"), settings))

    def test_mods_owner_and_bot_not_welcomed(self):
        with tempfile.TemporaryDirectory() as tmp:
            greeter = make_greeter(tmp)
            settings = {"enabled": True, "cooldown_seconds": 0}
            for roles in (["moderator"], ["broadcaster"], ["owner"]):
                self.assertIsNone(greeter.welcome_for(
                    msg(user="Mod", roles=roles), settings))
            self.assertIsNone(greeter.welcome_for(
                msg(user="JayNight98"), settings,
                exempt_users=["jaynight98", "BotN1GHT"]))
            self.assertIsNone(greeter.welcome_for(
                msg(user="BotN1GHT"), settings,
                exempt_users=["jaynight98", "BotN1GHT"]))

    def test_disabled_and_cooldown_do_not_spam_but_remember(self):
        with tempfile.TemporaryDirectory() as tmp:
            greeter = make_greeter(tmp)
            off = {"enabled": False, "cooldown_seconds": 0}
            self.assertIsNone(greeter.welcome_for(msg(), off))
            on = {"enabled": True, "cooldown_seconds": 30}
            # Zapnutie neskôr starého diváka už nevíta.
            self.assertIsNone(greeter.welcome_for(msg(), on, now=100))
            self.assertIsNotNone(greeter.welcome_for(
                msg(user="Druhy"), on, now=100))
            # Ďalší nový počas cooldownu bez správy (anti-spam).
            self.assertIsNone(greeter.welcome_for(
                msg(user="Treti"), on, now=110))
            self.assertIsNotNone(greeter.welcome_for(
                msg(user="Stvrty"), on, now=131))

    def test_custom_message_always_mentions_user(self):
        with tempfile.TemporaryDirectory() as tmp:
            greeter = make_greeter(tmp)
            text = greeter.welcome_for(
                msg(), {"enabled": True, "cooldown_seconds": 0,
                        "message": "Čauko {user}, vitaj!"})
            self.assertEqual(text, "@NovyDivak Čauko NovyDivak, vitaj!")
            text = greeter.welcome_for(
                msg(user="Iny"), {"enabled": True,
                                   "cooldown_seconds": 0,
                                   "message": "Vitaj medzi nami!"})
            self.assertTrue(text.startswith("@Iny "))


class RaidTest(unittest.TestCase):
    PAYLOAD = {"from_broadcaster_user_login": "raiderx",
               "from_broadcaster_user_name": "RaiderX",
               "to_broadcaster_user_login": "jaynight98",
               "viewers": 42}

    def test_parse_twitch_raid(self):
        parsed = parse_raid("twitch", self.PAYLOAD)
        self.assertEqual(parsed["user"], "RaiderX")
        self.assertEqual(parsed["viewers"], "42")
        self.assertEqual(parsed["url"], "https://twitch.tv/raiderx")

    def test_shoutout_text_dedup_and_disable(self):
        with tempfile.TemporaryDirectory() as tmp:
            greeter = make_greeter(tmp)
            settings = {"enabled": True}
            text = greeter.raid_shoutout(
                "twitch", "channel.raid", self.PAYLOAD, settings,
                now=100)
            self.assertIn("@RaiderX", text)
            self.assertIn("42", text)
            self.assertIn("https://twitch.tv/raiderx", text)
            # Duplikát tej istej udalosti znova neposiela.
            self.assertIsNone(greeter.raid_shoutout(
                "twitch", "channel.raid", self.PAYLOAD, settings,
                now=110))
            self.assertIsNone(greeter.raid_shoutout(
                "twitch", "channel.raid", self.PAYLOAD,
                {"enabled": False}, now=1000))
            self.assertIsNone(greeter.raid_shoutout(
                "twitch", "channel.follow", self.PAYLOAD, settings,
                now=1000))

    def test_kick_raid_payload_if_it_ever_arrives(self):
        parsed = parse_raid("kick", {
            "host": {"username": "HostX", "slug": "hostx"},
            "number_viewers": 7})
        self.assertEqual(parsed["url"], "https://kick.com/hostx")
        self.assertEqual(parsed["viewers"], "7")


def make_bot(tmp):
    bot = bot_module.N1ghtStreamBot.__new__(
        bot_module.N1ghtStreamBot)
    bot.config = copy.deepcopy(DEFAULT_CONFIG)
    bot.config["platforms"]["twitch"]["enabled"] = True
    bot.config["platforms"]["kick"]["enabled"] = True
    bot.logs = deque(maxlen=200)
    bot.adapters = {"twitch": mock.Mock(), "kick": mock.Mock()}
    for adapter in bot.adapters.values():
        adapter.send.return_value = True
    bot.interactive = mock.Mock()
    bot.interactive.handle.return_value = None
    bot.outro = mock.Mock()
    bot.greeter = CommunityGreeter(Path(tmp) / "welcomed-users.json")
    bot._rebuild_engines()
    return bot


class BotIntegrationTest(unittest.TestCase):
    def test_welcome_sent_on_first_chat_message_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            bot = make_bot(tmp)
            bot.config["welcome"]["cooldown_seconds"] = 0
            bot.handle_message(msg(platform="twitch"))
            bot.handle_message(msg(platform="twitch", text="znova"))
            sent = [c.args[0] for c in
                    bot.adapters["twitch"].send.call_args_list]
            self.assertEqual(
                sent, ["Vitaj v N1GHT komunite, @NovyDivak! 🌙"])

    def test_twitch_raid_shoutout_sent_to_chat(self):
        with tempfile.TemporaryDirectory() as tmp:
            bot = make_bot(tmp)
            bot.handle_event("twitch", "channel.raid",
                             RaidTest.PAYLOAD)
            sent = bot.adapters["twitch"].send.call_args.args[0]
            self.assertIn("RAID", sent)
            self.assertIn("https://twitch.tv/raiderx", sent)


if __name__ == "__main__":
    unittest.main()
