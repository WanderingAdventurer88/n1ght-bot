"""Testy diagnostiky (health.py), refreshu po 401 a vnoreného widgetu."""
import base64
import copy
import os
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from n1ght_stream_bot import adapters, health, oauth, secrets_store
from n1ght_stream_bot.config import DEFAULT_CONFIG
from n1ght_stream_bot.sound_alerts import SoundAlertManager
from n1ght_stream_bot.widgets import WidgetManager, find_script_dir

FULL_SCOPES = oauth.TWITCH_SCOPES.split()


def fake_discord_token() -> str:
    first = base64.urlsafe_b64encode(
        b"123456789012345678").decode().rstrip("=")
    return f"{first}.mock01." + "x" * 30


class HealthTestCase(unittest.TestCase):
    def setUp(self):
        oauth._refresh_state.clear()
        self.addCleanup(oauth._refresh_state.clear)


class TwitchHealthTest(HealthTestCase):
    def test_missing_token(self):
        with mock.patch.dict(os.environ, {
                "TWITCH_ACCESS_TOKEN": "", "TWITCH_REFRESH_TOKEN": "",
                "TWITCH_TOKEN_SCOPES": ""}):
            result = health.twitch_token_health(
                http=lambda *a, **k: self.fail("bez tokenu sa nevolá API"))
        self.assertEqual(result["status"], "missing")
        self.assertFalse(result["has_clips_edit"])
        self.assertTrue(result["needs_reconnect"])
        self.assertTrue(any("clips:edit" in step
                            for step in result["steps"]))

    def test_invalid_token_401_and_no_leak(self):
        seen = {}

        def http(method, url, headers=None):
            seen["headers"] = headers
            return 401, {"status": 401, "message": "invalid access token"}

        with mock.patch.dict(os.environ, {
                "TWITCH_ACCESS_TOKEN": "tajny-access-token",
                "TWITCH_CLIENT_ID": "cid", "TWITCH_CLIENT_SECRET": "sec",
                "TWITCH_REFRESH_TOKEN": "tajny-refresh",
                "TWITCH_TOKEN_SCOPES": ""}):
            result = health.twitch_token_health(http=http)
        self.assertEqual(seen["headers"]["Authorization"],
                         "OAuth tajny-access-token")
        self.assertEqual(result["status"], "invalid")
        self.assertFalse(result["valid"])
        self.assertNotIn("tajny-access-token", str(result))
        self.assertNotIn("tajny-refresh", str(result))

    def test_valid_token_with_clips_edit(self):
        with mock.patch.dict(os.environ, {
                "TWITCH_ACCESS_TOKEN": "tok",
                "TWITCH_REFRESH_TOKEN": "rt"}):
            result = health.twitch_token_health(http=lambda *a, **k: (
                200, {"login": "botn1ght", "scopes": FULL_SCOPES,
                      "expires_in": 3600}))
        self.assertEqual(result["status"], "ok")
        self.assertTrue(result["has_clips_edit"])
        self.assertEqual(result["missing_scopes"], [])
        self.assertEqual(result["steps"], [])

    def test_valid_token_missing_clips_edit(self):
        scopes = [s for s in FULL_SCOPES if s != "clips:edit"]
        with mock.patch.dict(os.environ, {
                "TWITCH_ACCESS_TOKEN": "tok",
                "TWITCH_REFRESH_TOKEN": "rt"}):
            result = health.twitch_token_health(http=lambda *a, **k: (
                200, {"login": "botn1ght", "scopes": scopes,
                      "expires_in": 3600}))
        self.assertEqual(result["status"], "missing_scope")
        self.assertFalse(result["has_clips_edit"])
        self.assertIn("clips:edit", result["missing_scopes"])
        self.assertTrue(result["needs_reconnect"])
        self.assertIn("!clip", result["message"])

    def test_network_failure_is_unknown_not_invalid(self):
        with mock.patch.dict(os.environ, {
                "TWITCH_ACCESS_TOKEN": "tok",
                "TWITCH_TOKEN_SCOPES": oauth.TWITCH_SCOPES}):
            result = health.twitch_token_health(
                http=lambda *a, **k: (0, {}))
        self.assertEqual(result["status"], "unknown")
        self.assertIsNone(result["valid"])
        self.assertTrue(result["has_clips_edit"])  # z uložených scope


