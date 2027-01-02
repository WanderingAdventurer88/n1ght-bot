"""Testy okna „Čo je nové“ (patch notes po aktualizácii)."""
import copy
import http.client
import json
import sys
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from n1ght_stream_bot import __version__, patch_notes
from n1ght_stream_bot.config import DEFAULT_CONFIG
from n1ght_stream_bot.dashboard import STATIC, make_handler
from n1ght_stream_bot.widgets import WidgetManager

ROOT = Path(__file__).resolve().parent.parent


def config_with_seen(seen):
    cfg = copy.deepcopy(DEFAULT_CONFIG)
    cfg["app"]["language"] = "sk"
    cfg["app"]["seen_patch_notes_version"] = seen
    return cfg


class PatchNotesStateTest(unittest.TestCase):
    def test_show_after_version_change(self):
        state = patch_notes.state(config_with_seen("2026.12.31.2"))
        self.assertTrue(state["show"])
        self.assertFalse(state["fresh_install"])
        self.assertEqual([n["version"] for n in state["notes"]],
                         ["1.7.7", "1.7.6", "1.7.5", "1.7.4", "1.7.3", "1.7.2", "1.7.1", "1.7.0", "1.6.0", "1.5.0", "1.4.0", "1.3.0", "1.2.0", "1.1.3", "1.1.2", "1.1.1", "1.1.0"])

    def test_no_show_after_acknowledge(self):
        cfg = config_with_seen("2026.12.31.2")
        patch_notes.acknowledge(cfg)
        self.assertEqual(cfg["app"]["seen_patch_notes_version"],
                         __version__)
        state = patch_notes.state(cfg)
        self.assertFalse(state["show"])
        self.assertEqual(state["notes"], [])

    def test_upgrade_without_seen_version_shows_current(self):
        # Aktualizácia zo staršej verzie bez tejto funkcie: seen chýba,
        # ale dáta z predchádzajúcej inštalácie existujú.
        state = patch_notes.state(config_with_seen(""),
                                  has_existing_data=True)
        self.assertTrue(state["show"])
        self.assertEqual(state["notes"][0]["version"], __version__)

    def test_fresh_install_does_not_show(self):
        state = patch_notes.state(config_with_seen(""),
                                  has_existing_data=False)
        self.assertFalse(state["show"])
        self.assertTrue(state["fresh_install"])
        self.assertEqual(state["notes"], [])

    def test_skipped_versions_show_all_in_between(self):
        state = patch_notes.state(config_with_seen("2026.12.31.1"))
        self.assertEqual([n["version"] for n in state["notes"]],
                         ["1.7.7", "1.7.6", "1.7.5", "1.7.4", "1.7.3", "1.7.2", "1.7.1", "1.7.0", "1.6.0", "1.5.0", "1.4.0", "1.3.0", "1.2.0", "1.1.3", "1.1.2", "1.1.1", "1.1.0", "1.0.0"])

    def test_categories_only_with_items_and_in_order(self):
        state = patch_notes.state(config_with_seen("2026.12.31.2"))
        categories = next(n["categories"] for n in state["notes"]
                          if n["version"] == "1.1.0")
        self.assertEqual([c["label"] for c in categories],
                         ["✨ Pridané", "🛠️ Opravené", "🔄 Zmenené"])
        for category in categories:
            self.assertTrue(category["items"])
        # História obsahuje aj predchádzajúce verzie pre kartu Novinky.
        self.assertEqual([n["version"] for n in state["history"]],
                         ["1.7.7", "1.7.6", "1.7.5", "1.7.4", "1.7.3", "1.7.2", "1.7.1", "1.7.0", "1.6.0", "1.5.0", "1.4.0", "1.3.0", "1.2.0", "1.1.3", "1.1.2", "1.1.1", "1.1.0", "1.0.0", "0.9.0"])

    def test_current_notes_cover_new_features(self):
        text = json.dumps(patch_notes.notes_for("1.1.0"),
                          ensure_ascii=False)
        for expected in ("Discord modul", "Zvukové alerty", "!clip",
                         "Cieľ followerov", "shoutout pri followe",
                         "Loyalty", "YouTube", "Moderovanie",
                         "Čo je nové"):
            self.assertIn(expected, text)
        self.assertNotIn("/sance", text)

    def test_readme_uses_same_source(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(patch_notes.render_markdown().strip(), readme)


class FakeBot:
    def __init__(self):
        self.logs = []
        self.widgets = WidgetManager(on_log=self.log,
                                     settings_provider=lambda: {},
                                     enabled=False)
        self.tunnel = mock.Mock()
        self.tunnel.status.return_value = {"running": False}
        self.reloaded = 0

    def log(self, text):
        self.logs.append(text)

    def status(self):
        return {"platforms": {}, "interactive": {},
                "widgets": self.widgets.status(), "logs": self.logs}

    def reload_config(self):
        self.reloaded += 1

    def enable_platform(self, platform):
        return False


class PatchNotesApiTest(unittest.TestCase):
    def setUp(self):
        self.bot = FakeBot()
        self.server = ThreadingHTTPServer(("127.0.0.1", 0),
                                          make_handler(self.bot))
        self.port = self.server.server_address[1]
        threading.Thread(target=self.server.serve_forever,
                         daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def request(self, method, path, body=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port,
                                          timeout=5)
        conn.request(method, path,
                     body=json.dumps(body) if body is not None else None,
                     headers={"Content-Type": "application/json",
                              "X-N1GHT-Dashboard": "1"})
        response = conn.getresponse()
        data = response.read()
        conn.close()
        return response.status, json.loads(data or b"{}")

    def test_api_show_ack_and_no_show_again(self):
        stored = config_with_seen("2026.12.31.2")
        saved = {}

        def fake_save(cfg):
            saved.update(copy.deepcopy(cfg))

        with mock.patch("n1ght_stream_bot.dashboard.load_config",
                        side_effect=lambda: copy.deepcopy(
                            saved or stored)), \
                mock.patch("n1ght_stream_bot.dashboard.save_config",
                           side_effect=fake_save), \
                mock.patch("n1ght_stream_bot.dashboard."
                           "_has_existing_data", return_value=True):
            status, data = self.request("GET", "/api/patch-notes")
            self.assertEqual(status, 200)
            self.assertTrue(data["show"])
            self.assertEqual(data["current_version"], __version__)

            status, data = self.request("POST", "/api/patch-notes/ack",
                                        {})
            self.assertEqual(status, 200)
            self.assertEqual(
                saved["app"]["seen_patch_notes_version"], __version__)

            status, data = self.request("GET", "/api/patch-notes")
            self.assertEqual(status, 200)
            self.assertFalse(data["show"])

            # Starší config z dashboardu potvrdenie neprepíše.
            status, _ = self.request(
                "POST", "/api/config", config_with_seen(""))
            self.assertEqual(status, 200)
            self.assertEqual(
                saved["app"]["seen_patch_notes_version"], __version__)

    def test_dashboard_has_modal_and_button(self):
        html = (STATIC / "index.html").read_text(encoding="utf-8")
        for expected in ("patch-notes-overlay", "Rozumiem",
                         "openPatchNotes(true)", "loadPatchNotes()",
                         "/api/patch-notes/ack", "Čo je nové vo verzii"):
            self.assertIn(expected, html)


if __name__ == "__main__":
    unittest.main()


class PatchNotesOrderUiTest(unittest.TestCase):
    def test_newest_at_bottom_near_ok_button(self):
        # Ladislav 2.1.2027: najnovšie novinky dole pri tlačidle
        # Rozumiem, okno odscrollované dole.
        html = (ROOT / "static" / "index.html").read_text(
            encoding="utf-8")
        self.assertIn("[...entries].reverse()", html)
        self.assertIn("body.scrollTop=body.scrollHeight", html)
        self.assertIn("#patch-notes-body{overflow:auto", html)
