"""Testy funkcií 1.4.0: kompaktné rozloženie, pozadie, skratky,
Windows notifikácie, chat Kick+Twitch, týždenná záloha, nové témy,
testovací stream režim a sumár v Prehľade."""
import base64
import copy
import http.client
import json
import tempfile
import threading
import unittest
from datetime import datetime, timedelta, timezone
from http.server import ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from n1ght_stream_bot import (analytics, appearance, backup, dashboard,
                              overview, scheduler, test_stream)
from n1ght_stream_bot.chat_feed import ChatFeed
from n1ght_stream_bot.config import DEFAULT_CONFIG
from n1ght_stream_bot.dashboard import make_handler
from n1ght_stream_bot.desktop_notifications import (
    DesktopNotifier, parse_stream_event, settings_from_config)
from n1ght_stream_bot.engine import ChatMessage

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / "static" / "index.html").read_text(encoding="utf-8")
TZ = timezone(timedelta(hours=1))
PNG_1PX = base64.b64encode(
    b"\x89PNG\r\n\x1a\n" + b"\x00" * 32).decode()


class LayoutThemeTest(unittest.TestCase):
    def test_compact_layout_and_new_themes(self):
        self.assertIn("kompaktne", dashboard.LAYOUTS)
        self.assertEqual(len(dashboard.LAYOUTS), 5)
        self.assertEqual(dashboard.normalize_layout("kompaktne"),
                         "kompaktne")
        for theme in ("fialova", "cervena"):
            self.assertIn(theme, dashboard.THEMES)
            self.assertEqual(dashboard.normalize_theme(theme), theme)
            self.assertIn(f'html[data-theme="{theme}"]', INDEX)
            self.assertIn(f'data-theme-option="{theme}"', INDEX)
            self.assertIn(f'value="{theme}"', INDEX)
        self.assertEqual(len(dashboard.THEMES), 10)
        self.assertIn('data-layout-option="kompaktne"', INDEX)
        self.assertIn('html[data-layout="kompaktne"]', INDEX)
        # Kompaktné rozloženie + téma sa kombinujú v injekcii stránky.
        html = dashboard._inject_i18n(
            b'<html lang="sk"><!--N1GHT-I18N-->',
            {"app": {"theme": "fialova", "layout": "kompaktne",
                     "language": "sk"}})
        self.assertIn(b'data-theme="fialova"', html)
        self.assertIn(b'data-layout="kompaktne"', html)


class BackgroundTest(unittest.TestCase):
    def test_gradient_and_url_validation(self):
        bg = appearance.normalize_background(
            {"type": "gradient", "color1": "#A855F7",
             "color2": "zla", "angle": 999})
        self.assertEqual(bg["color1"], "#a855f7")
        self.assertEqual(bg["color2"], "#e11d48")
        self.assertEqual(bg["angle"], 360)
        self.assertIn("linear-gradient(360deg",
                      appearance.background_css(bg))
        # URL s tokenom (query), http a injekcia sa odmietnu.
        for bad in ("https://x.sk/a.jpg?token=abc",
                    "http://x.sk/a.jpg",
                    'https://x.sk/a.jpg");}body{display:none',
                    "https://user:pass@x.sk/a.jpg",
                    "javascript:alert(1)"):
            self.assertIsNone(appearance.validate_background_url(bad),
                              bad)
            self.assertEqual(appearance.normalize_background(
                {"type": "image", "image_url": bad})["type"], "none")
        good = appearance.normalize_background(
            {"type": "image",
             "image_url": "https://x.sk/pozadie.jpg"})
        self.assertEqual(good["type"], "image")
        self.assertIn("url(", appearance.background_css(good))

    def test_local_upload_magic_and_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            ok, _, name = appearance.save_background_image(
                PNG_1PX, "../../zlo.png", base_dir=base)
            self.assertTrue(ok)
            self.assertEqual(name, "pozadie.png")
            found = appearance.background_file_path(name, base)
            self.assertIsNotNone(found)
            self.assertEqual(found[1], "image/png")
            # Falošný obrázok a traversal sa odmietnu.
            ok, _, _ = appearance.save_background_image(
                base64.b64encode(b"nie je obrazok").decode(),
                "x.png", base_dir=base)
            self.assertFalse(ok)
            self.assertIsNone(appearance.background_file_path(
                "../config.json", base))
            self.assertIsNone(appearance.background_file_path(
                "..\\pozadie.png", base))

    def test_inject_background(self):
        html = dashboard._inject_i18n(
            b'<html lang="sk"><!--N1GHT-I18N-->',
            {"app": {"language": "sk", "background": {
                "type": "gradient", "color1": "#111111",
                "color2": "#222222", "angle": 90}}})
        self.assertIn(b"linear-gradient(90deg,#111111,#222222)", html)
        self.assertIn(b"__N1GHT_BACKGROUND__", html)


