"""Testy spúšťania widgetov (Spotify) spolu s botom."""
import json
import os
import socket
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

from n1ght_stream_bot import widgets as widgets_module
from n1ght_stream_bot.widgets import WidgetManager


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def fake_widget_script(port: int) -> str:
    return f'''
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
with open("env.json", "w") as f:
    json.dump(dict(os.environ), f)
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        body = json.dumps({{"connected": True, "has_credentials": True}}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
print("fake widget bezi", flush=True)
ThreadingHTTPServer(("127.0.0.1", {port}), H).serve_forever()
'''


class WidgetManagerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.bot_dir = root / "n1ght-stream-bot"
        self.bot_dir.mkdir()
        self.widget_dir = root / "spotify-widget"
        self.widget_dir.mkdir()
        self.port = free_port()
        (self.widget_dir / "server.py").write_text(
            fake_widget_script(self.port), encoding="utf-8")
        self.settings = {"spotify": {"autostart": True, "path": ""}}
        self.logs = []
        self.definitions = {"spotify": {
            "name": "Spotify widget", "icon": "🎵", "script": "server.py",
            "dir_names": ["spotify-widget"], "port": self.port,
            "probe_path": "/api/status",
            "probe_keys": ("connected", "has_credentials"),
            "url": f"http://127.0.0.1:{self.port}/",
            "setup_url": f"http://127.0.0.1:{self.port}/setup",
            "description": "test",
        }}
        self.manager = self.make_manager()

    def make_manager(self, **kwargs):
        kwargs.setdefault("restart_delay", 0.1)
        kwargs.setdefault("adopt_poll", 0.2)
        return WidgetManager(
            on_log=self.logs.append,
            settings_provider=lambda: self.settings,
            definitions=self.definitions, base_dir=self.bot_dir,
            register_atexit=False, **kwargs)

    def tearDown(self):
        self.manager.stop_all()
        self.tmp.cleanup()

    def wait_state(self, state, timeout=10):
        deadline = time.time() + timeout
        while time.time() < deadline:
            if self.manager.status()["spotify"]["state"] == state:
                return True
            time.sleep(0.1)
        return False

    # ---------------------------------------------------------- hľadanie
    def test_find_dir_sibling_of_bot(self):
        self.assertEqual(self.manager.find_dir("spotify"), self.widget_dir)

    def test_find_dir_inside_bot(self):
        inside = self.bot_dir / "spotify-widget"
        inside.mkdir()
        (inside / "server.py").write_text("", encoding="utf-8")
        (self.widget_dir / "server.py").unlink()
        self.assertEqual(self.manager.find_dir("spotify"), inside)

    def test_find_dir_custom_path(self):
        elsewhere = Path(self.tmp.name) / "inde"
        elsewhere.mkdir()
        (elsewhere / "server.py").write_text("", encoding="utf-8")
        self.settings["spotify"]["path"] = str(elsewhere)
        self.assertEqual(self.manager.find_dir("spotify"), elsewhere)
        self.settings["spotify"]["path"] = str(elsewhere / "server.py")
        self.assertEqual(self.manager.find_dir("spotify"), elsewhere)

    def test_not_found_status_and_start(self):
        (self.widget_dir / "server.py").unlink()
        status = self.manager.status()["spotify"]
        self.assertEqual(status["state"], "not_found")
        self.assertIn("Widgety", status["detail"])
        ok, message = self.manager.start("spotify")
        self.assertFalse(ok)
        self.assertIn("spotify-widget", message)

    def test_custom_path_invalid(self):
        # Neplatná vlastná cesta nesmie widget zablokovať – nájde sa
        # automaticky vedľa bota.
        self.settings["spotify"]["path"] = str(Path(self.tmp.name) / "nie-je")
        self.assertEqual(self.manager.find_dir("spotify"), self.widget_dir)
        ok, _ = self.manager.start("spotify")
        self.assertTrue(ok)

    def test_find_dir_space_in_name(self):
        # Ladislavova štruktúra: „spotify widget“ (s medzerou) vedľa
        # priečinka bota vnútri spoločného priečinka.
        spaced = Path(self.tmp.name) / "spotify widget"
        spaced.mkdir()
        (spaced / "server.py").write_text("", encoding="utf-8")
        (self.widget_dir / "server.py").unlink()
        self.assertEqual(self.manager.find_dir("spotify"), spaced)

    # ---------------------------------------------------------- beh
    def test_start_stop_and_child_env(self):
        with mock.patch.dict(os.environ, {"KICK_ACCESS_TOKEN": "tajne"}):
            ok, _ = self.manager.start("spotify")
        self.assertTrue(ok)
        self.assertTrue(self.wait_state("running"))
        # počkaj, kým widget naozaj odpovedá (ready), nielen že proces žije
        deadline = time.time() + 10
        while time.time() < deadline and \
                not self.manager._states["spotify"].ready:
            time.sleep(0.1)
        self.assertTrue(self.manager._states["spotify"].ready)
        # druhý start nespustí druhú kópiu
        ok, message = self.manager.start("spotify")
        self.assertTrue(ok)
        self.assertIn("už beží", message)
        env = json.loads((self.widget_dir / "env.json").read_text())
        self.assertNotIn("KICK_ACCESS_TOKEN", env)
        self.assertEqual(env.get("N1GHT_WIDGET_NO_BROWSER"), "1")
        ok, _ = self.manager.stop("spotify")
        self.assertTrue(ok)
        self.assertTrue(self.wait_state("stopped"))

    def test_autostart_only_when_enabled(self):
        self.settings["spotify"]["autostart"] = False
        self.manager.start_autostart()
        time.sleep(0.3)
        self.assertEqual(self.manager.status()["spotify"]["state"], "stopped")
        self.settings["spotify"]["autostart"] = True
        self.manager.start_autostart()
        self.assertTrue(self.wait_state("running"))

    def test_external_widget_not_duplicated_and_adopted(self):
        # Widget spustený mimo bota (ako cez start-windows.bat)
        class H(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_GET(self):
                body = json.dumps(
                    {"connected": True, "has_credentials": True}).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        external = ThreadingHTTPServer(("127.0.0.1", self.port), H)
        threading.Thread(target=external.serve_forever, daemon=True).start()
        try:
            ok, message = self.manager.start("spotify")
            self.assertTrue(ok)
            self.assertIn("mimo bota", message)
            self.assertEqual(self.manager.status()["spotify"]["state"],
                             "external")
            self.assertIsNone(self.manager._states["spotify"].process)
            # Zastavenie v dashboarde externý widget nezabije, len
            # vypne dohľad bota; opätovné spustenie dohľad obnoví.
            ok, message = self.manager.stop("spotify")
            self.assertTrue(ok)
            self.assertIn("mimo bota", message)
            self.assertEqual(self.manager.status()["spotify"]["state"],
                             "external")
            ok, _ = self.manager.start("spotify")
            self.assertTrue(ok)
        finally:
            external.shutdown()
            external.server_close()
        # Keď externý widget spadne, bot ho spustí sám
        self.assertTrue(self.wait_state("running"))
        self.assertIsNotNone(self.manager._states["spotify"].process)

    def test_crash_restart_cap(self):
        (self.widget_dir / "server.py").write_text(
            "print('padam', flush=True)\nraise SystemExit(1)\n",
            encoding="utf-8")
        self.manager = self.make_manager(max_restarts=2)
        ok, _ = self.manager.start("spotify")
        self.assertTrue(ok)
        deadline = time.time() + 10
        while time.time() < deadline:
            if not self.manager._states["spotify"].desired:
                break
            time.sleep(0.1)
        self.assertFalse(self.manager._states["spotify"].desired)
        self.assertIn("padá", self.manager._states["spotify"].last_error)
        self.assertTrue(any("reštart" in line for line in self.logs))

    def test_missing_python_when_frozen(self):
        with mock.patch.object(widgets_module.sys, "frozen", True,
                               create=True), \
                mock.patch.object(widgets_module.shutil, "which",
                                  return_value=None):
            ok, message = self.manager.start("spotify")
        self.assertFalse(ok)
        self.assertIn("Python", message)


if __name__ == "__main__":
    unittest.main()
