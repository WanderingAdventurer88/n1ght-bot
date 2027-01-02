"""Testy 1.4.0: stav platforiem, presun „Čo je nové“ do Nastavení
a YouTube modul (komentáre/moderovanie/nové videá, mock API –
bez reálneho Google účtu)."""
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
from urllib.parse import parse_qs, urlparse

from n1ght_stream_bot import dashboard, platform_status
from n1ght_stream_bot.config import DEFAULT_CONFIG
from n1ght_stream_bot.dashboard import make_handler
from n1ght_stream_bot.youtube_module import (
    YouTubeModule, comment_is_spam, settings_from_config)
from n1ght_stream_bot.widgets import WidgetManager

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / "static" / "index.html").read_text(encoding="utf-8")


def panel_html(name: str) -> str:
    start = INDEX.index(f'id="panel-{name}"')
    nxt = INDEX.find('<div class="panel"', start + 10)
    return INDEX[start:nxt if nxt != -1 else len(INDEX)]


class PlatformStatusTest(unittest.TestCase):
    def build(self, **overrides):
        kwargs = dict(
            config={
                "platforms": {
                    "kick": {"enabled": True, "channel": "kanal"},
                    "twitch": {"enabled": False, "channel": "kanal"},
                    "youtube": {"enabled": True, "channel": ""}},
                "discord": {"enabled": True},
                "tunnel": {"autostart": True}},
            adapter_statuses={
                "kick": "pripravený",
                "twitch": "pripojený (EventSub, chat beží)",
                "youtube": "nepripojený – vyplň Setup a klikni "
                           "Pripojiť YouTube"},
            tokens={"kick": True, "twitch": True, "youtube": False,
                    "discord": True},
            discord_status={"state": "pripojený ako Bot",
                            "connected": True},
            tunnel_status={"running": True,
                           "url": "https://x.ngrok-free.app"},
            ngrok_configured=True)
        kwargs.update(overrides)
        return {r["id"]: r
                for r in platform_status.build_platform_status(**kwargs)}

    def test_all_rows_states_and_actions(self):
        rows = self.build()
        self.assertEqual(list(rows),
                         ["kick", "twitch", "youtube", "discord",
                          "tunnel"])
        self.assertEqual(rows["kick"]["state"], "connected")
        self.assertEqual(rows["kick"]["channel"], "kanal")
        # Pripojený, ale vypnutý Twitch -> tlačidlo Zapnúť.
        self.assertEqual(rows["twitch"]["state"], "connected")
        self.assertEqual(rows["twitch"]["action"], "enable:twitch")
        self.assertIn("vypnutý", rows["twitch"]["action_text"])
        # Nepripojený YouTube -> Pripojiť + čo treba spraviť.
        self.assertEqual(rows["youtube"]["state"], "disconnected")
        self.assertEqual(rows["youtube"]["state_label"], "nepripojený")
        self.assertEqual(rows["youtube"]["action"], "connect:youtube")
        self.assertIn("Client ID", rows["youtube"]["action_text"])
        self.assertEqual(rows["discord"]["state"], "connected")
        self.assertEqual(rows["tunnel"]["state"], "connected")
        self.assertEqual(rows["tunnel"]["url"],
                         "https://x.ngrok-free.app")
        summary = platform_status.summary(list(rows.values()))
        self.assertEqual(summary, {"connected": 4, "disconnected": 1,
                                   "error": 0, "total": 5})

    def test_error_rows(self):
        rows = self.build(
            adapter_statuses={
                "kick": "pripojený, ale chýba verejná URL pre "
                        "webhooky (Setup)",
                "twitch": "refresh Twitch tokenu zlyhal – znova "
                          "klikni Pripojiť Twitch v Setupe",
                "youtube": "pripojený, čaká na livestream "
                           "(liveChatId nájde sám)"},
            tokens={"kick": True, "twitch": True, "youtube": True,
                    "discord": True},
            discord_status={"state": "chyba: neplatný token",
                            "connected": False},
            tunnel_status={"running": False,
                           "error": "ngrok tunel sa nepodarilo "
                                    "spustiť."})
        self.assertEqual(rows["kick"]["state"], "error")
        self.assertEqual(rows["kick"]["action"], "start_tunnel")
        self.assertEqual(rows["twitch"]["state"], "error")
        self.assertEqual(rows["twitch"]["action"], "connect:twitch")
        # Čakanie na livestream nie je chyba.
        self.assertEqual(rows["youtube"]["state"], "connected")
        self.assertEqual(rows["discord"]["state"], "error")
        self.assertEqual(rows["discord"]["action"], "open_discord")
        self.assertEqual(rows["tunnel"]["state"], "error")
        self.assertEqual(rows["tunnel"]["action"], "start_tunnel")

    def test_disconnected_discord_and_tunnel(self):
        rows = self.build(
            tokens={"kick": True, "twitch": True, "youtube": True,
                    "discord": False},
            discord_status={"state": "nepripojený – vlož Discord "
                                     "bot token v Setupe",
                            "connected": False},
            tunnel_status={"running": False, "error": ""},
            ngrok_configured=False)
        self.assertEqual(rows["discord"]["state"], "disconnected")
        self.assertIn("Application ID",
                      rows["discord"]["action_text"])
        self.assertEqual(rows["tunnel"]["state"], "disconnected")
        self.assertIn("ngrok", rows["tunnel"]["action_text"])