class ShortcutUiTest(unittest.TestCase):
    def test_shortcuts_listed_and_typing_safe(self):
        self.assertIn("⌨️ Klávesové skratky", INDEX)
        for key in "GDSPEFACOL":
            self.assertIn(f"Alt + {key}", INDEX)
        # Skratky sa nespúšťajú pri písaní do polí.
        self.assertIn("input,textarea,select,[contenteditable]", INDEX)
        self.assertIn("e.altKey", INDEX)
        self.assertIn("quickGiveaway('start')", INDEX)
        self.assertIn("quickPoll()", INDEX)
        self.assertIn("quickSound('fanfara')", INDEX)


class DesktopNotificationTest(unittest.TestCase):
    def test_parse_events(self):
        self.assertEqual(parse_stream_event(
            "twitch", "channel.follow",
            {"user_login": "anna", "user_name": "Anna"}),
            {"kind": "follow", "user": "Anna", "detail": ""})
        self.assertEqual(parse_stream_event(
            "kick", "channel.subscription.new",
            {"subscriber": {"username": "Boris"}})["kind"], "sub")
        raid = parse_stream_event(
            "twitch", "channel.raid",
            {"from_broadcaster_user_login": "raider",
             "from_broadcaster_user_name": "Raider", "viewers": 42})
        self.assertEqual(raid["kind"], "raid")
        self.assertIn("42", raid["detail"])
        self.assertIsNone(parse_stream_event(
            "kick", "chat.message.sent", {}))

    def test_settings_dedup_and_fallback(self):
        sent = []
        notifier = DesktopNotifier(
            runner=lambda title, body: sent.append((title, body))
            or (True, "ok"))
        cfg = {"desktop_notifications": {"enabled": True}}
        result = notifier.handle_event(
            "twitch", "channel.follow",
            {"user_login": "anna", "user_name": "Anna"}, cfg,
            now=100, async_send=False)
        self.assertTrue(result["notified"])
        self.assertEqual(len(sent), 1)
        # Duplicita v okne sa neopakuje.
        again = notifier.handle_event(
            "twitch", "channel.follow",
            {"user_login": "anna", "user_name": "Anna"}, cfg,
            now=110, async_send=False)
        self.assertTrue(again["duplicate"])
        self.assertEqual(len(sent), 1)
        # Vypnuté nastavenie = žiadna notifikácia.
        off = {"desktop_notifications": {"enabled": False}}
        result = notifier.handle_event(
            "kick", "channel.followed",
            {"follower": {"username": "Cyril"}}, off,
            now=200, async_send=False)
        self.assertFalse(result["notified"])
        self.assertEqual(len(sent), 1)
        self.assertFalse(settings_from_config(off)["enabled"])
        self.assertTrue(settings_from_config({})["raid"])

    def test_non_windows_fallback_and_test_button(self):
        logs = []
        notifier = DesktopNotifier(on_log=logs.append,
                                   is_windows=False)
        result = notifier.test({})
        self.assertTrue(result["ok"])
        self.assertFalse(result["shown"])
        self.assertIn("logu", result["message"])
        self.assertTrue(logs)


class ChatFeedTest(unittest.TestCase):
    def test_feed_filter_and_clear(self):
        feed = ChatFeed(max_messages=10)
        feed.add("kick", "Anna", "ahoj")
        feed.add("twitch", "Boris", "zdravim")
        feed.add("youtube", "Cyril", "ignoruj")
        feed.add("kick", "TEST", "test", test=True)
        all_rows = feed.messages()
        self.assertEqual(len(all_rows["messages"]), 3)
        kick = feed.messages(platform="kick")
        self.assertEqual([m["user"] for m in kick["messages"]],
                         ["Anna", "TEST"])
        self.assertTrue(kick["messages"][1]["test"])
        after = feed.messages(after_id=all_rows["last_id"])
        self.assertEqual(after["messages"], [])
        self.assertEqual(feed.clear(), 3)
        self.assertEqual(len(feed), 0)

    def test_chat_panel_ui(self):
        self.assertIn('data-tab="chat"', INDEX)
        self.assertIn('id="panel-chat"', INDEX)
        self.assertIn("/api/chat-feed", INDEX)


