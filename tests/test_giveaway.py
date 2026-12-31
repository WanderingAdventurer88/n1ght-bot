"""Testy giveaway: prihlasovanie, podmienky, losovanie, prelosovanie, história,
váhy subov podľa tieru, panel víťaza a battle royale scenár."""
import http.client
import json
import os
import random
import socket
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from n1ght_stream_bot.adapters import KickAdapter, TwitchAdapter
from n1ght_stream_bot.dashboard import STATIC, make_handler
from _ensure_icons import ensure_icons

ensure_icons()
from n1ght_stream_bot.engine import ChatMessage
from n1ght_stream_bot.features import InteractiveEngine, PointsStore
from n1ght_stream_bot.giveaway import (GiveawayManager, battle_duration,
                                       detect_tier, normalize_arena,
                                       normalize_tier_weights)


def msg(user, text, platform="kick", roles=None):
    return ChatMessage(platform=platform, user=user, text=text, roles=roles or [])


class GiveawayTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.points = PointsStore(path=Path(self.tmp.name) / "points.json",
                                  starting_points=100)
        self.gw = GiveawayManager(points=self.points, rng=random.Random(42),
                                  history_path=Path(self.tmp.name) / "history.json")

    def tearDown(self):
        self.tmp.cleanup()

    def test_start_enter_draw_and_history(self):
        ok, announce = self.gw.start("Steam kľúč", "!giveaway", duration_minutes=10)
        self.assertTrue(ok)
        self.assertIn("Steam kľúč", announce)
        self.assertIn("je v hre", self.gw.handle_message(msg("anna", "!giveaway")))
        self.assertIn("je v hre", self.gw.handle_message(msg("boris", "!GIVEAWAY", "twitch")))
        self.assertIsNone(self.gw.handle_message(msg("anna", "!giveaway")))  # duplicitne
        self.assertIsNone(self.gw.handle_message(msg("cyril", "ahoj")))
        status = self.gw.status()
        self.assertEqual(len(status["active"]["entrants"]), 2)
        ok, result = self.gw.draw()
        self.assertTrue(ok)
        self.assertIn("vyhráva giveaway", result)
        self.assertTrue(result.startswith("🏆 @"), result)
        self.assertEqual(len(self.gw.status()["history"]), 1)

    def test_redraw_picks_someone_else(self):
        self.gw.start("Cena", "vyhra", duration_minutes=0)
        self.gw.handle_message(msg("anna", "vyhra"))
        self.gw.handle_message(msg("boris", "vyhra"))
        _, first = self.gw.draw()
        _, second = self.gw.draw(redraw=True)
        self.assertNotEqual(first, second)
        ok, _ = self.gw.draw(redraw=True)  # už nie je koho
        self.assertFalse(ok)

    def test_duration_closes_entries(self):
        self.gw.start("Cena", "!giveaway", duration_minutes=5, now=1000.0)
        self.assertIn("je v hre", self.gw.handle_message(msg("anna", "!giveaway"), now=1100.0))
        reply = self.gw.handle_message(msg("boris", "!giveaway"), now=2000.0)
        self.assertIn("uzavreté", reply)
        announcements = self.gw.poll_announcements(now=2000.0)
        self.assertEqual(len(announcements), 1)
        self.assertEqual(self.gw.poll_announcements(now=2001.0), [])  # len raz

    def test_subs_only_and_min_points(self):
        self.gw.start("Cena", "!giveaway", subs_only=True, min_points=500)
        reply = self.gw.handle_message(msg("anna", "!giveaway"))
        self.assertIn("len pre subov", reply)
        reply = self.gw.handle_message(msg("boris", "!giveaway", roles=["subscriber"]))
        self.assertIn("500 bodov", reply)  # má len štartovných 100
        self.points.add("kick", "cyril", 1000)
        reply = self.gw.handle_message(msg("cyril", "!giveaway", roles=["member"]))
        self.assertIn("je v hre", reply)

    def test_validation_and_empty_draw(self):
        self.assertFalse(self.gw.start("")[0])
        self.assertFalse(self.gw.start("Cena", "dve slova")[0])
        self.gw.start("Cena")
        self.assertFalse(self.gw.draw()[0])  # nikto prihlásený
        ok, _ = self.gw.stop()
        self.assertTrue(ok)
        self.assertIsNone(self.gw.status()["active"])

    def test_engine_routes_keyword(self):
        engine = InteractiveEngine({"games": {"enabled": True}}, points=self.points,
                                   rng=random.Random(1))
        engine.giveaway = self.gw
        self.gw.start("Cena", "!giveaway")
        reply = engine.handle(msg("anna", "!giveaway"))
        self.assertIn("je v hre", reply)


class GiveawayWeightsBattleTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.gw = GiveawayManager(
            rng=random.Random(7),
            history_path=Path(self.tmp.name) / "history.json")

    def tearDown(self):
        self.tmp.cleanup()

    def _enter(self, names, subs=()):
        for name in names:
            roles = ["subscriber"] if name in subs else []
            self.gw.handle_message(msg(name, "!giveaway", roles=roles))

    def test_sub_detected_from_badge_and_manual_toggle(self):
        self.gw.start("Cena", sub_weight=2)
        self._enter(["anna", "boris"], subs=["anna"])
        entrants = {e["user"]: e
                    for e in self.gw.status()["active"]["entrants"]}
        self.assertTrue(entrants["anna"]["sub"])
        self.assertFalse(entrants["boris"]["sub"])
        self.assertEqual(self.gw.status()["active"]["sub_weight"], 2)
        ok, _ = self.gw.set_sub("kick", "boris", True)
        self.assertTrue(ok)
        entrants = {e["user"]: e
                    for e in self.gw.status()["active"]["entrants"]}
        self.assertTrue(entrants["boris"]["sub"])
        self.assertFalse(self.gw.set_sub("kick", "nikto", True)[0])

    def test_weighted_draw_favours_subs(self):
        # 1 sub s váhou 9 vs 1 nesub: sub má vyhrávať ~90 % losovaní.
        wins = {"sub": 0, "plain": 0}
        for seed in range(400):
            gw = GiveawayManager(rng=random.Random(seed),
                                 history_path=Path(self.tmp.name) / "h.json")
            gw.start("Cena", sub_weight=9)
            gw.handle_message(msg("sub", "!giveaway", roles=["subscriber"]))
            gw.handle_message(msg("plain", "!giveaway"))
            _, message = gw.draw()
            wins["sub" if "@sub" in message else "plain"] += 1
        self.assertGreater(wins["sub"], wins["plain"] * 4)

    def test_equal_chance_ignores_sub(self):
        wins = {"sub": 0, "plain": 0}
        for seed in range(400):
            gw = GiveawayManager(rng=random.Random(seed),
                                 history_path=Path(self.tmp.name) / "h.json")
            # explicitný equal režim: sub nemá žiadnu výhodu
            # (predvolený režim bez parametrov je tier)
            gw.start("Cena", chance_mode="equal")
            gw.handle_message(msg("sub", "!giveaway", roles=["subscriber"]))
            gw.handle_message(msg("plain", "!giveaway"))
            _, message = gw.draw()
            wins["sub" if "@sub" in message else "plain"] += 1
        self.assertTrue(140 < wins["sub"] < 260, wins)

    def test_battle_winner_matches_draw_and_elimination_order(self):
        self.gw.start("Steam kľúč", sub_weight=2)
        names = [f"hrac{i}" for i in range(10)]
        self._enter(names, subs=["hrac1", "hrac2"])
        ok, announce, info = self.gw.start_battle()
        self.assertTrue(ok)
        self.assertIn("BATTLE ROYALE", announce)
        state = self.gw.battle_state()["battle"]
        self.assertEqual(len(state["entrants"]), 10)
        # každý okrem výhercu je v poradí vyraďovania práve raz,
        # výherca v ňom nie je (zostáva posledný)
        self.assertEqual(sorted(state["elimination_order"]),
                         sorted(e["key"] for e in state["entrants"]
                                if e["key"] != state["winner"]))
        winner = next(e for e in state["entrants"]
                      if e["key"] == state["winner"])
        self.assertIn("@" + winner["user"], info["winner_message"])
        self.assertEqual(info["winner"], winner["user"])
        # história zapísaná rovnako ako pri klasickom losovaní
        self.assertEqual(self.gw.status()["history"][0]["winner"],
                         winner["user"])
        # váhy v scenári: sub 2, ostatní 1
        weights = {e["user"]: e["weight"] for e in state["entrants"]}
        self.assertEqual(weights["hrac1"], 2)
        self.assertEqual(weights["hrac3"], 1)

    def test_battle_redraw_excludes_previous_winner(self):
        self.gw.start("Cena")
        self._enter(["anna", "boris", "cyril"])
        _, _, first = self.gw.start_battle()
        ok, _, second = self.gw.start_battle(redraw=True)
        self.assertTrue(ok)
        self.assertNotEqual(first["winner"], second["winner"])
        self.assertIn("Prelosované", second["winner_message"])

    def test_battle_needs_two_entrants(self):
        self.gw.start("Cena")
        self._enter(["anna"])
        ok, message, info = self.gw.start_battle()
        self.assertFalse(ok)
        self.assertIn("aspoň 2", message)
        self.assertIsNone(info)

    def test_battle_duration_scales_and_caps(self):
        self.assertEqual(battle_duration(1), 0)
        self.assertTrue(12 <= battle_duration(2) <= 20)   # duel
        self.assertLess(battle_duration(5), battle_duration(20))
        self.assertLessEqual(battle_duration(500), 90)


