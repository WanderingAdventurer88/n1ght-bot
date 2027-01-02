"""Testy balíka 1.1.0: Discord modul, zvuky, clip, follower
cieľ, follow shoutout, loyalty, moderovanie, YouTube."""
import copy
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from n1ght_stream_bot import config as config_mod
from n1ght_stream_bot.clips import ClipService
from n1ght_stream_bot.discord_module import (
    DiscordModule, LiveTracker, build_live_embed, invite_url,
    parse_command)
from n1ght_stream_bot.engine import ChatMessage, Moderator
from n1ght_stream_bot.features import InteractiveEngine, PointsStore, ShopStore
from n1ght_stream_bot.follower_goal import FollowerGoal
from n1ght_stream_bot.greetings import CommunityGreeter
from n1ght_stream_bot.sound_alerts import SoundAlertManager


def make_config(**overrides):
    cfg = copy.deepcopy(config_mod.DEFAULT_CONFIG)
    cfg["app"]["language"] = "sk"
    for key, value in overrides.items():
        cfg[key] = value
    return cfg


def make_engine(tmp, cfg=None):
    cfg = cfg or make_config()
    points = PointsStore(path=Path(tmp) / "points.json",
                         starting_points=100)
    shop = ShopStore(path=Path(tmp) / "shop.json")
    sounds = SoundAlertManager(sounds_dir=Path(tmp) / "sounds")
    return InteractiveEngine(cfg, points=points, shop=shop,
                             sound_alerts=sounds)


class SoundAlertsTest(unittest.TestCase):
    def test_zvuk_debits_points_and_queues(self):
        with tempfile.TemporaryDirectory() as tmp:
            engine = make_engine(tmp)
            engine.points.add("twitch", "divak", 200)
            reply = engine.handle(ChatMessage(
                "twitch", "divak", "!zvuk fanfara"), now=1000.0)
            self.assertIn("fanfara", reply)
            self.assertEqual(engine.points.balance("twitch", "divak"), 200)
            state = engine.sound_alerts.state(0)
            self.assertEqual(len(state["events"]), 1)
            self.assertEqual(state["events"][0]["name"], "fanfara")

    def test_zvuk_insufficient_points_no_debit(self):
        with tempfile.TemporaryDirectory() as tmp:
            engine = make_engine(tmp)  # štart 100, cena 100 -> ok raz
            reply = engine.handle(ChatMessage(
                "twitch", "divak", "!zvuk laser"), now=1000.0)
            self.assertIn("laser", reply)
            reply = engine.handle(ChatMessage(
                "twitch", "divak", "!zvuk laser"), now=2000.0)
            self.assertIn("Nič sa ti nestrhlo", reply)
            self.assertEqual(engine.points.balance("twitch", "divak"), 0)

    def test_zvuk_cooldown_no_debit(self):
        with tempfile.TemporaryDirectory() as tmp:
            engine = make_engine(tmp)
            engine.points.add("twitch", "a", 500)
            engine.points.add("twitch", "b", 500)
            engine.handle(ChatMessage("twitch", "a", "!zvuk zvon"),
                          now=1000.0)
            reply = engine.handle(ChatMessage(
                "twitch", "b", "!zvuk zvon"), now=1005.0)
            self.assertIn("cooldown", reply)
            self.assertEqual(engine.points.balance("twitch", "b"), 600)

    def test_zvuky_list_and_unknown(self):
        with tempfile.TemporaryDirectory() as tmp:
            engine = make_engine(tmp)
            reply = engine.handle(ChatMessage("kick", "x", "!zvuky"),
                                  now=1000.0)
            self.assertIn("fanfara", reply)
            reply = engine.handle(ChatMessage(
                "kick", "x", "!zvuk neexistuje"), now=2000.0)
            self.assertIn("nepoznám", reply)

    def test_custom_sound_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "sounds"
            folder.mkdir()
            (folder / "moj-zvuk.mp3").write_bytes(b"fake")
            manager = SoundAlertManager(sounds_dir=folder)
            self.assertIn("moj-zvuk", manager.available())
            self.assertTrue(manager.available()["moj-zvuk"]["custom"])
            self.assertIsNotNone(manager.custom_file("moj-zvuk"))
            self.assertIsNone(manager.custom_file("../moj-zvuk"))