class AutoBackupTest(unittest.TestCase):
    def test_weekly_due_rotation_no_tokens(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "config.json").write_text(json.dumps(
                {"bot_name": "Test", "api_token": "tajne"}),
                encoding="utf-8")
            (base / ".env").write_text("TOKEN=tajne\n",
                                       encoding="utf-8")
            cfg = {"backup": {"auto_weekly": True, "keep": 2}}
            now = datetime(2027, 1, 8, 12, tzinfo=TZ)
            self.assertTrue(backup.auto_backup_due(cfg, base, now))
            for day in (1, 2, 3):
                report = backup.run_auto_backup(
                    base, cfg, now=datetime(2027, 1, day, 12,
                                            tzinfo=TZ), force=True)
                self.assertTrue(report["created"])
            files = backup.list_auto_backups(base)
            self.assertEqual(len(files), 2)  # rotácia keep=2
            raw = files[0].read_text(encoding="utf-8")
            self.assertNotIn("tajne", raw)
            self.assertFalse(json.loads(raw)["contains_tokens"])
            # Po zálohe už týždeň nie je splatná, vypnutá nikdy.
            cfg["backup"]["last_auto_backup"] = now.isoformat()
            self.assertFalse(backup.auto_backup_due(cfg, base, now))
            self.assertTrue(backup.auto_backup_due(
                cfg, base, now + timedelta(days=7)))
            cfg["backup"]["auto_weekly"] = False
            self.assertFalse(backup.auto_backup_due(
                cfg, base, now + timedelta(days=30)))
            status = backup.auto_backup_status(cfg, base)
            self.assertEqual(status["count"], 2)
            self.assertEqual(status["folder"], "backups")


class TestStreamTest(unittest.TestCase):
    def _bot(self):
        return SimpleNamespace(
            config=copy.deepcopy(DEFAULT_CONFIG),
            chat_feed=ChatFeed(),
            desktop_notifications=DesktopNotifier(
                runner=lambda t, b: (True, "ok")),
            interactive=SimpleNamespace(sound_alerts=None),
            adapters={"kick": mock.Mock(), "twitch": mock.Mock()})

    def test_all_kinds_marked_and_no_real_chat(self):
        bot = self._bot()
        result = test_stream.simulate("all", bot=bot)
        self.assertTrue(result["ok"], result)
        self.assertTrue(result["test"])
        self.assertIn("TEST", result["message"])
        for kind in ("follow", "sub", "raid", "chat", "giveaway",
                     "poll", "sound"):
            self.assertTrue(result["results"][kind]["ok"], kind)
            self.assertTrue(result["results"][kind]["test"], kind)
        # Nič nešlo do reálneho chatu, správy sú len v prehľade.
        for adapter in bot.adapters.values():
            adapter.send.assert_not_called()
        rows = bot.chat_feed.messages(limit=50)["messages"]
        self.assertTrue(rows)
        self.assertTrue(all(m["test"] for m in rows))
        self.assertEqual({m["platform"] for m in rows},
                         {"kick", "twitch"})

    def test_giveaway_isolated_and_unknown_kind(self):
        bot = self._bot()
        result = test_stream.simulate("giveaway", bot=bot)
        self.assertTrue(result["ok"])
        self.assertIn(result["winner"],
                      {"DemoDivák", "DemoDiváčka", "TestHráč",
                       "TestFanúšik"})
        bad = test_stream.simulate("nezmysel", bot=bot)
        self.assertFalse(bad["ok"])


