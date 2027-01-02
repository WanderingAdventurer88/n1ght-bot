import copy
import random
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from n1ght_stream_bot.config import DEFAULT_CONFIG
from n1ght_stream_bot.engine import ChatMessage
from n1ght_stream_bot.features import InteractiveEngine, PointsStore


def msg(text, platform="kick", user="Jano", roles=None):
    return ChatMessage(platform=platform, user=user, text=text, roles=roles or [])


MOD = ["moderator"]


class FeaturesBase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.points = PointsStore(Path(self.tmp.name) / "points.json",
                                  starting_points=100)
        self.cfg = copy.deepcopy(DEFAULT_CONFIG)
        self.cfg["app"]["language"] = "sk"
        self.engine = InteractiveEngine(self.cfg, points=self.points,
                                        rng=random.Random(42))

    def tearDown(self):
        self.tmp.cleanup()


class Points(FeaturesBase):
    def test_starting_balance_and_persistence(self):
        self.assertEqual(self.points.balance("kick", "Jano"), 100)
        self.points.add("kick", "Jano", 50)
        reloaded = PointsStore(Path(self.tmp.name) / "points.json")
        self.assertEqual(reloaded.balance("kick", "jano"), 150)
        self.assertEqual(reloaded.balance("twitch", "Jano"), 100)  # per platforma

    def test_body_command_and_cooldown(self):
        self.assertIn("100 bodov", self.engine.handle(msg("!body"), now=0))
        self.assertIsNone(self.engine.handle(msg("!body"), now=1))
        self.assertIn("100 bodov", self.engine.handle(msg("!body"), now=10))


class Games(FeaturesBase):
    def test_kocky_win_lose_draw_accounting(self):
        before = self.points.balance("kick", "Jano")
        reply = self.engine.handle(msg("!kocky 50"), now=0)
        self.assertIn("🎲", reply)
        self.assertIn(self.points.balance("kick", "Jano"), (before - 50, before, before + 50))

    def test_kocky_rejects_bad_bets(self):
        self.assertIn("stávku", self.engine.handle(msg("!kocky"), now=0))
        self.assertIn("10–1000", self.engine.handle(msg("!kocky 5"), now=10))
        self.assertIn("len 100", self.engine.handle(msg("!kocky 500"), now=20))
        self.assertEqual(self.points.balance("kick", "Jano"), 100)

    def test_coinflip_choice_and_payout(self):
        reply = self.engine.handle(msg("!coinflip hlava 40"), now=0)
        self.assertIn("🪙", reply)
        self.assertIn(self.points.balance("kick", "Jano"), (60, 140))
        self.assertIn("!coinflip hlava", self.engine.handle(msg("!coinflip 40"), now=10))

    def test_games_disabled_per_platform(self):
        self.cfg["games"]["platforms"] = ["twitch"]
        self.assertIsNone(self.engine.handle(msg("!kocky 50", platform="kick"), now=0))
        self.assertIsNotNone(self.engine.handle(msg("!kocky 50", platform="twitch"), now=0))


class Predictions(FeaturesBase):
    def test_full_prediction_flow(self):
        # len moderátor spúšťa
        self.assertIn("moderátor", self.engine.handle(
            msg("!predpoved Vyhráme? | áno | nie"), now=0))
        reply = self.engine.handle(
            msg("!predpoved Vyhráme? | áno | nie", user="Mod", roles=MOD), now=0)
        self.assertIn("🎯", reply)
        self.assertIn("tipuje", self.engine.handle(msg("!tip 1 60"), now=1))
        self.assertIn("už si tipoval", self.engine.handle(msg("!tip 2 10"), now=2))
        self.assertIn("tipuje", self.engine.handle(msg("!tip 2 30", user="Petra"), now=3))
        self.assertEqual(self.points.balance("kick", "Jano"), 40)
        self.assertIn("Bank: 90", self.engine.handle(msg("!predpoved-stav"), now=4))
        # koniec len moderátor; víťaz berie celý bank
        self.assertIn("moderátor", self.engine.handle(msg("!predpoved-koniec 1"), now=5))
        reply = self.engine.handle(msg("!predpoved-koniec 1", user="Mod", roles=MOD), now=6)
        self.assertIn("+90", reply)
        self.assertEqual(self.points.balance("kick", "Jano"), 130)
        self.assertEqual(self.points.balance("kick", "Petra"), 70)

    def test_prediction_no_winner_refunds(self):
        self.engine.handle(msg("!predpoved X? | a | b", user="Mod", roles=MOD), now=0)
        self.engine.handle(msg("!tip 1 50"), now=1)
        reply = self.engine.handle(msg("!predpoved-koniec 2", user="Mod", roles=MOD), now=2)
        self.assertIn("vracajú", reply)
        self.assertEqual(self.points.balance("kick", "Jano"), 100)

    def test_prediction_invalid_option_keeps_running(self):
        self.engine.handle(msg("!predpoved X? | a | b", user="Mod", roles=MOD), now=0)
        self.assertIn("1–2", self.engine.handle(
            msg("!predpoved-koniec 9", user="Mod", roles=MOD), now=1))
        self.assertIn("kick", self.engine.predictions)


class Polls(FeaturesBase):
    def test_poll_flow(self):
        self.assertIn("moderátor", self.engine.handle(msg("!anketa Hra? | GTA | CS2"), now=0))
        self.engine.handle(msg("!anketa Hra? | GTA | CS2", user="Mod", roles=MOD), now=0)
        self.assertIsNone(self.engine.handle(msg("!hlas 1"), now=1))  # tichý hlas
        self.engine.handle(msg("!hlas 1", user="Petra"), now=2)
        self.engine.handle(msg("!hlas 2", user="Petra"), now=3)  # zmena hlasu
        self.assertIn("Hlasov: 2", self.engine.handle(msg("!anketa-stav"), now=4))
        reply = self.engine.handle(msg("!anketa-koniec", user="Mod", roles=MOD), now=5)
        self.assertIn("Anketa skončila", reply)


class SongRequests(FeaturesBase):
    def test_sr_youtube_link_title_and_queue(self):
        reply = self.engine.handle(
            msg("!sr https://www.youtube.com/watch?v=abcdefghijk"), now=0)
        self.assertIn("pozíciu 1", reply)
        self.assertIn("už vo fronte", self.engine.handle(
            msg("!sr https://youtu.be/abcdefghijk", user="Petra"), now=20))
        self.assertIn("len YouTube", self.engine.handle(
            msg("!sr https://evil.example.com/x", user="Petra"), now=40))
        self.assertIn("pozíciu 2", self.engine.handle(
            msg("!sr nejaká pieseň", user="Petra"), now=60))
        self.assertIn("Fronta:", self.engine.handle(msg("!fronta"), now=80))

    def test_skip_mod_only(self):
        self.engine.handle(msg("!sr pieseň jedna"), now=0)
        self.engine.handle(msg("!sr pieseň dva", user="Petra"), now=1)
        self.assertIn("moderátor", self.engine.handle(msg("!skip"), now=2))
        reply = self.engine.handle(msg("!skip", user="Mod", roles=MOD), now=3)
        self.assertIn("Preskočené: pieseň jedna", reply)
        self.assertIn("pieseň dva", reply)

    def test_per_user_limit(self):
        for i in range(3):
            self.engine.handle(msg(f"!sr pieseň {i}"), now=i * 20)
        self.assertIn("max 3", self.engine.handle(msg("!sr ďalšia"), now=100))


if __name__ == "__main__":
    unittest.main()
