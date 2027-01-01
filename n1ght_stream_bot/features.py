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
from .i18n import bot_language, t, translate_message
from .quiz import is_correct, questions_for
from .sound_alerts import SoundAlertManager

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

    def all_balances(self) -> list[tuple[str, str, int]]:
        """Všetky zostatky ako (platforma, používateľ, body)."""
        with self._lock:
            rows = []
            for key, value in self._balances.items():
                platform, _, user = key.partition(":")
                rows.append((platform, user, value))
        return sorted(rows, key=lambda r: -r[2])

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
                 shop: ShopStore | None = None,
                 sound_alerts: SoundAlertManager | None = None):
        self.config = config
        self.points = points or PointsStore(
            starting_points=int(self._cfg("games").get("starting_points", 100)))
        self.rng = rng or random.Random()
        self._cooldowns: dict[tuple[str, str, str], float] = {}
        self.predictions: dict[str, dict] = {}   # platforma -> aktívna predpoveď
        self.polls: dict[str, dict] = {}         # platforma -> aktívna anketa
        self.song_queue: list[dict] = []         # {title, url, user, platform}
        self.giveaway = GiveawayManager(
            points=self.points, rng=self.rng,
            config_provider=lambda: self.config)
        self.shop = shop or ShopStore()
        self.duels: list[dict] = []        # čakajúce výzvy na duel
        self.quizzes: dict[str, dict] = {}  # platforma -> aktívny kvíz
        self._quiz_last: dict[str, float] = {}
        self._quiz_bag: list[int] = []     # miešané otázky bez opakovania
        self._quiz_bag_language = ""
        self.lottery: dict | None = None   # jedna lotéria naprieč platformami
        self._lottery_last_end = -1e18
        self.sound_alerts = sound_alerts or SoundAlertManager()
        # Loyalty: aktívni diváci v chate a čas posledného pripísania.
        self._active: dict[tuple[str, str], float] = {}
        self._loyalty_last_award: float | None = None

    def set_config(self, config: dict) -> None:
        self.config = config

    def _cfg(self, section: str) -> dict:
        return self.config.get(section, {}) or {}

    @property
    def _lang(self) -> str:
        """Jazyk správ bota do chatu (app.bot_language)."""
        return bot_language(self.config)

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
            "zvuk": self._zvuk, "zvuky": self._zvuky,
            "uroven": self._uroven, "level": self._uroven,
        }.get(name)
        if handler is None:
            return None
        return handler(msg, args, now)

    # ------------------------------------------------------------ hry o body
    def _bet(self, msg: ChatMessage, raw: str) -> tuple[int | None, str | None]:
        cfg = self._cfg("games")
        lang = self._lang
        try:
            bet = int(raw)
        except (TypeError, ValueError):
            return None, t(
                "@{user}, zadaj stávku v bodoch, napr. !kocky 50",
                lang, user=msg.user)
        low, high = int(cfg.get("min_bet", 10)), int(cfg.get("max_bet", 1000))
        if not low <= bet <= high:
            return None, t(
                "@{user}, stávka musí byť {low}–{high} bodov.", lang,
                user=msg.user, low=low, high=high)
        balance = self.points.balance(msg.platform, msg.user)
        if bet > balance:
            return None, t(
                "@{user}, máš len {balance} bodov, toľko staviť "
                "nemôžeš.", lang, user=msg.user, balance=balance)
        return bet, None

    def _kocky(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "kocky", now):
            return None
        bet, error = self._bet(msg, args.split()[0] if args else "")
        if error:
            return error
        lang = self._lang
        mine = [self.rng.randint(1, 6), self.rng.randint(1, 6)]
        bot = [self.rng.randint(1, 6), self.rng.randint(1, 6)]
        head = t(
            "🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot "
            "{c}+{d}={bot_total}.", lang, user=msg.user,
            a=mine[0], b=mine[1], total=sum(mine),
            c=bot[0], d=bot[1], bot_total=sum(bot))
        if sum(mine) > sum(bot):
            balance = self.points.add(msg.platform, msg.user, bet)
            return t("{head} Výhra +{bet} bodov! Zostatok: {balance}.",
                     lang, head=head, bet=bet, balance=balance)
        if sum(mine) < sum(bot):
            balance = self.points.add(msg.platform, msg.user, -bet)
            return t("{head} Prehra -{bet} bodov. Zostatok: {balance}.",
                     lang, head=head, bet=bet, balance=balance)
        return t(
            "{head} Remíza, stávka sa vracia. Zostatok: {balance}.",
            lang, head=head,
            balance=self.points.balance(msg.platform, msg.user))

    def _coinflip(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "coinflip", now):
            return None
        lang = self._lang
        tokens = args.lower().split()
        # Anglické heads/tails ako alias, príkaz ostáva rovnaký.
        aliases = {"hlava": "hlava", "heads": "hlava",
                   "znak": "znak", "tails": "znak"}
        choice = next((aliases[token] for token in tokens
                       if token in aliases), "")
        bet_raw = next((token for token in tokens
                        if token.isdigit()), "")
        if not choice:
            return t("@{user}, použi !coinflip hlava 50 alebo "
                     "!coinflip znak 50", lang, user=msg.user)
        bet, error = self._bet(msg, bet_raw)
        if error:
            return error
        landed = self.rng.choice(["hlava", "znak"])
        landed_text = translate_message(landed, lang)
        if landed == choice:
            balance = self.points.add(msg.platform, msg.user, bet)
            return t(
                "🪙 Padla {landed}! @{user} vyhráva +{bet} bodov. "
                "Zostatok: {balance}.", lang, landed=landed_text,
                user=msg.user, bet=bet, balance=balance)
        balance = self.points.add(msg.platform, msg.user, -bet)
        return t(
            "🪙 Padla {landed}. @{user} prehráva -{bet} bodov. "
            "Zostatok: {balance}.", lang, landed=landed_text,
            user=msg.user, bet=bet, balance=balance)

    def _body(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "body", now):
            return None
        balance = self.points.balance(msg.platform, msg.user)
        level = self.level_for(balance)
        return t("@{user}, máš {balance} bodov (úroveň: {level}).",
                 self._lang, user=msg.user, balance=balance,
                 level=translate_message(level["name"], self._lang))

    def _topbody(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "topbody", now):
            return None
        top = self.points.top(msg.platform)
        if not top:
            return t("Zatiaľ nikto nemá body. Skús !kocky 50 🎲",
                     self._lang)
        return t("🏆 Top body: {listing}", self._lang,
                 listing=", ".join(f"{u} ({b})" for u, b in top))


    # ------------------------------------------------------------ duel
    def _duel(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "duel", now):
            return None
        lang = self._lang
        tokens = args.split()
        target = tokens[0].lstrip("@") if tokens else ""
        bet_raw = tokens[1] if len(tokens) > 1 else ""
        if not target or not bet_raw:
            return t("@{user}, použi !duel @meno <stavka>, napr. "
                     "!duel @kamos 100", lang, user=msg.user)
        if target.lower() == msg.user.lower():
            return t("@{user}, sám so sebou duelovať nemôžeš. 😄",
                     lang, user=msg.user)
        bet, error = self._bet(msg, bet_raw)
        if error:
            return error
        for duel in self.duels:
            if duel["platform"] != msg.platform:
                continue
            if duel["challenger"].lower() == msg.user.lower():
                return t("@{user}, už máš čakajúcu výzvu, počkaj na "
                         "odpoveď.", lang, user=msg.user)
            if duel["target"].lower() == target.lower():
                return t("@{user}, @{target} už má čakajúcu výzvu.",
                         lang, user=msg.user, target=target)
        if self.points.try_debit(msg.platform, msg.user, bet) is None:
            return t("@{user}, máš len {balance} bodov.", lang,
                     user=msg.user,
                     balance=self.points.balance(msg.platform,
                                                 msg.user))
        timeout = int(self._cfg("games").get("duel_timeout_seconds", 60))
        self.duels.append({
            "platform": msg.platform, "challenger": msg.user,
            "target": target, "bet": bet, "expires": now + timeout})
        return t(
            "⚔️ @{user} vyzýva @{target} na duel o {bet} bodov! "
            "@{target}, prijmi cez !prijat alebo odmietni cez "
            "!odmietnut (máš {timeout} s).", lang, user=msg.user,
            target=target, bet=bet, timeout=timeout)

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
        lang = self._lang
        duel = self._duel_for(msg)
        if duel is None:
            return t("@{user}, nikto ťa práve nevyzýva na duel.",
                     lang, user=msg.user)
        if now > duel["expires"]:
            self.duels.remove(duel)
            self.points.add(duel["platform"], duel["challenger"],
                            duel["bet"])
            return t("@{user}, výzva už vypršala, @{challenger} "
                     "dostal stávku späť.", lang, user=msg.user,
                     challenger=duel["challenger"])
        bet = duel["bet"]
        if self.points.try_debit(msg.platform, msg.user, bet) is None:
            return t("@{user}, na duel potrebuješ {bet} bodov, máš "
                     "len {balance}.", lang, user=msg.user, bet=bet,
                     balance=self.points.balance(msg.platform,
                                                 msg.user))
        self.duels.remove(duel)
        winner, loser = ((duel["challenger"], msg.user)
                         if self.rng.random() < 0.5
                         else (msg.user, duel["challenger"]))
        balance = self.points.add(msg.platform, winner, bet * 2)
        return t(
            "⚔️ Duel @{challenger} vs @{user} o {bet} bodov vyhráva "
            "@{winner} a berie bank {bank} bodov! Zostatok víťaza: "
            "{balance}.", lang, challenger=duel["challenger"],
            user=msg.user, bet=bet, winner=winner, bank=bet * 2,
            balance=balance)

    def _duel_decline(self, msg: ChatMessage, args: str,
                      now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        lang = self._lang
        duel = self._duel_for(msg)
        if duel is None:
            return t("@{user}, nikto ťa práve nevyzýva na duel.",
                     lang, user=msg.user)
        self.duels.remove(duel)
        self.points.add(duel["platform"], duel["challenger"], duel["bet"])
        return t("⚔️ @{user} odmietol duel, @{challenger} dostáva "
                 "{bet} bodov späť.", lang, user=msg.user,
                 challenger=duel["challenger"], bet=duel["bet"])

    # ------------------------------------------------------------ kvíz
    def _next_question(self) -> tuple[str, list[str]]:
        questions = questions_for(self._lang)
        if self._quiz_bag_language != self._lang:
            self._quiz_bag = []
            self._quiz_bag_language = self._lang
        if not self._quiz_bag:
            self._quiz_bag = list(range(len(questions)))
            self.rng.shuffle(self._quiz_bag)
        return questions[self._quiz_bag.pop()]

    def _kviz(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        lang = self._lang
        if msg.platform in self.quizzes:
            return t("@{user}, kvíz už beží, odpovedaj v chate!",
                     lang, user=msg.user)
        cooldown = float(self._cfg("games").get(
            "quiz_cooldown_seconds", 300))
        last = self._quiz_last.get(msg.platform, -1e18)
        if now - last < cooldown and not is_mod(msg):
            wait = int(cooldown - (now - last)) + 1
            return t("@{user}, ďalší kvíz bude možný o {wait} s "
                     "(moderátor ho môže spustiť hneď).", lang,
                     user=msg.user, wait=wait)
        question, answers = self._next_question()
        reward = int(self._cfg("games").get("quiz_reward", 100))
        seconds = int(self._cfg("games").get("quiz_time_seconds", 60))
        self.quizzes[msg.platform] = {
            "question": question, "answers": answers, "reward": reward,
            "expires": now + seconds}
        self._quiz_last[msg.platform] = now
        return t(
            "🧠 KVÍZ o {reward} bodov: {question} Odpovedaj v chate, "
            "máš {seconds} s. Prvý správny vyhráva!", lang,
            reward=reward, question=question, seconds=seconds)

    def _quiz_answer(self, msg: ChatMessage, text: str,
                     now: float) -> str | None:
        quiz = self.quizzes.get(msg.platform)
        if quiz is None or now > quiz["expires"]:
            return None
        if not is_correct(text, quiz["answers"]):
            return None
        del self.quizzes[msg.platform]
        balance = self.points.add(msg.platform, msg.user, quiz["reward"])
        return t(
            "🧠 Správne, @{user}! Vyhrávaš {reward} bodov. "
            "Zostatok: {balance}.", self._lang, user=msg.user,
            reward=quiz["reward"], balance=balance)

    # ------------------------------------------------------------ lotéria
    def _loteria(self, msg: ChatMessage, args: str,
                 now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        lang = self._lang
        if self.lottery is None:
            if now - self._lottery_last_end < 60 and not is_mod(msg):
                return t("@{user}, lotéria bola pred chvíľou, skús "
                         "o minútu.", lang, user=msg.user)
            bet, error = self._bet(msg, args.split()[0] if args else "")
            if error:
                return error
            if self.points.try_debit(msg.platform, msg.user, bet) is None:
                return t("@{user}, máš len {balance} bodov.", lang,
                         user=msg.user,
                         balance=self.points.balance(msg.platform,
                                                     msg.user))
            seconds = int(self._cfg("games").get("lottery_seconds", 60))
            self.lottery = {
                "bet": bet, "expires": now + seconds,
                "entries": {msg.user.lower(): (msg.platform, msg.user)}}
            return t(
                "🎟️ LOTÉRIA o bank! @{user} zakladá lotériu so "
                "stávkou {bet} bodov. Prihlás sa cez !loteria "
                "(rovnaká stávka), žrebuje sa o {seconds} s. Jeden "
                "vstup na meno.", lang, user=msg.user, bet=bet,
                seconds=seconds)
        lottery = self.lottery
        if now > lottery["expires"]:
            return t("@{user}, lotéria sa práve žrebuje, počkaj na "
                     "výsledok.", lang, user=msg.user)
        if msg.user.lower() in lottery["entries"]:
            return t("@{user}, v lotérii už si, jeden vstup na meno.",
                     lang, user=msg.user)
        bet = lottery["bet"]
        if self.points.try_debit(msg.platform, msg.user, bet) is None:
            return t("@{user}, vstup do lotérie stojí {bet} bodov, "
                     "máš len {balance}.", lang, user=msg.user,
                     bet=bet,
                     balance=self.points.balance(msg.platform,
                                                 msg.user))
        lottery["entries"][msg.user.lower()] = (msg.platform, msg.user)
        return t(
            "🎟️ @{user} je v lotérii! Bank: {bank} bodov "
            "({count} hráčov).", lang, user=msg.user,
            bank=bet * len(lottery["entries"]),
            count=len(lottery["entries"]))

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
        lang = self._lang
        prices = self._shop_prices()
        listing = " · ".join(
            t("!kupit {key} – {price} b.", lang, key=key,
              price=prices[key]) for key in SHOP_ITEMS)
        return t("🛒 Obchod za body (máš {balance}): {listing}",
                 lang,
                 balance=self.points.balance(msg.platform, msg.user),
                 listing=listing)

    def _kupit(self, msg: ChatMessage, args: str,
               now: float) -> str | None:
        if not self._enabled("games", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "kupit", now):
            return None
        lang = self._lang
        parts = args.split(None, 1)
        item = parts[0].lower() if parts else ""
        note = parts[1].strip() if len(parts) > 1 else ""
        if item not in SHOP_ITEMS:
            return t("@{user}, použi !kupit shoutout / vyber-hry / "
                     "vlastny-prikaz. Ceny ukáže !obchod.", lang,
                     user=msg.user)
        if item == "vlastny-prikaz" and not note:
            return t("@{user}, napíš aj čo má príkaz robiť, napr. "
                     "!kupit vlastny-prikaz !ahoj = pozdrav pre mňa",
                     lang, user=msg.user)
        if item == "vyber-hry" and not note:
            return t("@{user}, napíš aj akú hru chceš, napr. "
                     "!kupit vyber-hry Minecraft", lang, user=msg.user)
        price = self._shop_prices()[item]
        balance = self.points.try_debit(msg.platform, msg.user, price)
        if balance is None:
            return t(
                "@{user}, {item} stojí {price} bodov, máš len "
                "{balance}. Nič sa ti nestrhlo.", lang, user=msg.user,
                item=item, price=price,
                balance=self.points.balance(msg.platform, msg.user))
        self.shop.record(msg.platform, msg.user, item, price, note)
        if item == "shoutout":
            return t(
                "📣 SHOUTOUT pre @{user}! Ďakujeme, že si tu s nami "
                "v N1GHT komunite, choďte ho podporiť! 🔥 (Zostatok: "
                "{balance} bodov.)", lang, user=msg.user,
                balance=balance)
        return t(
            "🛒 @{user}, kúpené: {item} za {price} bodov. Jay to "
            "uvidí v dashboarde a vybaví. Zostatok: {balance} bodov.",
            lang, user=msg.user, item=item, price=price,
            balance=balance)

    def _help(self, msg: ChatMessage, args: str,
              now: float) -> str | None:
        if not self._cooldown_ok("games", msg, "help", now):
            return None
        return t(
            "🎮 Príkazy: !kocky <stavka> · !coinflip hlava|znak "
            "<stavka> · !duel @meno <stavka> (!prijat/!odmietnut) · "
            "!kviz · !loteria <stavka> · !body · !topbody · "
            "!obchod · !kupit <polozka> · !zvuk <meno> (!zvuky) · "
            "!uroven · !clip · !sr <pieseň> · !discord · !socials",
            self._lang)

    # ------------------------------------------------- časové udalosti
    def poll_announcements(self, now: float | None = None
                           ) -> list[tuple[str, str]]:
        """Vypršané duely/kvízy a žrebovanie lotérie.

        Vracia [(platforma, správa)] pre časovú slučku bota; lotéria
        oznamuje na všetkých platformách, kde boli účastníci.
        """
        now = time.monotonic() if now is None else now
        lang = self._lang
        out: list[tuple[str, str]] = []
        for duel in list(self.duels):
            if now > duel["expires"]:
                self.duels.remove(duel)
                self.points.add(duel["platform"], duel["challenger"],
                                duel["bet"])
                out.append((duel["platform"], t(
                    "⚔️ Duelová výzva pre @{target} vypršala, "
                    "@{challenger} dostáva {bet} bodov späť.", lang,
                    target=duel["target"],
                    challenger=duel["challenger"], bet=duel["bet"])))
        for platform, quiz in list(self.quizzes.items()):
            if now > quiz["expires"]:
                del self.quizzes[platform]
                out.append((platform, t(
                    "🧠 Kvíz skončil bez víťaza. Správna odpoveď: "
                    "{answer}.", lang, answer=quiz["answers"][0])))
        if self.lottery is not None and now > self.lottery["expires"]:
            lottery, self.lottery = self.lottery, None
            self._lottery_last_end = now
            entries = list(lottery["entries"].values())
            platforms = sorted({p for p, _ in entries})
            if len(entries) < 2:
                platform, user = entries[0]
                self.points.add(platform, user, lottery["bet"])
                text = t(
                    "🎟️ Lotéria skončila bez žrebovania (len jeden "
                    "hráč), @{user} dostáva {bet} bodov späť.", lang,
                    user=user, bet=lottery["bet"])
            else:
                platform, user = self.rng.choice(entries)
                bank = lottery["bet"] * len(entries)
                balance = self.points.add(platform, user, bank)
                text = t(
                    "🎟️ LOTÉRIU vyhráva @{user} a berie bank {bank} "
                    "bodov! Zostatok: {balance}. Gratulujeme!", lang,
                    user=user, bank=bank, balance=balance)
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
        lang = self._lang
        if not is_mod(msg):
            return t("@{user}, predpoveď môže spustiť len moderátor.",
                     lang, user=msg.user)
        if msg.platform in self.predictions:
            return t("Už beží predpoveď, najprv ju ukonči cez "
                     "!predpoved-koniec <číslo>.", lang)
        question, options = self._parse_options(args)
        if not question or not 2 <= len(options) <= 5:
            return t("Použi: !predpoved Otázka? | možnosť 1 | "
                     "možnosť 2 (2–5 možností)", lang)
        self.predictions[msg.platform] = {
            "question": question, "options": options, "bets": {}}
        listing = " · ".join(f"{i + 1}. {o}" for i, o in enumerate(options))
        return t(
            "🎯 Predpoveď: {question} Možnosti: {listing}. Tipuj "
            "cez !tip <číslo> <body>.", lang, question=question,
            listing=listing)

    def _tip(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        lang = self._lang
        pred = self.predictions.get(msg.platform)
        if not pred:
            return t("@{user}, práve nebeží žiadna predpoveď.", lang,
                     user=msg.user)
        tokens = args.split()
        if len(tokens) < 2 or not tokens[0].isdigit() or not tokens[1].isdigit():
            return t("@{user}, použi !tip <číslo možnosti> <body>, "
                     "napr. !tip 1 100", lang, user=msg.user)
        choice, bet = int(tokens[0]), int(tokens[1])
        if not 1 <= choice <= len(pred["options"]):
            return t("@{user}, možnosť musí byť 1–{count}.", lang,
                     user=msg.user, count=len(pred["options"]))
        cfg = self._cfg("predictions")
        low, high = int(cfg.get("min_bet", 10)), int(cfg.get("max_bet", 1000))
        if not low <= bet <= high:
            return t("@{user}, stávka musí byť {low}–{high} bodov.",
                     lang, user=msg.user, low=low, high=high)
        key = msg.user.lower()
        if key in pred["bets"]:
            return t("@{user}, už si tipoval, tip sa nedá meniť.",
                     lang, user=msg.user)
        balance = self.points.balance(msg.platform, msg.user)
        if bet > balance:
            return t("@{user}, máš len {balance} bodov.", lang,
                     user=msg.user, balance=balance)
        self.points.add(msg.platform, msg.user, -bet)
        pred["bets"][key] = (choice, bet, msg.user)
        return t("🎯 @{user} tipuje {bet} bodov na „{option}“.",
                 lang, user=msg.user, bet=bet,
                 option=pred["options"][choice - 1])

    def _predpoved_stav(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        lang = self._lang
        pred = self.predictions.get(msg.platform)
        if not pred:
            return t("Práve nebeží žiadna predpoveď.", lang)
        pool = sum(bet for _, bet, _ in pred["bets"].values())
        per_option = []
        for i, option in enumerate(pred["options"], 1):
            total = sum(bet for c, bet, _ in pred["bets"].values() if c == i)
            per_option.append(t("{i}. {option}: {total} b.", lang,
                                i=i, option=option, total=total))
        return t(
            "🎯 {question} Bank: {pool} bodov ({count} tipov). "
            "{listing}", lang, question=pred["question"], pool=pool,
            count=len(pred["bets"]), listing=" · ".join(per_option))

    def _predpoved_koniec(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        lang = self._lang
        if not is_mod(msg):
            return t("@{user}, predpoveď môže ukončiť len moderátor.",
                     lang, user=msg.user)
        pred = self.predictions.pop(msg.platform, None)
        if not pred:
            return t("Práve nebeží žiadna predpoveď.", lang)
        token = args.split()[0] if args.split() else ""
        if not token.isdigit() or not 1 <= int(token) <= len(pred["options"]):
            self.predictions[msg.platform] = pred  # neplatné číslo = neukončuj
            return t("Zadaj číslo víťaznej možnosti 1–{count}.", lang,
                     count=len(pred["options"]))
        winner = int(token)
        pool = sum(bet for _, bet, _ in pred["bets"].values())
        winners = [(bet, user) for c, bet, user in pred["bets"].values() if c == winner]
        if not winners:
            for _, bet, user in pred["bets"].values():
                self.points.add(msg.platform, user, bet)
            return t(
                "🎯 Správna možnosť: „{option}“. Nikto netipoval "
                "správne, stávky sa vracajú.", lang,
                option=pred["options"][winner - 1])
        winning_pool = sum(bet for bet, _ in winners)
        payouts = []
        for bet, user in winners:
            payout = max(bet, pool * bet // winning_pool)
            self.points.add(msg.platform, user, payout)
            payouts.append(f"@{user} +{payout}")
        return t(
            "🎯 Správna možnosť: „{option}“. Bank {pool} bodov si "
            "delia: {payouts}", lang,
            option=pred["options"][winner - 1], pool=pool,
            payouts=", ".join(payouts))

    # ------------------------------------------------------------ ankety
    def _anketa(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        if not args:
            return self._anketa_stav(msg, args, now)
        lang = self._lang
        if not is_mod(msg):
            return t("@{user}, anketu môže spustiť len moderátor.",
                     lang, user=msg.user)
        if msg.platform in self.polls:
            return t("Už beží anketa, najprv ju ukonči cez "
                     "!anketa-koniec.", lang)
        question, options = self._parse_options(args)
        if not question or not 2 <= len(options) <= 5:
            return t("Použi: !anketa Otázka? | možnosť 1 | možnosť 2 "
                     "(2–5 možností)", lang)
        self.polls[msg.platform] = {"question": question, "options": options,
                                     "votes": {}}
        listing = " · ".join(f"{i + 1}. {o}" for i, o in enumerate(options))
        return t(
            "📊 Anketa: {question} Možnosti: {listing}. Hlasuj cez "
            "!hlas <číslo>.", lang, question=question,
            listing=listing)

    def _hlas(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        lang = self._lang
        poll = self.polls.get(msg.platform)
        if not poll:
            return t("@{user}, práve nebeží žiadna anketa.", lang,
                     user=msg.user)
        token = args.split()[0] if args.split() else ""
        if not token.isdigit() or not 1 <= int(token) <= len(poll["options"]):
            return t("@{user}, hlasuj číslom 1–{count}, napr. "
                     "!hlas 1", lang, user=msg.user,
                     count=len(poll["options"]))
        poll["votes"][msg.user.lower()] = int(token)  # hlas sa dá zmeniť
        return None  # ticho, aby chat nezahltil; stav cez !anketa-stav

    def _anketa_stav(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        lang = self._lang
        poll = self.polls.get(msg.platform)
        if not poll:
            return t("Práve nebeží žiadna anketa.", lang)
        counts = [sum(1 for v in poll["votes"].values() if v == i)
                  for i in range(1, len(poll["options"]) + 1)]
        listing = " · ".join(f"{i + 1}. {o}: {c}"
                              for i, (o, c) in enumerate(zip(poll["options"], counts)))
        return t("📊 {question} Hlasov: {count}. {listing}", lang,
                 question=poll["question"],
                 count=len(poll["votes"]), listing=listing)

    def _anketa_koniec(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("predictions", msg.platform):
            return None
        lang = self._lang
        if not is_mod(msg):
            return t("@{user}, anketu môže ukončiť len moderátor.",
                     lang, user=msg.user)
        poll = self.polls.pop(msg.platform, None)
        if not poll:
            return t("Práve nebeží žiadna anketa.", lang)
        counts = [sum(1 for v in poll["votes"].values() if v == i)
                  for i in range(1, len(poll["options"]) + 1)]
        best = max(counts) if counts else 0
        winners = [poll["options"][i] for i, c in enumerate(counts) if c == best]
        listing = " · ".join(f"{o}: {c}" for o, c in zip(poll["options"], counts))
        return t(
            "📊 Anketa skončila: {question} Vyhráva „{winners}“ "
            "({best} hlasov). {listing}", lang,
            question=poll["question"],
            winners=" / ".join(winners), best=best, listing=listing)

    # ------------------------------------------------------------ song request
    def _sr(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("song_requests", msg.platform):
            return None
        if not self._cooldown_ok("song_requests", msg, "sr", now):
            return None
        lang = self._lang
        cfg = self._cfg("song_requests")
        if not args:
            return t("@{user}, použi !sr <YouTube link alebo názov "
                     "piesne>", lang, user=msg.user)
        max_queue = int(cfg.get("max_queue", 20))
        max_per_user = int(cfg.get("max_per_user", 3))
        if len(self.song_queue) >= max_queue:
            return t("@{user}, fronta je plná ({max} piesní).", lang,
                     user=msg.user, max=max_queue)
        mine = sum(1 for s in self.song_queue
                   if s["platform"] == msg.platform
                   and s["user"].lower() == msg.user.lower())
        if mine >= max_per_user and not is_mod(msg):
            return t("@{user}, vo fronte už máš {mine} piesní "
                     "(max {max}).", lang, user=msg.user, mine=mine,
                     max=max_per_user)
        match = YOUTUBE_RE.search(args)
        if match:
            url = f"https://www.youtube.com/watch?v={match.group(1)}"
            title = url
        elif LINK_RE.search(args):
            return t("@{user}, beriem len YouTube linky alebo názov "
                     "piesne.", lang, user=msg.user)
        else:
            url, title = "", args[:120]
        if url and any(s["url"] == url for s in self.song_queue):
            return t("@{user}, táto pieseň už vo fronte je.", lang,
                     user=msg.user)
        self.song_queue.append({"title": title, "url": url,
                                 "user": msg.user, "platform": msg.platform})
        return t(
            "🎵 @{user}, pridané do fronty na pozíciu {position}: "
            "{title}", lang, user=msg.user,
            position=len(self.song_queue), title=title)

    def _fronta(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("song_requests", msg.platform):
            return None
        if not self._cooldown_ok("song_requests", msg, "fronta", now):
            return None
        lang = self._lang
        if not self.song_queue:
            return t("🎵 Fronta je prázdna. Pridaj pieseň cez !sr "
                     "<link alebo názov>.", lang)
        listing = " · ".join(f"{i + 1}. {s['title']} (@{s['user']})"
                              for i, s in enumerate(self.song_queue[:5]))
        more = (t(" (+{count} ďalších)", lang,
                  count=len(self.song_queue) - 5)
                if len(self.song_queue) > 5 else "")
        return t("🎵 Fronta: {listing}{more}", lang,
                 listing=listing, more=more)

    def _skip(self, msg: ChatMessage, args: str, now: float) -> str | None:
        if not self._enabled("song_requests", msg.platform):
            return None
        lang = self._lang
        if not is_mod(msg):
            return t("@{user}, preskočiť pieseň môže len moderátor.",
                     lang, user=msg.user)
        if not self.song_queue:
            return t("🎵 Fronta je prázdna, nie je čo preskočiť.",
                     lang)
        skipped = self.song_queue.pop(0)
        nxt = (t(" Ďalšia: {title} (@{user}).", lang,
                 title=self.song_queue[0]["title"],
                 user=self.song_queue[0]["user"])
               if self.song_queue
               else t(" Fronta je prázdna.", lang))
        return t("⏭️ Preskočené: {title}.{next}", lang,
                 title=skipped["title"], next=nxt)

    # ------------------------------------------------- zvukové alerty
    def _zvuky(self, msg: ChatMessage, args: str,
                now: float) -> str | None:
        if not self._enabled("sound_alerts", msg.platform):
            return None
        if not self._cooldown_ok("games", msg, "zvuky", now):
            return None
        lang = self._lang
        cfg = self._cfg("sound_alerts")
        listing = " · ".join(
            t("{name} ({price} b.)", lang, name=name,
              price=self.sound_alerts.price(name, cfg))
            for name in sorted(self.sound_alerts.available()))
        return t("🔊 Zvuky za body (!zvuk <meno>): {listing}", lang,
                 listing=listing)

    def _zvuk(self, msg: ChatMessage, args: str,
              now: float) -> str | None:
        if not self._enabled("sound_alerts", msg.platform):
            return None
        name = args.split()[0].lower() if args.split() else ""
        if not name:
            return self._zvuky(msg, args, now)
        lang = self._lang
        cfg = self._cfg("sound_alerts")
        if name not in self.sound_alerts.available():
            return t("@{user}, zvuk „{name}“ nepoznám. Zoznam ukáže "
                     "!zvuky.", lang, user=msg.user, name=name)
        price = self.sound_alerts.price(name, cfg)
        balance = self.points.balance(msg.platform, msg.user)
        if balance < price:
            return t(
                "@{user}, zvuk {name} stojí {price} bodov, máš len "
                "{balance}. Nič sa ti nestrhlo.", lang, user=msg.user,
                name=name, price=price, balance=balance)
        ok, reason = self.sound_alerts.try_enqueue(
            name, msg.user, msg.platform, cfg, now=now,
            language=lang)
        if not ok:
            return t("@{user}, {reason}. Body sa ti nestrhli.", lang,
                     user=msg.user, reason=reason)
        new_balance = self.points.try_debit(msg.platform, msg.user, price)
        if new_balance is None:  # medzitým minul body inde
            self.sound_alerts.cancel_last(name, msg.user)
            return t("@{user}, na zvuk {name} ti chýbajú body.", lang,
                     user=msg.user, name=name)
        return t(
            "🔊 @{user} púšťa zvuk {name} za {price} bodov! "
            "Zostatok: {balance}.", lang, user=msg.user, name=name,
            price=price, balance=new_balance)

    # ------------------------------------------------------------ loyalty
    def _levels(self) -> list[dict]:
        raw = self._cfg("loyalty").get("levels") or []
        levels = []
        for item in raw:
            if isinstance(item, dict) and str(item.get("name", "")).strip():
                try:
                    levels.append({"name": str(item["name"]).strip(),
                                   "points": max(0, int(item.get(
                                       "points", 0)))})
                except (TypeError, ValueError):
                    continue
        levels.sort(key=lambda lv: lv["points"])
        return levels or [{"name": "Divák", "points": 0}]

    def level_for(self, balance: int) -> dict:
        """Aktuálna úroveň + ďalšia úroveň a koľko bodov do nej chýba."""
        levels = self._levels()
        current = levels[0]
        nxt = None
        for level in levels:
            if balance >= level["points"]:
                current = level
            elif nxt is None:
                nxt = level
        return {**current, "next": nxt,
                "missing": (nxt["points"] - balance) if nxt else 0}

    def _uroven(self, msg: ChatMessage, args: str,
                now: float) -> str | None:
        if not self._cooldown_ok("games", msg, "uroven", now):
            return None
        lang = self._lang
        balance = self.points.balance(msg.platform, msg.user)
        level = self.level_for(balance)
        if level["next"]:
            return t(
                "⭐ @{user}, úroveň {level} ({balance} bodov). Do "
                "úrovne {next_level} ti chýba {missing} bodov.", lang,
                user=msg.user,
                level=translate_message(level["name"], lang),
                balance=balance,
                next_level=translate_message(level["next"]["name"],
                                             lang),
                missing=level["missing"])
        return t(
            "⭐ @{user}, úroveň {level} ({balance} bodov) – "
            "najvyššia úroveň! 🏆", lang, user=msg.user,
            level=translate_message(level["name"], lang),
            balance=balance)

    def note_activity(self, msg: ChatMessage,
                      now: float | None = None) -> None:
        """Zaznamená aktivitu diváka v chate pre loyalty body."""
        if not self._enabled("loyalty", msg.platform):
            return
        user = str(msg.user or "").strip().lstrip("@")
        if not user or user == "?":
            return
        roles = {r.lower() for r in msg.roles}
        if roles & {"broadcaster", "owner", "bot"}:
            return
        now = time.monotonic() if now is None else now
        self._active[(msg.platform, user)] = now

    def poll_loyalty(self, now: float | None = None) -> int:
        """Pripíše body aktívnym divákom, ak uplynul interval.

        Volá časová slučka bota. Vracia počet odmenených divákov.
        Platformy zoznam divákov botovi nedávajú, preto sa odmeňuje
        aktivita v chate za posledné okno (active_window_minutes).
        """
        cfg = self._cfg("loyalty")
        if not cfg.get("enabled", True):
            return 0
        now = time.monotonic() if now is None else now
        interval = max(60.0, float(cfg.get("interval_minutes", 10)
                                   or 10) * 60)
        if self._loyalty_last_award is None:
            self._loyalty_last_award = now
            return 0
        if now - self._loyalty_last_award < interval:
            return 0
        self._loyalty_last_award = now
        window = max(60.0, float(cfg.get("active_window_minutes", 15)
                                 or 15) * 60)
        amount = max(1, int(cfg.get("points_per_interval", 10) or 10))
        platforms = cfg.get("platforms", ["kick", "twitch", "youtube"])
        awarded = 0
        for (platform, user), seen in list(self._active.items()):
            if now - seen > window:
                del self._active[(platform, user)]
                continue
            if platform in platforms:
                self.points.add(platform, user, amount)
                awarded += 1
        return awarded

    def loyalty_status(self, limit: int = 10) -> dict:
        top = [{"platform": platform, "user": user, "points": points,
                "level": self.level_for(points)["name"]}
               for platform, user, points
               in self.points.all_balances()[:limit]]
        return {"top": top, "levels": self._levels(),
                "active": len(self._active)}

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
            "loyalty": self.loyalty_status(),
            "sound_alerts": {
                name: {**info,
                       "price": self.sound_alerts.price(
                           name, self._cfg("sound_alerts"))}
                for name, info in self.sound_alerts.available().items()},
        }
