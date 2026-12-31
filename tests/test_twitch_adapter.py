"""Testy Twitch adaptéra: doplnenie ID, EventSub odbery, odosielanie.

Regresia: TWITCH_BROADCASTER_ID sa po pripojení nikdy nedoplnilo,
EventSub slučka donekonečna čakala a !discord nefungoval, hoci
dashboard tvrdil „pripojený“. Odbery aj odosielanie navyše ignorovali
odpoveď Twitch API, takže zlyhanie nebolo nikde vidieť.
"""
import os
import unittest
from unittest import mock

from n1ght_stream_bot import oauth, secrets_store
from n1ght_stream_bot.adapters import TwitchAdapter

ENV = {"TWITCH_ACCESS_TOKEN": "tok", "TWITCH_CLIENT_ID": "cid",
       "TWITCH_BROADCASTER_ID": "", "TWITCH_BOT_USER_ID": ""}


def make_adapter(logs=None, messages=None):
    return TwitchAdapter(
        (messages.append if messages is not None else lambda m: None),
        lambda *a: None,
        on_log=(logs.append if logs is not None else None),
        channel_slug=lambda: "jaynight98")


class ResolveIdsTest(unittest.TestCase):
    def test_resolve_ids_fills_broadcaster_and_bot(self):
        logs = []
        adapter = make_adapter(logs)
        with mock.patch.dict(os.environ, ENV), \
             mock.patch("n1ght_stream_bot.adapters.request_json",
                        side_effect=[
                            (200, {"data": [{"id": "999",
                                             "login": "botn1ght"}]}),
                            (200, {"data": [{"id": "12345",
                                             "login": "jaynight98"}]}),
                        ]) as req, \
             mock.patch.object(secrets_store, "save_values",
                               side_effect=lambda v: os.environ.update(v)):
            self.assertTrue(adapter.resolve_ids())
            self.assertEqual(os.environ["TWITCH_BOT_USER_ID"], "999")
            self.assertEqual(os.environ["TWITCH_BROADCASTER_ID"], "12345")
            # Druhé volanie už API neotravuje.
            self.assertTrue(adapter.resolve_ids())
            self.assertEqual(req.call_count, 2)
        self.assertTrue(any("ID kanála jaynight98 doplnené" in line
                            for line in logs))

    def test_resolve_ids_failure_is_logged(self):
        logs = []
        adapter = make_adapter(logs)
        with mock.patch.dict(os.environ, ENV), \
             mock.patch("n1ght_stream_bot.adapters.request_json",
                        return_value=(401, {"message": "Invalid OAuth token"})), \
             mock.patch.object(secrets_store, "save_values"):
            self.assertFalse(adapter.resolve_ids())
        self.assertTrue(any("nepodarilo zistiť" in line for line in logs))


class SubscribeTest(unittest.TestCase):
    def _env(self):
        return mock.patch.dict(os.environ, {
            **ENV, "TWITCH_BROADCASTER_ID": "12345",
            "TWITCH_BOT_USER_ID": "999"})

    def test_subscribe_chat_success(self):
        logs = []
        adapter = make_adapter(logs)
        with self._env(), \
             mock.patch("n1ght_stream_bot.adapters.request_json",
                        return_value=(202, {"data": [{}]})) as req:
            self.assertTrue(adapter._subscribe("session-1"))
        body = req.call_args_list[0].kwargs["body"]
        self.assertEqual(body["type"], "channel.chat.message")
        self.assertEqual(body["condition"],
                         {"broadcaster_user_id": "12345", "user_id": "999"})
        self.assertEqual(body["transport"],
                         {"method": "websocket", "session_id": "session-1"})
        # Raid shoutout: odber prichádzajúcich raidov.
        raid_body = req.call_args_list[-1].kwargs["body"]
        self.assertEqual(raid_body["type"], "channel.raid")
        self.assertEqual(raid_body["condition"],
                         {"to_broadcaster_user_id": "12345"})

    def test_subscribe_chat_failure_is_logged_not_silent(self):
        logs = []
        adapter = make_adapter(logs)
        with self._env(), \
             mock.patch("n1ght_stream_bot.adapters.request_json",
                        side_effect=[
                            (403, {"message": "subscription missing "
                                              "proper authorization"}),
                            (202, {"data": [{}]}),
                            (403, {"message": "missing scope"}),
                            (202, {"data": [{}]}),  # channel.raid
                        ]):
            self.assertFalse(adapter._subscribe("session-1"))
        joined = "\n".join(logs)
        self.assertIn("odber chatu ZLYHAL", joined)
        self.assertIn("moderátor", joined)
        self.assertIn("voliteľný EventSub odber channel.subscribe", joined)


