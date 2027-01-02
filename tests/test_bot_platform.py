"""Testy zapínania platforiem a viditeľného logovania ignorovaných príkazov."""
import os
import unittest
from unittest import mock

from n1ght_stream_bot import bot as bot_module
from n1ght_stream_bot import oauth
from n1ght_stream_bot.engine import ChatMessage


def make_bot():
    bot = bot_module.N1ghtStreamBot.__new__(bot_module.N1ghtStreamBot)
    from collections import deque
    from n1ght_stream_bot.config import DEFAULT_CONFIG
    import copy
    bot.config = copy.deepcopy(DEFAULT_CONFIG)
    bot.config["app"]["language"] = "sk"
    bot.logs = deque(maxlen=200)
    bot.adapters = {}
    bot.interactive = mock.Mock()
    bot.interactive.handle.return_value = None
    bot._rebuild_engines()
    return bot


class PlatformEnabledTest(unittest.TestCase):
    def test_disabled_platform_logs_instead_of_silent_drop(self):
        bot = make_bot()
        self.assertFalse(bot.platform_enabled("kick"))
        bot.handle_message(ChatMessage(platform="kick", user="jaynight98",
                                       text="!discord"))
        self.assertTrue(any("vypnutá" in line for line in bot.logs))

    def test_enable_platform_flips_and_saves(self):
        bot = make_bot()
        with mock.patch.object(bot_module, "save_config") as save:
            self.assertTrue(bot.enable_platform("kick"))
            self.assertTrue(bot.platform_enabled("kick"))
            save.assert_called_once()
            # druhýkrát už nič nemení
            self.assertFalse(bot.enable_platform("kick"))

    def test_enabled_platform_answers_command(self):
        bot = make_bot()
        bot.config["platforms"]["kick"]["enabled"] = True
        adapter = mock.Mock()
        adapter.send.return_value = True
        bot.adapters = {"kick": adapter}
        bot.handle_message(ChatMessage(platform="kick", user="jaynight98",
                                       text="!discord"))
        adapter.send.assert_called_once()
        self.assertIn("Discord", adapter.send.call_args.args[0])

    def test_failed_send_is_logged_as_failure(self):
        bot = make_bot()
        bot.config["platforms"]["kick"]["enabled"] = True
        adapter = mock.Mock()
        adapter.send.return_value = False
        bot.adapters = {"kick": adapter}
        bot.handle_message(ChatMessage(platform="kick", user="jaynight98",
                                       text="!discord"))
        self.assertTrue(any("odoslanie odpovede zlyhalo" in line
                            for line in bot.logs))


class MentionReplyTest(unittest.TestCase):
    """Odpoveď na príkaz označuje toho, kto príkaz napísal."""

    def _bot_with_adapter(self, platform):
        bot = make_bot()
        bot.config["platforms"][platform]["enabled"] = True
        adapter = mock.Mock()
        adapter.send.return_value = True
        bot.adapters = {platform: adapter}
        return bot, adapter

    def test_command_reply_mentions_user_on_all_platforms(self):
        for platform in ("kick", "twitch", "youtube"):
            bot, adapter = self._bot_with_adapter(platform)
            bot.handle_message(ChatMessage(platform=platform,
                                           user="JayNight98",
                                           text="!discord"))
            sent = adapter.send.call_args.args[0]
            self.assertTrue(sent.startswith("@JayNight98 Pridaj sa"), sent)
            self.assertIn("Discord", sent)

    def test_no_double_mention_when_reply_already_mentions_user(self):
        for reply in ("@JayNight98, máš 100 bodov.",
                      "🎲 @JayNight98 hodil 3+4=7."):
            bot, adapter = self._bot_with_adapter("kick")
            bot.interactive.handle.return_value = reply
            bot.handle_message(ChatMessage(platform="kick",
                                           user="JayNight98", text="!body"))
            self.assertEqual(adapter.send.call_args.args[0], reply)

    def test_reply_truncated_to_platform_limit(self):
        for platform, limit in (("kick", 500), ("twitch", 500),
                                ("youtube", 200)):
            bot, adapter = self._bot_with_adapter(platform)
            bot.interactive.handle.return_value = "x" * 600
            bot.handle_message(ChatMessage(platform=platform,
                                           user="JayNight98", text="!dlhy"))
            sent = adapter.send.call_args.args[0]
            self.assertLessEqual(len(sent), limit)
            self.assertTrue(sent.startswith("@JayNight98 "))
            self.assertTrue(sent.endswith("…"))

    def test_alerts_and_announcements_have_no_mention_prefix(self):
        bot, adapter = self._bot_with_adapter("kick")
        bot.handle_event("kick", "channel.followed",
                         {"follower": {"username": "NovyDivak"}})
        self.assertEqual(adapter.send.call_args.args[0],
                         "💜 Ďakujeme za follow, @NovyDivak! "
                         "Vitaj v komunite 🎮")
        bot.announce("Ahoj chat!")
        self.assertEqual(adapter.send.call_args.args[0], "Ahoj chat!")


class RegisterWebhooksTest(unittest.TestCase):
    def test_reports_confirmed_subscriptions(self):
        with mock.patch.dict(os.environ,
                             {"KICK_ACCESS_TOKEN": "tok",
                              "KICK_PUBLIC_URL": "https://x.trycloudflare.com"}), \
             mock.patch.object(oauth, "request_json", return_value=(200, {
                 "data": [{"name": "chat.message.sent"},
                          {"name": "channel.followed"}]})):
            ok, message = oauth.register_kick_webhooks()
        self.assertTrue(ok)
        self.assertIn("chat.message.sent", message)
        self.assertIn("/webhook/kick", message)


if __name__ == "__main__":
    unittest.main()
