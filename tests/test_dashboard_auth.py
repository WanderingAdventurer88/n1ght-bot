"""Testy prihlasovania do dashboardu (server režim) a PWA súborov."""
import http.client
import json
import os
import socket
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock

from n1ght_stream_bot import auth, secrets_store
from n1ght_stream_bot.dashboard import make_handler
from n1ght_stream_bot.widgets import WidgetManager
from _ensure_icons import ensure_icons

ensure_icons()


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


class FakeBot:
    """Minimálny bot pre dashboard handler (bez platforiem)."""

    def __init__(self):
        self.logs = []
        self.config = {"platforms": {}}
        self.adapters = {}
        self.widgets = WidgetManager(on_log=self.log,
                                     settings_provider=lambda: {},
                                     enabled=False)
        self.tunnel = mock.Mock()
        self.tunnel.status.return_value = {"running": False}

    def log(self, text):
        self.logs.append(text)

    def status(self):
        return {"platforms": {}, "interactive": {},
                "widgets": self.widgets.status(), "logs": self.logs}

    def reload_config(self):
        pass

    def enable_platform(self, platform):
        return False


class DashboardAuthTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env_path = Path(self.tmp.name) / ".env"
        self._old_env_path = secrets_store.ENV_PATH
        secrets_store.ENV_PATH = self.env_path
        self._saved = {key: os.environ.get(key) for key in (
            "N1GHT_SERVER_MODE", "DASHBOARD_PASSWORD",
            "DASHBOARD_PASSWORD_HASH", "DASHBOARD_SESSION_SECRET")}
        for key in self._saved:
            os.environ.pop(key, None)
        os.environ["N1GHT_SERVER_MODE"] = "1"
        auth._failures.clear()
        # /api/config nesmie v teste prepísať skutočný config.json.
        patcher = mock.patch("n1ght_stream_bot.dashboard.save_config")
        patcher.start()
        self.addCleanup(patcher.stop)
        patcher = mock.patch(
            "n1ght_stream_bot.dashboard.load_config",
            return_value={"app": {"language": "sk"}})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.bot = FakeBot()
        self.port = free_port()
        self.server = ThreadingHTTPServer(("127.0.0.1", self.port),
                                          make_handler(self.bot))
        threading.Thread(target=self.server.serve_forever,
                         daemon=True).start()

    def tearDown(self):
        self.server.shutdown()
        secrets_store.ENV_PATH = self._old_env_path
        for key, value in self._saved.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
        self.tmp.cleanup()

    def request(self, method, path, body=None, headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port,
                                          timeout=10)
        payload = json.dumps(body) if body is not None else None
        all_headers = {"Content-Type": "application/json"}
        all_headers.update(headers or {})
        conn.request(method, path, body=payload, headers=all_headers)
        response = conn.getresponse()
        data = response.read()
        conn.close()
        return response.status, dict(response.getheaders()), data

    def setup_password(self, password="tajne-heslo-123"):
        code = auth.ensure_setup_code()
        self.assertTrue(code)
        status, headers, _ = self.request(
            "POST", "/api/setup-password",
            {"code": code, "password": password, "password2": password})
        self.assertEqual(status, 200)
        return headers["Set-Cookie"].split(";")[0]

    def test_dashboard_locked_until_password_created(self):
        status, headers, _ = self.request("GET", "/")
        self.assertEqual(status, 302)
        self.assertEqual(headers["Location"], "/login")
        status, _, data = self.request("GET", "/api/status")
        self.assertEqual(status, 401)
        status, _, data = self.request("GET", "/login")
        self.assertEqual(status, 200)
        self.assertIn("setup kód".encode(), data.lower())

    def test_setup_code_and_login_flow(self):
        status, _, _ = self.request(
            "POST", "/api/setup-password",
            {"code": "ZLY-KOD", "password": "tajne-heslo-123",
             "password2": "tajne-heslo-123"})
        self.assertEqual(status, 401)
        cookie = self.setup_password()
        # Heslo je uložené len ako hash, setup kód zmizol.
        env_text = self.env_path.read_text(encoding="utf-8")
        self.assertIn("DASHBOARD_PASSWORD_HASH=pbkdf2$", env_text)
        self.assertNotIn("tajne-heslo-123", env_text)
        self.assertFalse((Path(self.tmp.name)
                          / "dashboard-setup-code.txt").exists())
        status, _, _ = self.request("GET", "/api/status",
                                    headers={"Cookie": cookie})
        self.assertEqual(status, 200)
        # Zlé heslo neprejde, dobré áno.
        status, _, _ = self.request("POST", "/api/login",
                                    {"password": "zle"})
        self.assertEqual(status, 401)
        status, headers, _ = self.request(
            "POST", "/api/login", {"password": "tajne-heslo-123"})
        self.assertEqual(status, 200)
        self.assertIn("HttpOnly", headers["Set-Cookie"])
        self.assertIn("SameSite=Lax", headers["Set-Cookie"])

    def test_post_api_requires_csrf_header(self):
        cookie = self.setup_password()
        status, _, _ = self.request("POST", "/api/config", {},
                                    headers={"Cookie": cookie})
        self.assertEqual(status, 403)
        status, _, _ = self.request(
            "POST", "/api/config", {},
            headers={"Cookie": cookie, "X-N1GHT-Dashboard": "1"})
        self.assertEqual(status, 200)

    def test_webhook_stays_public_but_signature_checked(self):
        self.setup_password()
        status, _, data = self.request("POST", "/webhook/kick", {},
                                       headers={"Kick-Event-Type": "x"})
        self.assertEqual(status, 401)
        self.assertIn(b"invalid signature", data)

    def test_change_password_rotates_session(self):
        cookie = self.setup_password()
        status, headers, _ = self.request(
            "POST", "/api/change-password",
            {"current": "tajne-heslo-123", "password": "nove-heslo-456",
             "password2": "nove-heslo-456"},
            headers={"Cookie": cookie, "X-N1GHT-Dashboard": "1"})
        self.assertEqual(status, 200)
        status, _, _ = self.request("GET", "/api/status",
                                    headers={"Cookie": cookie})
        self.assertEqual(status, 401)  # stará session už neplatí
        new_cookie = headers["Set-Cookie"].split(";")[0]
        status, _, _ = self.request("GET", "/api/status",
                                    headers={"Cookie": new_cookie})
        self.assertEqual(status, 200)

    def test_login_rate_limit(self):
        self.setup_password()
        for _ in range(5):
            self.request("POST", "/api/login", {"password": "zle"})
        status, _, _ = self.request(
            "POST", "/api/login", {"password": "tajne-heslo-123"})
        self.assertEqual(status, 429)

    def test_pwa_files_public(self):
        for path in ("/manifest.webmanifest", "/sw.js", "/icon-192.png",
                     "/icon-512.png", "/icon-maskable-512.png"):
            status, _, data = self.request("GET", path)
            self.assertEqual(status, 200, path)
            self.assertTrue(data, path)

    def test_widgets_disabled_in_server_mode(self):
        status = self.bot.widgets.status()
        self.assertEqual(status["spotify"]["state"], "disabled")
        ok, message = self.bot.widgets.start("spotify")
        self.assertFalse(ok)
        self.assertIn("server režime", message)
        self.bot.widgets.start_autostart()  # nesmie spadnúť ani spustiť


class LocalModeTest(unittest.TestCase):
    """Desktop bez hesla: dashboard zostáva otvorený ako doteraz."""

    def test_auth_not_required_locally(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            for key in ("N1GHT_SERVER_MODE", "DASHBOARD_PASSWORD",
                        "DASHBOARD_PASSWORD_HASH"):
                os.environ.pop(key, None)
            self.assertFalse(auth.auth_required())


if __name__ == "__main__":
    unittest.main()