class SendTest(unittest.TestCase):
    def _env(self):
        return mock.patch.dict(os.environ, {
            **ENV, "TWITCH_BROADCASTER_ID": "12345",
            "TWITCH_BOT_USER_ID": "999"})

    def test_send_success_logs_is_sent(self):
        logs = []
        adapter = make_adapter(logs)
        adapter._ids_resolved = True
        with self._env(), \
             mock.patch("n1ght_stream_bot.adapters.request_json",
                        return_value=(200, {"data": [{
                            "message_id": "m1", "is_sent": True}]})) as req:
            self.assertTrue(adapter.send("@jaynight98 ahoj"))
        body = req.call_args.kwargs["body"]
        self.assertEqual(body["broadcaster_id"], "12345")
        self.assertEqual(body["sender_id"], "999")
        self.assertTrue(any("is_sent=True" in line for line in logs))

    def test_send_dropped_message_is_failure_with_reason(self):
        logs = []
        adapter = make_adapter(logs)
        adapter._ids_resolved = True
        with self._env(), \
             mock.patch("n1ght_stream_bot.adapters.request_json",
                        return_value=(200, {"data": [{
                            "message_id": "", "is_sent": False,
                            "drop_reason": {
                                "code": "msg_duplicate",
                                "message": "duplicate message"}}]})):
            self.assertFalse(adapter.send("ahoj"))
        self.assertTrue(any("ZLYHALO" in line and "duplicate" in line
                            for line in logs))


class NotificationTest(unittest.TestCase):
    def test_own_message_ignored_other_message_passes(self):
        messages = []
        adapter = make_adapter(messages=messages)
        meta = {"subscription_type": "channel.chat.message"}
        with mock.patch.dict(os.environ, {
                **ENV, "TWITCH_BOT_USER_ID": "999"}):
            adapter._handle_notification(meta, {"event": {
                "chatter_user_id": "999", "chatter_user_name": "BotN1GHT",
                "message": {"text": "!discord"}, "badges": [],
                "message_id": "1"}})
            adapter._handle_notification(meta, {"event": {
                "chatter_user_id": "12345",
                "chatter_user_name": "JayNight98",
                "message": {"text": "!discord"},
                "badges": [{"set_id": "broadcaster"}],
                "message_id": "2"}})
        self.assertEqual(len(messages), 1)
        self.assertEqual(messages[0].user, "JayNight98")
        self.assertEqual(messages[0].roles, ["broadcaster"])


class AfterConnectTest(unittest.TestCase):
    def test_after_connect_fills_both_ids(self):
        saved = {}
        with mock.patch.dict(os.environ, {
                "TWITCH_ACCESS_TOKEN": "tok", "TWITCH_CLIENT_ID": "cid"}), \
             mock.patch.object(oauth, "request_json", side_effect=[
                 (200, {"data": [{"id": "999", "login": "botn1ght"}]}),
                 (200, {"data": [{"id": "12345", "login": "jaynight98"}]}),
             ]) as req, \
             mock.patch.object(secrets_store, "save_values",
                               side_effect=saved.update), \
             mock.patch("n1ght_stream_bot.config.load_config",
                        return_value={"platforms": {
                            "twitch": {"channel": "jaynight98"}}}):
            oauth._after_connect("twitch")
        self.assertEqual(saved["TWITCH_BOT_USER_ID"], "999")
        self.assertEqual(saved["TWITCH_BROADCASTER_ID"], "12345")
        self.assertIn("login=jaynight98", req.call_args_list[1].args[1])

    def test_scopes_include_chat_and_followers(self):
        for scope in ("user:bot", "user:read:chat", "user:write:chat",
                      "moderator:read:followers"):
            self.assertIn(scope, oauth.TWITCH_SCOPES.split())


if __name__ == "__main__":
    unittest.main()
