"""Testy zálohy (backup), štatistík (analytics) a plánovača (scheduler)."""
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from n1ght_stream_bot import analytics, backup, scheduler

TZ = timezone(timedelta(hours=1))


def at(day, hour=19, minute=0):
    return datetime(2027, 1, day, hour, minute, tzinfo=TZ)


class BackupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name) / "app"
        self.base.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, content):
        path = self.base / name
        if isinstance(content, str):
            path.write_text(content, encoding="utf-8")
        else:
            path.write_text(json.dumps(content), encoding="utf-8")
        return path

    def test_export_excludes_env_and_secret_keys(self):
        self.write(".env", "NEJAKA_HODNOTA=nesmie-byt-v-zalohe\n")
        self.write("config.json", {
            "bot_name": "Test",
            "commands": [{"name": "discord", "response": "odkaz"}],
            "timers": [{"name": "t", "message": "ahoj"}],
            "api_token": "nesmie-byt-v-zalohe",
            "nested": {"password": "nesmie-byt-v-zalohe", "ok": 1},
            "notifications": {"discord_webhook_enabled": True},
        })
        self.write("points.json", {"twitch:divak": 250})
        self.write("welcomed-users.json", {"twitch": ["divak"]})

        data = backup.export_backup(self.base)
        self.assertEqual(data["format"], "n1ght-bot-backup")
        self.assertFalse(data["contains_tokens"])
        self.assertIn(".env", data["note"])
        self.assertNotIn(".env", data["files"])
        raw = backup.export_backup_bytes(self.base).decode("utf-8")
        self.assertNotIn("nesmie-byt-v-zalohe", raw)
        config = data["files"]["config.json"]
        self.assertNotIn("api_token", config)
        self.assertEqual(config["nested"], {"ok": 1})
        # Bežný prepínač sa odstrániť nesmie.
        self.assertTrue(config["notifications"]["discord_webhook_enabled"])
        self.assertEqual(sorted(data["stripped_secret_keys"]),
                         ["api_token", "nested.password"])
        self.assertEqual(data["files"]["points.json"],
                         {"twitch:divak": 250})

    def test_export_skips_corrupt_and_missing(self):
        self.write("config.json", "{rozbity json")
        self.write("points.json", [1, 2, 3])  # zlý typ
        data = backup.export_backup(self.base)
        self.assertEqual(data["files"], {})
        self.assertEqual({s["file"] for s in data["skipped"]},
                         {"config.json", "points.json"})

    def test_roundtrip_with_bak(self):
        self.write("config.json", {"bot_name": "Stary"})
        self.write("points.json", {"kick:a": 10})
        exported = backup.export_backup_bytes(self.base)

        other = Path(self.tmp.name) / "nova-app"
        other.mkdir()
        (other / "config.json").write_text(
            json.dumps({"bot_name": "Povodny"}), encoding="utf-8")

        report = backup.import_backup(other, exported)
        self.assertTrue(report["ok"])
        self.assertTrue(report["complete"])
        self.assertEqual(sorted(report["imported"]),
                         ["config.json", "points.json"])
        self.assertEqual(report["backups"], ["config.json.bak"])
        self.assertEqual(
            json.loads((other / "config.json").read_text())["bot_name"],
            "Stary")
        self.assertEqual(
            json.loads((other / "config.json.bak").read_text())["bot_name"],
            "Povodny")
        self.assertEqual(json.loads((other / "points.json").read_text()),
                         {"kick:a": 10})

    def test_import_rejects_traversal_and_unknown(self):
        payload = {
            "format": "n1ght-bot-backup", "version": 1,
            "files": {
                "../.env": {"x": 1},
                ".env": {"x": 1},
                "/etc/passwd": {"x": 1},
                "sub/config.json": {"x": 1},
                "neznamy.json": {"x": 1},
                "points.json": {"kick:a": "vela"},  # zlý typ bodov
                "config.json": {"bot_name": "OK",
                                "access_token": "nesmie-prejst"},
            },
        }
        report = backup.import_backup(self.base, json.dumps(payload))
        self.assertTrue(report["ok"])          # config prešiel
        self.assertFalse(report["complete"])
        self.assertEqual(report["imported"], ["config.json"])
        rejected = {r["file"] for r in report["rejected"]}
        self.assertEqual(rejected, {"../.env", ".env", "/etc/passwd",
                                    "sub/config.json", "neznamy.json",
                                    "points.json"})
        self.assertFalse((self.base / ".env").exists())
        self.assertFalse((Path(self.tmp.name) / ".env").exists())
        config = json.loads((self.base / "config.json").read_text())
        self.assertEqual(config, {"bot_name": "OK"})
        self.assertEqual(report["stripped_secret_keys"], ["access_token"])

    def test_import_rejects_garbage(self):
        for bad in (b"nie je json", "{}", json.dumps(
                {"format": "ine", "version": 1, "files": {}}),
                json.dumps({"format": "n1ght-bot-backup", "version": 99,
                            "files": {"config.json": {}}})):
            report = backup.import_backup(self.base, bad)
            self.assertFalse(report["ok"], bad)
            self.assertIsNotNone(report["error"])
        self.assertEqual(list(self.base.iterdir()), [])

    def test_analytics_jsonl_roundtrip(self):
        (self.base / "analytics-events.jsonl").write_text(
            '{"ts": "2027-01-01T19:00:00+01:00", "type": "chat_message",'
            ' "platform": "kick", "user": "a"}\n', encoding="utf-8")
        exported = backup.export_backup(self.base)
        self.assertEqual(len(exported["files"]["analytics-events.jsonl"]), 1)

        other = Path(self.tmp.name) / "nova"
        report = backup.import_backup(other, exported)
        self.assertTrue(report["ok"])
        lines = (other / "analytics-events.jsonl").read_text().splitlines()
        self.assertEqual(json.loads(lines[0])["user"], "a")

    def test_backup_filename(self):
        self.assertEqual(
            backup.backup_filename(datetime(2027, 1, 2, 19, 30, 5)),
            "n1ght-bot-zaloha-20270102-193005.json")


class AnalyticsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_summary_aggregation(self):
        now = at(10)
        for user, when in [("Anna", at(10)), ("anna", at(10, 20)),
                           ("Boris", at(10)), ("Anna", at(9)),
                           ("Stary", at(1))]:  # mimo 7-dňového rozsahu
            self.assertTrue(analytics.record_chat_message(
                "twitch", user, timestamp=when, base_dir=self.base))
        analytics.record_command("twitch", "Anna", "!Discord",
                                 timestamp=at(10), base_dir=self.base)
        analytics.record_command("kick", "Boris", "discord",
                                 timestamp=at(10), base_dir=self.base)
        analytics.record_command("kick", "Boris", "socials",
                                 timestamp=at(9), base_dir=self.base)
        analytics.record_followers("twitch", 100, timestamp=at(9),
                                   base_dir=self.base)
        analytics.record_followers("twitch", 110, timestamp=at(10),
                                   base_dir=self.base)
        analytics.record_followers("twitch", 105, timestamp=at(10, 18),
                                   base_dir=self.base)
        analytics.record_viewers("twitch", 30, timestamp=at(10, 18),
                                 base_dir=self.base)
        analytics.record_viewers("twitch", 55, timestamp=at(10),
                                 base_dir=self.base)
        analytics.record_viewers("twitch", 40, timestamp=at(10, 21),
                                 base_dir=self.base)

        result = analytics.summary(days=7, base_dir=self.base, now=now)
        self.assertEqual(result["since"], "2027-01-04")
        self.assertEqual(result["until"], "2027-01-10")
        self.assertEqual(result["totals"]["chat_messages"], 4)
        self.assertEqual(result["totals"]["commands"], 3)
        self.assertEqual(result["totals"]["unique_chatters"], 2)
        self.assertEqual(result["top_chatters"][0],
                         {"user": "Anna", "platform": "twitch",
                          "messages": 3})
        self.assertEqual(result["top_commands"][0],
                         {"command": "discord", "count": 2})
        self.assertEqual(result["by_platform"]["twitch"]["chat_messages"], 4)
        self.assertEqual(len(result["daily"]), 7)
        self.assertEqual(result["daily"][-1],
                         {"date": "2027-01-10", "chat_messages": 3,
                          "commands": 2, "unique_chatters": 2})
        self.assertEqual(result["daily"][0]["chat_messages"], 0)
        # Posledný snapshot dňa vyhráva (110 o 19:00 po 105 o 18:00).
        self.assertEqual(result["followers_series"], [
            {"date": "2027-01-09", "platform": "twitch", "followers": 100},
            {"date": "2027-01-10", "platform": "twitch", "followers": 110}])
        self.assertEqual(result["viewers_series"], [
            {"date": "2027-01-10", "platform": "twitch",
             "viewers": 55, "last": 40}])
        self.assertEqual(result["followers_latest"], {"twitch": 110})
        self.assertEqual(result["viewers_latest"], {"twitch": 40})

    def test_empty_and_corrupt_lines(self):
        result = analytics.summary(days=3, base_dir=self.base, now=at(5))
        self.assertEqual(result["totals"]["events"], 0)
        self.assertEqual(len(result["daily"]), 3)

        (self.base / "analytics-events.jsonl").write_text(
            "rozbity riadok\n"
            '{"ts": "zly cas", "type": "chat_message"}\n'
            '{"ts": "2027-01-05T19:00:00+01:00", "type": "chat_message",'
            ' "platform": "kick", "user": "x"}\n', encoding="utf-8")
        result = analytics.summary(days=3, base_dir=self.base, now=at(5))
        self.assertEqual(result["totals"]["chat_messages"], 1)

    def test_record_validation_and_prune(self):
        self.assertFalse(analytics.record_event("", base_dir=self.base))
        analytics.record_chat_message("kick", "stary", timestamp=at(1),
                                      base_dir=self.base)
        analytics.record_chat_message("kick", "novy", timestamp=at(10),
                                      base_dir=self.base)
        removed = analytics.prune(older_than_days=5, base_dir=self.base,
                                  now=at(10))
        self.assertEqual(removed, 1)
        result = analytics.summary(days=30, base_dir=self.base, now=at(10))
        self.assertEqual(result["totals"]["chat_messages"], 1)


class SchedulerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_add_list_remove_persistence(self):
        first = scheduler.add_stream(
            "Večerný stream", at(12), platforms=["Kick", "twitch"],
            base_dir=self.base)
        scheduler.add_stream("Ranný stream", "2027-01-11 09:00",
                             offsets=[60, 60, -5, 999999],
                             base_dir=self.base)
        self.assertTrue(first["id"])
        self.assertEqual(first["platforms"], ["kick", "twitch"])
        self.assertEqual(first["announce_offsets_minutes"], [1440, 60, 10])

        streams = scheduler.list_streams(now=at(10), base_dir=self.base)
        self.assertEqual([s["title"] for s in streams],
                         ["Ranný stream", "Večerný stream"])
        self.assertEqual(streams[0]["announce_offsets_minutes"], [60])

        # Nová inštancia (reštart) vidí tie isté dáta.
        fresh = scheduler.StreamScheduler(self.base / "stream-schedule.json")
        self.assertEqual(len(fresh.list_streams(now=at(10))), 2)

        self.assertTrue(scheduler.remove_stream(first["id"],
                                                base_dir=self.base))
        self.assertFalse(scheduler.remove_stream(first["id"],
                                                 base_dir=self.base))
        self.assertEqual(len(scheduler.list_streams(
            now=at(10), base_dir=self.base)), 1)

    def test_add_validation(self):
        with self.assertRaises(ValueError):
            scheduler.add_stream("  ", at(12), base_dir=self.base)
        with self.assertRaises(ValueError):
            scheduler.add_stream("Stream", "nie je cas",
                                 base_dir=self.base)

    def test_due_announcements_no_duplicates(self):
        stream = scheduler.add_stream(
            "Herný večer", at(12, 19), offsets=[1440, 60, 10],
            base_dir=self.base)
        sid = stream["id"]

        # Deň pred: splatné len 1440.
        due = scheduler.due_announcements(now=at(11, 19),
                                          base_dir=self.base)
        self.assertEqual([d["offset_minutes"] for d in due], [1440])
        self.assertIn("Zajtra", due[0]["message"])
        self.assertEqual(due[0]["key"], f"{sid}:1440")
        # Samotné due nič nemení – bez mark_sent ostáva splatné.
        self.assertEqual(len(scheduler.due_announcements(
            now=at(11, 19), base_dir=self.base)), 1)

        self.assertTrue(scheduler.mark_sent(sid, 1440,
                                            base_dir=self.base))
        self.assertEqual(scheduler.due_announcements(
            now=at(11, 19), base_dir=self.base), [])

        # Hodinu pred: splatné 60.
        due = scheduler.due_announcements(now=at(12, 18),
                                          base_dir=self.base)
        self.assertEqual([d["offset_minutes"] for d in due], [60])
        self.assertEqual(due[0]["minutes_until"], 60)
        scheduler.mark_sent(sid, 60, base_dir=self.base)

        # 10 minút pred + po začiatku už nič (všetko odoslané).
        due = scheduler.due_announcements(now=at(12, 18, 55),
                                          base_dir=self.base)
        self.assertEqual([d["offset_minutes"] for d in due], [10])
        scheduler.mark_sent(sid, 10, base_dir=self.base)
        self.assertEqual(scheduler.due_announcements(
            now=at(12, 19, 30), base_dir=self.base), [])
        self.assertFalse(scheduler.mark_sent("neexistuje", 10,
                                             base_dir=self.base))

    def test_superseded_offsets_when_bot_was_off(self):
        stream = scheduler.add_stream(
            "Stream", at(12, 19), offsets=[1440, 60, 10],
            base_dir=self.base)
        # Bot sa zapne až 30 minút pred streamom: 1440 aj 60 sú splatné,
        # vráti sa len najaktuálnejšie (60) a mark_sent pohltí aj 1440.
        due = scheduler.due_announcements(now=at(12, 18, 30),
                                          base_dir=self.base)
        self.assertEqual(len(due), 1)
        self.assertEqual(due[0]["offset_minutes"], 60)
        self.assertEqual(due[0]["superseded_offsets"], [1440])
        scheduler.mark_sent(stream["id"], 60, base_dir=self.base)
        self.assertEqual(scheduler.due_announcements(
            now=at(12, 18, 31), base_dir=self.base), [])
        # 10-minútové ešte príde.
        due = scheduler.due_announcements(now=at(12, 18, 50),
                                          base_dir=self.base)
        self.assertEqual([d["offset_minutes"] for d in due], [10])

    def test_past_stream_not_due_and_prune(self):
        scheduler.add_stream("Starý", at(5), offsets=[60, 0],
                             base_dir=self.base)
        self.assertEqual(scheduler.due_announcements(
            now=at(10), base_dir=self.base), [])
        self.assertEqual(scheduler.list_streams(now=at(10),
                                                base_dir=self.base), [])
        self.assertEqual(len(scheduler.list_streams(
            include_past=True, now=at(10), base_dir=self.base)), 1)
        self.assertEqual(scheduler.prune_past(days=3, now=at(10),
                                              base_dir=self.base), 1)
        self.assertEqual(scheduler.list_streams(
            include_past=True, now=at(10), base_dir=self.base), [])

    def test_offset_zero_and_custom_message(self):
        scheduler.add_stream(
            "Špeciál", at(12, 19), offsets=[0],
            message="🔴 {title} práve začína ({time})!",
            platforms=["kick"], base_dir=self.base)
        due = scheduler.due_announcements(now=at(12, 19, 5),
                                          base_dir=self.base)
        self.assertEqual(len(due), 1)
        self.assertEqual(due[0]["message"],
                         "🔴 Špeciál práve začína (19:00)!")
        self.assertEqual(due[0]["platforms"], ["kick"])
        # Po grace okne (15 min) už nie.
        self.assertEqual(scheduler.due_announcements(
            now=at(12, 19, 20), base_dir=self.base), [])

    def test_update_resets_announced_on_time_change(self):
        stream = scheduler.add_stream("Stream", at(12), offsets=[60],
                                      base_dir=self.base)
        scheduler.mark_sent(stream["id"], 60, base_dir=self.base)
        updated = scheduler.update_stream(
            stream["id"], base_dir=self.base, title="Nový názov")
        self.assertEqual(updated["announced_offsets_minutes"], [60])
        updated = scheduler.update_stream(
            stream["id"], base_dir=self.base, starts_at=at(13))
        self.assertEqual(updated["announced_offsets_minutes"], [])
        self.assertIsNone(scheduler.update_stream(
            "neexistuje", base_dir=self.base, title="x"))


if __name__ == "__main__":
    unittest.main()
