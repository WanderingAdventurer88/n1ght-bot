"""Testy Setup obrazovky, OAuth flow a overenia Kick webhook podpisu."""
import os
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from n1ght_stream_bot import oauth, secrets_store

TEST_PUBLIC_KEY = """-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAw9j22hKxZZVp35jPUaTQ
8k+d7GfDLNCYBd1gkJ1izjmM7V/PNjqurjjeLj1+zYFdG61RnzDft5OWyCBOUizM
RWMDcz5Yvk8h0LtHSPavap57aWiXp2zTXgMymZu9FXTfZonAV+YXHnkY5RXwS0c8
2ZAEk3Yf2qP/eCCzz0OkSePGG+uwCxBa/9zj02ZAg1pcf8HGUzDu6aFYqYQRdlT5
e7PHXdGPWZ/IWK3eDdeL6X/yx85dR7Z+53B8ziHSpcIi0o84BwE8bv5Kv5sszsGd
sWuv9gOzYemaM5CtSwJ0/iVeANYRpae+rzTxln4X8fTh8c9q7nB+NzY7BAtmnPfU
owIDAQAB
-----END PUBLIC KEY-----"""
# Podpis správy 'msg-123.2026-12-27T00:00:00Z.{"hello":"world"}' testovacím kľúčom
TEST_SIGNATURE = ("ncamlksT3/6wVt0pwuv0BpAMeX3ZII/GNqKemcuUjShnL/uv1a4loL/egY0dIDjtE7IPL48AaYbvEalpPvMFgE+"
                  "D76Ewm3Ukr8botMgXFDXIjeaAJMiP5WBvtZIzrfHoshs+hP35cAxhxYEsWXbSAgYXl0oInITLS1D58yo/6s+"
                  "R9mq3Tbljfe9G6fvs5/8CFMtqJjxEdXQmtk8ERHG2v1Fe9S9Ml6x/26ZQ+AUQoTmkYR2EloYT8EiRBauS0J"
                  "zkwJ4OHO6JkRYXBPKJqiw3iwEsyKCcGe/wZb+OWeKL96b6G8s48f41zcv9Naj0oUapcWVQOV2fGi8KG39J"
                  "CN70Sg==")
TEST_MESSAGE = b'msg-123.2026-12-27T00:00:00Z.{"hello":"world"}'


class SecretsStoreTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / ".env"
        self.env_patch = mock.patch.dict(os.environ, {}, clear=False)
        self.env_patch.start()

    def tearDown(self):
        self.env_patch.stop()
        self.tmp.cleanup()

    def test_save_and_read_roundtrip(self):
        secrets_store.save_values({"KICK_CLIENT_ID": "abc", "KICK_CLIENT_SECRET": "s3cr3t"},
                                  path=self.path)
        values = secrets_store.read_env_file(self.path)
        self.assertEqual(values["KICK_CLIENT_ID"], "abc")
        self.assertEqual(os.environ["KICK_CLIENT_SECRET"], "s3cr3t")
        secrets_store.save_values({"KICK_CLIENT_SECRET": ""}, path=self.path)
        self.assertNotIn("KICK_CLIENT_SECRET", secrets_store.read_env_file(self.path))

    def test_setup_status_never_leaks_secrets(self):
        os.environ["KICK_CLIENT_SECRET"] = "s3cr3t"
        os.environ["KICK_CLIENT_ID"] = "abc"
        os.environ["NGROK_AUTHTOKEN"] = "ngrok-secret"
        os.environ["NGROK_STATIC_DOMAIN"] = "nieco.ngrok-free.app"
        status = secrets_store.setup_status()
        fields = {f["key"]: f for f in status["fields"]}
        self.assertTrue(fields["KICK_CLIENT_SECRET"]["set"])
        self.assertEqual(fields["KICK_CLIENT_SECRET"]["value"], "")
        self.assertEqual(fields["KICK_CLIENT_ID"]["value"], "abc")
        self.assertTrue(fields["NGROK_AUTHTOKEN"]["set"])
        self.assertEqual(fields["NGROK_AUTHTOKEN"]["value"], "")
        self.assertEqual(fields["NGROK_STATIC_DOMAIN"]["value"],
                         "nieco.ngrok-free.app")
        self.assertNotIn("s3cr3t", str(status))
        self.assertNotIn("ngrok-secret", str(status))


