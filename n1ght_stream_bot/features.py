"""Interaktívne funkcie chatu: hry o body, predpovede, ankety, song request.

Len štandardná knižnica. Body sa ukladajú lokálne do points.json (vedľa
config.json, cesta sa dá zmeniť env premennou N1GHT_POINTS). Predpoveď,
anketa a fronta piesní žijú v pamäti – po reštarte bota sa začínajú nanovo.
Tokeny sem nepatria, žiadne sa tu nepoužívajú.
"""
from __future__ import annotations

import json
import os
import random
import re
import threading
import time
from pathlib import Path

from .config import ROOT
from .engine import ChatMessage
from .giveaway import GiveawayManager
from .quiz import QUESTIONS, is_correct

POINTS_PATH = Path(os.environ.get("N1GHT_POINTS", ROOT / "points.json"))
MOD_ROLES = {"broadcaster", "moderator", "owner", "admin"}
YOUTUBE_RE = re.compile(
    r"(?:youtube\.com/(?:watch\?[^ ]*v=|shorts/|live/)|youtu\.be/)([\w-]{6,})", re.I)
LINK_RE = re.compile(r"(https?://|www\.)\S+", re.I)


def is_mod(msg: ChatMessage) -> bool:
    return bool(MOD_ROLES & {r.lower() for r in msg.roles})


class PointsStore:
    """Zostatky bodov per platforma:používateľ, uložené v JSON súbore."""

    def __init__(self, path: Path | None = None, starting_points: int = 100):
        self.path = path or POINTS_PATH
        self.starting_points = starting_points
        self._lock = threading.Lock()
        self._balances: dict[str, int] = {}
        if self.path.exists():
            try:
                data = json.loads(self.path.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    self._balances = {str(k): int(v) for k, v in data.items()}
            except (ValueError, OSError, TypeError):
                self._balances = {}

    @staticmethod
    def _key(platform: str, user: str) -> str:
        return f"{platform}:{user.lower()}"

    def _save(self) -> None:
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self._balances, ensure_ascii=False, indent=2),
                       encoding="utf-8")
        tmp.replace(self.path)

    def balance(self, platform: str, user: str) -> int:
        """Zostatok; nový používateľ dostane štartovné body."""
        with self._lock:
            key = self._key(platform, user)
            if key not in self._balances:
                self._balances[key] = self.starting_points
                self._save()
            return self._balances[key]

    def add(self, platform: str, user: str, delta: int) -> int:
        with self._lock:
            key = self._key(platform, user)
            current = self._balances.get(key, self.starting_points)
            self._balances[key] = max(0, current + delta)
            self._save()
            return self._balances[key]

    def try_debit(self, platform: str, user: str,
                  amount: int) -> int | None:
        """Atomicky strhne body; None ak ich používateľ nemá dosť
        (nič sa nestrhne, zostatok nikdy nejde do mínusu)."""
        with self._lock:
            key = self._key(platform, user)
            current = self._balances.get(key, self.starting_points)
            if amount <= 0 or current < amount:
                return None
            self._balances[key] = current - amount
            self._save()
            return self._balances[key]

    def debit_many(self, entries: list[tuple[str, str, int]]) -> bool:
        """Atomicky strhne body viacerým naraz (duel): buď všetkým,
        alebo nikomu."""
        with self._lock:
            for platform, user, amount in entries:
                current = self._balances.get(
                    self._key(platform, user), self.starting_points)
                if amount <= 0 or current < amount:
                    return False
            for platform, user, amount in entries:
                key = self._key(platform, user)
                self._balances[key] = self._balances.get(
                    key, self.starting_points) - amount
            self._save()
            return True

    def top(self, platform: str, limit: int = 5) -> list[tuple[str, int]]:
        prefix = f"{platform}:"
        rows = [(k[len(prefix):], v) for k, v in self._balances.items()
                if k.startswith(prefix)]
        return sorted(rows, key=lambda r: -r[1])[:limit]



SHOP_PATH = Path(os.environ.get("N1GHT_SHOP", ROOT / "shop-purchases.json"))
SHOP_ITEMS = {
    "shoutout": "📣 Shoutout v chate (bot ťa hneď pochváli pred všetkými)",
    "vyber-hry": "🎮 Výber hry (Jay si žiadosť pozrie v dashboarde)",
    "vlastny-prikaz": "✏️ Vlastný príkaz (napíš za položku, čo má robiť)",
}
DEFAULT_SHOP_PRICES = {"shoutout": 250, "vyber-hry": 1000,
                       "vlastny-prikaz": 2000}


