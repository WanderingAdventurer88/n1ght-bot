"""Testy Windows autostartu: tunel sám po štarte, vypnutie, skripty."""
import copy
import http.client
import json
import socket
import threading
import unittest
from collections import deque
from pathlib import Path
from unittest import mock

from http.server import ThreadingHTTPServer

from n1ght_stream_bot import bot as bot_module
from n1ght_stream_bot.config import DEFAULT_CONFIG, load_config
from n1ght_stream_bot.dashboard import make_handler

ROOT = Path(__file__).resolve().parent.parent


def make_bot():
    bot = bot_module.N1ghtStreamBot.__new__(bot_module.N1ghtStreamBot)
    bot.config = copy.deepcopy(DEFAULT_CONFIG)
    bot.logs = deque(maxlen=200)
    bot.adapters = {}
    bot.interactive = mock.Mock()
    bot._stop = threading.Event()
    bot.tunnel = mock.Mock()
    bot.tunnel.status.return_value = {"running": False}
    bot._rebuild_engines()
    return bot


class TunnelAutostartTest(unittest.TestCase):
    def test_default_autostart_on(self):
        config = load_config(ROOT / "neexistuje-config.json")
        self.assertTrue(config["tunnel"]["autostart"])

    def test_set_tunnel_settings_saves_and_starts(self):
        bot = make_bot()
        bot.config["tunnel"]["autostart"] = False
        with mock.patch.object(bot_module, "save_config") as save, \
                mock.patch.object(bot, "_start_tunnel_now") as start:
            ok, _ = bot.set_tunnel_settings(True)
        self.assertTrue(ok)
        self.assertTrue(bot.tunnel_autostart())
        save.assert_called_once()
        # štart beží na pozadí – počkáme na vlákno
        for _ in range(50):
            if start.called:
                break
            threading.Event().wait(0.02)
        start.assert_called_once()

    def test_turning_off_does_not_stop_running_tunnel(self):
        bot = make_bot()
        with mock.patch.object(bot_module, "save_config"):
            ok, message = bot.set_tunnel_settings(False)
        self.assertTrue(ok)
        self.assertFalse(bot.tunnel_autostart())
        bot.tunnel.stop.assert_not_called()
        self.assertIn("vypnuté", message)

    def test_supervisor_waits_when_autostart_off(self):
        bot = make_bot()
        bot.config["tunnel"]["autostart"] = False

        def stop_soon():
            threading.Event().wait(0.2)
            bot._stop.set()

        threading.Thread(target=stop_soon, daemon=True).start()
        with mock.patch.object(bot_module, "env", return_value="x"):
            bot._tunnel_supervisor()
        bot.tunnel.start.assert_not_called()

    def test_supervisor_starts_tunnel_when_configured(self):
        bot = make_bot()
        bot.tunnel.start.side_effect = lambda: (
            bot._stop.set(), (True, "Tunel beží"))[1]
        with mock.patch.object(bot_module, "env", return_value="x"):
            bot._tunnel_supervisor()
        bot.tunnel.start.assert_called_once()


class ShutdownEndpointTest(unittest.TestCase):
    def setUp(self):
        self.bot = make_bot()
        self.bot.widgets = mock.Mock()
        self.bot.widgets.status.return_value = {}
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            self.port = sock.getsockname()[1]
        self.server = ThreadingHTTPServer(
            ("127.0.0.1", self.port), make_handler(self.bot))
        threading.Thread(target=self.server.serve_forever,
                         daemon=True).start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def post_shutdown(self, headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port,
                                          timeout=5)
        conn.request("POST", "/api/shutdown", body="{}",
                     headers={"Content-Type": "application/json",
                              "X-N1GHT-Dashboard": "1",
                              **(headers or {})})
        response = conn.getresponse()
        data = json.loads(response.read())
        conn.close()
        return response.status, data

    def test_local_shutdown_ok(self):
        status, data = self.post_shutdown()
        self.assertEqual(status, 200)
        self.assertTrue(data["ok"])

    def test_shutdown_via_tunnel_rejected(self):
        # ngrok pridáva X-Forwarded-For – cez tunel sa bot vypnúť nesmie
        # (bez prihlásenia heslom rovno 401; prihlásenému mobilu 403
        # kryje test_mobile_control).
        status, _ = self.post_shutdown(
            {"X-Forwarded-For": "203.0.113.7"})
        self.assertEqual(status, 401)


class WindowsScriptsTest(unittest.TestCase):
    def test_scripts_exist_and_use_crlf(self):
        for name in ("start-windows.bat", "stop-windows.bat",
                     "stop-windows.ps1", "install-autostart.bat",
                     "install-autostart.ps1",
                     "uninstall-autostart.bat",
                     "uninstall-autostart.ps1"):
            data = (ROOT / name).read_bytes()
            self.assertIn(b"\r\n", data, name)
            # ASCII only – cmd/PowerShell 5.1 by diakritiku rozbili
            data.decode("ascii")

    def test_start_uses_pythonw_hidden(self):
        text = (ROOT / "start-windows.bat").read_text()
        self.assertIn("pythonw", text)
        self.assertIn('start "" pythonw', text)

    def test_install_creates_startup_and_desktop_shortcuts(self):
        text = (ROOT / "install-autostart.ps1").read_text()
        self.assertIn("GetFolderPath('Startup')", text)
        self.assertIn("GetFolderPath('Desktop')", text)
        self.assertIn("--no-browser", text)
        self.assertIn("--app=http://127.0.0.1:8765", text)


if __name__ == "__main__":
    unittest.main()