class OAuthUrlTest(unittest.TestCase):
    def test_kick_url_has_pkce_and_redirect(self):
        with mock.patch.dict(os.environ, {"KICK_CLIENT_ID": "cid",
                                          "NGROK_STATIC_DOMAIN": "",
                                          "KICK_PUBLIC_URL": ""}):
            url, error = oauth.authorize_url("kick")
        self.assertEqual(error, "")
        self.assertIn("id.kick.com/oauth/authorize", url)
        self.assertIn("code_challenge_method=S256", url)
        self.assertIn("127.0.0.1%3A8765%2Foauth%2Fkick", url)

    def test_twitch_redirect_uses_ngrok_domain(self):
        with mock.patch.dict(os.environ, {
                "TWITCH_CLIENT_ID": "cid",
                "NGROK_STATIC_DOMAIN": "example.ngrok-free.dev",
                "KICK_PUBLIC_URL": ""}):
            self.assertEqual(
                oauth.redirect_uri("twitch"),
                "https://example.ngrok-free.dev/oauth/twitch")
            url, error = oauth.authorize_url("twitch")
        self.assertEqual(error, "")
        self.assertIn("id.twitch.tv/oauth2/authorize", url)
        self.assertIn(
            "redirect_uri=https%3A%2F%2Fexample"
            ".ngrok-free.dev%2Foauth%2Ftwitch", url)
        self.assertIn("code_challenge_method=S256", url)

    def test_all_platforms_use_public_redirect_when_configured(self):
        with mock.patch.dict(os.environ, {
                "NGROK_STATIC_DOMAIN": "nieco.ngrok-free.app",
                "KICK_PUBLIC_URL": ""}):
            self.assertEqual(oauth.redirect_uris(), {
                "kick": "https://nieco.ngrok-free.app/oauth/kick",
                "twitch": "https://nieco.ngrok-free.app/oauth/twitch",
                "youtube": "https://nieco.ngrok-free.app/oauth/youtube",
            })
            self.assertTrue(oauth.uses_public_redirect())

    def test_redirect_falls_back_to_localhost_without_public_domain(self):
        with mock.patch.dict(os.environ, {"NGROK_STATIC_DOMAIN": "",
                                          "KICK_PUBLIC_URL": ""}):
            self.assertEqual(oauth.redirect_uri("kick"),
                             "http://127.0.0.1:8765/oauth/kick")
            # Twitch odmieta 127.0.0.1, literálne localhost prijíma.
            self.assertEqual(oauth.redirect_uri("twitch"),
                             "http://localhost:8765/oauth/twitch")
            self.assertEqual(oauth.redirect_uri("youtube"),
                             "http://127.0.0.1:8765/oauth/youtube")
            self.assertFalse(oauth.uses_public_redirect())

    def test_public_base_url_ignores_ephemeral_and_http_urls(self):
        for raw in ("https://abc-def.trycloudflare.com",
                    "http://nieco.ngrok-free.app",
                    "https://user:heslo@nieco.ngrok-free.app"):
            with mock.patch.dict(os.environ, {"NGROK_STATIC_DOMAIN": "",
                                              "KICK_PUBLIC_URL": raw}):
                self.assertEqual(oauth.public_base_url(), "", raw)
        with mock.patch.dict(os.environ, {
                "NGROK_STATIC_DOMAIN": "",
                "KICK_PUBLIC_URL": "https://bot.example.com/webhook/kick"}):
            self.assertEqual(oauth.public_base_url(),
                             "https://bot.example.com")

    def test_exchange_uses_redirect_uri_stored_with_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            env_path = Path(tmp) / ".env"
            with mock.patch.dict(os.environ, {
                    "TWITCH_CLIENT_ID": "cid",
                    "TWITCH_CLIENT_SECRET": "sec",
                    "NGROK_STATIC_DOMAIN": "nieco.ngrok-free.dev",
                    "KICK_PUBLIC_URL": ""}), \
                 mock.patch.object(secrets_store, "ENV_PATH", env_path), \
                 mock.patch.object(oauth, "_after_connect"), \
                 mock.patch.object(oauth, "request_json", return_value=(
                     200, {"access_token": "at", "refresh_token": "rt",
                           "expires_in": 3600})) as req:
                url, _ = oauth.authorize_url("twitch")
                state = url.split("state=")[1]
                # Nastavenie tunela sa medzitým zmení – výmena kódu musí
                # aj tak poslať presne tú redirect URI z autorizácie.
                os.environ["NGROK_STATIC_DOMAIN"] = "ina.ngrok-free.dev"
                ok, _ = oauth.exchange_code("twitch", "code123", state)
                self.assertTrue(ok)
                # State je jednorazový.
                ok, _ = oauth.exchange_code("twitch", "code123", state)
                self.assertFalse(ok)
            form = req.call_args.kwargs["form"]
            self.assertEqual(form["redirect_uri"],
                             "https://nieco.ngrok-free.dev/oauth/twitch")
            self.assertIn("code_verifier", form)
            self.assertEqual(form["client_secret"], "sec")

    def test_missing_client_id_gives_human_error(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            url, error = oauth.authorize_url("twitch")
        self.assertEqual(url, "")
        self.assertIn("Client ID", error)

    def test_exchange_code_stores_tokens(self):
        with tempfile.TemporaryDirectory() as tmp:
            env_path = Path(tmp) / ".env"
            with mock.patch.dict(os.environ, {"KICK_CLIENT_ID": "cid",
                                              "KICK_CLIENT_SECRET": "sec"}), \
                 mock.patch.object(secrets_store, "ENV_PATH", env_path), \
                 mock.patch.object(oauth, "request_json", side_effect=[
                     (200, {"access_token": "at", "refresh_token": "rt",
                            "expires_in": 3600}),
                     # pripojený účet je bot účet – jeho ID nie je kanál
                     (200, {"data": [{"user_id": 999, "name": "BotN1GHT"}]}),
                     # ID kanála jaynight98 podľa slugu
                     (200, {"data": [{"broadcaster_user_id": 12345,
                                      "slug": "jaynight98"}]}),
                 ]) as req:
                url, _ = oauth.authorize_url("kick")
                state = url.split("state=")[1]
                ok, _ = oauth.exchange_code("kick", "code123", state)
                self.assertTrue(ok)
                self.assertEqual(os.environ["KICK_ACCESS_TOKEN"], "at")
                self.assertEqual(os.environ["KICK_REFRESH_TOKEN"], "rt")
                self.assertEqual(os.environ["KICK_CONNECTED_USER_ID"], "999")
                self.assertEqual(os.environ["KICK_BROADCASTER_USER_ID"], "12345")
            form = req.call_args_list[0].kwargs["form"]
            self.assertEqual(form["grant_type"], "authorization_code")
            self.assertIn("code_verifier", form)

    def test_exchange_rejects_unknown_state(self):
        ok, _ = oauth.exchange_code("kick", "code", "neznamy-state")
        self.assertFalse(ok)

    def test_refresh_token(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.dict(os.environ, {"TWITCH_CLIENT_ID": "cid",
                                              "TWITCH_CLIENT_SECRET": "sec",
                                              "TWITCH_REFRESH_TOKEN": "old"}), \
                 mock.patch.object(secrets_store, "ENV_PATH", Path(tmp) / ".env"), \
                 mock.patch.object(oauth, "request_json",
                                   return_value=(200, {"access_token": "new",
                                                       "refresh_token": "new-rt",
                                                       "expires_in": 3600})):
                self.assertTrue(oauth.refresh_token("twitch"))
                self.assertEqual(os.environ["TWITCH_ACCESS_TOKEN"], "new")


class KickSignatureTest(unittest.TestCase):
    def test_parse_and_verify_valid_signature(self):
        key = oauth.parse_rsa_public_key(TEST_PUBLIC_KEY)
        self.assertTrue(oauth.verify_rsa_sha256(key, TEST_MESSAGE, TEST_SIGNATURE))

    def test_rejects_tampered_message(self):
        key = oauth.parse_rsa_public_key(TEST_PUBLIC_KEY)
        self.assertFalse(oauth.verify_rsa_sha256(key, TEST_MESSAGE + b"x", TEST_SIGNATURE))
        self.assertFalse(oauth.verify_rsa_sha256(key, TEST_MESSAGE, "AAAA"))

    def test_webhook_headers(self):
        headers = {"Kick-Event-Signature": TEST_SIGNATURE,
                   "Kick-Event-Message-Id": "msg-123",
                   "Kick-Event-Message-Timestamp": "2026-12-27T00:00:00Z"}
        with mock.patch.dict(os.environ, {}, clear=True), \
             mock.patch.object(oauth, "_kick_public_key",
                               return_value=oauth.parse_rsa_public_key(TEST_PUBLIC_KEY)):
            self.assertTrue(oauth.verify_kick_webhook(headers, b'{"hello":"world"}'))
            self.assertFalse(oauth.verify_kick_webhook(headers, b'{"hello":"hacker"}'))
            self.assertFalse(oauth.verify_kick_webhook({}, b"{}"))


class FakeTunnelProcess:
    def __init__(self, lines, returncode=None):
        self.stdout = iter(lines)
        self.returncode = returncode
        self.terminated = False

    def poll(self):
        return self.returncode

    def terminate(self):
        self.terminated = True
        self.returncode = 0

    def kill(self):
        self.returncode = -9

    def wait(self, timeout=None):
        return self.returncode


class TunnelManagerTest(unittest.TestCase):
    def _start_with_fake_process(self, manager, process):
        real_sleep = time.sleep
        with mock.patch.object(oauth.subprocess, "Popen",
                               return_value=process) as popen, \
             mock.patch.object(oauth.time, "sleep",
                               side_effect=lambda _: real_sleep(0.01)):
            ok, message = manager.start()
        return ok, message, popen

    def test_normalize_ngrok_domain(self):
        self.assertEqual(
            oauth.normalize_ngrok_domain("Nieco.NGROK-FREE.app"),
            "nieco.ngrok-free.app")
        self.assertEqual(
            oauth.normalize_ngrok_domain(
                "https://nieco.ngrok-free.dev/webhook/kick"),
            "nieco.ngrok-free.dev")
        self.assertEqual(oauth.normalize_ngrok_domain("nie je doména"), "")
        self.assertEqual(oauth.normalize_ngrok_domain("localhost"), "")

    def test_ngrok_static_domain_uses_env_authtoken(self):
        process = FakeTunnelProcess([
            'lvl=info msg="started tunnel" '
            'url=https://nieco.ngrok-free.app addr=http://localhost:8765\n'])
        manager = oauth.TunnelManager()
        with mock.patch.dict(os.environ, {
                "NGROK_STATIC_DOMAIN":
                    "https://nieco.ngrok-free.app/webhook/kick",
                "NGROK_AUTHTOKEN": "ngrok-secret"}), \
             mock.patch.object(oauth.TunnelManager, "_find_binary",
                               return_value="ngrok"), \
             mock.patch.object(secrets_store, "save_values") as save:
            ok, message, popen = self._start_with_fake_process(manager, process)
        self.assertTrue(ok, message)
        command = popen.call_args.args[0]
        self.assertEqual(command, ["ngrok", "http",
                                   "--url=nieco.ngrok-free.app", "8765",
                                   "--log", "stdout"])
        self.assertNotIn("ngrok-secret", " ".join(command))
        self.assertNotIn("ngrok-secret", message)
        self.assertEqual(popen.call_args.kwargs["env"]["NGROK_AUTHTOKEN"],
                         "ngrok-secret")
        save.assert_called_once_with({
            "KICK_PUBLIC_URL": "https://nieco.ngrok-free.app",
            "NGROK_STATIC_DOMAIN": "nieco.ngrok-free.app"})
        self.assertEqual(manager.provider, "ngrok")

    def test_ngrok_missing_binary_gives_install_instructions(self):
        manager = oauth.TunnelManager()
        with mock.patch.dict(os.environ, {
                "NGROK_STATIC_DOMAIN": "nieco.ngrok-free.app",
                "NGROK_AUTHTOKEN": "ngrok-secret"}), \
             mock.patch.object(oauth.TunnelManager, "_find_binary",
                               return_value=None):
            ok, message = manager.start()
        self.assertFalse(ok)
        self.assertIn("winget install ngrok -s msstore", message)
        self.assertIn("vymaž pole ngrok statická doména", message)

    def test_ngrok_missing_authtoken(self):
        manager = oauth.TunnelManager()
        with mock.patch.dict(os.environ, {
                "NGROK_STATIC_DOMAIN": "nieco.ngrok-free.app",
                "NGROK_AUTHTOKEN": ""}), \
             mock.patch.object(oauth.TunnelManager, "_find_binary",
                               return_value="ngrok"):
            ok, message = manager.start()
        self.assertFalse(ok)
        self.assertIn("Chýba ngrok authtoken", message)

    def test_cloudflared_fallback_without_ngrok_domain(self):
        process = FakeTunnelProcess([
            "https://abc-def.trycloudflare.com\n"])
        manager = oauth.TunnelManager()
        with mock.patch.dict(os.environ, {"NGROK_STATIC_DOMAIN": ""}), \
             mock.patch.object(oauth.TunnelManager, "_find_binary",
                               return_value="cloudflared"), \
             mock.patch.object(secrets_store, "save_values") as save:
            ok, message, popen = self._start_with_fake_process(manager, process)
        self.assertTrue(ok, message)
        self.assertEqual(popen.call_args.args[0], [
            "cloudflared", "tunnel", "--url", "http://127.0.0.1:8765"])
        save.assert_called_once_with(
            {"KICK_PUBLIC_URL": "https://abc-def.trycloudflare.com"})
        self.assertEqual(manager.provider, "cloudflared")


class YouTubeAutoChatTest(unittest.TestCase):
    def test_find_live_chat_id(self):
        from n1ght_stream_bot.adapters import YouTubeAdapter
        adapter = YouTubeAdapter(lambda m: None, lambda *a: None)
        with mock.patch.dict(os.environ, {"YOUTUBE_ACCESS_TOKEN": "tok"}), \
             mock.patch("n1ght_stream_bot.adapters.request_json",
                        return_value=(200, {"items": [
                            {"snippet": {"liveChatId": "chat42"}}]})):
            self.assertEqual(adapter.find_live_chat_id(), "chat42")


if __name__ == "__main__":
    unittest.main()
