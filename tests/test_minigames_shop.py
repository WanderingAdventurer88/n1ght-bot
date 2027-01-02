"""Testy minihier (!duel !kviz !loteria) a obchodu za body."""
import copy
import random
import tempfile
import unittest
from pathlib import Path

from n1ght_stream_bot.config import DEFAULT_CONFIG
from n1ght_stream_bot.engine import ChatMessage
from n1ght_stream_bot.features import InteractiveEngine, PointsStore, ShopStore
from n1ght_stream_bot.quiz import QUESTIONS


def make_engine():
    tmp = tempfile.mkdtemp()
    config = copy.deepcopy(DEFAULT_CONFIG)
    config["app"]["language"] = "sk"
    points = PointsStore(Path(tmp) / "points.json", starting_points=100)
    shop = ShopStore(Path(tmp) / "shop.json")
    engine = InteractiveEngine(config, points=points,
                               rng=random.Random(42), shop=shop)
    return engine, points, shop


def msg(user, text, platform="kick", roles=None):
    return ChatMessage(platform=platform, user=user, text=text,
                       roles=roles or [])


class DuelTests(unittest.TestCase):
    def test_accept_winner_takes_bank(self):
        engine, points, _ = make_engine()
        reply = engine.handle(msg("anna", "!duel @boris 50"), now=0)
        self.assertIn("vyzýva @boris", reply)
        self.assertEqual(points.balance("kick", "anna"), 50)  # escrow
        reply = engine.handle(msg("boris", "!prijat"), now=10)
        self.assertIn("vyhráva", reply)
        total = (points.balance("kick", "anna")
                 + points.balance("kick", "boris"))
        self.assertEqual(total, 200)  # body sa nestratili ani nevytvorili
        self.assertEqual(engine.duels, [])

    def test_expiry_refunds_challenger(self):
        engine, points, _ = make_engine()
        engine.handle(msg("anna", "!duel @boris 50"), now=0)
        out = engine.poll_announcements(now=1000)
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0][0], "kick")
        self.assertEqual(points.balance("kick", "anna"), 100)

    def test_decline_refunds(self):
        engine, points, _ = make_engine()
        engine.handle(msg("anna", "!duel @boris 50"), now=0)
        reply = engine.handle(msg("boris", "!odmietnut"), now=5)
        self.assertIn("odmietol", reply)
        self.assertEqual(points.balance("kick", "anna"), 100)

    def test_cannot_duel_without_points(self):
        engine, points, _ = make_engine()
        reply = engine.handle(msg("anna", "!duel @boris 500"), now=0)
        self.assertIn("máš len 100", reply)
        self.assertEqual(engine.duels, [])


class QuizTests(unittest.TestCase):
    def test_first_correct_wins(self):
        engine, points, _ = make_engine()
        reply = engine.handle(msg("anna", "!kviz"), now=0)
        self.assertIn("KVÍZ", reply)
        quiz = engine.quizzes["kick"]
        wrong = engine.handle(msg("boris", "neviem"), now=5)
        self.assertIsNone(wrong)
        reply = engine.handle(msg("boris", quiz["answers"][0]), now=6)
        self.assertIn("Správne, @boris", reply)
        self.assertEqual(points.balance("kick", "boris"), 200)
        # Druhá správna odpoveď už nič nedá.
        self.assertIsNone(engine.handle(
            msg("anna", quiz["answers"][0]), now=7))

    def test_cooldown_and_mod_bypass(self):
        engine, _, _ = make_engine()
        engine.handle(msg("anna", "!kviz"), now=0)
        engine.quizzes.clear()
        reply = engine.handle(msg("anna", "!kviz"), now=10)
        self.assertIn("ďalší kvíz bude možný", reply)
        reply = engine.handle(
            msg("jaynight98", "!kviz", roles=["broadcaster"]), now=11)
        self.assertIn("KVÍZ", reply)

    def test_questions_count_and_no_repeat_bag(self):
        self.assertGreaterEqual(len(QUESTIONS), 30)
        engine, _, _ = make_engine()
        seen = [engine._next_question()[0] for _ in range(len(QUESTIONS))]
        self.assertEqual(len(set(seen)), len(QUESTIONS))

    def test_quiz_timeout_announces_answer(self):
        engine, _, _ = make_engine()
        engine.handle(msg("anna", "!kviz"), now=0)
        out = engine.poll_announcements(now=1000)
        self.assertIn("bez víťaza", out[0][1])


