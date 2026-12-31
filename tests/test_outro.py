"""Testy outro titulkov: záznam follow/sub/gift udalostí, dedup,
ručné pridanie, prehranie, reset a HTTP tok widgetu."""
import http.client
import json
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace

from n1ght_stream_bot.dashboard import make_handler
from n1ght_stream_bot.outro import OutroManager, parse_event


class ParseEventTest(unittest.TestCase):
    def test_kick_events(self):
        self.assertEqual(
            parse_event("kick", "channel.followed",
                        {"follower": {"username": "A"}})["action"], "follow")
        self.assertEqual(
            parse_event("kick", "channel.subscription.new",
                        {"subscriber": {"username": "B"}})["action"], "sub")
        gift = parse_event("kick", "channel.subscription.gifts",
                           {"gifter": {"username": "C"},
                            "giftees": [{"username": "D"},
                                        {"username": "E"}]})
        self.assertEqual((gift["action"], gift["detail"]),
                         ("gift", "2× gift sub"))
        kicks = parse_event("kick", "kicks.gifted",
                            {"sender": {"username": "F"},
                             "gift": {"amount": 500, "name": "KICKs"}})
        self.assertEqual(kicks["action"], "kicks")

    def test_twitch_events(self):
        self.assertEqual(
            parse_event("twitch", "channel.follow",
                        {"user_name": "A"})["action"], "follow")
        sub = parse_event("twitch", "channel.subscribe",
                          {"user_name": "B", "tier": "3000",
                           "is_gift": False})
        self.assertEqual((sub["action"], sub["detail"]), ("sub", "Tier 3"))
        self.assertEqual(
            parse_event("twitch", "channel.subscribe",
                        {"user_name": "C", "is_gift": True})["action"],
            "gift")

    def test_unknown_or_anonymous(self):
        self.assertIsNone(parse_event("kick", "chat.message.sent", {}))
        self.assertIsNone(parse_event("kick", "channel.followed", {}))


class OutroManagerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "outro-events.json"
        self.outro = OutroManager(events_path=self.path)

    def tearDown(self):
        self.tmp.cleanup()

    def test_record_persist_and_dedup(self):
        payload = {"follower": {"username": "A"}}
        self.assertIsNotNone(
            self.outro.record("kick", "channel.followed", payload))
        # Duplicitný webhook do minúty sa nezaznamená znova.
        self.assertIsNone(
            self.outro.record("kick", "channel.followed", payload))
        self.assertEqual(self.outro.status()["count"], 1)
        # Po reštarte bota zoznam zostáva.
        self.assertEqual(
            OutroManager(events_path=self.path).status()["count"], 1)

    def test_manual_play_reset(self):
        ok, _ = self.outro.add_manual("@Darca", "donate", "10 €")
        self.assertTrue(ok)
        ok, _ = self.outro.add_manual("", "donate")
        self.assertFalse(ok)
        ok, message = self.outro.play()
        self.assertTrue(ok)
        state = self.outro.state()
        self.assertEqual(state["seq"], 1)
        self.assertEqual(state["events"][0]["user"], "Darca")
        ok, _ = self.outro.reset()
        self.assertTrue(ok)
        self.assertEqual(self.outro.status()["count"], 0)
        # Snapshot prehrávania reset nemení.
        self.assertEqual(len(self.outro.state()["events"]), 1)


class OutroHttpTest(unittest.TestCase):
    def test_widget_flow(self):
        tmp = tempfile.TemporaryDirectory()
        outro = OutroManager(
            events_path=Path(tmp.name) / "outro-events.json")
        bot = SimpleNamespace(
            outro=outro, log=lambda *a: None,
            status=lambda: {}, tunnel=SimpleNamespace(status=dict))
        server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(bot))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        port = server.server_address[1]

        def call(method, path, body=None, headers=None):
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request(method, path,
                         body=json.dumps(body) if body is not None else None,
                         headers={"Content-Type": "application/json",
                              "X-N1GHT-Dashboard": "1",
                                  **(headers or {})})
            resp = conn.getresponse()
            data = resp.read()
            conn.close()
            return resp.status, data

        try:
            status, data = call("GET", "/outro")
            self.assertEqual(status, 200)
            self.assertIn("ĎAKUJEM ZA DNEŠNÝ STREAM", data.decode())
            status, data = call("POST", "/api/outro/add",
                                {"user": "Darca", "action": "donate",
                                 "detail": "10 €"})
            self.assertEqual(status, 200)
            status, data = call("POST", "/api/outro/play", {})
            self.assertEqual(status, 200)
            status, data = call("GET", "/api/outro/state")
            state = json.loads(data)
            self.assertEqual(state["seq"], 1)
            self.assertEqual(state["events"][0]["user"], "Darca")
            # Cez tunel (X-Forwarded-For) sa mená nevydajú.
            status, _ = call("GET", "/api/outro/state",
                             headers={"X-Forwarded-For": "1.2.3.4"})
            self.assertEqual(status, 403)
        finally:
            server.shutdown()
            tmp.cleanup()


if __name__ == "__main__":
    unittest.main()