class NgrokDiagnosticsTest(HealthTestCase):
    def diagnose(self, env_values, **kwargs):
        kwargs.setdefault("find_binary", lambda name: "/usr/bin/ngrok")
        kwargs.setdefault("port_probe", lambda port: True)
        kwargs.setdefault("process_probe", lambda pid: False)
        with mock.patch.dict(os.environ, env_values):
            return health.ngrok_diagnostics(**kwargs)

    def test_all_good(self):
        result = self.diagnose({
            "NGROK_STATIC_DOMAIN": "nieco.ngrok-free.app",
            "NGROK_AUTHTOKEN": "tajny-authtoken"})
        self.assertTrue(result["ok"])
        self.assertTrue(result["domain_set"])
        self.assertTrue(result["domain_valid"])
        self.assertTrue(result["authtoken_set"])
        self.assertNotIn("tajny-authtoken", str(result))
        self.assertNotIn("nieco.ngrok-free.app", str(result))

    def test_missing_authtoken_and_binary(self):
        result = self.diagnose(
            {"NGROK_STATIC_DOMAIN": "nieco.ngrok-free.app",
             "NGROK_AUTHTOKEN": ""},
            find_binary=lambda name: None)
        codes = {p["code"] for p in result["problems"]}
        self.assertIn("ngrok_authtoken_missing", codes)
        self.assertIn("ngrok_binary_missing", codes)
        self.assertFalse(result["ok"])
        self.assertTrue(any("winget install ngrok" in step
                            for step in result["steps"]))

    def test_invalid_domain_port_and_other_process(self):
        result = self.diagnose(
            {"NGROK_STATIC_DOMAIN": "nie je doména",
             "NGROK_AUTHTOKEN": "x"},
            port_probe=lambda port: False,
            process_probe=lambda pid: True)
        codes = {p["code"] for p in result["problems"]}
        self.assertIn("ngrok_domain_invalid", codes)
        self.assertIn("dashboard_port_not_listening", codes)
        self.assertIn("ngrok_other_process", codes)
        self.assertFalse(result["port_listening"])

    def test_tunnel_error_explained_and_redacted(self):
        tunnel = SimpleNamespace(
            status=lambda: {
                "running": False, "provider": "",
                "error": ("authentication failed for "
                          "tajna.ngrok-free.app with token "
                          "tajny-authtoken")},
            process=None)
        result = self.diagnose(
            {"NGROK_STATIC_DOMAIN": "tajna.ngrok-free.app",
             "NGROK_AUTHTOKEN": "tajny-authtoken"},
            tunnel=tunnel)
        codes = {p["code"] for p in result["problems"]}
        self.assertIn("ngrok_authtoken_rejected", codes)
        self.assertNotIn("tajny-authtoken", str(result))
        self.assertNotIn("tajna.ngrok-free.app", str(result))


class DiscordSelfTestTest(HealthTestCase):
    def test_token_format(self):
        self.assertTrue(health.validate_discord_token_format(
            fake_discord_token())["format_ok"])
        self.assertFalse(health.validate_discord_token_format(
            "nie-je-token")["format_ok"])
        result = health.validate_discord_token_format(
            fake_discord_token())
        self.assertNotIn(fake_discord_token(), str(result))

    def test_self_test_without_real_token(self):
        with mock.patch.dict(os.environ, {
                "DISCORD_BOT_TOKEN": "", "DISCORD_CLIENT_ID": ""}):
            result = health.discord_self_test(config={})
        self.assertTrue(result["ok"], result["checks"])
        self.assertFalse(result["configured"]["token_set"])
        names = {c["name"] for c in result["checks"]}
        self.assertIn("uvítanie nového člena", names)
        self.assertIn("príkaz !ping", names)
        steps = " ".join(result["live_test_steps"])
        self.assertIn("vlastnú", steps)
        self.assertIn("nedotýka", steps)
        self.assertIn("nedotýka", result["note"])