class LoyaltyTest(unittest.TestCase):
    def test_award_active_viewers_after_interval(self):
        with tempfile.TemporaryDirectory() as tmp:
            engine = make_engine(tmp)
            engine.note_activity(ChatMessage("twitch", "divak", "ahoj"),
                                 now=0.0)
            engine.note_activity(ChatMessage(
                "twitch", "streamer", "ahoj", roles=["broadcaster"]),
                now=0.0)
            self.assertEqual(engine.poll_loyalty(now=0.0), 0)  # štart
            self.assertEqual(engine.poll_loyalty(now=599.0), 0)
            engine.note_activity(ChatMessage("twitch", "divak", "znova"),
                                 now=590.0)
            self.assertEqual(engine.poll_loyalty(now=600.0), 1)
            self.assertEqual(
                engine.points.balance("twitch", "divak"), 110)

    def test_levels_and_uroven_command(self):
        with tempfile.TemporaryDirectory() as tmp:
            engine = make_engine(tmp)
            engine.points.add("kick", "fan", 2500)
            level = engine.level_for(2600)
            self.assertEqual(level["name"], "Verný fanúšik")
            self.assertEqual(level["missing"], 7400)
            reply = engine.handle(ChatMessage("kick", "fan", "!uroven"),
                                  now=1000.0)
            self.assertIn("Verný fanúšik", reply)
            reply = engine.handle(ChatMessage("kick", "fan", "!body"),
                                  now=2000.0)
            self.assertIn("úroveň", reply)

    def test_loyalty_status_top(self):
        with tempfile.TemporaryDirectory() as tmp:
            engine = make_engine(tmp)
            engine.points.add("kick", "a", 900)
            status = engine.loyalty_status()
            self.assertEqual(status["top"][0]["user"], "a")
            self.assertEqual(status["top"][0]["level"],
                             "Pravidelný divák")


class ClipTest(unittest.TestCase):
    def settings(self, **kw):
        base = {"enabled": True, "platforms": ["kick", "twitch",
                                                "youtube"],
                "cooldown_seconds": 60, "who": "everyone"}
        base.update(kw)
        return base

    def test_twitch_clip_success(self):
        calls = []

        def fake_http(method, url, **kw):
            calls.append((method, url))
            return 202, {"data": [{"id": "AbCd123",
                                   "edit_url": "https://x"}]}

        service = ClipService(http=fake_http)
        env = {"TWITCH_ACCESS_TOKEN": "t", "TWITCH_CLIENT_ID": "c",
               "TWITCH_BROADCASTER_ID": "42"}
        with patch.dict(os.environ, env):
            ok, text, url = service.create(
                ChatMessage("twitch", "divak", "!clip"),
                self.settings(), now=1000.0)
        self.assertTrue(ok)
        self.assertEqual(url, "https://clips.twitch.tv/AbCd123")
        self.assertIn("broadcaster_id=42", calls[0][1])
        # cooldown
        with patch.dict(os.environ, env):
            ok, text, _ = service.create(
                ChatMessage("twitch", "iny", "!clip"),
                self.settings(), now=1010.0)
        self.assertFalse(ok)
        self.assertIn("o 51 s", text)

    def test_twitch_clip_missing_scope_message(self):
        service = ClipService(http=lambda *a, **k: (401, {"message": "x"}))
        env = {"TWITCH_ACCESS_TOKEN": "t", "TWITCH_CLIENT_ID": "c",
               "TWITCH_BROADCASTER_ID": "42"}
        with patch.dict(os.environ, env):
            ok, text, _ = service.create(
                ChatMessage("twitch", "divak", "!clip"),
                self.settings(), now=1000.0)
        self.assertFalse(ok)
        self.assertIn("clips:edit", text)
        self.assertIn("Pripojiť Twitch", text)

    def test_kick_youtube_honest_message(self):
        service = ClipService(http=lambda *a, **k: (200, {}))
        for platform in ("kick", "youtube"):
            ok, text, url = service.create(
                ChatMessage(platform, "divak", "!clip"),
                self.settings(), now=1000.0)
            self.assertFalse(ok)
            self.assertIn("API", text)
            self.assertEqual(url, "")

    def test_who_mods_only(self):
        service = ClipService(http=lambda *a, **k: (202, {"data": [
            {"id": "X"}]}))
        ok, text, _ = service.create(
            ChatMessage("twitch", "divak", "!clip"),
            self.settings(who="mods"), now=1000.0)
        self.assertFalse(ok)
        self.assertIn("moderátori", text)