class GiveawayDedupSignupTest(unittest.TestCase):
    """Zákaz duplicitných mien naprieč platformami + signup stav widgetu."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.gw = GiveawayManager(
            rng=random.Random(11),
            history_path=Path(self.tmp.name) / "history.json")

    def tearDown(self):
        self.tmp.cleanup()

    def test_dupe_name_other_platform_rejected_once(self):
        self.gw.start("Cena", sub_weight=2)
        self.assertIn("je v hre", self.gw.handle_message(msg("anna", "!giveaway")))
        # rovnaké meno (case-insensitive) z inej platformy sa neprijme,
        # oznámi sa raz a zaloguje; sub odznak z dupe vstupu sa neprenesie
        with self.assertLogs("n1ght-bot.giveaway", level="INFO"):
            reply = self.gw.handle_message(
                msg("ANNA", "!giveaway", "twitch", roles=["subscriber"]))
        self.assertIn("jedno meno = jedno prihlásenie", reply)
        self.assertIn("kick", reply)
        # ďalší pokus z tej istej platformy je ticho
        self.assertIsNone(self.gw.handle_message(msg("Anna", "!giveaway", "twitch")))
        entrants = self.gw.status()["active"]["entrants"]
        self.assertEqual(len(entrants), 1)
        self.assertEqual(entrants[0]["platform"], "kick")
        self.assertFalse(entrants[0]["sub"])

    def test_same_platform_repeat_only_fills_sub_badge(self):
        self.gw.start("Cena", sub_weight=2)
        self.assertIn("je v hre", self.gw.handle_message(msg("anna", "!giveaway")))
        # opakovaný vstup z tej istej platformy (aj iná veľkosť písmen)
        # nespamuje, len doplní sub odznak
        self.assertIsNone(self.gw.handle_message(
            msg("ANNA", "!giveaway", roles=["subscriber"])))
        entrants = self.gw.status()["active"]["entrants"]
        self.assertEqual(len(entrants), 1)
        self.assertTrue(entrants[0]["sub"])
        # bez odznaku sa sub nezníži
        self.assertIsNone(self.gw.handle_message(msg("anna", "!giveaway")))
        self.assertTrue(self.gw.status()["active"]["entrants"][0]["sub"])

    def test_dupe_after_signup_closed_not_entered(self):
        self.gw.start("Cena", duration_minutes=5, now=1000.0)
        self.gw.handle_message(msg("anna", "!giveaway"), now=1000.0)
        reply = self.gw.handle_message(msg("ANNA", "!giveaway", "twitch"),
                                       now=2000.0)
        self.assertIn("uzavreté", reply)
        self.assertEqual(len(self.gw.status()["active"]["entrants"]), 1)

    def test_set_sub_and_redraw_with_dedup(self):
        self.gw.start("Cena")
        self.gw.handle_message(msg("anna", "!giveaway"))
        self.gw.handle_message(msg("ANNA", "!giveaway", "twitch"))  # odmietnutá
        self.gw.handle_message(msg("boris", "!giveaway", "twitch"))
        # odmietnutý dupe vstup nie je účastník, set_sub ho nenájde
        self.assertFalse(self.gw.set_sub("twitch", "ANNA", True)[0])
        self.assertTrue(self.gw.set_sub("kick", "Anna", True)[0])
        _, first = self.gw.draw()
        _, second = self.gw.draw(redraw=True)
        self.assertNotEqual(first, second)
        self.assertFalse(self.gw.draw(redraw=True)[0])  # už len 2 účastníci

    def test_battle_state_signup_content_and_stop(self):
        # bez giveaway nie je ani signup (len predvolený režim šancí)
        state = self.gw.battle_state()
        self.assertIsNone(state["battle"])
        self.assertIsNone(state["signup"])
        self.assertEqual(state["chance_mode"], "tier")
        self.assertEqual(state["tier_weights"],
                         {"tier1": 1.2, "tier2": 1.4, "tier3": 1.6})
        self.gw.start("Steam kľúč", "!giveaway", duration_minutes=10,
                      sub_weight=2, now=1000.0)
        # poradie prihlásenia (boris pred annou), nie abecedné
        self.gw.handle_message(msg("boris", "!giveaway", "twitch",
                                   roles=["subscriber"]), now=1000.0)
        self.gw.handle_message(msg("anna", "!giveaway", "kick"), now=1000.0)
        state = self.gw.battle_state(arena="lava", sound=True, now=1100.0)
        self.assertIsNone(state["battle"])
        signup = state["signup"]
        self.assertGreaterEqual(signup["id"], 1)
        self.assertEqual(signup["prize"], "Steam kľúč")
        self.assertEqual(signup["keyword"], "!giveaway")
        self.assertTrue(signup["open"])
        self.assertEqual(signup["ends_at"], 1600.0)
        self.assertEqual(signup["seconds_left"], 500)
        self.assertEqual(signup["sub_weight"], 2)
        # staré volanie len so sub_weight: každý sub má váhu 2
        self.assertEqual(signup["chance_mode"], "tier")
        self.assertEqual(signup["tier_weights"],
                         {"tier1": 2.0, "tier2": 2.0, "tier3": 2.0})
        self.assertEqual(state["chance_mode"], "tier")
        self.assertEqual(signup["arena"], "lava")
        self.assertTrue(signup["sound"])
        self.assertEqual(
            [(e["key"], e["user"], e["platform"], e["sub"], e["tier"],
              e["weight"]) for e in signup["entrants"]],
            [("twitch:boris", "boris", "twitch", True, 1, 2),
             ("kick:anna", "anna", "kick", False, 0, 1)])
        # po uplynutí trvania: uzavreté, seconds_left neklesne pod 0
        signup = self.gw.battle_state(now=1700.0)["signup"]
        self.assertFalse(signup["open"])
        self.assertEqual(signup["seconds_left"], 0)
        # neznáma aréna sa normalizuje na predvolenú
        self.assertEqual(self.gw.battle_state(arena="neon")["signup"]["arena"],
                         "gladiator")
        self.gw.stop()
        self.assertIsNone(self.gw.battle_state()["signup"])
        # bez trvania nie je deadline
        self.gw.start("Cena", duration_minutes=0, now=1000.0)
        signup = self.gw.battle_state(now=1000.0)["signup"]
        self.assertTrue(signup["open"])
        self.assertIsNone(signup["ends_at"])
        self.assertIsNone(signup["seconds_left"])

    def test_winner_messages_start_with_mention(self):
        # klasický los + prelosovanie
        self.gw.start("Cena")
        self.gw.handle_message(msg("anna", "!giveaway"))
        self.gw.handle_message(msg("boris", "!giveaway", "twitch"))
        ok, message = self.gw.draw()
        self.assertTrue(ok)
        self.assertTrue(message.startswith(("🏆 @anna ", "🏆 @boris ")),
                        message)
        self.assertIn("vyhráva giveaway o Cena! Gratulujeme, ozvi sa "
                      "do 2 minút, inak losujeme znova.", message)
        ok, message = self.gw.draw(redraw=True)
        self.assertTrue(ok)
        self.assertTrue(message.startswith(
            ("🏆 Prelosované! @anna ", "🏆 Prelosované! @boris ")), message)
        self.assertIn("vyhráva giveaway", message)
        # battle winner_message (oznamuje sa až po animácii)
        self.gw.start("Cena")
        self.gw.handle_message(msg("anna", "!giveaway"))
        self.gw.handle_message(msg("boris", "!giveaway", "twitch"))
        ok, _, info = self.gw.start_battle()
        self.assertTrue(ok)
        self.assertEqual(
            info["winner_message"],
            f"🏆 @{info['winner']} vyhráva giveaway o Cena! Gratulujeme, "
            "ozvi sa do 2 minút, inak losujeme znova.")
        ok, _, info = self.gw.start_battle(redraw=True)
        self.assertTrue(ok)
        self.assertEqual(
            info["winner_message"],
            f"🏆 Prelosované! @{info['winner']} vyhráva giveaway o Cena! "
            "Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.")


class GiveawayTierChanceTest(unittest.TestCase):
    """Šance podľa tieru suba, set_tier a panel víťaza."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.gw = GiveawayManager(
            rng=random.Random(5),
            history_path=Path(self.tmp.name) / "history.json")

    def tearDown(self):
        self.tmp.cleanup()

    def _entrants(self):
        return {e["user"]: e
                for e in self.gw.status()["active"]["entrants"]}

    def test_detect_tier_from_roles(self):
        self.assertEqual(detect_tier([]), 0)
        self.assertEqual(detect_tier(["moderator"]), 0)
        # sub bez tieru = Tier 1
        self.assertEqual(detect_tier(["subscriber"]), 1)
        self.assertEqual(detect_tier(["member"]), 1)
        for role, tier in [("tier1", 1), ("tier-1", 1), ("tier_1", 1),
                           ("tier 1", 1), ("Tier2", 2), ("TIER-2", 2),
                           ("tier_3", 3), ("Tier 3", 3),
                           ("subscriber-tier-2", 2)]:
            self.assertEqual(detect_tier([role]), tier, role)
        # najvyšší tier platí, tier12 nie je Tier 1
        self.assertEqual(detect_tier(["tier1", "tier3"]), 3)
        self.assertEqual(detect_tier(["tier12"]), 0)
        self.assertEqual(detect_tier(None), 0)

    def test_default_tier_mode_weights_and_announce(self):
        ok, announce = self.gw.start("Cena")  # predvolene tier režim
        self.assertTrue(ok)
        self.assertIn("subovia majú väčšiu šancu: tier 1 1,2×, "
                      "tier 2 1,4×, tier 3 1,6×", announce.lower())
        self.gw.handle_message(msg("plain", "!giveaway"))
        self.gw.handle_message(msg("sub", "!giveaway",
                                   roles=["subscriber"]))
        self.gw.handle_message(msg("dvojka", "!giveaway",
                                   roles=["subscriber", "tier-2"]))
        self.gw.handle_message(msg("trojka", "!giveaway", "twitch",
                                   roles=["Tier 3"]))
        entrants = self._entrants()
        self.assertEqual(
            {name: (e["sub"], e["tier"], e["weight"])
             for name, e in entrants.items()},
            {"plain": (False, 0, 1.0), "sub": (True, 1, 1.2),
             "dvojka": (True, 2, 1.4), "trojka": (True, 3, 1.6)})
        status = self.gw.status()
        self.assertEqual(status["chance_mode"], "tier")
        self.assertEqual(status["active"]["chance_mode"], "tier")
        self.assertEqual(status["tier_weights"],
                         {"tier1": 1.2, "tier2": 1.4, "tier3": 1.6})
        self.assertEqual(status["active"]["tier_weights"],
                         status["tier_weights"])
        self.assertIsNone(status["winner"])
        self.assertEqual(status["winner_messages"], [])

    def test_tier_weights_keys_and_clamp(self):
        self.assertEqual(
            normalize_tier_weights({1: 2, "2": "1,5", "tier3": 99}),
            {"tier1": 2.0, "tier2": 1.5, "tier3": 10.0})
        self.assertEqual(
            normalize_tier_weights({"tier-1": 0, "tier_2": "blbosť"}),
            {"tier1": 0.1, "tier2": 1.4, "tier3": 1.6})
        self.assertEqual(normalize_tier_weights(None),
                         {"tier1": 1.2, "tier2": 1.4, "tier3": 1.6})
        ok, announce = self.gw.start(
            "Cena", chance_mode="tier",
            tier_weights={"tier1": 2, 2: 3, "3": 4})
        self.assertTrue(ok)
        self.assertIn("Tier 1 2×, Tier 2 3×, Tier 3 4×", announce)
        self.gw.handle_message(msg("trojka", "!giveaway", roles=["tier3"]))
        self.assertEqual(self._entrants()["trojka"]["weight"], 4.0)

    def test_equal_mode_all_weights_one(self):
        ok, announce = self.gw.start("Cena", chance_mode="equal",
                                     sub_weight=9)
        self.assertTrue(ok)
        self.assertIn("všetci majú rovnakú šancu", announce)
        self.gw.handle_message(msg("plain", "!giveaway"))
        self.gw.handle_message(msg("trojka", "!giveaway", roles=["tier3"]))
        entrants = self._entrants()
        self.assertEqual(entrants["plain"]["weight"], 1.0)
        self.assertEqual(entrants["trojka"]["weight"], 1.0)
        self.assertEqual(entrants["trojka"]["tier"], 3)  # tier sa drží
        self.assertEqual(self.gw.status()["chance_mode"], "equal")

    def test_legacy_sub_weight_and_explicit_tier_wins(self):
        # staré volanie: sub_weight > 1 bez chance_mode = ako doteraz,
        # každý sub má váhu sub_weight bez ohľadu na tier
        ok, announce = self.gw.start("Cena", sub_weight=3)
        self.assertTrue(ok)
        self.assertIn("subovia majú 3× väčšiu šancu", announce)
        self.gw.handle_message(msg("dvojka", "!giveaway", roles=["tier2"]))
        self.gw.handle_message(msg("plain", "!giveaway"))
        entrants = self._entrants()
        self.assertEqual(entrants["dvojka"]["weight"], 3.0)
        self.assertEqual(entrants["plain"]["weight"], 1.0)
        self.assertEqual(self.gw.status()["tier_weights"],
                         {"tier1": 3.0, "tier2": 3.0, "tier3": 3.0})
        # explicitný tier režim má pred sub_weight prednosť
        self.gw.start("Cena", chance_mode="tier", sub_weight=3)
        self.gw.handle_message(msg("dvojka", "!giveaway", roles=["tier2"]))
        self.assertEqual(self._entrants()["dvojka"]["weight"], 1.4)

    def test_pick_winner_uses_tier_weight_deterministically(self):
        # plain (1×) vs Tier 3 (1,6×): hod 0,49 z celkových 2,6 je
        # 1,274 – za plain, takže vyhrá Tier 3; v equal režime ten
        # istý hod (0,98 z 2) vyhrá plain. Sub je zvýhodnený,
        # nie neporaziteľný.
        for mode, expected in [("tier", "trojka"), ("equal", "plain")]:
            gw = GiveawayManager(
                rng=SimpleNamespace(random=lambda: 0.49),
                history_path=Path(self.tmp.name) / "h.json")
            gw.start("Cena", chance_mode=mode)
            gw.handle_message(msg("plain", "!giveaway"))
            gw.handle_message(msg("trojka", "!giveaway", roles=["tier3"]))
            ok, message = gw.draw()
            self.assertTrue(ok)
            self.assertIn(f"@{expected} vyhráva", message, mode)
            self.assertEqual(gw.status()["winner"]["user"], expected)

    def test_tier_draw_statistically_favours_tier3_but_not_always(self):
        wins = {"trojka": 0, "plain": 0}
        for seed in range(600):
            gw = GiveawayManager(rng=random.Random(seed),
                                 history_path=Path(self.tmp.name) / "h.json")
            gw.start("Cena")  # tier režim, 1,6× vs 1×
            gw.handle_message(msg("trojka", "!giveaway", roles=["tier3"]))
            gw.handle_message(msg("plain", "!giveaway"))
            _, message = gw.draw()
            wins["trojka" if "@trojka" in message else "plain"] += 1
        # očakávaných ~61,5 % pre Tier 3, plain stále vyhráva často
        self.assertTrue(320 < wins["trojka"] < 420, wins)
        self.assertGreater(wins["plain"], 150, wins)

    def test_set_tier_and_set_sub(self):
        self.gw.start("Cena")
        self.gw.handle_message(msg("anna", "!giveaway"))
        ok, message = self.gw.set_tier("kick", "Anna", 3)
        self.assertTrue(ok)
        self.assertIn("Tier 3", message)
        entrant = self._entrants()["anna"]
        self.assertEqual((entrant["sub"], entrant["tier"],
                          entrant["weight"]), (True, 3, 1.6))
        # set_sub True vyšší tier nezníži, False ho vynuluje
        self.assertTrue(self.gw.set_sub("kick", "anna", True)[0])
        self.assertEqual(self._entrants()["anna"]["tier"], 3)
        self.assertTrue(self.gw.set_sub("kick", "anna", False)[0])
        entrant = self._entrants()["anna"]
        self.assertEqual((entrant["sub"], entrant["tier"]), (False, 0))
        # set_sub True zo žiadneho tieru = Tier 1
        self.assertTrue(self.gw.set_sub("kick", "anna", True)[0])
        self.assertEqual(self._entrants()["anna"]["tier"], 1)
        # neplatné tiery a neznámy účastník
        self.assertFalse(self.gw.set_tier("kick", "anna", 4)[0])
        self.assertFalse(self.gw.set_tier("kick", "anna", -1)[0])
        self.assertFalse(self.gw.set_tier("kick", "anna", "x")[0])
        self.assertFalse(self.gw.set_tier("kick", "nikto", 2)[0])
        self.assertEqual(self._entrants()["anna"]["tier"], 1)

    def test_repeat_entry_upgrades_tier_never_downgrades(self):
        self.gw.start("Cena")
        self.gw.handle_message(msg("anna", "!giveaway"))
        self.assertIsNone(self.gw.handle_message(
            msg("anna", "!giveaway", roles=["tier2"])))
        self.assertEqual(self._entrants()["anna"]["tier"], 2)
        # ďalší vstup len so sub odznakom tier nezníži
        self.assertIsNone(self.gw.handle_message(
            msg("anna", "!giveaway", roles=["subscriber"])))
        self.assertEqual(self._entrants()["anna"]["tier"], 2)
        # ani ručne nastavený Tier 3 sa opakovaným vstupom nezníži
        self.gw.set_tier("kick", "anna", 3)
        self.assertIsNone(self.gw.handle_message(msg("anna", "!giveaway")))
        self.assertEqual(self._entrants()["anna"]["tier"], 3)

    def test_one_name_one_entry_tier_not_transferred(self):
        self.gw.start("Cena")
        self.gw.handle_message(msg("anna", "!giveaway"))
        reply = self.gw.handle_message(
            msg("ANNA", "!giveaway", "twitch", roles=["tier3"]))
        self.assertIn("jedno meno = jedno prihlásenie", reply)
        entrants = self.gw.status()["active"]["entrants"]
        self.assertEqual(len(entrants), 1)
        self.assertEqual(entrants[0]["tier"], 0)  # tier z dupe sa neprenesie

    def test_battle_state_and_info_carry_tier(self):
        self.gw.start("Cena", chance_mode="tier")
        self.gw.handle_message(msg("plain", "!giveaway"))
        self.gw.handle_message(msg("dvojka", "!giveaway", "twitch",
                                   roles=["tier2"]))
        self.gw.handle_message(msg("trojka", "!giveaway", roles=["tier3"]))
        signup = self.gw.battle_state()["signup"]
        self.assertEqual(signup["chance_mode"], "tier")
        self.assertEqual(signup["tier_weights"],
                         {"tier1": 1.2, "tier2": 1.4, "tier3": 1.6})
        self.assertEqual(
            {e["user"]: (e["tier"], e["weight"]) for e in signup["entrants"]},
            {"plain": (0, 1.0), "dvojka": (2, 1.4), "trojka": (3, 1.6)})
        ok, announce, info = self.gw.start_battle()
        self.assertTrue(ok)
        self.assertNotIn("vyhráva giveaway", announce)
        # winner_message + dĺžka animácie pre odložené oznámenie
        self.assertGreater(info["duration"], 0)
        # dashboard pridáva 1 s rezervu: oznámenie duration + 1
        self.assertEqual(info["announce_delay"], info["duration"])
        self.assertIn("vyhráva giveaway o Cena", info["winner_message"])
        self.assertEqual(info["chance_mode"], "tier")
        battle = self.gw.battle_state()["battle"]
        self.assertEqual(battle["chance_mode"], "tier")
        self.assertEqual(battle["tier_weights"], signup["tier_weights"])
        self.assertEqual(battle["duration"], info["duration"])
        self.assertEqual(battle["announce_delay"], info["announce_delay"])
        for entrant in battle["entrants"]:
            self.assertEqual(
                set(entrant),
                {"key", "user", "platform", "sub", "tier", "weight"})
        # víťaz battle je víťaz v paneli, ostatní sú v poradí vyraďovania
        winner = next(e for e in battle["entrants"]
                      if e["key"] == battle["winner"])
        self.assertEqual(self.gw.status()["winner"],
                         {"user": winner["user"],
                          "platform": winner["platform"], "prize": "Cena"})
        self.assertEqual(sorted(battle["elimination_order"]),
                         sorted(e["key"] for e in battle["entrants"]
                                if e["key"] != battle["winner"]))

    def test_winner_messages_capture_and_clearing(self):
        self.gw.start("Steam kľúč")
        self.gw.handle_message(msg("anna", "!giveaway"))
        self.gw.handle_message(msg("boris", "!giveaway", "twitch"))
        # pred losovaním sa nič neukladá
        self.assertFalse(self.gw.record_winner_message(msg("anna", "ja!")))
        self.assertEqual(self.gw.status()["winner_messages"], [])
        ok, _ = self.gw.draw()
        self.assertTrue(ok)
        winner = self.gw.status()["winner"]
        self.assertEqual(set(winner), {"user", "platform", "prize"})
        self.assertEqual(winner["prize"], "Steam kľúč")
        self.assertIn(winner["user"], ("anna", "boris"))
        loser = "boris" if winner["user"] == "anna" else "anna"
        # správa nevýhercu sa neuloží, víťazova áno (aj z inej
        # platformy a s inou veľkosťou písmen)
        self.assertFalse(self.gw.record_winner_message(msg(loser, "ja!")))
        self.assertTrue(self.gw.record_winner_message(
            msg(winner["user"].upper(), "  tu som! 🎉  ", "youtube"),
            now=1234567890.0))
        messages = self.gw.status()["winner_messages"]
        self.assertEqual(messages, [{
            "user": winner["user"].upper(), "platform": "youtube",
            "text": "tu som! 🎉", "time": 1234567890.0}])
        self.assertEqual(self.gw.status()["active"]["winner_messages"],
                         messages)
        # prelosovanie: nový víťaz, prázdne správy
        ok, _ = self.gw.draw(redraw=True)
        self.assertTrue(ok)
        status = self.gw.status()
        self.assertEqual(status["winner"]["user"], loser)
        self.assertEqual(status["winner_messages"], [])
        self.assertTrue(self.gw.record_winner_message(msg(loser, "díky")))
        # štart novej giveaway panel vyčistí
        self.gw.start("Iná cena")
        status = self.gw.status()
        self.assertIsNone(status["winner"])
        self.assertEqual(status["winner_messages"], [])
        self.assertFalse(self.gw.record_winner_message(msg(loser, "haló")))

    def test_winner_messages_capped_and_trimmed(self):
        self.gw.start("Cena")
        self.gw.handle_message(msg("anna", "!giveaway"))
        self.gw.draw()
        for i in range(105):
            self.assertTrue(self.gw.record_winner_message(
                msg("anna", f"správa {i}")))
        messages = self.gw.status()["winner_messages"]
        self.assertEqual(len(messages), 100)
        self.assertEqual(messages[0]["text"], "správa 5")
        self.assertEqual(messages[-1]["text"], "správa 104")
        # dlhý text sa oreže, prázdny sa neuloží
        self.assertTrue(self.gw.record_winner_message(
            msg("anna", "x" * 1000)))
        self.assertLessEqual(
            len(self.gw.status()["winner_messages"][-1]["text"]), 500)
        self.assertFalse(self.gw.record_winner_message(msg("anna", "   ")))

    def test_battle_redraw_clears_winner_messages(self):
        self.gw.start("Cena")
        self.gw.handle_message(msg("anna", "!giveaway"))
        self.gw.handle_message(msg("boris", "!giveaway", "twitch"))
        self.gw.handle_message(msg("cyril", "!giveaway", "youtube"))
        ok, _, info = self.gw.start_battle()
        self.assertTrue(ok)
        self.assertTrue(self.gw.record_winner_message(
            msg(info["winner"], "vyhral som?")))
        self.assertEqual(len(self.gw.status()["winner_messages"]), 1)
        ok, _, info = self.gw.start_battle(redraw=True)
        self.assertTrue(ok)
        status = self.gw.status()
        self.assertEqual(status["winner"]["user"], info["winner"])
        self.assertEqual(status["winner_messages"], [])

    def test_adapters_do_not_invent_tier_from_months(self):
        # Kick: badge count = mesiace subu, nie tier
        received = []
        kick = KickAdapter(received.append, lambda *a: None)
        kick.handle_webhook("chat.message.sent", {
            "content": "!giveaway", "message_id": "1",
            "sender": {"username": "anna", "identity": {"badges": [
                {"type": "subscriber", "text": "Subscriber", "count": 3},
            ]}}})
        self.assertEqual(received[-1].roles, ["subscriber"])
        self.assertEqual(detect_tier(received[-1].roles), 1)
        # explicitný tier v texte odznaku sa prenesie
        kick.handle_webhook("chat.message.sent", {
            "content": "!giveaway", "message_id": "2",
            "sender": {"username": "boris", "identity": {"badges": [
                {"type": "subscriber", "text": "Tier 2 Subscriber",
                 "count": 24},
            ]}}})
        self.assertIn("tier2", received[-1].roles)
        self.assertEqual(detect_tier(received[-1].roles), 2)
        # Twitch: badge id/info = verzia odznaku / mesiace, nie tier
        twitch = TwitchAdapter(received.append, lambda *a: None)
        twitch._handle_notification(
            {"subscription_type": "channel.chat.message"},
            {"event": {"chatter_user_name": "cyril",
                       "chatter_user_id": "9",
                       "message": {"text": "!giveaway"},
                       "message_id": "3",
                       "badges": [{"set_id": "subscriber", "id": "3",
                                   "info": "3"}]}})
        self.assertEqual(received[-1].roles, ["subscriber"])
        self.assertEqual(detect_tier(received[-1].roles), 1)