class DemoEventsTest(HealthTestCase):
    def setUp(self):
        super().setUp()
        self.config = copy.deepcopy(DEFAULT_CONFIG)

    def test_demo_sound_alert_restores_cooldown(self):
        manager = SoundAlertManager(sounds_dir=Path("/nonexistent"))
        manager._last_global = 123.0
        result = health.demo_sound_alert(manager)
        self.assertTrue(result["ok"])
        self.assertFalse(result["preview_only"])
        self.assertEqual(result["event"]["name"], "fanfara")
        self.assertEqual(manager._last_global, 123.0)
        # Demo ide zopakovať hneď, cooldown ho neblokuje.
        self.assertTrue(health.demo_sound_alert(manager)["ok"])

    def test_demo_follower_goal(self):
        result = health.demo_follower_goal(self.config, current=75,
                                           goal=100)
        self.assertTrue(result["ok"])
        self.assertEqual(result["state"]["percent"], 75.0)
        self.assertEqual(result["state"]["source"], "ručne")

    def test_demo_follow_shoutout(self):
        result = health.demo_follow_shoutout(self.config)
        self.assertTrue(result["ok"])
        self.assertIn("@DemoDivák", result["text"])
        self.assertNotIn("twitch.tv", result["text"])

    def test_demo_loyalty_isolated(self):
        result = health.demo_loyalty(self.config, balance=490)
        self.assertTrue(result["ok"])
        self.assertEqual(result["points_before"], 490)
        self.assertEqual(result["points_after"], 500)
        self.assertEqual(result["level"]["name"], "Pravidelný divák")

    def test_demo_events_bundle(self):
        result = health.demo_events(self.config)
        self.assertTrue(result["ok"], result)
        self.assertEqual(set(result["events"]),
                         {"sound_alert", "follower_goal",
                          "follow_shoutout", "loyalty"})


class RefreshTokenTest(HealthTestCase):
    def test_refresh_success_stores_and_status_ok(self):
        with tempfile.TemporaryDirectory() as tmp, \
             mock.patch.dict(os.environ, {
                 "KICK_CLIENT_ID": "cid", "KICK_CLIENT_SECRET": "sec",
                 "KICK_REFRESH_TOKEN": "old-rt",
                 "KICK_ACCESS_TOKEN": "old-at"}), \
             mock.patch.object(secrets_store, "ENV_PATH",
                               Path(tmp) / ".env"), \
             mock.patch.object(oauth, "request_json", return_value=(
                 200, {"access_token": "new-at",
                       "refresh_token": "new-rt", "expires_in": 3600,
                       "scope": "user:read chat:write"})):
            self.assertTrue(oauth.refresh_token("kick"))
            self.assertEqual(os.environ["KICK_ACCESS_TOKEN"], "new-at")
            self.assertEqual(os.environ["KICK_REFRESH_TOKEN"], "new-rt")
            self.assertEqual(os.environ["KICK_TOKEN_SCOPES"],
                             "user:read chat:write")
            status = oauth.refresh_status("kick")
        self.assertEqual(status["state"], "ok")
        self.assertFalse(status["failed"])
        self.assertNotIn("new-rt", str(status))

    def test_refresh_failure_state_and_cooldown(self):
        with mock.patch.dict(os.environ, {
                "TWITCH_CLIENT_ID": "cid", "TWITCH_CLIENT_SECRET": "sec",
                "TWITCH_REFRESH_TOKEN": "rt"}), \
             mock.patch.object(oauth, "request_json",
                               return_value=(400, {})) as req:
            self.assertFalse(oauth.refresh_token("twitch"))
            status = oauth.refresh_status("twitch")
            self.assertTrue(status["failed"])
            self.assertIn("Pripojiť Twitch", status["message"])
            # Ďalší pokus hneď potom endpoint nezahlcuje, force áno.
            self.assertFalse(oauth.refresh_token("twitch"))
            self.assertEqual(req.call_count, 1)
            self.assertFalse(oauth.refresh_token("twitch", force=True))
            self.assertEqual(req.call_count, 2)

    def test_refresh_missing_refresh_token(self):
        with mock.patch.dict(os.environ, {
                "TWITCH_CLIENT_ID": "cid", "TWITCH_CLIENT_SECRET": "sec",
                "TWITCH_REFRESH_TOKEN": ""}):
            self.assertFalse(oauth.refresh_token("twitch"))
        self.assertTrue(oauth.refresh_status("twitch")["failed"])

    def test_refresh_if_stale_already_refreshed(self):
        with mock.patch.dict(os.environ,
                             {"TWITCH_ACCESS_TOKEN": "new-at"}), \
             mock.patch.object(oauth, "request_json") as req:
            self.assertTrue(oauth.refresh_if_stale("twitch", "old-at"))
            req.assert_not_called()

    def test_ensure_fresh_recovers_missing_access_token(self):
        with tempfile.TemporaryDirectory() as tmp, \
             mock.patch.dict(os.environ, {
                 "TWITCH_CLIENT_ID": "cid", "TWITCH_CLIENT_SECRET": "sec",
                 "TWITCH_ACCESS_TOKEN": "", "TWITCH_REFRESH_TOKEN": "rt",
                 "TWITCH_TOKEN_EXPIRES_AT": ""}), \
             mock.patch.object(secrets_store, "ENV_PATH",
                               Path(tmp) / ".env"), \
             mock.patch.object(oauth, "request_json", return_value=(
                 200, {"access_token": "new-at", "expires_in": 3600})):
            self.assertTrue(oauth.ensure_fresh("twitch"))
            self.assertEqual(os.environ["TWITCH_ACCESS_TOKEN"], "new-at")


