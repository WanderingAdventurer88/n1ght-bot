"""Testy zabudovaného Spotify widgetu (jedna inštalácia, 1.7.0)."""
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
    def test_find_dir_is_always_inside_bot_folder(self):
        # Jedna inštalácia: priečinok widgetu je v priečinku bota,
        # vznikne sám a netreba nič sťahovať ani nastavovať cestu.
        self.assertEqual(self.manager.find_dir("spotify"),
                         self.bot_dir / "spotify-widget")
        self.assertTrue((self.bot_dir / "spotify-widget").is_dir())
        for name in ("sounds", "backgrounds", "backups", "logs"):
            self.assertTrue((self.bot_dir / name).is_dir(), name)

    def test_old_spotify_config_is_migrated(self):
        (self.widget_dir / "config.json").write_text(json.dumps(
            {"client_id": "x", "refresh_token": "y"}),
            encoding="utf-8")
        manager = self.make_manager()
        target = self.bot_dir / "spotify-widget" / "config.json"
        self.assertTrue(target.is_file())
        self.assertEqual(json.loads(target.read_text())["client_id"],
                         "x")
        manager.stop_all()

    def test_start_without_external_folder(self):
        (self.widget_dir / "server.py").unlink()
        status = self.manager.status()["spotify"]
        self.assertEqual(status["state"], "stopped")
        self.assertTrue(status["bundled"])
        ok, message = self.manager.start("spotify")
        self.assertTrue(ok)
        self.assertIn("zabudovaný", message)
        self.assertTrue(self.wait_state("running"))

    # ---------------------------------------------------------- beh
    def test_start_stop_bundled(self):
        ok, _ = self.manager.start("spotify")
        self.assertTrue(ok)
        self.assertTrue(self.wait_state("running"))
        self.assertTrue(self.manager._states["spotify"].ready)
        self.assertIsNone(self.manager._states["spotify"].process)
        ok, message = self.manager.start("spotify")
        self.assertTrue(ok)
        self.assertIn("už beží", message)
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
        self.assertIsNotNone(
            self.manager._states["spotify"].bundled_server)

    def test_bundled_needs_no_python_or_external_files(self):
        (self.widget_dir / "server.py").unlink()
        with mock.patch.object(widgets_module.sys, "frozen", True,
                               create=True), \
                mock.patch.object(widgets_module.shutil, "which",
                                  return_value=None):
            ok, message = self.manager.start("spotify")
        self.assertTrue(ok, message)
        self.assertTrue(self.wait_state("running"))