class FollowerGoalTest(unittest.TestCase):
    def test_manual_fallback(self):
        cfg = make_config(follower_goal={
            "enabled": True, "platform": "twitch", "goal": 200,
            "manual_current": 50, "use_api": False, "label": "Cieľ"})
        goal = FollowerGoal(lambda: cfg)
        state = goal.state(now=1000.0)
        self.assertEqual(state["current"], 50)
        self.assertEqual(state["percent"], 25.0)
        self.assertEqual(state["source"], "ručne")

    def test_twitch_api_and_cache(self):
        cfg = make_config(follower_goal={
            "enabled": True, "platform": "twitch", "goal": 100,
            "manual_current": 1, "use_api": True, "label": "Cieľ"})
        calls = []

        def fake_http(method, url, **kw):
            calls.append(url)
            return 200, {"total": 87, "data": []}

        goal = FollowerGoal(lambda: cfg, http=fake_http)
        env = {"TWITCH_ACCESS_TOKEN": "t", "TWITCH_CLIENT_ID": "c",
               "TWITCH_BROADCASTER_ID": "42"}
        with patch.dict(os.environ, env):
            state = goal.state(now=1000.0)
            goal.state(now=1010.0)  # cache, druhý dotaz nesmie ísť
        self.assertEqual(state["current"], 87)
        self.assertEqual(state["source"], "Twitch API")
        self.assertEqual(len(calls), 1)

    def test_api_failure_falls_back_to_manual(self):
        cfg = make_config(follower_goal={
            "enabled": True, "platform": "kick", "goal": 100,
            "manual_current": 33, "use_api": True, "label": "Cieľ"})
        goal = FollowerGoal(lambda: cfg,
                            http=lambda *a, **k: (500, {}))
        cfg["platforms"]["kick"]["channel"] = "streamer"
        with patch.dict(os.environ, {"KICK_ACCESS_TOKEN": "t"}):
            state = goal.state(now=1000.0)
        self.assertEqual(state["current"], 33)


class FollowShoutoutTest(unittest.TestCase):
    def greeter(self, tmp):
        return CommunityGreeter(welcomed_path=Path(tmp) / "w.json")

    def test_twitch_follow_shoutout_thanks_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            greeter = self.greeter(tmp)
            text = greeter.follow_shoutout(
                "twitch", "channel.follow",
                {"user_login": "novy", "user_name": "Novy"},
                {"follow_enabled": True}, now=1000.0)
            self.assertIn("@Novy", text)
            self.assertNotIn("twitch.tv", text)

    def test_follow_spam_protection(self):
        with tempfile.TemporaryDirectory() as tmp:
            greeter = self.greeter(tmp)
            settings = {"follow_enabled": True,
                        "cooldown_seconds": 120,
                        "user_cooldown_seconds": 3600}
            first = greeter.follow_shoutout(
                "kick", "channel.followed",
                {"follower": {"username": "a"}}, settings, now=1000.0)
            self.assertIsNotNone(first)
            # globálny cooldown
            self.assertIsNone(greeter.follow_shoutout(
                "kick", "channel.followed",
                {"follower": {"username": "b"}}, settings, now=1010.0))
            # ten istý človek po globálnom cooldowne stále blokovaný
            self.assertIsNone(greeter.follow_shoutout(
                "kick", "channel.followed",
                {"follower": {"username": "a"}}, settings, now=2000.0))
            # iný človek po cooldowne prejde
            self.assertIsNotNone(greeter.follow_shoutout(
                "kick", "channel.followed",
                {"follower": {"username": "b"}}, settings, now=2000.0))

    def test_follow_disabled(self):
        with tempfile.TemporaryDirectory() as tmp:
            greeter = self.greeter(tmp)
            self.assertIsNone(greeter.follow_shoutout(
                "twitch", "channel.follow", {"user_login": "x"},
                {"follow_enabled": False}, now=1000.0))