class AdapterRefreshRetryTest(HealthTestCase):
    def test_twitch_send_refreshes_after_401(self):
        logs = []
        adapter = adapters.TwitchAdapter(
            lambda m: None, lambda *a: None, on_log=logs.append,
            channel_slug=lambda: "jaynight98")
        adapter._ids_resolved = True

        def fake_refresh(platform, failed_token):
            os.environ["TWITCH_ACCESS_TOKEN"] = "new-at"
            return True

        with mock.patch.dict(os.environ, {
                "TWITCH_ACCESS_TOKEN": "old-at",
                "TWITCH_CLIENT_ID": "cid",
                "TWITCH_BROADCASTER_ID": "12345",
                "TWITCH_BOT_USER_ID": "999"}), \
             mock.patch.object(adapters, "request_json", side_effect=[
                 (401, {"message": "Invalid OAuth token"}),
                 (200, {"data": [{"message_id": "m1",
                                  "is_sent": True}]})]) as req, \
             mock.patch.object(adapters, "refresh_if_stale",
                               side_effect=fake_refresh):
            self.assertTrue(adapter.send("ahoj"))
        self.assertEqual(req.call_count, 2)
        self.assertEqual(req.call_args_list[0].kwargs["token"], "old-at")
        self.assertEqual(req.call_args_list[1].kwargs["token"], "new-at")

    def test_kick_send_refreshes_after_401(self):
        adapter = adapters.KickAdapter(
            lambda m: None, lambda *a: None, on_log=lambda t: None,
            channel_slug=lambda: "jaynight98")
        adapter._resolved_broadcaster_id = "12345"

        def fake_refresh(platform, failed_token):
            os.environ["KICK_ACCESS_TOKEN"] = "new-at"
            return True

        with mock.patch.dict(os.environ,
                             {"KICK_ACCESS_TOKEN": "old-at"}), \
             mock.patch.object(adapters, "request_json", side_effect=[
                 (401, {"message": "unauthorized"}),
                 (200, {"data": {"message_id": "m1",
                                 "is_sent": True}})]) as req, \
             mock.patch.object(adapters, "refresh_if_stale",
                               side_effect=fake_refresh):
            self.assertTrue(adapter.send("ahoj"))
        self.assertEqual(req.call_args_list[1].kwargs["token"], "new-at")

    def test_no_retry_when_refresh_fails(self):
        adapter = adapters.TwitchAdapter(
            lambda m: None, lambda *a: None, on_log=lambda t: None,
            channel_slug=lambda: "jaynight98")
        adapter._ids_resolved = True
        with mock.patch.dict(os.environ, {
                "TWITCH_ACCESS_TOKEN": "old-at",
                "TWITCH_CLIENT_ID": "cid",
                "TWITCH_BROADCASTER_ID": "12345",
                "TWITCH_BOT_USER_ID": "999"}), \
             mock.patch.object(adapters, "request_json", return_value=(
                 401, {"message": "Invalid OAuth token"})) as req, \
             mock.patch.object(adapters, "refresh_if_stale",
                               return_value=False):
            self.assertFalse(adapter.send("ahoj"))
        self.assertEqual(req.call_count, 1)


class NestedWidgetTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.bot_dir = root / "n1ght-stream-bot"
        self.bot_dir.mkdir()
        self.settings = {"spotify": {"autostart": False, "path": ""}}
        self.definitions = {"spotify": {
            "name": "Spotify widget", "icon": "🎵", "script": "server.py",
            "dir_names": ["spotify-widget"], "port": 8888,
            "probe_path": "/api/status",
            "probe_keys": ("connected", "has_credentials"),
            "url": "http://127.0.0.1:8888/", "setup_url": "",
            "description": "test"}}
        self.manager = WidgetManager(
            on_log=lambda text: None,
            settings_provider=lambda: self.settings,
            definitions=self.definitions, base_dir=self.bot_dir,
            register_atexit=False)
        self.addCleanup(self.manager.stop_all)
        self.addCleanup(self.tmp.cleanup)

    def test_custom_path_with_nested_folder(self):
        # Ladislavov prípad: nastavená cesta ...\spotify-widget,
        # server.py je až vo vnorenom spotify-widget\spotify-widget.
        outer = Path(self.tmp.name) / "spotify-widget"
        inner = outer / "spotify-widget"
        inner.mkdir(parents=True)
        (inner / "server.py").write_text("", encoding="utf-8")
        self.settings["spotify"]["path"] = str(outer)
        # Od 1.7.0 je widget zabudovaný: vždy priečinok bota.
        self.assertEqual(self.manager.find_dir("spotify"),
                         self.bot_dir / "spotify-widget")

    def test_auto_search_finds_nested_sibling(self):
        outer = Path(self.tmp.name) / "spotify-widget"
        inner = outer / "spotify-widget"
        inner.mkdir(parents=True)
        (inner / "server.py").write_text("", encoding="utf-8")
        self.assertEqual(self.manager.find_dir("spotify"),
                         self.bot_dir / "spotify-widget")

    def test_direct_dir_wins_over_nested(self):
        outer = Path(self.tmp.name) / "spotify-widget"
        inner = outer / "spotify-widget"
        inner.mkdir(parents=True)
        (inner / "server.py").write_text("", encoding="utf-8")
        (outer / "server.py").write_text("", encoding="utf-8")
        self.assertEqual(self.manager.find_dir("spotify"),
                         self.bot_dir / "spotify-widget")

    def test_search_depth_limit(self):
        root = Path(self.tmp.name) / "hlboky"
        deep = root / "a" / "b" / "c"
        deep.mkdir(parents=True)
        (deep / "server.py").write_text("", encoding="utf-8")
        self.assertEqual(find_script_dir(root, "server.py"), deep)
        deeper = deep / "d"
        deeper.mkdir()
        (deep / "server.py").unlink()
        (deeper / "server.py").write_text("", encoding="utf-8")
        self.assertIsNone(find_script_dir(root, "server.py"))

    def test_not_found_message_is_clear(self):
        # Od 1.7.0 widget nikdy nechýba: je zabudovaný v appke.
        self.settings["spotify"]["path"] = str(
            Path(self.tmp.name) / "spotify-widget")
        status = self.manager.status()["spotify"]
        self.assertEqual(status["state"], "stopped")
        self.assertTrue(status["bundled"])


if __name__ == "__main__":
    unittest.main()