class ShopStore:
    """Nákupy z obchodu za body, uložené v JSON vedľa points.json."""

    def __init__(self, path: Path | None = None):
        self.path = path or SHOP_PATH
        self._lock = threading.Lock()
        self._purchases: list[dict] = []
        if self.path.exists():
            try:
                data = json.loads(self.path.read_text(encoding="utf-8"))
                if isinstance(data, list):
                    self._purchases = [d for d in data
                                       if isinstance(d, dict)]
            except (ValueError, OSError, TypeError):
                self._purchases = []

    def _save(self) -> None:
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self._purchases, ensure_ascii=False,
                                  indent=2), encoding="utf-8")
        tmp.replace(self.path)

    def record(self, platform: str, user: str, item: str, price: int,
               note: str = "") -> dict:
        with self._lock:
            purchase = {
                "id": (max((int(p.get("id", 0))
                            for p in self._purchases), default=0) + 1),
                "time": time.strftime("%Y-%m-%d %H:%M:%S"),
                "platform": platform, "user": user, "item": item,
                "price": price, "note": note[:200], "done": False,
            }
            self._purchases.append(purchase)
            self._save()
            return purchase

    def mark_done(self, purchase_id: int) -> bool:
        with self._lock:
            for purchase in self._purchases:
                if int(purchase.get("id", 0)) == purchase_id:
                    purchase["done"] = True
                    self._save()
                    return True
            return False

    def purchases(self, limit: int = 50) -> list[dict]:
        with self._lock:
            return [dict(p) for p in self._purchases[-limit:]][::-1]