class OverviewTest(unittest.TestCase):
    def test_empty_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = overview.build_overview(
                None, days=30, base_dir=Path(tmp),
                now=datetime(2027, 1, 10, tzinfo=TZ))
            self.assertFalse(result["has_data"])
            self.assertEqual(result["kpi"]["chat_messages"], 0)
            self.assertEqual(result["streams"], [])

    def test_summary_with_data(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            now = datetime(2027, 1, 10, 20, tzinfo=TZ)
            analytics.record_chat_message(
                "twitch", "Anna", timestamp=now, base_dir=base)
            analytics.record_chat_message(
                "kick", "Boris", timestamp=now, base_dir=base)
            analytics.record_command(
                "twitch", "Anna", "discord", timestamp=now,
                base_dir=base)
            analytics.record_followers(
                "twitch", 100, timestamp=now - timedelta(days=2),
                base_dir=base)
            analytics.record_followers(
                "twitch", 120, timestamp=now, base_dir=base)
            analytics.record_event(
                "follow", platform="twitch", user="Anna",
                timestamp=now, base_dir=base)
            analytics.record_event(
                "raid", platform="twitch", user="Raider",
                timestamp=now, base_dir=base)
            scheduler.add_stream(
                "GTA večer", "2027-01-09T19:00:00+01:00",
                platforms=["kick", "twitch"], base_dir=base)
            bot = SimpleNamespace(
                interactive=SimpleNamespace(
                    points=SimpleNamespace(all_balances=lambda: [
                        ("twitch", "anna", 500),
                        ("kick", "boris", 300)]),
                    giveaway=SimpleNamespace(history=[{
                        "prize": "Hra", "winner": "Anna",
                        "platform": "twitch", "entrants": 10,
                        "time": "2027-01-09 21:00:00"}])),
                outro=SimpleNamespace(
                    status=lambda: {"counts": {"follow": 1}}))
            result = overview.build_overview(
                bot, days=30, base_dir=base, now=now)
            self.assertTrue(result["has_data"])
            kpi = result["kpi"]
            self.assertEqual(kpi["chat_messages"], 2)
            self.assertEqual(kpi["commands"], 1)
            self.assertEqual(kpi["followers"], 120)
            self.assertEqual(kpi["followers_delta"], 20)
            self.assertEqual(kpi["follows"], 1)
            self.assertEqual(kpi["raids"], 1)
            self.assertEqual(kpi["points_total"], 800)
            self.assertEqual(kpi["giveaways"], 1)
            self.assertEqual(result["streams"][0]["title"],
                             "GTA večer")
            self.assertFalse(result["streams"][0]["upcoming"])
            self.assertEqual(len(result["daily"]), 30)

    def test_overview_ui(self):
        self.assertIn('id="overview-card"', INDEX)
        self.assertIn("/api/overview", INDEX)
        self.assertIn("kpi-grid", INDEX)
        self.assertIn("day-bars", INDEX)


class DashboardEndpointTest(unittest.TestCase):
    """Endpointy nových funkcií cez skutočný HTTP handler."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.cfg = copy.deepcopy(DEFAULT_CONFIG)
        self.bot = SimpleNamespace(
            config=self.cfg, logs=[], chat_feed=ChatFeed(),
            desktop_notifications=DesktopNotifier(
                is_windows=False, on_log=lambda text: None),
            interactive=SimpleNamespace(sound_alerts=None),
            adapters={})
        self.bot.log = lambda text: self.bot.logs.append(text)
        self.bot.reload_config = lambda: None
        self.bot.status = lambda: {"platforms": {}}
        self.bot.tunnel = SimpleNamespace(
            status=lambda: {"running": False})
        patches = [
            mock.patch.object(dashboard, "load_config",
                              lambda: copy.deepcopy(self.cfg)),
            mock.patch.object(
                dashboard, "save_config",
                lambda cfg: self.cfg.update(copy.deepcopy(cfg))),
            mock.patch.object(appearance, "ROOT", self.base),
            mock.patch.object(backup, "ROOT", self.base),
        ]
        for patcher in patches:
            patcher.start()
            self.addCleanup(patcher.stop)
        self.server = ThreadingHTTPServer(
            ("127.0.0.1", 0), make_handler(self.bot))
        self.port = self.server.server_address[1]
        threading.Thread(target=self.server.serve_forever,
                         daemon=True).start()
        self.addCleanup(self.server.shutdown)
        self.addCleanup(self.tmp.cleanup)

    def call(self, method, path, body=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port,
                                          timeout=5)
        conn.request(method, path,
                     body=json.dumps(body) if body is not None
                     else None,
                     headers={"Content-Type": "application/json",
                              "X-N1GHT-Dashboard": "1"})
        response = conn.getresponse()
        raw = response.read()
        conn.close()
        try:
            data = json.loads(raw)
        except ValueError:
            data = raw
        return response.status, data

    def test_endpoints(self):
        # Pozadie: gradient áno, URL s tokenom nie.
        status, data = self.call("POST", "/api/background", {
            "type": "gradient", "color1": "#111111",
            "color2": "#222222", "angle": 45})
        self.assertEqual(status, 200)
        self.assertEqual(self.cfg["app"]["background"]["type"],
                         "gradient")
        status, _ = self.call("POST", "/api/background", {
            "type": "image",
            "image_url": "https://x.sk/a.jpg?token=abc"})
        self.assertEqual(status, 400)
        # Nahranie lokálneho obrázka + vydanie súboru.
        status, data = self.call("POST", "/api/background/upload", {
            "filename": "x.png", "data_base64": PNG_1PX})
        self.assertEqual(status, 200)
        self.assertEqual(data["background"]["image_file"],
                         "pozadie.png")
        status, raw = self.call("GET",
                                "/api/background/file/pozadie.png")
        self.assertEqual(status, 200)
        self.assertTrue(raw.startswith(b"\x89PNG"))
        status, _ = self.call(
            "GET", "/api/background/file/..%2Fconfig.json")
        self.assertEqual(status, 404)
        # Chat feed + vymazanie.
        self.bot.chat_feed.add("kick", "Anna", "ahoj")
        status, data = self.call("GET", "/api/chat-feed")
        self.assertEqual(data["messages"][0]["user"], "Anna")
        status, data = self.call("POST", "/api/chat-feed/clear", {})
        self.assertEqual(data["cleared"], 1)
        # Notifikácie: nastavenie + test (fallback mimo Windowsu).
        status, data = self.call(
            "POST", "/api/notifications/settings",
            {"enabled": False, "raid": True})
        self.assertFalse(
            self.cfg["desktop_notifications"]["enabled"])
        status, data = self.call("POST", "/api/notifications/test",
                                 {})
        self.assertEqual(status, 200)
        self.assertIn("warning", data)
        # Automatická záloha: nastavenie, stav, záloha hneď.
        status, data = self.call("POST", "/api/backup/auto",
                                 {"auto_weekly": True, "keep": 3})
        self.assertEqual(data["keep"], 3)
        status, data = self.call("POST", "/api/backup/run-now", {})
        self.assertEqual(status, 200)
        self.assertEqual(data["count"], 1)
        self.assertTrue((self.base / "backups").is_dir())
        status, data = self.call("GET", "/api/backup/status")
        self.assertEqual(data["count"], 1)
        # Testovací režim + overview.
        status, data = self.call("POST", "/api/test-stream",
                                 {"kind": "chat"})
        self.assertEqual(status, 200)
        self.assertTrue(data["test"])
        status, data = self.call("GET", "/api/overview?days=7")
        self.assertEqual(status, 200)
        self.assertIn("kpi", data)
        self.assertEqual(data["days"], 7)


class BotWiringTest(unittest.TestCase):
    def test_chat_feed_and_event_analytics(self):
        from collections import deque

        from n1ght_stream_bot import bot as bot_module
        from n1ght_stream_bot.greetings import CommunityGreeter
        with tempfile.TemporaryDirectory() as tmp:
            bot = bot_module.N1ghtStreamBot.__new__(
                bot_module.N1ghtStreamBot)
            bot.config = copy.deepcopy(DEFAULT_CONFIG)
            bot.config["platforms"]["twitch"]["enabled"] = True
            bot.logs = deque(maxlen=200)
            bot.adapters = {"twitch": mock.Mock()}
            bot.adapters["twitch"].send.return_value = True
            bot.interactive = mock.Mock()
            bot.interactive.handle.return_value = None
            bot.outro = mock.Mock()
            bot.chat_feed = ChatFeed()
            sent = []
            bot.desktop_notifications = DesktopNotifier(
                runner=lambda t, b: sent.append(t) or (True, "ok"))
            bot.greeter = CommunityGreeter(
                Path(tmp) / "welcomed-users.json")
            bot._rebuild_engines()
            bot.handle_message(ChatMessage(
                platform="twitch", user="Anna", text="ahoj"))
            rows = bot.chat_feed.messages()["messages"]
            self.assertEqual(rows[0]["user"], "Anna")
            with mock.patch.object(
                    bot_module.analytics, "record_event") as record:
                bot.handle_event(
                    "twitch", "channel.follow",
                    {"user_login": "boris", "user_name": "Boris"})
            record.assert_called_once()
            self.assertEqual(record.call_args.args[0], "follow")
            # Toast išiel asynchrónne, chvíľu počkaj.
            for _ in range(50):
                if sent:
                    break
                threading.Event().wait(0.02)
            self.assertTrue(sent)


if __name__ == "__main__":
    unittest.main()