class ModerationNextTest(unittest.TestCase):
    def moderator(self, **kw):
        rules = copy.deepcopy(
            config_mod.DEFAULT_CONFIG["moderation"])
        rules.update(kw)
        return Moderator(rules)

    def test_exempt_subs(self):
        mod = self.moderator(exempt_subs=True)
        result = mod.check(ChatMessage(
            "twitch", "sub", "pozri https://example.com",
            roles=["subscriber"]), now=1000.0)
        self.assertEqual(result.action, "allow")
        mod2 = self.moderator(exempt_subs=False)
        result = mod2.check(ChatMessage(
            "twitch", "sub", "pozri https://example.com",
            roles=["subscriber"]), now=1000.0)
        self.assertEqual(result.action, "delete")

    def test_warning_can_be_disabled(self):
        mod = self.moderator(warning_enabled=False)
        result = mod.check(ChatMessage(
            "kick", "x", "TOTO JE VELMI DLHA CAPS SPRAVA"), now=1000.0)
        self.assertEqual(result.action, "delete")
        self.assertEqual(result.warning, "")

    def test_allowed_domain_subdomain(self):
        mod = self.moderator()
        result = mod.check(ChatMessage(
            "kick", "x", "klip https://clips.twitch.tv/abc"),
            now=1000.0)
        self.assertEqual(result.action, "allow")


class DiscordModuleTest(unittest.TestCase):
    def module(self, cfg=None, http=None):
        cfg = cfg or make_config()
        return DiscordModule(lambda: cfg, http=http)

    def test_parse_command_ping_and_custom(self):
        commands = [{"name": "discord", "response": "Odkaz v popise",
                     "enabled": True}]
        self.assertIn("Pong", parse_command("!ping", "!", commands))
        self.assertEqual(parse_command("!discord", "!", commands),
                         "Odkaz v popise")
        self.assertIsNone(parse_command("ahoj", "!", commands))
        self.assertIsNone(parse_command("!neznamy", "!", commands))

    def test_invite_url(self):
        url = invite_url("123456")
        self.assertIn("client_id=123456", url)
        self.assertIn("scope=bot", url)
        self.assertEqual(invite_url("abc"), "")

    def test_live_tracker_only_on_transition(self):
        tracker = LiveTracker()
        self.assertFalse(tracker.update("twitch", True))   # prvý dotaz
        self.assertFalse(tracker.update("twitch", True))
        self.assertFalse(tracker.update("twitch", False))
        self.assertTrue(tracker.update("twitch", True))    # štart
        self.assertFalse(tracker.update("twitch", True))

    def test_live_embed(self):
        embed = build_live_embed("kick", "streamer", title="Hráme!",
                                 url="https://kick.com/streamer")
        self.assertIn("streamer", embed["title"])
        self.assertEqual(embed["description"], "Hráme!")
        self.assertEqual(embed["url"], "https://kick.com/streamer")

    def test_welcome_member_add(self):
        sent = []

        def fake_http(method, url, **kw):
            sent.append((url, kw.get("body")))
            return 200, {}

        cfg = make_config()
        cfg["discord"].update({"enabled": True,
                               "welcome_channel_id": "111"})
        module = self.module(cfg, http=fake_http)
        with patch.dict(os.environ, {"DISCORD_BOT_TOKEN": "secret"}):
            module.handle_event("GUILD_MEMBER_ADD", {
                "user": {"id": "999", "username": "novy"}})
        self.assertEqual(len(sent), 1)
        self.assertIn("/channels/111/messages", sent[0][0])
        self.assertIn("<@999>", sent[0][1]["content"])
        self.assertNotIn("secret", json.dumps(sent))

    def test_message_command_reply_and_bot_ignored(self):
        sent = []
        cfg = make_config()
        cfg["discord"]["enabled"] = True
        module = self.module(
            cfg, http=lambda m, u, **k: (sent.append(k.get("body")),
                                         (200, {}))[1])
        with patch.dict(os.environ, {"DISCORD_BOT_TOKEN": "x"}):
            module.handle_event("MESSAGE_CREATE", {
                "channel_id": "5", "content": "!ping",
                "author": {"id": "1", "bot": False}})
            module.handle_event("MESSAGE_CREATE", {
                "channel_id": "5", "content": "!ping",
                "author": {"id": "2", "bot": True}})
        self.assertEqual(len(sent), 1)
        self.assertIn("Pong", sent[0]["content"])

    def test_live_announcement_once(self):
        sent = []

        def fake_http(method, url, **kw):
            if "helix/streams" in url:
                return 200, {"data": [{"title": "Live titulok"}]}
            sent.append((url, kw.get("body")))
            return 200, {}

        cfg = make_config()
        cfg["platforms"]["twitch"]["channel"] = "streamer"
        cfg["discord"].update({"enabled": True,
                               "live_channel_id": "222",
                               "live_platforms": ["twitch"],
                               "live_ping_role": True,
                               "live_role_id": "333"})
        module = self.module(cfg, http=fake_http)
        env = {"DISCORD_BOT_TOKEN": "x", "TWITCH_ACCESS_TOKEN": "t",
               "TWITCH_CLIENT_ID": "c"}
        with patch.dict(os.environ, env):
            # prvý dotaz: stream už beží, neoznamuje sa
            self.assertEqual(module.check_live(now=1000.0), [])
            module._tracker.update("twitch", False)
            announced = module.check_live(now=2000.0)
            self.assertEqual(announced, ["twitch"])
            # znova už neoznámi
            self.assertEqual(module.check_live(now=3000.0), [])
        self.assertEqual(len(sent), 1)
        self.assertIn("<@&333>", sent[0][1]["content"])
        self.assertEqual(sent[0][1]["embeds"][0]["description"],
                         "Live titulok")

    def test_status_without_token(self):
        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop("DISCORD_BOT_TOKEN", None)
            status = self.module().status()
        self.assertIn("nepripojený", status["state"])