class InteractiveEngine:
    """Príkazy !kocky !coinflip !body !predpoved !tip !anketa !hlas !sr !fronta !skip."""

    def __init__(self, config: dict, points: PointsStore | None = None,
                 rng: random.Random | None = None,
                 shop: ShopStore | None = None):
        self.config = config
        self.points = points or PointsStore(
            starting_points=int(self._cfg("games").get("starting_points", 100)))
        self.rng = rng or random.Random()
        self._cooldowns: dict[tuple[str, str, str], float] = {}
        self.predictions: dict[str, dict] = {}   # platforma -> aktívna predpoveď
        self.polls: dict[str, dict] = {}         # platforma -> aktívna anketa
        self.song_queue: list[dict] = []         # {title, url, user, platform}
        self.giveaway = GiveawayManager(points=self.points, rng=self.rng)
        self.shop = shop or ShopStore()
        self.duels: list[dict] = []        # čakajúce výzvy na duel
        self.quizzes: dict[str, dict] = {}  # platforma -> aktívny kvíz
        self._quiz_last: dict[str, float] = {}
        self._quiz_bag: list[int] = []     # miešané otázky bez opakovania
        self.lottery: dict | None = None   # jedna lotéria naprieč platformami
        self._lottery_last_end = -1e18

    def set_config(self, config: dict) -> None:
        self.config = config

    def _cfg(self, section: str) -> dict:
        return self.config.get(section, {}) or {}

    def _enabled(self, section: str, platform: str) -> bool:
        cfg = self._cfg(section)
        return bool(cfg.get("enabled", True)) and \
            platform in cfg.get("platforms", ["kick", "twitch", "youtube"])

    def _cooldown_ok(self, section: str, msg: ChatMessage, command: str,
                     now: float) -> bool:
        cooldown = float(self._cfg(section).get("cooldown_seconds", 5))
        key = (msg.platform, msg.user.lower(), command)
        if now - self._cooldowns.get(key, -1e18) < cooldown:
            return False
        self._cooldowns[key] = now
        return True

    # ------------------------------------------------------------ vstup
    def handle(self, msg: ChatMessage, now: float | None = None) -> str | None:
        # Správy víťaza giveaway zachytávaj pre panel v dashboarde
        # (všetky platformy, nič navyše sa do chatu neposiela).
        record_winner = getattr(self.giveaway, "record_winner_message",
                                None)
        if callable(record_winner):
            try:
                record_winner(msg)
            except Exception:
                pass  # panel víťaza nesmie zhodiť spracovanie chatu
        # Giveaway kľúčové slovo má prednosť (môže byť aj bez !)
        giveaway_reply = self.giveaway.handle_message(msg)
        if giveaway_reply:
            return giveaway_reply
        text = msg.text.strip()
        now = time.monotonic() if now is None else now
        # Kvíz: odpovedá sa obyčajnou správou v chate (bez !).
        if not text.startswith("!"):
            return self._quiz_answer(msg, text, now)
        if len(text) < 2:
            return None
        parts = text[1:].split(None, 1)
        name = parts[0].lower()
        args = parts[1].strip() if len(parts) > 1 else ""
        handler = {
            "kocky": self._kocky, "coinflip": self._coinflip,
            "body": self._body, "topbody": self._topbody,
            "predpoved": self._predpoved, "tip": self._tip,
            "predpoved-stav": self._predpoved_stav,
            "predpoved-koniec": self._predpoved_koniec,
            "anketa": self._anketa, "hlas": self._hlas,
            "anketa-stav": self._anketa_stav, "anketa-koniec": self._anketa_koniec,
            "sr": self._sr, "fronta": self._fronta, "skip": self._skip,
            "duel": self._duel, "prijat": self._duel_accept,
            "odmietnut": self._duel_decline,
            "kviz": self._kviz, "loteria": self._loteria,
            "obchod": self._obchod, "kupit": self._kupit,
            "help": self._help, "prikazy": self._help,
        }.get(name)
        if handler is None:
            return None
        return handler(msg, args, now)

    # ------------------------------------------------------------ hry o body
    def _bet(self, msg: ChatMessage, raw: str) -> tuple[int | None, str | None]:
        cfg = self._cfg("games")
        try:
            bet = int(raw)
        except (TypeError, ValueError):
            return None, f"@{msg.user}, zadaj stávku v bodoch, napr. !kocky 50"
        low, high = int(cfg.get("min_bet", 10)), int(cfg.get("max_bet", 1000))
        if not low <= bet <= high:
            return None, f"@{msg.user}, stávka musí byť {low}–{high} bodov."
        balance = self.points.balance(msg.platform, msg.user)
        if bet > balance:
            return None, f"@{msg.user}, máš len {balance} bodov, toľko staviť nemôžeš."
        return bet, None

    def _kocky(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "kocky", now):
            return None
        bet, error = self._bet(msg, args.split()[0] if args else "")
        if error:
            return error
        mine = [self.rng.randint(1, 6), self.rng.randint(1, 6)]
        bot = [self.rng.randint(1, 6), self.rng.randint(1, 6)]
        head = (f"🎲 @{msg.user} hodil {mine[0]}+{mine[1]}={sum(mine)}, "
                f"N1GHT Bot {bot[0]}+{bot[1]}={sum(bot)}.")
        if sum(mine) > sum(bot):
            balance = self.points.add(msg.platform, msg.user, bet)
            return f"{head} Výhra +{bet} bodov! Zostatok: {balance}."
        if sum(mine) < sum(bot):
            balance = self.points.add(msg.platform, msg.user, -bet)
            return f"{head} Prehra -{bet} bodov. Zostatok: {balance}."
        return f"{head} Remíza, stávka sa vracia. Zostatok: {self.points.balance(msg.platform, msg.user)}."

    def _coinflip(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "coinflip", now):
            return None
        tokens = args.lower().split()
        choice = next((t for t in tokens if t in ("hlava", "znak")), "")
        bet_raw = next((t for t in tokens if t.isdigit()), "")
        if not choice:
            return f"@{msg.user}, použi !coinflip hlava 50 alebo !coinflip znak 50"
        bet, error = self._bet(msg, bet_raw)
        if error:
            return error
        landed = self.rng.choice(["hlava", "znak"])
        if landed == choice:
            balance = self.points.add(msg.platform, msg.user, bet)
            return (f"🪙 Padla {landed}! @{msg.user} vyhráva +{bet} bodov. "
                    f"Zostatok: {balance}.")
        balance = self.points.add(msg.platform, msg.user, -bet)
        return (f"🪙 Padla {landed}. @{msg.user} prehráva -{bet} bodov. "
                f"Zostatok: {balance}.")

    def _body(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "body", now):
            return None
        return f"@{msg.user}, máš {self.points.balance(msg.platform, msg.user)} bodov."

    def _topbody(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "topbody", now):
            return None
        top = self.points.top(msg.platform)
        if not top:
            return "Zatiaľ nikto nemá body. Skús !kocky 50 🎲"
        return "🏆 Top body: " + ", ".join(f"{u} ({b})" for u, b in top)


    # ------------------------------------------------------------ duel
    def _duel(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "duel", now):
            return None
        tokens = args.split()
        target = tokens[0].lstrip("@") if tokens else ""
        bet_raw = tokens[1] if len(tokens) > 1 else ""
        if not target or not bet_raw:
            return f"@{msg.user}, použi !duel @meno <stavka>, napr. !duel @kamos 100"
        if target.lower() == msg.user.lower():
            return f"@{msg.user}, sám so sebou duelovať nemôžeš. 😄"
        bet, error = self._bet(msg, bet_raw)
        if error:
            return error
        for duel in self.duels:
            if duel["platform"] != msg.platform:
                continue
            if duel["challenger"].lower() == msg.user.lower():
                return f"@{msg.user}, už máš čakajúcu výzvu, počkaj na odpoveď."
            if duel["target"].lower() == target.lower():
                return f"@{msg.user}, @{target} už má čakajúcu výzvu."
        if self.points.try_debit(msg.platform, msg.user, bet) is None:
            return (f"@{msg.user}, máš len "
                    f"{self.points.balance(msg.platform, msg.user)} bodov.")
        timeout = int(self._cfg("games").get("duel_timeout_seconds", 60))
        self.duels.append({
            "platform": msg.platform, "challenger": msg.user,
            "target": target, "bet": bet, "expires": now + timeout})
        return (f"⚔️ @{msg.user} vyzýva @{target} na duel o {bet} bodov! "
                f"@{target}, prijmi cez !prijat alebo odmietni cez "
                f"!odmietnut (máš {timeout} s).")

    def _duel_for(self, msg: ChatMessage) -> dict | None:
        for duel in self.duels:
            if (duel["platform"] == msg.platform
                    and duel["target"].lower() == msg.user.lower()):
                return duel
        return None

    def _duel_accept(self, msg: ChatMessage, args: str,
                     now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        duel = self._duel_for(msg)
        if duel is None:
            return f"@{msg.user}, nikto ťa práve nevyzýva na duel."
        if now > duel["expires"]:
            self.duels.remove(duel)
            self.points.add(duel["platform"], duel["challenger"],
                            duel["bet"])
            return (f"@{msg.user}, výzva už vypršala, "
                    f"@{duel['challenger']} dostal stávku späť.")
        bet = duel["bet"]
        if self.points.try_debit(msg.platform, msg.user, bet) is None:
            return (f"@{msg.user}, na duel potrebuješ {bet} bodov, máš "
                    f"len {self.points.balance(msg.platform, msg.user)}.")
        self.duels.remove(duel)
        winner, loser = ((duel["challenger"], msg.user)
                         if self.rng.random() < 0.5
                         else (msg.user, duel["challenger"]))
        balance = self.points.add(msg.platform, winner, bet * 2)
        return (f"⚔️ Duel @{duel['challenger']} vs @{msg.user} o {bet} "
                f"bodov vyhráva @{winner} a berie bank {bet * 2} bodov! "
                f"Zostatok víťaza: {balance}.")

    def _duel_decline(self, msg: ChatMessage, args: str,
                      now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        duel = self._duel_for(msg)
        if duel is None:
            return f"@{msg.user}, nikto ťa práve nevyzýva na duel."
        self.duels.remove(duel)
        self.points.add(duel["platform"], duel["challenger"], duel["bet"])
        return (f"⚔️ @{msg.user} odmietol duel, @{duel['challenger']} "
                f"dostáva {duel['bet']} bodov späť.")

    # ------------------------------------------------------------ kvíz
    def _next_question(self) -> tuple[str, list[str]]:
        if not self._quiz_bag:
            self._quiz_bag = list(range(len(QUESTIONS)))
            self.rng.shuffle(self._quiz_bag)
        return QUESTIONS[self._quiz_bag.pop()]

    def _kviz(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if msg.platform in self.quizzes:
            return f"@{msg.user}, kvíz už beží, odpovedaj v chate!"
        cooldown = float(self._cfg("games").get(
            "quiz_cooldown_seconds", 300))
        last = self._quiz_last.get(msg.platform, -1e18)
        if now - last < cooldown and not is_mod(msg):
            wait = int(cooldown - (now - last)) + 1
            return (f"@{msg.user}, ďalší kvíz bude možný o {wait} s "
                    f"(moderátor ho môže spustiť hneď).")
        question, answers = self._next_question()
        reward = int(self._cfg("games").get("quiz_reward", 100))
        seconds = int(self._cfg("games").get("quiz_time_seconds", 60))
        self.quizzes[msg.platform] = {
            "question": question, "answers": answers, "reward": reward,
            "expires": now + seconds}
        self._quiz_last[msg.platform] = now
        return (f"🧠 KVÍZ o {reward} bodov: {question} "
                f"Odpovedaj v chate, máš {seconds} s. Prvý správny vyhráva!")

    def _quiz_answer(self, msg: ChatMessage, text: str,
                     now: float) -> str | None:
        quiz = self.quizzes.get(msg.platform)
        if quiz is None or now > quiz["expires"]:
            return None
        if not is_correct(text, quiz["answers"]):
            return None
        del self.quizzes[msg.platform]
        balance = self.points.add(msg.platform, msg.user, quiz["reward"])
        return (f"🧠 Správne, @{msg.user}! Vyhrávaš {quiz['reward']} "
                f"bodov. Zostatok: {balance}.")

    # ------------------------------------------------------------ lotéria
    def _loteria(self, msg: ChatMessage, args: str,
                 now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if self.lottery is None:
            if now - self._lottery_last_end < 60 and not is_mod(msg):
                return (f"@{msg.user}, lotéria bola pred chvíľou, "
                        f"skús o minútu.")
            bet, error = self._bet(msg, args.split()[0] if args else "")
            if error:
                return error
            if self.points.try_debit(msg.platform, msg.user, bet) is None:
                return (f"@{msg.user}, máš len "
                        f"{self.points.balance(msg.platform, msg.user)} "
                        f"bodov.")
            seconds = int(self._cfg("games").get("lottery_seconds", 60))
            self.lottery = {
                "bet": bet, "expires": now + seconds,
                "entries": {msg.user.lower(): (msg.platform, msg.user)}}
            return (f"🎟️ LOTÉRIA o bank! @{msg.user} zakladá lotériu so "
                    f"stávkou {bet} bodov. Prihlás sa cez !loteria "
                    f"(rovnaká stávka), žrebuje sa o {seconds} s. "
                    f"Jeden vstup na meno.")
        lottery = self.lottery
        if now > lottery["expires"]:
            return f"@{msg.user}, lotéria sa práve žrebuje, počkaj na výsledok."
        if msg.user.lower() in lottery["entries"]:
            return f"@{msg.user}, v lotérii už si, jeden vstup na meno."
        bet = lottery["bet"]
        if self.points.try_debit(msg.platform, msg.user, bet) is None:
            return (f"@{msg.user}, vstup do lotérie stojí {bet} bodov, "
                    f"máš len {self.points.balance(msg.platform, msg.user)}.")
        lottery["entries"][msg.user.lower()] = (msg.platform, msg.user)
        return (f"🎟️ @{msg.user} je v lotérii! Bank: "
                f"{bet * len(lottery['entries'])} bodov "
                f"({len(lottery['entries'])} hráčov).")

    # ------------------------------------------------------------ obchod
    def _shop_prices(self) -> dict[str, int]:
        prices = dict(DEFAULT_SHOP_PRICES)
        for key, value in (self._cfg("games").get("shop_prices")
                           or {}).items():
            if key in prices:
                try:
                    prices[key] = max(1, int(value))
                except (TypeError, ValueError):
                    pass
        return prices

    def _obchod(self, msg: ChatMessage, args: str,
                now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "obchod", now):
            return None
        prices = self._shop_prices()
        listing = " · ".join(
            f"!kupit {key} – {prices[key]} b." for key in SHOP_ITEMS)
        return (f"🛒 Obchod za body (máš "
                f"{self.points.balance(msg.platform, msg.user)}): "
                f"{listing}")

    def _kupit(self, msg: ChatMessage, args: str,
               now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "kupit", now):
            return None
        parts = args.split(None, 1)
        item = parts[0].lower() if parts else ""
        note = parts[1].strip() if len(parts) > 1 else ""
        if item not in SHOP_ITEMS:
            return (f"@{msg.user}, použi !kupit shoutout / vyber-hry / "
                    f"vlastny-prikaz. Ceny ukáže !obchod.")
        if item == "vlastny-prikaz" and not note:
            return (f"@{msg.user}, napíš aj čo má príkaz robiť, napr. "
                    f"!kupit vlastny-prikaz !ahoj = pozdrav pre mňa")
        if item == "vyber-hry" and not note:
            return (f"@{msg.user}, napíš aj akú hru chceš, napr. "
                    f"!kupit vyber-hry Minecraft")
        price = self._shop_prices()[item]
        balance = self.points.try_debit(msg.platform, msg.user, price)
        if balance is None:
            return (f"@{msg.user}, {item} stojí {price} bodov, máš len "
                    f"{self.points.balance(msg.platform, msg.user)}. "
                    f"Nič sa ti nestrhlo.")
        self.shop.record(msg.platform, msg.user, item, price, note)
        if item == "shoutout":
            return (f"📣 SHOUTOUT pre @{msg.user}! Ďakujeme, že si tu "
                    f"s nami v N1GHT komunite, choďte ho podporiť! 🔥 "
                    f"(Zostatok: {balance} bodov.)")
        return (f"🛒 @{msg.user}, kúpené: {item} za {price} bodov. "
                f"Jay to uvidí v dashboarde a vybaví. "
                f"Zostatok: {balance} bodov.")

    def _help(self, msg: ChatMessage, args: str,
              now: float) -> str | None:
        if not self._cooldown_ok("games", msg, "help", now):
            return None
        return ("🎮 Príkazy: !kocky <stavka> · !coinflip hlava|znak "
                "<stavka> · !duel @meno <stavka> (!prijat/!odmietnut) · "
                "!kviz · !loteria <stavka> · !body · !topbody · "
                "!obchod · !kupit <polozka> · !sr <pieseň> · "
                "!discord · !socials")

    # ------------------------------------------------- časové udalosti
    def poll_announcements(self, now: float | None = None
                           ) -> list[tuple[str, str]]:
        """Vypršané duely/kvízy a žrebovanie lotérie.

        Vracia [(platforma, správa)] pre časovú slučku bota; lotéria
        oznamuje na všetkých platformách, kde boli účastníci.
        """
        now = time.monotonic() if now is None else now
        out: list[tuple[str, str]] = []
        for duel in list(self.duels):
            if now > duel["expires"]:
                self.duels.remove(duel)
                self.points.add(duel["platform"], duel["challenger"],
                                duel["bet"])
                out.append((duel["platform"],
                            f"⚔️ Duelová výzva pre @{duel['target']} "
                            f"vypršala, @{duel['challenger']} dostáva "
                            f"{duel['bet']} bodov späť."))
        for platform, quiz in list(self.quizzes.items()):
            if now > quiz["expires"]:
                del self.quizzes[platform]
                out.append((platform,
                            f"🧠 Kvíz skončil bez víťaza. Správna "
                            f"odpoveď: {quiz['answers'][0]}."))
        if self.lottery is not None and now > self.lottery["expires"]:
            lottery, self.lottery = self.lottery, None
            self._lottery_last_end = now
            entries = list(lottery["entries"].values())
            platforms = sorted({p for p, _ in entries})
            if len(entries) < 2:
                platform, user = entries[0]
                self.points.add(platform, user, lottery["bet"])
                text = (f"🎟️ Lotéria skončila bez žrebovania (len jeden "
                        f"hráč), @{user} dostáva {lottery['bet']} "
                        f"bodov späť.")
            else:
                platform, user = self.rng.choice(entries)
                bank = lottery["bet"] * len(entries)
                balance = self.points.add(platform, user, bank)
                text = (f"🎟️ LOTÉRIU vyhráva @{user} a berie bank "
                        f"{bank} bodov! Zostatok: {balance}. Gratulujeme!")
            out.extend((platform, text) for platform in platforms)
        return out

    # ------------------------------------------------------------ predpovede
    @staticmethod
    def _parse_options(args: str) -> tuple[str, list[str]]:
        parts = [p.strip() for p in args.split("|") if p.strip()]
        return (parts[0], parts[1:]) if parts else ("", [])

    def _predpoved(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        if not args:  # bez argumentov = stav
            return self._predpoved_stav(msg, args, now)
        if not is_mod(msg):
            return f"@{msg.user}, predpoveď môže spustiť len moderátor."
        if msg.platform in self.predictions:
            return "Už beží predpoveď, najprv ju ukonči cez !predpoved-koniec <číslo>."
        question, options = self._parse_options(args)
        if not question or not 2 <= len(options) <= 5:
            return "Použi: !predpoved Otázka? | možnosť 1 | možnosť 2 (2–5 možností)"
        self.predictions[msg.platform] = {
            "question": question, "options": options, "bets": {}}
        listing = " · ".join(f"{i + 1}. {o}" for i, o in enumerate(options))
        return (f"🎯 Predpoveď: {question} Možnosti: {listing}. "
                f"Tipuj cez !tip <číslo> <body>.")

    def _tip(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        pred = self.predictions.get(msg.platform)
        if not pred:
            return f"@{msg.user}, práve nebeží žiadna predpoveď."
        tokens = args.split()
        if len(tokens) < 2 or not tokens[0].isdigit() or not tokens[1].isdigit():
            return f"@{msg.user}, použi !tip <číslo možnosti> <body>, napr. !tip 1 100"
        choice, bet = int(tokens[0]), int(tokens[1])
        if not 1 <= choice <= len(pred["options"]):
            return f"@{msg.user}, možnosť musí byť 1–{len(pred['options'])}."
        cfg = self._cfg("predictions")
        low, high = int(cfg.get("min_bet", 10)), int(cfg.get("max_bet", 1000))
        if not low <= bet <= high:
            return f"@{msg.user}, stávka musí byť {low}–{high} bodov."
        key = msg.user.lower()
        if key in pred["bets"]:
            return f"@{msg.user}, už si tipoval, tip sa nedá meniť."
        balance = self.points.balance(msg.platform, msg.user)
        if bet > balance:
            return f"@{msg.user}, máš len {balance} bodov."
        self.points.add(msg.platform, msg.user, -bet)
        pred["bets"][key] = (choice, bet, msg.user)
        return (f"🎯 @{msg.user} tipuje {bet} bodov na "
                f"„{pred['options'][choice - 1]}“.")

    def _predpoved_stav(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        pred = self.predictions.get(msg.platform)
        if not pred:
            return "Práve nebeží žiadna predpoveď."
        pool = sum(bet for _, bet, _ in pred["bets"].values())
        per_option = []
        for i, option in enumerate(pred["options"], 1):
            total = sum(bet for c, bet, _ in pred["bets"].values() if c == i)
            per_option.append(f"{i}. {option}: {total} b.")
        return (f"🎯 {pred['question']} Bank: {pool} bodov "
                f"({len(pred['bets'])} tipov). " + " · ".join(per_option))

    def _predpoved_koniec(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        if not is_mod(msg):
            return f"@{msg.user}, predpoveď môže ukončiť len moderátor."
        pred = self.predictions.pop(msg.platform, None)
        if not pred:
            return "Práve nebeží žiadna predpoveď."
        token = args.split()[0] if args.split() else ""
        if not token.isdigit() or not 1 <= int(token) <= len(pred["options"]):
            self.predictions[msg.platform] = pred  # neplatné číslo = neukončuj
            return f"Zadaj číslo víťaznej možnosti 1–{len(pred['options'])}."
        winner = int(token)
        pool = sum(bet for _, bet, _ in pred["bets"].values())
        winners = [(bet, user) for c, bet, user in pred["bets"].values() if c == winner]
        if not winners:
            for _, bet, user in pred["bets"].values():
                self.points.add(msg.platform, user, bet)
            return (f"🎯 Správna možnosť: „{pred['options'][winner - 1]}“. "
                    f"Nikto netipoval správne, stávky sa vracajú.")
        winning_pool = sum(bet for bet, _ in winners)
        payouts = []
        for bet, user in winners:
            payout = max(bet, pool * bet // winning_pool)
            self.points.add(msg.platform, user, payout)
            payouts.append(f"@{user} +{payout}")
        return (f"🎯 Správna možnosť: „{pred['options'][winner - 1]}“. "
                f"Bank {pool} bodov si delia: " + ", ".join(payouts))

    # ------------------------------------------------------------ ankety
    def _anketa(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        if not args:
            return self._anketa_stav(msg, args, now)
        if not is_mod(msg):
            return f"@{msg.user}, anketu môže spustiť len moderátor."
        if msg.platform in self.polls:
            return "Už beží anketa, najprv ju ukonči cez !anketa-koniec."
        question, options = self._parse_options(args)
        if not question or not 2 <= len(options) <= 5:
            return "Použi: !anketa Otázka? | možnosť 1 | možnosť 2 (2–5 možností)"
        self.polls[msg.platform] = {"question": question, "options": options,
                                     "votes": {}}
        listing = " · ".join(f"{i + 1}. {o}" for i, o in enumerate(options))
        return f"📊 Anketa: {question} Možnosti: {listing}. Hlasuj cez !hlas <číslo>."

    def _hlas(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        poll = self.polls.get(msg.platform)
        if not poll:
            return f"@{msg.user}, práve nebeží žiadna anketa."
        token = args.split()[0] if args.split() else ""
        if not token.isdigit() or not 1 <= int(token) <= len(poll["options"]):
            return f"@{msg.user}, hlasuj číslom 1–{len(poll['options'])}, napr. !hlas 1"
        poll["votes"][msg.user.lower()] = int(token)  # hlas sa dá zmeniť
        return None  # ticho, aby chat nezahltil; stav cez !anketa-stav

    def _anketa_stav(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        poll = self.polls.get(msg.platform)
        if not poll:
            return "Práve nebeží žiadna anketa."
        counts = [sum(1 for v in poll["votes"].values() if v == i)
                  for i in range(1, len(poll["options"]) + 1)]
        listing = " · ".join(f"{i + 1}. {o}: {c}"
                              for i, (o, c) in enumerate(zip(poll["options"], counts)))
        return f"📊 {poll['question']} Hlasov: {len(poll['votes'])}. {listing}"

    def _anketa_koniec(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        if not is_mod(msg):
            return f"@{msg.user}, anketu môže ukončiť len moderátor."
        poll = self.polls.pop(msg.platform, None)
        if not poll:
            return "Práve nebeží žiadna anketa."
        counts = [sum(1 for v in poll["votes"].values() if v == i)
                  for i in range(1, len(poll["options"]) + 1)]
        best = max(counts) if counts else 0
        winners = [poll["options"][i] for i, c in enumerate(counts) if c == best]
        listing = " · ".join(f"{o}: {c}" for o, c in zip(poll["options"], counts))
        return (f"📊 Anketa skončila: {poll['question']} Vyhráva "
                f"„{' / '.join(winners)}“ ({best} hlasov). {listing}")

    # ------------------------------------------------------------ song request
    def _sr(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("song_requests", msg.platform):
            return None
        if not self._cooldown_ok("song_requests", msg, "sr", now):
            return None
        cfg = self._cfg("song_requests")
        if not args:
            return f"@{msg.user}, použi !sr <YouTube link alebo názov piesne>"
        max_queue = int(cfg.get("max_queue", 20))
        max_per_user = int(cfg.get("max_per_user", 3))
        if len(self.song_queue) >= max_queue:
            return f"@{msg.user}, fronta je plná ({max_queue} piesní)."
        mine = sum(1 for s in self.song_queue
                   if s["platform"] == msg.platform
                   and s["user"].lower() == msg.user.lower())
        if mine >= max_per_user and not is_mod(msg):
            return f"@{msg.user}, vo fronte už máš {mine} piesní (max {max_per_user})."
        match = YOUTUBE_RE.search(args)
        if match:
            url = f"https://www.youtube.com/watch?v={match.group(1)}"
            title = url
        elif LINK_RE.search(args):
            return f"@{msg.user}, beriem len YouTube linky alebo názov piesne."
        else:
            url, title = "", args[:120]
        if url and any(s["url"] == url for s in self.song_queue):
            return f"@{msg.user}, táto pieseň už vo fronte je."
        self.song_queue.append({"title": title, "url": url,
                                 "user": msg.user, "platform": msg.platform})
        return (f"🎵 @{msg.user}, pridané do fronty na pozíciu "
                f"{len(self.song_queue)}: {title}")

    def _fronta(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("song_requests", msg.platform):
            return None
        if not self._cooldown_ok("song_requests", msg, "fronta", now):
            return None
        if not self.song_queue:
            return "🎵 Fronta je prázdna. Pridaj pieseň cez !sr <link alebo názov>."
        listing = " · ".join(f"{i + 1}. {s['title']} (@{s['user']})"
                              for i, s in enumerate(self.song_queue[:5]))
        more = f" (+{len(self.song_queue) - 5} ďalších)" if len(self.song_queue) > 5 else ""
        return f"🎵 Fronta: {listing}{more}"

    def _skip(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("song_requests", msg.platform):
            return None
        if not is_mod(msg):
            return f"@{msg.user}, preskočiť pieseň môže len moderátor."
        if not self.song_queue:
            return "🎵 Fronta je prázdna, nie je čo preskočiť."
        skipped = self.song_queue.pop(0)
        nxt = (f" Ďalšia: {self.song_queue[0]['title']} "
               f"(@{self.song_queue[0]['user']}).") if self.song_queue else " Fronta je prázdna."
        return f"⏭️ Preskočené: {skipped['title']}.{nxt}"

    # ------------------------------------------------------------ stav pre dashboard
    def status(self) -> dict:
        return {
            "song_queue": [{"title": s["title"], "user": s["user"],
                            "platform": s["platform"]} for s in self.song_queue],
            "predictions": {p: {"question": v["question"], "options": v["options"],
                                "bets": len(v["bets"])}
                            for p, v in self.predictions.items()},
            "polls": {p: {"question": v["question"], "options": v["options"],
                          "votes": len(v["votes"])}
                      for p, v in self.polls.items()},
            "giveaway": self.giveaway.status(),
            "duels": [{"platform": d["platform"],
                       "challenger": d["challenger"],
                       "target": d["target"], "bet": d["bet"]}
                      for d in self.duels],
            "quizzes": {p: {"question": q["question"],
                            "reward": q["reward"]}
                        for p, q in self.quizzes.items()},
            "lottery": ({"bet": self.lottery["bet"],
                         "entries": len(self.lottery["entries"])}
                        if self.lottery else None),
            "shop_purchases": self.shop.purchases(),
            "shop_prices": self._shop_prices(),
        }