class PatchNotesPlacementTest(unittest.TestCase):
    def test_whats_new_moved_to_settings(self):
        self.assertNotIn("patch-notes-card", panel_html("prehlad"))
        self.assertNotIn("Novinky", panel_html("prehlad"))
        settings = panel_html("nastavenia")
        self.assertIn("patch-notes-card", settings)
        self.assertIn("Čo je nové", settings)
        self.assertIn("openPatchNotes(true)", settings)
        # Popup po aktualizácii ostáva.
        self.assertIn('id="patch-notes-overlay"', INDEX)
        self.assertIn("openPatchNotes(false)", INDEX)

    def test_status_cards_in_overview_and_setup(self):
        self.assertIn('id="status"', panel_html("prehlad"))
        self.assertIn('id="setup-status"', panel_html("setup"))
        self.assertIn("platformRowsHtml", INDEX)
        self.assertIn("platformAction('diagnostics')", INDEX)
        self.assertIn('id="panel-youtube"', INDEX)
        self.assertIn('data-tab="youtube"', INDEX)


# ------------------------------------------------------------ mock YouTube API
class FakeYouTubeApi:
    """Simulácia YouTube Data API v3 (žiadna sieť, žiadny účet)."""

    def __init__(self):
        self.calls = []
        self.videos = [self._video("v1", "Prvé video")]
        self.comments = {
            "published": [self._comment("c1", "Anna", "Super video!")],
            "heldForReview": [],
            "likelySpam": [],
        }
        self.moderated = []
        self.deleted = []
        self.fail_with = None  # (status, data)

    @staticmethod
    def _video(video_id, title, rejection=""):
        return {"id": video_id, "title": title,
                "rejection": rejection}

    @staticmethod
    def _comment(cid, author, text, author_channel="UCviewer"):
        return {"id": cid, "author": author, "text": text,
                "author_channel": author_channel}

    def __call__(self, method, url, body=None):
        parsed = urlparse(url)
        query = {k: v[0] for k, v in parse_qs(parsed.query).items()}
        self.calls.append((method, parsed.path, query))
        if self.fail_with:
            return self.fail_with
        path = parsed.path
        if path.endswith("/channels"):
            return 200, {"items": [{
                "id": "UCowner",
                "snippet": {"title": "Môj kanál",
                            "customUrl": "@mojkanal"},
                "contentDetails": {"relatedPlaylists":
                                   {"uploads": "UUuploads"}},
                "status": {"longUploadsStatus": "allowed",
                           "privacyStatus": "public"}}]}
        if path.endswith("/playlistItems"):
            return 200, {"items": [{
                "snippet": {"title": v["title"],
                            "publishedAt": "2027-01-01T10:00:00Z",
                            "resourceId": {"videoId": v["id"]}},
                "contentDetails": {"videoId": v["id"]}}
                for v in self.videos]}
        if path.endswith("/videos"):
            return 200, {"items": [{
                "id": v["id"],
                "status": {
                    "privacyStatus": "public",
                    "uploadStatus": ("rejected" if v["rejection"]
                                     else "processed"),
                    "rejectionReason": v["rejection"]}}
                for v in self.videos]}
        if path.endswith("/commentThreads"):
            rows = self.comments.get(query.get("moderationStatus"),
                                     [])
            return 200, {"items": [{
                "id": "thread-" + c["id"],
                "snippet": {
                    "videoId": "v1", "totalReplyCount": 0,
                    "topLevelComment": {
                        "id": c["id"],
                        "snippet": {
                            "authorDisplayName": c["author"],
                            "authorChannelId":
                                {"value": c["author_channel"]},
                            "textDisplay": c["text"],
                            "likeCount": 1,
                            "publishedAt": "2027-01-01T11:00:00Z"}}}}
                for c in rows]}
        if path.endswith("/comments/setModerationStatus"):
            self.moderated.append(query)
            return 204, {}
        if path.endswith("/comments") and method == "DELETE":
            self.deleted.append(query.get("id"))
            return 204, {}
        return 404, {"error": {"errors": [{"reason": "notFound"}]}}


class YouTubeModuleTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.api = FakeYouTubeApi()
        self.notifications = []
        self.config = {"youtube_module": {
            "enabled": True, "notify_new_comments": True,
            "notify_new_videos": True, "auto_moderation": False}}
        self.module = YouTubeModule(
            config_provider=lambda: self.config,
            notify=lambda title, body: self.notifications.append(
                (title, body)),
            request=self.api,
            state_path=Path(self.tmp.name) / "youtube-module.json")
        env_patch = mock.patch.dict(
            os.environ, {"YOUTUBE_ACCESS_TOKEN": "test-token"})
        env_patch.start()
        self.addCleanup(env_patch.stop)

    def test_baseline_then_new_comment_and_video_notify(self):
        result = self.module.check_now()
        self.assertTrue(result["ok"], result)
        # Prvá kontrola = východiskový stav, nič nehlási.
        self.assertEqual(result["new_comments"], 0)
        self.assertEqual(result["new_videos"], 0)
        self.assertEqual(self.notifications, [])
        status = self.module.status()
        self.assertEqual(status["state"], "connected")
        self.assertEqual(status["channel"]["title"], "Môj kanál")
        self.assertEqual(len(status["comments"]), 1)
        self.assertEqual(len(status["videos"]), 1)
        # Kvóta: kanál+uploads+videá+3x komentáre = 6 jednotiek.
        self.assertEqual(status["quota_used_session"], 6)

        self.api.comments["published"].insert(
            0, FakeYouTubeApi._comment("c2", "Boris", "Paráda!"))
        self.api.videos.insert(
            0, FakeYouTubeApi._video("v2", "Nové video"))
        result = self.module.check_now()
        self.assertEqual(result["new_comments"], 1)
        self.assertEqual(result["new_videos"], 1)
        titles = [t for t, _ in self.notifications]
        self.assertIn("💬 Nový YouTube komentár", titles)
        self.assertIn("▶️ Nové YouTube video", titles)
        # Tretia kontrola bez zmien nič nehlási znova.
        self.notifications.clear()
        result = self.module.check_now()
        self.assertEqual(result["new_comments"], 0)
        self.assertEqual(self.notifications, [])

    def test_auto_moderation_spam_and_banned_words(self):
        self.config["youtube_module"].update({
            "auto_moderation": True, "auto_action": "heldForReview",
            "banned_words": ["zadarmo"], "block_links": True})
        self.api.comments["likelySpam"] = [
            FakeYouTubeApi._comment("spam1", "Spam", "klikni sem")]
        self.api.comments["published"].append(
            FakeYouTubeApi._comment("c9", "Eva",
                                    "výplata zadarmo tu"))
        self.module.check_now()
        moderated_ids = {q["id"] for q in self.api.moderated}
        self.assertEqual(moderated_ids, {"spam1", "c9"})
        for query in self.api.moderated:
            self.assertEqual(query["moderationStatus"],
                             "heldForReview")
        # Bežný komentár sa nemoderuje.
        self.assertNotIn("c1", moderated_ids)

    def test_spam_rules_keep_normal_comments(self):
        settings = settings_from_config({"youtube_module": {
            "banned_words": "zadarmo, výplata", "block_links": True}})
        self.assertEqual(settings["banned_words"],
                         ["zadarmo", "výplata"])
        self.assertEqual(comment_is_spam(
            "Super video, ďakujem!", settings), "")
        self.assertIn("zakázané slovo", comment_is_spam(
            "máš to zadarmo", settings))
        self.assertIn("odkaz", comment_is_spam(
            "pozri www.priklad.sk", settings))
        self.assertIn("spam", comment_is_spam(
            "hocičo", settings, "likelySpam"))

    def test_manual_moderate_and_delete_rules(self):
        self.api.comments["published"].append(
            FakeYouTubeApi._comment("own1", "Môj kanál", "Ďakujem!",
                                    author_channel="UCowner"))
        self.module.check_now()
        ok, message = self.module.moderate("c1", "rejected",
                                           ban_author=True)
        self.assertTrue(ok, message)
        self.assertEqual(self.api.moderated[-1]["banAuthor"], "true")
        # Cudzí komentár sa cez API mazať nedá – jasná správa.
        ok, message = self.module.delete_comment("c1")
        self.assertFalse(ok)
        self.assertIn("Skryť", message)
        self.assertEqual(self.api.deleted, [])
        # Vlastný komentár zmazať ide.
        ok, _ = self.module.delete_comment("own1")
        self.assertTrue(ok)
        self.assertEqual(self.api.deleted, ["own1"])
        ok, _ = self.module.moderate("c1", "zmazat-vsetko")
        self.assertFalse(ok)

    def test_rejected_video_reason_surfaces(self):
        self.module.check_now()
        self.api.videos.insert(
            0, FakeYouTubeApi._video("v3", "Zamietnuté",
                                     rejection="copyright"))
        self.module.check_now()
        video = self.module.status()["videos"][0]
        self.assertEqual(video["upload_status"], "rejected")
        self.assertEqual(video["rejection_reason"], "copyright")
        self.assertTrue(any("zamietnuté" in t
                            for t, _ in self.notifications))

    def test_no_token_calls_nothing(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("YOUTUBE_ACCESS_TOKEN", None)
            result = self.module.check_now(manual=True)
            self.assertFalse(result["ok"])
            self.assertIn("Pripojiť YouTube", result["message"])
            self.assertEqual(self.api.calls, [])
            self.assertEqual(self.module.status()["state"],
                             "disconnected")

    def test_quota_error_is_clear(self):
        self.api.fail_with = (403, {"error": {"errors": [
            {"reason": "quotaExceeded"}]}})
        result = self.module.check_now()
        self.assertFalse(result["ok"])
        self.assertIn("kvóta", result["message"].lower())
        self.assertEqual(self.module.status()["state"], "error")

    def test_settings_normalization_and_defaults(self):
        self.assertFalse(DEFAULT_CONFIG["youtube_module"]["enabled"])
        self.assertFalse(
            DEFAULT_CONFIG["youtube_module"]["auto_moderation"])
        settings = settings_from_config({"youtube_module": {
            "check_interval_minutes": 1, "max_videos": 999,
            "auto_action": "delete"}})
        self.assertEqual(settings["check_interval_minutes"], 5)
        self.assertEqual(settings["max_videos"], 50)
        self.assertEqual(settings["auto_action"], "heldForReview")


class FakeBot:
    def __init__(self, module):
        self.logs = []
        self.config = {"platforms": {}}
        self.adapters = {}
        self.youtube_module = module
        self.widgets = WidgetManager(on_log=self.log,
                                     settings_provider=lambda: {},
                                     enabled=False)
        self.tunnel = mock.Mock()
        self.tunnel.status.return_value = {"running": False,
                                           "error": ""}

    def log(self, text):
        self.logs.append(text)

    def status(self):
        return {"platforms": {
                    "kick": {"enabled": True, "channel": "kanal",
                             "adapter": "pripravený"},
                    "twitch": {"enabled": True, "channel": "kanal",
                               "adapter": "pripravený"},
                    "youtube": {"enabled": False, "channel": "",
                                "adapter": "nepripojený – vyplň "
                                           "Setup"}},
                "interactive": {}, "discord": {"state": "vypnutý",
                                               "connected": False},
                "youtube_module": self.youtube_module.status(),
                "widgets": self.widgets.status(), "logs": self.logs}

    def reload_config(self):
        pass

    def enable_platform(self, platform):
        return False


class DashboardYouTubeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.api = FakeYouTubeApi()
        self.config = {"app": {"language": "sk"},
                       "youtube_module": {"enabled": True}}
        module = YouTubeModule(
            config_provider=lambda: self.config,
            request=self.api,
            state_path=Path(self.tmp.name) / "state.json")
        self.bot = FakeBot(module)
        self.saved = {}
        for name, fake in (
                ("load_config", lambda: json.loads(
                    json.dumps(self.config))),
                ("save_config",
                 lambda cfg: self.saved.update(cfg))):
            patcher = mock.patch.object(dashboard, name, fake)
            patcher.start()
            self.addCleanup(patcher.stop)
        env_patch = mock.patch.dict(os.environ, {
            "YOUTUBE_ACCESS_TOKEN": "test-token",
            "KICK_ACCESS_TOKEN": "test-token",
            "TWITCH_ACCESS_TOKEN": "test-token"})
        env_patch.start()
        self.addCleanup(env_patch.stop)
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            self.port = sock.getsockname()[1]
        self.server = ThreadingHTTPServer(
            ("127.0.0.1", self.port), make_handler(self.bot))
        threading.Thread(target=self.server.serve_forever,
                         daemon=True).start()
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

    def test_status_includes_platform_rows(self):
        status, data = self.request("GET", "/api/status")
        self.assertEqual(status, 200)
        rows = {r["id"]: r for r in data["platform_status"]}
        self.assertEqual(set(rows), {"kick", "twitch", "youtube",
                                     "discord", "tunnel"})
        self.assertEqual(rows["kick"]["state"], "connected")
        self.assertEqual(data["platform_summary"]["total"], 5)

    def test_youtube_endpoints(self):
        status, data = self.request("GET", "/api/youtube-module")
        self.assertEqual(status, 200)
        self.assertIn("settings", data["youtube_module"])

        status, data = self.request(
            "POST", "/api/youtube-module/settings",
            {"enabled": True, "auto_moderation": True,
             "banned_words": "zadarmo"})
        self.assertEqual(status, 200)
        self.assertTrue(
            self.saved["youtube_module"]["auto_moderation"])
        self.assertEqual(
            self.saved["youtube_module"]["banned_words"], ["zadarmo"])

        status, data = self.request("POST",
                                    "/api/youtube-module/check", {})
        self.assertEqual(status, 200, data)
        self.assertTrue(data["ok"])

        status, data = self.request(
            "POST", "/api/youtube-module/moderate",
            {"id": "c1", "action": "heldForReview"})
        self.assertEqual(status, 200, data)
        self.assertEqual(self.api.moderated[-1]["id"], "c1")

        # Cudzí komentár: delete odmietne s vysvetlením.
        status, data = self.request(
            "POST", "/api/youtube-module/delete", {"id": "c1"})
        self.assertEqual(status, 400)
        self.assertIn("Skryť", data["message"])


if __name__ == "__main__":
    unittest.main()