class BattleDashboardTest(unittest.TestCase):
    """Widget stránka a battle-state cez dashboard HTTP."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        gw = GiveawayManager(rng=random.Random(3),
                             history_path=Path(self.tmp.name) / "h.json")
        self.gw = gw
        self.announced = []
        bot = SimpleNamespace(
            config={"platforms": {}}, adapters={},
            interactive=SimpleNamespace(giveaway=gw),
            log=lambda text: None,
            announce=self.announced.append)
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            self.port = sock.getsockname()[1]
        env = {k: v for k, v in os.environ.items()
               if k != "N1GHT_SERVER_MODE"}
        patcher = mock.patch.dict(os.environ, env, clear=True)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.server = ThreadingHTTPServer(("127.0.0.1", self.port),
                                          make_handler(bot))
        threading.Thread(target=self.server.serve_forever,
                         daemon=True).start()

    def tearDown(self):
        self.server.shutdown()
        self.tmp.cleanup()

    def _request(self, method, path, body=None, headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        conn.request(method, path,
                     body=json.dumps(body) if body is not None else None,
                     headers={"Content-Type": "application/json",
                              "X-N1GHT-Dashboard": "1",
                              **(headers or {})})
        resp = conn.getresponse()
        data = resp.read()
        conn.close()
        return resp.status, data

    def test_battle_page_and_state_flow(self):
        status, page = self._request("GET", "/giveaway-battle")
        self.assertEqual(status, 200)
        self.assertIn(b"BATTLE ROYALE", page)
        status, data = self._request("GET", "/api/giveaway/battle-state")
        state = json.loads(data)
        self.assertIsNone(state["battle"])
        self.assertIsNone(state["signup"])
        self.assertEqual(state["chance_mode"], "tier")
        self.assertEqual(state["tier_weights"],
                         {"tier1": 1.2, "tier2": 1.4, "tier3": 1.6})

        status, _ = self._request("POST", "/api/giveaway/start", {
            "prize": "Cena", "keyword": "!giveaway", "sub_weight": 2})
        self.assertEqual(status, 200)
        self.gw.handle_message(msg("anna", "!giveaway", roles=["subscriber"]))
        self.gw.handle_message(msg("boris", "!giveaway"))
        status, _ = self._request("POST", "/api/giveaway/toggle-sub", {
            "platform": "kick", "user": "boris", "sub": True})
        self.assertEqual(status, 200)
        status, data = self._request("POST", "/api/giveaway/battle", {})
        self.assertEqual(status, 200)
        self.assertTrue(json.loads(data)["ok"])
        # do chatu ide len ohlásenie bitky, výherca až po animácii
        self.assertIn("BATTLE ROYALE", self.announced[-1])
        self.assertNotIn("vyhráva giveaway", self.announced[-1])
        status, data = self._request("GET", "/api/giveaway/battle-state")
        battle = json.loads(data)["battle"]
        self.assertEqual(len(battle["entrants"]), 2)
        self.assertEqual(battle["sub_weight"], 2)
        # cez tunel (X-Forwarded-For) sa scenár s výhercom nevydá
        status, _ = self._request(
            "GET", "/api/giveaway/battle-state",
            headers={"X-Forwarded-For": "1.2.3.4"})
        self.assertEqual(status, 403)

    def test_arena_setting_saved_and_used_in_battle(self):
        # výber arény + zvuku sa uloží do configu a ďalšia bitka ho nesie
        saved = {}
        fake_cfg = {"giveaway_battle": {"arena": "gladiator", "sound": False}}
        with mock.patch("n1ght_stream_bot.dashboard.load_config",
                        return_value=fake_cfg), \
                mock.patch("n1ght_stream_bot.dashboard.save_config",
                           side_effect=lambda cfg: saved.update(cfg)):
            status, data = self._request("POST", "/api/giveaway/arena",
                                         {"arena": "lava", "sound": True})
            self.assertEqual(status, 200)
            payload = json.loads(data)
            self.assertTrue(payload["ok"])
            self.assertEqual(payload["giveaway_battle"],
                             {"arena": "lava", "sound": True})
            self.assertEqual(saved["giveaway_battle"]["arena"], "lava")
            # zmena arény sa neposiela do chatu
            self.assertEqual(self.announced, [])
            self._request("POST", "/api/giveaway/start",
                          {"prize": "Cena", "keyword": "!giveaway"})
            self.gw.handle_message(msg("anna", "!giveaway"))
            self.gw.handle_message(msg("boris", "!giveaway"))
            status, _ = self._request("POST", "/api/giveaway/battle", {})
            self.assertEqual(status, 200)
        battle = self.gw.battle_state()["battle"]
        self.assertEqual(battle["arena"], "lava")
        self.assertTrue(battle["sound"])

    def test_winner_announced_after_battle_with_mention(self):
        # výherca sa do chatu oznámi až po animácii (Timer duration+1)
        # a správa začína @menom víťaza
        timers = []

        class FakeTimer:
            def __init__(self, interval, function, args=()):
                self.interval, self.function, self.args = interval, function, args
                self.daemon = False
                timers.append(self)

            def start(self):
                pass

        self._request("POST", "/api/giveaway/start",
                      {"prize": "Cena", "keyword": "!giveaway"})
        self.gw.handle_message(msg("anna", "!giveaway"))
        self.gw.handle_message(msg("boris", "!giveaway", "twitch"))
        with mock.patch("n1ght_stream_bot.dashboard.threading.Timer",
                        FakeTimer):
            status, data = self._request("POST", "/api/giveaway/battle", {})
        self.assertEqual(status, 200)
        self.assertTrue(json.loads(data)["ok"])
        # pred animáciou je v chate len ohlásenie bitky, nie výherca
        self.assertIn("BATTLE ROYALE", self.announced[-1])
        self.assertNotIn("vyhráva giveaway", self.announced[-1])
        self.assertEqual(len(timers), 1)
        battle = self.gw.battle_state()["battle"]
        winner = next(e for e in battle["entrants"]
                      if e["key"] == battle["winner"])
        self.assertAlmostEqual(timers[0].interval, battle["duration"] + 1)
        # po animácii (spustenie timera) ide @mention víťaza
        timers[0].function(*timers[0].args)
        self.assertEqual(
            self.announced[-1],
            f"🏆 @{winner['user']} vyhráva giveaway o Cena! Gratulujeme, "
            "ozvi sa do 2 minút, inak losujeme znova.")

    def test_battle_js_modules_and_twitch_icon_routes(self):
        # JS moduly widgetu: 200 + javascript content-type, ak súbor
        # existuje (vytvárajú ho iní agenti), inak 404
        for name in ("battle-sprites.js", "battle-pixel.js"):
            conn = http.client.HTTPConnection("127.0.0.1", self.port,
                                              timeout=5)
            conn.request("GET", "/" + name)
            resp = conn.getresponse()
            data = resp.read()
            content_type = resp.getheader("Content-Type")
            conn.close()
            file_path = STATIC / name
            if file_path.is_file():
                self.assertEqual(resp.status, 200, name)
                self.assertTrue(
                    content_type.startswith("application/javascript"),
                    content_type)
                self.assertEqual(data, file_path.read_bytes())
            else:
                self.assertEqual(resp.status, 404, name)
        status, data = self._request("GET", "/icons/twitch.png")
        self.assertEqual(status, 200)
        self.assertTrue(data.startswith(b"\x89PNG"))

    def test_arena_normalization(self):
        self.assertEqual(normalize_arena("winter"), "winter")
        self.assertEqual(normalize_arena(" NIGHT "), "night")
        self.assertEqual(normalize_arena("neon"), "gladiator")
        self.assertEqual(normalize_arena(None), "gladiator")


if __name__ == "__main__":
    unittest.main()
