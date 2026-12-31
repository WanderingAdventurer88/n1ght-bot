"""Testy odosielania Kick správ: správny kanál + logovanie odpovede API."""
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from n1ght_stream_bot import adapters, secrets_store
from n1ght_stream_bot.adapters import KickAdapter


def make_adapter(logs):
    return KickAdapter(lambda msg: None, lambda *a: None,
                       on_log=logs.append, channel_slug=lambda: "jaynight98")


class KickSendTest(unittest.TestCase):
    def test_sends_to_channel_not_bot_account(self):
        # V .env je omylom ID bot účtu (999); kanál jaynight98 má 12345.
        logs = []
        adapter = make_adapter(logs)
        with tempfile.TemporaryDirectory() as tmp, \
             mock.patch.dict(os.environ, {"KICK_ACCESS_TOKEN": "tok",
                                          "KICK_BROADCASTER_USER_ID": "999"}), \
             mock.patch.object(secrets_store, "ENV_PATH", Path(tmp) / ".env"), \
             mock.patch.object(adapters, "request_json", side_effect=[
                 (200, {"data": [{"broadcaster_user_id": 12345,
                                  "slug": "jaynight98"}]}),
                 (200, {"data": {"message_id": "m1", "is_sent": True},
                        "message": "OK"}),
             ]) as req:
            self.assertTrue(adapter.send("ahoj"))
            self.assertEqual(os.environ["KICK_BROADCASTER_USER_ID"], "12345")
        body = req.call_args_list[1].kwargs["body"]
        self.assertEqual(body, {"content": "ahoj", "type": "user",
                                "broadcaster_user_id": 12345})
        self.assertTrue(any("HTTP 200" in line and "is_sent=True" in line
                            and "message_id=m1" in line for line in logs))
        self.assertTrue(any("opravené" in line for line in logs))

    def test_webhook_broadcaster_wins(self):
        logs, received = [], []
        adapter = KickAdapter(received.append, lambda *a: None,
                              on_log=logs.append,
                              channel_slug=lambda: "jaynight98")
        with tempfile.TemporaryDirectory() as tmp, \
             mock.patch.dict(os.environ, {"KICK_ACCESS_TOKEN": "tok",
                                          "KICK_BROADCASTER_USER_ID": "999"}), \
             mock.patch.object(secrets_store, "ENV_PATH", Path(tmp) / ".env"), \
             mock.patch.object(adapters, "request_json", return_value=(
                 200, {"data": {"message_id": "m2", "is_sent": True}})) as req:
            adapter.handle_webhook("chat.message.sent", {
                "content": "!discord",
                "broadcaster": {"user_id": 12345, "username": "jaynight98"},
                "sender": {"username": "jaynight98", "identity": {"badges": []}},
                "message_id": "x"})
            self.assertTrue(adapter.send("odpoveď"))
        # žiadny lookup podľa slugu netreba, webhook ID stačí
        req.assert_called_once()
        self.assertEqual(req.call_args.kwargs["body"]["broadcaster_user_id"],
                         12345)
        self.assertEqual(received[0].text, "!discord")

    def test_api_error_is_logged_with_body(self):
        logs = []
        adapter = make_adapter(logs)
        adapter._resolved_broadcaster_id = "12345"
        with mock.patch.dict(os.environ, {"KICK_ACCESS_TOKEN": "tok"}), \
             mock.patch.object(adapters, "request_json", return_value=(
                 403, {"message": "Forbidden: chat is in followers-only mode"})):
            self.assertFalse(adapter.send("ahoj"))
        self.assertTrue(any("ZLYHALO" in line and "HTTP 403" in line
                            and "followers-only" in line for line in logs))

    def test_is_sent_false_is_failure(self):
        logs = []
        adapter = make_adapter(logs)
        adapter._resolved_broadcaster_id = "12345"
        with mock.patch.dict(os.environ, {"KICK_ACCESS_TOKEN": "tok"}), \
             mock.patch.object(adapters, "request_json", return_value=(
                 200, {"data": {"message_id": None, "is_sent": False},
                       "message": "OK"})):
            self.assertFalse(adapter.send("ahoj"))
        self.assertTrue(any("is_sent=False" in line for line in logs))


if __name__ == "__main__":
    unittest.main()