class LotteryTests(unittest.TestCase):
    def test_one_entry_per_name_across_platforms_and_draw(self):
        engine, points, _ = make_engine()
        reply = engine.handle(msg("anna", "!loteria 50"), now=0)
        self.assertIn("LOTÉRIA", reply)
        # Rovnaké meno z inej platformy sa neprijme.
        reply = engine.handle(msg("Anna", "!loteria", platform="twitch"),
                              now=5)
        self.assertIn("jeden vstup na meno", reply)
        reply = engine.handle(msg("boris", "!loteria", platform="twitch"),
                              now=6)
        self.assertIn("je v lotérii", reply)
        out = engine.poll_announcements(now=1000)
        self.assertEqual({p for p, _ in out}, {"kick", "twitch"})
        total = (points.balance("kick", "anna")
                 + points.balance("twitch", "boris"))
        self.assertEqual(total, 200)  # bank 100 víťazovi, nič navyše

    def test_single_entrant_refunded(self):
        engine, points, _ = make_engine()
        engine.handle(msg("anna", "!loteria 50"), now=0)
        out = engine.poll_announcements(now=1000)
        self.assertIn("bez žrebovania", out[0][1])
        self.assertEqual(points.balance("kick", "anna"), 100)


class ShopTests(unittest.TestCase):
    def test_insufficient_points_no_debit(self):
        engine, points, shop = make_engine()
        reply = engine.handle(msg("anna", "!kupit shoutout"), now=0)
        self.assertIn("nič sa ti nestrhlo", reply.lower())
        self.assertEqual(points.balance("kick", "anna"), 100)
        self.assertEqual(shop.purchases(), [])

    def test_buy_shoutout_debits_and_records(self):
        engine, points, shop = make_engine()
        points.add("kick", "anna", 500)
        reply = engine.handle(msg("anna", "!kupit shoutout"), now=0)
        self.assertIn("SHOUTOUT pre @anna", reply)
        self.assertEqual(points.balance("kick", "anna"), 350)
        purchases = shop.purchases()
        self.assertEqual(len(purchases), 1)
        self.assertEqual(purchases[0]["item"], "shoutout")
        self.assertFalse(purchases[0]["done"])
        self.assertTrue(shop.mark_done(purchases[0]["id"]))
        self.assertTrue(shop.purchases()[0]["done"])

    def test_buy_game_choice_records_note(self):
        engine, points, shop = make_engine()
        points.add("kick", "anna", 2000)
        reply = engine.handle(
            msg("anna", "!kupit vyber-hry Minecraft"), now=0)
        self.assertIn("kúpené: vyber-hry", reply)
        self.assertEqual(shop.purchases()[0]["note"], "Minecraft")

    def test_obchod_lists_prices(self):
        engine, _, _ = make_engine()
        reply = engine.handle(msg("anna", "!obchod"), now=0)
        self.assertIn("!kupit shoutout – 250", reply)
        self.assertIn("!kupit vyber-hry – 1000", reply)
        self.assertIn("!kupit vlastny-prikaz – 2000", reply)

    def test_help_lists_new_commands(self):
        engine, _, _ = make_engine()
        reply = engine.handle(msg("anna", "!help"), now=0)
        for command in ("!duel", "!kviz", "!loteria", "!obchod"):
            self.assertIn(command, reply)


if __name__ == "__main__":
    unittest.main()
