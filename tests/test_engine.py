import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from n1ght_stream_bot.config import DEFAULT_CONFIG, load_config, save_config
from n1ght_stream_bot.engine import ChatMessage, CommandEngine, Moderator, TimerEngine


def msg(text, platform="kick", user="Jano", roles=None):
    return ChatMessage(platform=platform, user=user, text=text, roles=roles or [])


class Commands(unittest.TestCase):
    def setUp(self):
        self.engine = CommandEngine(DEFAULT_CONFIG["commands"])

    def test_discord_command(self):
        self.assertIn("Discord", self.engine.handle(msg("!discord"), now=100))

    def test_cooldown(self):
        self.assertIsNotNone(self.engine.handle(msg("!discord"), now=100))
        self.assertIsNone(self.engine.handle(msg("!discord"), now=105))
        self.assertIsNotNone(self.engine.handle(msg("!discord"), now=111))

    def test_unknown_and_plain_text(self):
        self.assertIsNone(self.engine.handle(msg("!neznamy"), now=1))
        self.assertIsNone(self.engine.handle(msg("ahoj"), now=1))

    def test_platform_toggle(self):
        engine = CommandEngine([{"name": "x", "response": "ok", "enabled": True,
                                 "platforms": ["twitch"], "cooldown_seconds": 0}])
        self.assertIsNone(engine.handle(msg("!x", platform="kick"), now=1))
        self.assertEqual(engine.handle(msg("!x", platform="twitch"), now=1), "ok")


class Moderation(unittest.TestCase):
    def setUp(self):
        rules = dict(DEFAULT_CONFIG["moderation"], banned_words=["nadavka"])
        self.mod = Moderator(rules)

    def test_banned_word_timeout(self):
        self.assertEqual(self.mod.check(msg("si nadavka"), now=1).action, "timeout")

    def test_foreign_link_deleted_allowed_kept(self):
        self.assertEqual(self.mod.check(msg("pozri evil.example.com"), now=1).action, "delete")
        self.assertEqual(self.mod.check(msg("pozri kick.com/jaynight98"), now=2).action, "allow")

    def test_caps(self):
        self.assertEqual(self.mod.check(msg("TOTO JE VELMI HLASNE"), now=1).action, "delete")

    def test_spam_repeats(self):
        for i in range(3):
            self.assertEqual(self.mod.check(msg("spam"), now=i).action, "allow")
        self.assertEqual(self.mod.check(msg("spam"), now=4).action, "timeout")

    def test_moderator_exempt(self):
        self.assertEqual(self.mod.check(msg("nadavka", roles=["moderator"]), now=1).action, "allow")


class Timers(unittest.TestCase):
    def test_due_after_interval_and_chat_activity(self):
        timers = TimerEngine([{"name": "t", "message": "hi", "interval_minutes": 15,
                               "enabled": True, "platforms": ["kick"], "min_chat_lines": 2}])
        self.assertEqual(timers.due("kick", now=0), [])          # prvý interval od štartu
        self.assertEqual(timers.due("kick", now=900), [])        # chat nežije
        timers.note_chat_line(); timers.note_chat_line()
        self.assertEqual(timers.due("kick", now=901), ["hi"])
        self.assertEqual(timers.due("twitch", now=2000), [])     # iná platforma


class Config(unittest.TestCase):
    def test_roundtrip(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            cfg = load_config(path)
            cfg["platforms"]["kick"]["enabled"] = True
            save_config(cfg, path)
            self.assertTrue(load_config(path)["platforms"]["kick"]["enabled"])


if __name__ == "__main__":
    unittest.main()