class YouTubeNextTest(unittest.TestCase):
    def test_first_poll_skips_history_and_own_messages(self):
        from n1ght_stream_bot.adapters import YouTubeAdapter
        messages, events = [], []
        adapter = YouTubeAdapter(messages.append,
                                 lambda p, t, d: events.append((t, d)))
        pages = [
            {"items": [{"id": "1", "snippet": {
                "type": "textMessageEvent",
                "displayMessage": "!discord"},
                "authorDetails": {"displayName": "stary",
                                  "channelId": "UC1"}}],
             "nextPageToken": "p2", "pollingIntervalMillis": 5000},
            {"items": [
                {"id": "2", "snippet": {"type": "textMessageEvent",
                                        "displayMessage": "!discord"},
                 "authorDetails": {"displayName": "divak",
                                   "channelId": "UC2"}},
                {"id": "3", "snippet": {"type": "textMessageEvent",
                                        "displayMessage": "vlastna"},
                 "authorDetails": {"displayName": "streamer",
                                   "channelId": "UCown"}},
                {"id": "4", "snippet": {"type": "newSponsorEvent",
                                        "displayMessage": ""},
                 "authorDetails": {"displayName": "clen",
                                   "channelId": "UC3"}}],
             "nextPageToken": "p3", "pollingIntervalMillis": 5000},
        ]
        calls = {"n": 0}

        def fake_request(method, url, **kw):
            page = pages[min(calls["n"], len(pages) - 1)]
            calls["n"] += 1
            if calls["n"] >= 2:
                adapter.stop()
            return 200, page

        env = {"YOUTUBE_ACCESS_TOKEN": "t",
               "YOUTUBE_LIVE_CHAT_ID": "chat1",
               "YOUTUBE_CHANNEL_ID": "UCown"}
        with patch.dict(os.environ, env), \
                patch("n1ght_stream_bot.adapters.request_json",
                      fake_request):
            adapter.run_forever()
        self.assertEqual([m.user for m in messages], ["divak"])
        self.assertEqual(messages[0].user_id, "UC2")
        self.assertEqual([t for t, _ in events], ["newSponsorEvent"])


class ConfigCompatTest(unittest.TestCase):
    def test_old_config_merges_new_sections(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps({
                "platforms": {"kick": {"enabled": True,
                                       "channel": "streamer"}},
                "moderation": {"enabled": False}}), encoding="utf-8")
            cfg = config_mod.load_config(path)
        self.assertEqual(cfg["platforms"]["kick"]["channel"],
                         "streamer")
        self.assertFalse(cfg["moderation"]["enabled"])
        for section in ("discord", "sound_alerts", "clips",
                        "follower_goal", "shoutout", "loyalty"):
            self.assertIn(section, cfg)
        self.assertFalse(cfg["discord"]["enabled"])


if __name__ == "__main__":
    unittest.main()
