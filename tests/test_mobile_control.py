"""Testy ovládania z mobilu: lokálne bez hesla, cez tunel s heslom."""
import http.client
import json
import os
import socket
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from n1ght_stream_bot import auth, qr, secrets_store
from n1ght_stream_bot.dashboard import make_handler
from n1ght_stream_bot.widgets import WidgetManager

REMOTE = {"Host": "example.ngrok-free.dev",
          "X-Forwarded-For": "203.0.113.7",
          "X-Forwarded-Proto": "https"}


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


class FakeBot:
    def __init__(self):
        self.logs = []
        self.config = {"platforms": {}}
        self.adapters = {}
        self.widgets = WidgetManager(on_log=self.log,
                                     settings_provider=lambda: {},
                                     enabled=False)
        self.tunnel = mock.Mock()
        self.tunnel.status.return_value = {
            "running": True,
            "url": "https://example.ngrok-free.dev"}
        giveaway = SimpleNamespace(
            battle_state=lambda arena, sound: {"winner": "TajnyVyherca"})
        self.interactive = SimpleNamespace(giveaway=giveaway)
        self.outro = SimpleNamespace(state=lambda: {"events": []})

    def log(self, text):
        self.logs.append(text)

    def status(self):
        return {"platforms": {}, "interactive": {},
                "widgets": self.widgets.status(), "logs": self.logs}

    def reload_config(self):
        pass

    def enable_platform(self, platform):
        return False


class MobileControlTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env_path = Path(self.tmp.name) / ".env"
        self._old_env_path = secrets_store.ENV_PATH
        secrets_store.ENV_PATH = self.env_path
        self._saved = {key: os.environ.get(key) for key in (
            "N1GHT_SERVER_MODE", "DASHBOARD_PASSWORD",
            "DASHBOARD_PASSWORD_HASH", "DASHBOARD_SESSION_SECRET",
            "NGROK_STATIC_DOMAIN")}
        for key in self._saved:
            os.environ.pop(key, None)
        os.environ["NGROK_STATIC_DOMAIN"] = \
            "example.ngrok-free.dev"
        auth._failures.clear()
        patcher = mock.patch("n1ght_stream_bot.dashboard.save_config")
        patcher.start()
        self.addCleanup(patcher.stop)
        patcher = mock.patch("n1ght_stream_bot.dashboard.load_config",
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
        all_headers = {"Content-Type": "application/json",
                       "X-N1GHT-Dashboard": "1"}
        all_headers.update(headers or {})
        conn.request(method, path, body=payload, headers=all_headers)
        response = conn.getresponse()
        data = response.read()
        conn.close()
        return response.status, dict(response.getheaders()), data

    def set_password_locally(self, password="mobilne-heslo-123"):
        status, _, data = self.request(
            "POST", "/api/change-password",
            {"current": "", "password": password, "password2": password})
        self.assertEqual(status, 200, data)

    def login_remote(self, password="mobilne-heslo-123"):
        status, headers, data = self.request(
            "POST", "/api/login", {"password": password},
            headers=REMOTE)
        self.assertEqual(status, 200, data)
        return headers["Set-Cookie"].split(";")[0], headers

    def test_local_without_password_and_remote_locked(self):
        status, _, _ = self.request("GET", "/")
        self.assertEqual(status, 200)
        status, headers, _ = self.request("GET", "/", headers=REMOTE)
        self.assertEqual(status, 302)
        self.assertEqual(headers["Location"], "/login")
        status, _, _ = self.request("GET", "/api/status", headers=REMOTE)
        self.assertEqual(status, 401)
        # Bez hesla sa z mobilu nedá ani prihlásiť, ani si ho nastaviť.
        status, _, data = self.request("GET", "/login", headers=REMOTE)
        self.assertEqual(status, 200)
        self.assertIn("Na počítači".encode(), data)
        status, _, _ = self.request(
            "POST", "/api/change-password",
            {"current": "", "password": "utocnikove-heslo",
             "password2": "utocnikove-heslo"}, headers=REMOTE)
        self.assertEqual(status, 401)
        self.assertFalse(auth.password_is_set())

    def test_password_set_on_pc_then_mobile_login(self):
        self.set_password_locally()
        # Na PC stále bez hesla, aj keď už je nastavené.
        status, _, _ = self.request("GET", "/api/status")
        self.assertEqual(status, 200)
        # Mobil: zlé heslo neprejde, dobré áno, cookie je Secure.
        status, _, _ = self.request(
            "POST", "/api/login", {"password": "zle"}, headers=REMOTE)
        self.assertEqual(status, 401)
        cookie, headers = self.login_remote()
        self.assertIn("Secure", headers["Set-Cookie"])
        self.assertIn("HttpOnly", headers["Set-Cookie"])
        status, _, data = self.request(
            "GET", "/api/status",
            headers={**REMOTE, "Cookie": cookie})
        self.assertEqual(status, 200)
        payload = json.loads(data)
        self.assertEqual(payload["mobile_url"],
                         "https://example.ngrok-free.dev/")
        self.assertTrue(payload["password_set"])

    def test_remote_limits_even_when_logged_in(self):
        self.set_password_locally()
        cookie, _ = self.login_remote()
        remote = {**REMOTE, "Cookie": cookie}
        # Scenár battle s výhercom sa cez tunel nevydáva vôbec.
        status, _, data = self.request(
            "GET", "/api/giveaway/battle-state", headers=remote)
        self.assertEqual(status, 403)
        self.assertNotIn(b"TajnyVyherca", data)
        status, _, data = self.request("GET", "/api/giveaway/battle-state")
        self.assertEqual(status, 200)
        self.assertIn(b"TajnyVyherca", data)
        # Setup s tokenmi a vypnutie bota len lokálne.
        status, _, _ = self.request(
            "POST", "/api/setup", {"values": {}}, headers=remote)
        self.assertEqual(status, 403)
        status, _, _ = self.request(
            "POST", "/api/shutdown", {}, headers=remote)
        self.assertEqual(status, 403)
        # Giveaway ovládanie z mobilu funguje (tu len neznáma akcia
        # prejde cez auth až k giveaway handleru).
        self.bot.interactive.giveaway.status = lambda: {}
        status, _, _ = self.request(
            "POST", "/api/giveaway/neznama", {}, headers=remote)
        self.assertEqual(status, 400)

    def test_csrf_header_required(self):
        self.set_password_locally()
        cookie, _ = self.login_remote()
        conn = http.client.HTTPConnection("127.0.0.1", self.port,
                                          timeout=10)
        conn.request("POST", "/api/config", body="{}",
                     headers={**REMOTE, "Cookie": cookie,
                              "Content-Type": "application/json"})
        response = conn.getresponse()
        response.read()
        conn.close()
        self.assertEqual(response.status, 403)

    def test_qr_endpoint(self):
        status, headers, data = self.request("GET", "/api/mobile/qr.svg")
        self.assertEqual(status, 200)
        self.assertIn("image/svg+xml", headers["Content-Type"])
        self.assertIn(b"<svg", data)
        status, _, _ = self.request("GET", "/api/mobile/qr.svg",
                                    headers=REMOTE)
        self.assertEqual(status, 401)
        status, _, data = self.request("GET", "/api/setup")
        self.assertEqual(
            json.loads(data)["mobile_url"],
            "https://example.ngrok-free.dev/")

    def test_forgotten_password_reset_locally(self):
        self.set_password_locally()
        cookie, _ = self.login_remote()
        # Lokálna zmena bez súčasného hesla; stará mobilná session padne.
        self.set_password_locally("nove-heslo-456")
        status, _, _ = self.request(
            "GET", "/api/status",
            headers={**REMOTE, "Cookie": cookie})
        self.assertEqual(status, 401)
        self.login_remote("nove-heslo-456")

    def test_webhook_and_oauth_unchanged(self):
        self.set_password_locally()
        status, _, data = self.request(
            "POST", "/webhook/kick", {},
            headers={**REMOTE, "Kick-Event-Type": "x"})
        self.assertEqual(status, 401)
        self.assertIn(b"invalid signature", data)


class QrTest(unittest.TestCase):
    def test_matrix_roundtrip_payload(self):
        text = "https://example.ngrok-free.dev/"
        matrix = qr.qr_matrix(text)
        size = len(matrix)
        self.assertEqual((size - 17) % 4, 0)
        # Finder vzory v rohoch.
        self.assertTrue(matrix[0][0] and matrix[0][6] and matrix[6][0])
        self.assertFalse(matrix[1][1])
        self.assertTrue(matrix[3][3])
        svg = qr.qr_svg(text)
        self.assertIn("<svg", svg)
        self.assertIn(f'viewBox="0 0 {size + 8} {size + 8}"', svg)

    def test_too_long_text(self):
        with self.assertRaises(ValueError):
            qr.qr_matrix("x" * 300)


class MobileUiTest(unittest.TestCase):
    def test_index_has_mobile_card_and_pwa(self):
        index = (Path(__file__).parent.parent / "static"
                 / "index.html").read_text(encoding="utf-8")
        for needle in ("Ovládanie z mobilu", "/api/mobile/qr.svg",
                       "beforeinstallprompt", "viewport-fit=cover",
                       "apple-mobile-web-app-capable", "quick-actions",
                       "gw-actions"):
            self.assertIn(needle, index)
        manifest = json.loads((Path(__file__).parent.parent / "static"
                               / "manifest.webmanifest")
                              .read_text(encoding="utf-8"))
        self.assertEqual(manifest["display"], "standalone")
        self.assertTrue(manifest["shortcuts"])


if __name__ == "__main__":
    unittest.main()
