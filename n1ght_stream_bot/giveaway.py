"""Giveaway: prihlasovanie kľúčovým slovom v chate a férové losovanie.

Spúšťa sa z dashboardu (cena, kľúčové slovo, trvanie, podmienky), diváci
sa prihlásia napísaním kľúčového slova na Kicku/Twitchi/YouTube, výherca
sa losuje náhodne spomedzi účastníkov a oznámi sa do chatu. Prelosovanie
vyberie niekoho iného. História výhercov sa ukladá do
giveaway-history.json vedľa aplikácie. Jedno meno = jedno prihlásenie
naprieč platformami.

Šance podľa tieru suba (predvolený režim ``chance_mode="tier"``):
bežný divák 1×, Tier 1 1,2×, Tier 2 1,4×, Tier 3 1,6×. Subovia sú
teda zvýhodnení len mierne, nie neporaziteľní – váha rozhoduje len
pri losovaní (a pri poradí vyraďovania v battle). Režim
``chance_mode="equal"`` dáva všetkým rovnakú šancu 1×.

Tier účastníka (0 = nie sub, 1–3 = tier suba) sa zisťuje z rolí/odznakov
chat správy (``tier1``/``tier-1``/``tier_1``/``tier 1`` …); sub bez
uvedeného tieru je Tier 1. Platformy tier v chat odznakoch reálne
neposielajú (Twitch/Kick posielajú počet mesiacov subu, YouTube len
príznak člena), takže vyšší tier sa dá účastníkovi nastaviť ručne
v dashboarde cez :meth:`GiveawayManager.set_tier`.

Spätná kompatibilita: starý parameter ``sub_weight`` zostáva. Ak je
zadaný > 1 a ``chance_mode`` nie je explicitne určený, správanie je
ako doteraz – každý sub (akýkoľvek tier) má váhu ``sub_weight``
(interné sa to reprezentuje ako tier režim s rovnakou váhou pre
všetky tiery). Explicitný ``chance_mode`` má pred ``sub_weight``
prednosť. Preto je predvolená hodnota ``chance_mode=None`` =
„neurčený“; efektívny predvolený režim bez ``sub_weight`` je "tier".

Battle royale: start_battle() vylosuje výhercu vopred podľa váh
a pripraví scenár pre OBS widget /giveaway-battle – poradie
vyraďovania je náhodné (subovia pri zvýhodnení prežívajú skôr
dlhšie), ale posledný zostávajúci je vždy vylosovaný výherca.
Animácia je len vizualizácia, výsledok určuje losovanie tu.
Výherca sa do chatu oznamuje až po animácii (``winner_message``
a ``duration``/``announce_delay`` v battle_info pre dashboard Timer).

Panel víťaza: status() nesie posledného vylosovaného víťaza
aktuálnej giveaway a jeho chat správy po výhre
(record_winner_message), aby dashboard videl, či sa víťaz ozval.
Správy sa mažú pri štarte novej giveaway a pri každom (pre)losovaní.
"""
from __future__ import annotations

import json
import logging
import os
import random
import re
import threading
import time
from pathlib import Path

from .config import ROOT
from .engine import ChatMessage, _resolve_language
from .i18n import t

log = logging.getLogger("n1ght-bot.giveaway")
HISTORY_PATH = Path(os.environ.get("N1GHT_GIVEAWAY_HISTORY",
                                   ROOT / "giveaway-history.json"))
# Odznaky/role, ktorými platformy v chate označujú predplatiteľov/členov.
# Follower sa z chat správy overiť nedá (platformy to neposielajú).
SUB_ROLES = {"subscriber", "sub", "founder", "member", "sponsor", "vip"}
# Váha suba sa drží v rozumných medziach (1 = rovnaká šanca).
MIN_SUB_WEIGHT, MAX_SUB_WEIGHT = 1.0, 10.0
# Predvolené váhy podľa tieru suba a medze pre ručné nastavenie.
DEFAULT_TIER_WEIGHTS = {"tier1": 1.2, "tier2": 1.4, "tier3": 1.6}
MIN_TIER_WEIGHT, MAX_TIER_WEIGHT = 0.1, 10.0
CHANCE_MODES = ("equal", "tier")
# Panel víťaza: koľko jeho správ si pamätať a ako dlhé môžu byť.
MAX_WINNER_MESSAGES = 100
MAX_WINNER_MESSAGE_CHARS = 500
# Vzhľady arény battle animácie (dashboard 🎁 Giveaway).
ARENAS = ("gladiator", "night", "winter", "lava")

# "tier1", "tier-1", "tier_1", "tier 1", "Tier: 2", "subscriber-tier-3" …
# Číslo nesmie pokračovať ďalšou číslicou (tier12 nie je Tier 1).
_TIER_RE = re.compile(r"(?<![a-z0-9])tier[\s\-_:]*([123])(?![0-9])",
                      re.IGNORECASE)


def normalize_arena(value) -> str:
    """Platný názov arény; neznáma hodnota = predvolená gladiátorská."""
    arena = str(value or "").strip().lower()
    return arena if arena in ARENAS else "gladiator"


def _clamp_sub_weight(value) -> float:
    try:
        weight = float(value)
    except (TypeError, ValueError):
        return 1.0
    return min(MAX_SUB_WEIGHT, max(MIN_SUB_WEIGHT, weight))


def _clamp_tier_weight(value, default: float) -> float:
    """Váha tieru orezaná na 0,1–10; neplatná hodnota = predvolená."""
    try:
        if isinstance(value, str):
            value = value.strip().replace(",", ".")
        weight = float(value)
    except (TypeError, ValueError):
        return default
    if weight != weight:  # NaN
        return default
    return min(MAX_TIER_WEIGHT, max(MIN_TIER_WEIGHT, weight))


def normalize_tier_weights(tier_weights=None) -> dict:
    """Normalizuje váhy tierov na {"tier1": …, "tier2": …, "tier3": …}.

    Akceptuje kľúče "tier1"/"tier-1"/"tier_1"/"tier 1", "1" aj 1
    (rovnako pre 2 a 3); chýbajúce/neplatné hodnoty nahradí
    predvolenými (1,2 / 1,4 / 1,6), hodnoty oreže na 0,1–10.
    """
    weights = dict(DEFAULT_TIER_WEIGHTS)
    if isinstance(tier_weights, (list, tuple)):
        tier_weights = {i + 1: value
                        for i, value in enumerate(tier_weights[:3])}
    if isinstance(tier_weights, dict):
        for key, value in tier_weights.items():
            match = _TIER_RE.search(str(key)) or re.fullmatch(
                r"\s*([123])\s*", str(key))
            if match:
                tier = int(match.group(1))
                weights[f"tier{tier}"] = _clamp_tier_weight(
                    value, DEFAULT_TIER_WEIGHTS[f"tier{tier}"])
    return weights


def detect_tier(roles) -> int:
    """Tier suba z rolí/odznakov chat správy: 0 = nie sub, 1–3 = tier.

    Rozpozná tvary tier1/tier-1/tier_1/"tier 1" (case-insensitive)
    pre tiery 1–3; sub odznak bez tieru znamená Tier 1. Pri viacerých
    tieroch platí najvyšší.
    """
    tier = 0
    is_sub = False
    for role in roles or []:
        text = str(role or "").strip().lower()
        if text in SUB_ROLES:
            is_sub = True
        match = _TIER_RE.search(text)
        if match:
            tier = max(tier, int(match.group(1)))
    if tier:
        return tier
    return 1 if is_sub else 0


def _fmt_weight(weight: float, language: str = "sk") -> str:
    """Váha podľa jazyka: SK 1.2 -> "1,2", EN "1.2", 2.0 -> "2"."""
    text = f"{float(weight):g}"
    return text if language == "en" else text.replace(".", ",")


def battle_duration(entrants: int) -> float:
    """Dĺžka battle animácie v sekundách podľa počtu účastníkov.

    Duel (2) ~15 s, s počtom rastie, strop 80 s – pri veľa
    účastníkoch widget vyraďuje rýchlejšie/viacerých naraz.
    """
    if entrants < 2:
        return 0.0
    return min(80.0, max(15.0, 9.0 + (entrants - 1) * 2.4))


class GiveawayManager:
    def __init__(self, points=None, rng: random.Random | None = None,
                 history_path: Path | None = None,
                 language=None, config_provider=None):
        self.points = points
        self._language = language
        self._config_provider = config_provider
        self.rng = rng or random.Random()
        self.history_path = history_path or HISTORY_PATH
        self._lock = threading.Lock()
        self.active: dict | None = None
        self.battle: dict | None = None   # scenár pre OBS widget
        self._battle_seq = 0
        self._signup_seq = 0
        # Panel víťaza: posledný vylosovaný víťaz + jeho správy po výhre.
        # Žije aj po stop(), maže sa pri start() a pri (pre)losovaní.
        self._winner: dict | None = None
        self._winner_messages: list[dict] = []
        self.history: list[dict] = self._load_history()

    @property
    def _lang(self) -> str:
        return _resolve_language(self._language,
                                 self._config_provider)

    # ------------------------------------------------------------ história
    def _load_history(self) -> list[dict]:
        if self.history_path.exists():
            try:
                data = json.loads(self.history_path.read_text(encoding="utf-8"))
                if isinstance(data, list):
                    return data
            except (ValueError, OSError):
                pass
        return []

    def _save_history(self) -> None:
        tmp = self.history_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.history, ensure_ascii=False, indent=2),
                       encoding="utf-8")
        tmp.replace(self.history_path)

    # ------------------------------------------------------------ váhy
    @staticmethod
    def _entrant_tier(entrant: dict) -> int:
        try:
            tier = int(entrant.get("tier") or 0)
        except (TypeError, ValueError):
            tier = 0
        if tier <= 0 and entrant.get("sub"):
            tier = 1
        return min(3, max(0, tier))

    @classmethod
    def _weight(cls, entrant: dict, active_or_sub_weight=None,
                chance_mode: str | None = None,
                tier_weights: dict | None = None) -> float:
        """Váha účastníka podľa režimu šancí aktívnej giveaway.

        ``active_or_sub_weight`` je buď dict aktívnej giveaway, alebo
        (spätne kompatibilne) číslo sub_weight – vtedy má sub túto
        váhu a ostatní 1.
        """
        if isinstance(active_or_sub_weight, dict):
            active = active_or_sub_weight
            chance_mode = active.get("chance_mode", "tier")
            tier_weights = active.get("tier_weights")
            sub_weight = active.get("sub_weight", 1.0)
        else:
            sub_weight = (1.0 if active_or_sub_weight is None
                          else active_or_sub_weight)
        tier = cls._entrant_tier(entrant)
        if chance_mode == "equal":
            return 1.0
        if chance_mode == "tier" or tier_weights is not None:
            if tier <= 0:
                return 1.0
            weights = normalize_tier_weights(tier_weights)
            return weights[f"tier{tier}"]
        # Staré správanie: sub má váhu sub_weight, ostatní 1.
        return _clamp_sub_weight(sub_weight) if tier > 0 else 1.0

    def _entrant_view(self, entrant: dict, active: dict | None,
                      with_key: bool = False) -> dict:
        """Kópia účastníka pre status/widget: {user, platform, sub,
        tier, weight} (+ key pre battle scenár)."""
        tier = self._entrant_tier(entrant)
        view = {}
        if with_key:
            view["key"] = f"{entrant['platform']}:{entrant['user'].lower()}"
        view.update({
            "user": entrant["user"],
            "platform": entrant["platform"],
            "sub": tier > 0,
            "tier": tier,
            "weight": self._weight(entrant, active),
        })
        return view

    # ------------------------------------------------------------ ovládanie
    def start(self, prize: str, keyword: str = "!giveaway",
              duration_minutes: float = 10, min_points: int = 0,
              subs_only: bool = False, confirm_entries: bool = True,
              sub_weight: float = 1.0,
              chance_mode: str | None = None,
              tier_weights: dict | None = None,
              now: float | None = None) -> tuple[bool, str]:
        """Spustí giveaway. ``chance_mode``: "tier" (predvolené správanie,
        váhy podľa tieru suba) alebo "equal" (všetci 1×);
        ``tier_weights`` napr. {"tier1": 1.2, "tier2": 1.4, "tier3": 1.6}.
        Bez explicitného ``chance_mode`` a so ``sub_weight`` > 1 platí
        staré správanie (každý sub má váhu sub_weight)."""
        prize = (prize or "").strip()
        keyword = (keyword or "!giveaway").strip().lower()
        if not prize:
            return False, t("Zadaj cenu giveaway.", self._lang)
        if not keyword or " " in keyword:
            return False, t(
                "Kľúčové slovo musí byť jedno slovo, napr. !giveaway.",
                self._lang)
        legacy_weight = _clamp_sub_weight(sub_weight)
        explicit_mode = (str(chance_mode).strip().lower()
                         if chance_mode is not None else None)
        if explicit_mode == "equal":
            mode = "equal"
            weights = normalize_tier_weights(tier_weights)
            effective_sub_weight = 1.0
            legacy = False
        elif explicit_mode is None and legacy_weight > 1:
            # Staré volanie len so sub_weight: ako doteraz – každý sub
            # (akýkoľvek tier) má váhu sub_weight.
            mode = "tier"
            weights = {f"tier{tier}": legacy_weight for tier in (1, 2, 3)}
            effective_sub_weight = legacy_weight
            legacy = True
        else:
            mode = "tier"
            weights = normalize_tier_weights(tier_weights)
            effective_sub_weight = weights["tier1"]
            legacy = False
        now = time.time() if now is None else now
        with self._lock:
            self._signup_seq += 1
            self.active = {
                "id": self._signup_seq,
                "prize": prize, "keyword": keyword,
                "started_at": now,
                "ends_at": now + max(0, float(duration_minutes)) * 60
                           if duration_minutes else None,
                "min_points": max(0, int(min_points or 0)),
                "subs_only": bool(subs_only),
                "chance_mode": mode,
                "tier_weights": weights,
                "sub_weight": effective_sub_weight,
                "confirm_entries": bool(confirm_entries),
                "entrants": {},          # "platforma:používateľ" -> účastník
                "rejected_dupes": set(),  # "platforma:meno" už odmietnuté duplicity
                "winners": [],           # vylosovaní (pri prelosovaní sa vylúčia)
                "closed_announced": False,
            }
            # Nová giveaway = nový panel víťaza.
            self._winner = None
            self._winner_messages = []
        lang = self._lang
        conditions = []
        if subs_only:
            conditions.append(t("len pre subov/členov", lang))
        if mode == "equal":
            conditions.append(t("všetci majú rovnakú šancu", lang))
        elif legacy:
            conditions.append(t(
                "subovia majú {weight}× väčšiu šancu", lang,
                weight=_fmt_weight(legacy_weight, lang)))
        else:
            conditions.append(t(
                "subovia majú väčšiu šancu: Tier 1 {tier1}×, "
                "Tier 2 {tier2}×, Tier 3 {tier3}×", lang,
                tier1=_fmt_weight(weights["tier1"], lang),
                tier2=_fmt_weight(weights["tier2"], lang),
                tier3=_fmt_weight(weights["tier3"], lang)))
        if min_points:
            conditions.append(t("minimálne {points} bodov", lang,
                                points=int(min_points)))
        suffix = f" ({', '.join(conditions)})" if conditions else ""
        duration = (t(" Prihlasovanie beží {minutes} minút.", lang,
                      minutes=f"{float(duration_minutes):g}")
                    if duration_minutes else "")
        return True, t(
            "🎁 GIVEAWAY o {prize}!{suffix} Prihlás sa napísaním "
            "{keyword} do chatu.{duration} Veľa šťastia! 🍀", lang,
            prize=prize, suffix=suffix, keyword=keyword,
            duration=duration)

    def stop(self) -> tuple[bool, str]:
        with self._lock:
            if not self.active:
                return False, t("Žiadna giveaway práve nebeží.",
                                self._lang)
            count = len(self.active["entrants"])
            prize = self.active["prize"]
            self.active = None
            # Víťaz a jeho správy zostávajú v paneli do ďalšej giveaway.
        return True, t(
            "🎁 Giveaway o {prize} ukončená. Účastníkov: {count}.",
            self._lang, prize=prize, count=count)

    def _is_open(self, now: float) -> bool:
        return bool(self.active) and (
            self.active["ends_at"] is None or now <= self.active["ends_at"])

    def poll_announcements(self, now: float | None = None) -> list[str]:
        """Oznámenie o uzavretí prihlasovania po uplynutí trvania (raz)."""
        now = time.time() if now is None else now
        with self._lock:
            active = self.active
            if (active and active["ends_at"] and now > active["ends_at"]
                    and not active["closed_announced"]):
                active["closed_announced"] = True
                return [t(
                    "🎁 Prihlasovanie do giveaway o {prize} je "
                    "uzavreté. Účastníkov: {count}. Losujeme čoskoro! 🍀",
                    self._lang, prize=active["prize"],
                    count=len(active["entrants"]))]
        return []

    # ------------------------------------------------------------ prihlasovanie
    def handle_message(self, msg: ChatMessage,
                       now: float | None = None) -> str | None:
        """Ak správa obsahuje kľúčové slovo, prihlási diváka. Inak None."""
        now = time.time() if now is None else now
        with self._lock:
            active = self.active
            if not active:
                return None
            text = msg.text.strip().lower()
            keyword = active["keyword"]
            if text != keyword and not text.startswith(keyword + " "):
                return None
            if not self._is_open(now):
                return t("@{user}, prihlasovanie do giveaway je už "
                         "uzavreté.", self._lang, user=msg.user)
            tier = detect_tier(msg.roles)
            if active["subs_only"] and tier <= 0:
                return t("@{user}, táto giveaway je len pre "
                         "subov/členov. Ďakujeme za podporu! 💜",
                         self._lang, user=msg.user)
            if active["min_points"] and self.points is not None:
                balance = self.points.balance(msg.platform, msg.user)
                if balance < active["min_points"]:
                    return t("@{user}, na giveaway treba aspoň "
                             "{points} bodov, máš {balance}.",
                             self._lang, user=msg.user,
                             points=active["min_points"],
                             balance=balance)
            key = f"{msg.platform}:{msg.user.lower()}"
            # Jedno meno = jedno prihlásenie naprieč platformami: ak je
            # rovnaké meno (bez ohľadu na veľkosť písmen) už prihlásené
            # z inej platformy, duplicitný vstup sa neprijme (ani jeho
            # sub/tier odznak sa neprenesie).
            dupe = next((e for k, e in active["entrants"].items()
                         if k != key
                         and e["user"].lower() == msg.user.lower()), None)
            if dupe is not None:
                log.info("Giveaway: duplicitné meno %r z %s odmietnuté "
                         "(už prihlásené z %s)", msg.user, msg.platform,
                         dupe["platform"])
                if key in active["rejected_dupes"]:
                    return None
                active["rejected_dupes"].add(key)
                return t("@{user}, meno {user} už je v giveaway "
                         "prihlásené (z platformy {platform}), jedno "
                         "meno = jedno prihlásenie.", self._lang,
                         user=msg.user, platform=dupe["platform"])
            if key in active["entrants"]:
                # Už je prihlásený; tier si len zvýš podľa odznaku,
                # bez spamu a bez zníženia ručne nastaveného tieru.
                entrant = active["entrants"][key]
                if tier > self._entrant_tier(entrant):
                    entrant["tier"] = tier
                    entrant["sub"] = tier > 0
                return None
            active["entrants"][key] = {"user": msg.user,
                                       "platform": msg.platform,
                                       "sub": tier > 0,
                                       "tier": tier}
            count = len(active["entrants"])
            if active["confirm_entries"]:
                return t("🎁 @{user} je v hre o {prize}! "
                         "(účastníkov: {count})", self._lang,
                         user=msg.user, prize=active["prize"],
                         count=count)
            return None

    def set_tier(self, platform: str, user: str,
                 tier) -> tuple[bool, str]:
        """Ručné nastavenie tieru účastníka z dashboardu (0–3;
        sub = tier > 0). Platformy tier v chate neposielajú, takže
        Tier 2/3 sa nastavuje takto."""
        try:
            tier = int(tier)
        except (TypeError, ValueError):
            return False, t("Tier musí byť číslo 0–3.", self._lang)
        if tier < 0 or tier > 3:
            return False, t("Tier musí byť číslo 0–3.", self._lang)
        with self._lock:
            if not self.active:
                return False, t("Žiadna giveaway práve nebeží.",
                                self._lang)
            key = f"{platform}:{str(user).lower()}"
            entrant = self.active["entrants"].get(key)
            if not entrant:
                return False, t("Taký účastník v giveaway nie je.",
                                self._lang)
            entrant["tier"] = tier
            entrant["sub"] = tier > 0
            label = (t("Tier {tier} ⭐", self._lang, tier=tier)
                     if tier > 0 else t("nie sub", self._lang))
            return True, t("@{user} označený ako {label}.",
                           self._lang, user=entrant["user"],
                           label=label)

    def set_sub(self, platform: str, user: str,
                sub: bool) -> tuple[bool, str]:
        """Ručné označenie účastníka ako suba z dashboardu.
        True = tier aspoň 1 (vyšší tier zostáva), False = tier 0."""
        with self._lock:
            if not self.active:
                return False, t("Žiadna giveaway práve nebeží.",
                                self._lang)
            key = f"{platform}:{str(user).lower()}"
            entrant = self.active["entrants"].get(key)
            if not entrant:
                return False, t("Taký účastník v giveaway nie je.",
                                self._lang)
            if sub:
                entrant["tier"] = max(1, self._entrant_tier(entrant))
            else:
                entrant["tier"] = 0
            entrant["sub"] = bool(sub)
            label = (t("sub ⭐", self._lang) if sub
                     else t("nie sub", self._lang))
            return True, t("@{user} označený ako {label}.",
                           self._lang, user=entrant["user"],
                           label=label)

    # ------------------------------------------------------------ panel víťaza
    def record_winner_message(self, msg,
                              now: float | None = None) -> bool:
        """Uloží chat správu víťaza pre panel v dashboarde.

        Volá sa pre každú prichádzajúcu chat správu (bot/features);
        uloží sa len správa, ktorej autor sa zhoduje s posledným
        vylosovaným víťazom (case-insensitive, akákoľvek platforma).
        Nič neposiela do chatu. Vracia True, ak sa správa uložila.
        """
        if isinstance(msg, dict):
            user = str(msg.get("user") or "")
            platform = str(msg.get("platform") or "")
            text = str(msg.get("text") or "")
        else:
            user = str(getattr(msg, "user", "") or "")
            platform = str(getattr(msg, "platform", "") or "")
            text = str(getattr(msg, "text", "") or "")
        text = text.strip()
        if not user or not text:
            return False
        with self._lock:
            winner = self._winner
            if not winner or winner["user"].lower() != user.lower():
                return False
            self._winner_messages.append({
                "user": user,
                "platform": platform,
                "text": text[:MAX_WINNER_MESSAGE_CHARS],
                "time": time.time() if now is None else now,
            })
            # Drž len posledných ~100 správ víťaza.
            del self._winner_messages[:-MAX_WINNER_MESSAGES]
            return True

    # ------------------------------------------------------------ losovanie
    def _pick_winner(self, pool: list[dict], active_or_sub_weight=None) -> dict:
        """Váhovaný náhodný výber podľa režimu šancí (equal = rovnaká)."""
        total = sum(self._weight(e, active_or_sub_weight) for e in pool)
        roll = self.rng.random() * total
        for entrant in pool:
            roll -= self._weight(entrant, active_or_sub_weight)
            if roll < 0:
                return entrant
        return pool[-1]  # zaokrúhlenie floatov

    def _draw_locked(self, redraw: bool) -> tuple[dict, dict] | tuple[None, str]:
        """Vylosuje výhercu (volaj pod zámkom). Vracia (active, winner)."""
        active = self.active
        if not active:
            return None, t("Žiadna giveaway práve nebeží.", self._lang)
        entrants = list(active["entrants"].values())
        if not entrants:
            return None, t("Zatiaľ sa nikto neprihlásil, nie je koho "
                           "losovať.", self._lang)
        pool = [e for e in entrants
                if f"{e['platform']}:{e['user'].lower()}" not in active["winners"]]
        if not pool:
            return None, t("Všetci účastníci už boli vylosovaní. "
                           "Spusti novú giveaway, ak chceš losovať "
                           "znova.", self._lang)
        winner = self._pick_winner(pool, active)
        active["winners"].append(f"{winner['platform']}:{winner['user'].lower()}")
        # Panel víťaza: nový víťaz (aj pri prelosovaní), prázdne správy.
        self._winner = {"user": winner["user"],
                        "platform": winner["platform"],
                        "prize": active["prize"]}
        self._winner_messages = []
        self.history.append({
            "prize": active["prize"], "winner": winner["user"],
            "platform": winner["platform"], "entrants": len(entrants),
            "tier": self._entrant_tier(winner),
            "redraw": bool(redraw),
            "time": time.strftime("%Y-%m-%d %H:%M:%S")})
        self._save_history()
        return active, winner

    def draw(self, redraw: bool = False) -> tuple[bool, str]:
        with self._lock:
            active, winner = self._draw_locked(redraw)
            if active is None:
                return False, winner
            prize = active["prize"]
        prefix = (t("🏆 Prelosované! ", self._lang)
                  if redraw else "🏆 ")
        return True, t(
            "{prefix}@{user} vyhráva giveaway o {prize}! "
            "Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.",
            self._lang, prefix=prefix, user=winner["user"],
            prize=prize)

    # ------------------------------------------------------ battle royale
    def start_battle(self, redraw: bool = False, arena: str = "gladiator",
                     sound: bool = False) -> tuple[bool, str, dict | None]:
        """Vylosuje výhercu a pripraví scenár battle animácie pre OBS.

        Vracia (ok, správa do chatu, info) – info obsahuje dĺžku
        animácie (duration, resp. announce_delay pre Timer) a správu
        s výhercom, ktorú dashboard oznámi až po skončení animácie,
        aby ju neprezradil vopred. Aréna a zvuk sú len
        vzhľad/nastavenie widgetu, výsledok neovplyvňujú.
        """
        with self._lock:
            active = self.active
            if active and len(active["entrants"]) < 2:
                return False, t(
                    "Na battle animáciu treba aspoň 2 účastníkov. "
                    "S jedným použi klasické losovanie.",
                    self._lang), None
            active, winner = self._draw_locked(redraw)
            if active is None:
                return False, winner, None
            entrants = list(active["entrants"].values())
            winner_key = f"{winner['platform']}:{winner['user'].lower()}"
            # Poradie vyraďovania: kľúč u^(1/váha) – pri zvýhodnení
            # subovia prežívajú skôr dlhšie, výherca je vždy posledný.
            others = [e for e in entrants
                      if f"{e['platform']}:{e['user'].lower()}" != winner_key]
            others.sort(key=lambda e: self.rng.random() ** (
                1.0 / self._weight(e, active)))
            self._battle_seq += 1
            duration = battle_duration(len(entrants))
            self.battle = {
                "id": self._battle_seq,
                "prize": active["prize"],
                "arena": normalize_arena(arena),
                "sound": bool(sound),
                "chance_mode": active.get("chance_mode", "tier"),
                "tier_weights": dict(active.get("tier_weights")
                                     or DEFAULT_TIER_WEIGHTS),
                "sub_weight": active.get("sub_weight", 1.0),
                "duration": duration,
                # dashboard si k announce_delay pridáva 1 s rezervu,
                # takže celkové oznámenie je duration + 1 ako doteraz
                "announce_delay": duration,
                "started_at": time.time(),
                "entrants": [self._entrant_view(e, active, with_key=True)
                             for e in entrants],
                "elimination_order": [
                    f"{e['platform']}:{e['user'].lower()}" for e in others],
                "winner": winner_key,
            }
            prize = active["prize"]
            chance_mode = self.battle["chance_mode"]
            tier_weights = dict(self.battle["tier_weights"])
        verb = (t("Prelosovanie", self._lang) if redraw
                else t("Losovanie", self._lang))
        announce = t(
            "⚔️ {verb} giveaway o {prize} ako BATTLE ROYALE! "
            "{count} bojovníkov vstupuje do arény, posledný "
            "zostávajúci vyhráva! 🏆", self._lang, verb=verb,
            prize=prize, count=len(entrants))
        prefix = (t("🏆 Prelosované! ", self._lang)
                  if redraw else "🏆 ")
        winner_message = t(
            "{prefix}@{user} vyhráva giveaway o {prize}! "
            "Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.",
            self._lang, prefix=prefix, user=winner["user"],
            prize=prize)
        # announce_delay = duration; dashboard si pridáva 1 s rezervu,
        # takže oznámenie víťaza je duration + 1 ako doteraz.
        return True, announce, {"duration": duration,
                                "announce_delay": duration,
                                "winner_message": winner_message,
                                "winner": winner["user"],
                                "winner_platform": winner["platform"],
                                "prize": prize,
                                "chance_mode": chance_mode,
                                "tier_weights": tier_weights}

    def battle_state(self, arena: str = "gladiator",
                     sound: bool = False,
                     now: float | None = None) -> dict:
        """Stav pre OBS widget (polling): prebiehajúce prihlasovanie
        (prázdna aréna + pribúdajúci účastníci) a scenár bitky.
        Aréna/zvuk sú aktuálne nastavenie z dashboardu, aby sa aréna
        prihlasovania menila hneď po prepnutí v dashboarde."""
        now = time.time() if now is None else now
        with self._lock:
            signup = None
            active = self.active
            if active:
                signup = {
                    "id": active.get("id", 0),
                    "prize": active["prize"],
                    "keyword": active["keyword"],
                    "open": self._is_open(now),
                    "ends_at": active["ends_at"],
                    "seconds_left": (max(0, int(active["ends_at"] - now))
                                     if active["ends_at"] else None),
                    "chance_mode": active.get("chance_mode", "tier"),
                    "tier_weights": dict(active.get("tier_weights")
                                         or DEFAULT_TIER_WEIGHTS),
                    "sub_weight": active.get("sub_weight", 1.0),
                    "arena": normalize_arena(arena),
                    "sound": bool(sound),
                    "entrants": [self._entrant_view(e, active, with_key=True)
                                 for e in active["entrants"].values()],
                }
            # chance_mode/tier_weights aj na vrchnej úrovni stavu
            # (z prihlasovania, inak z poslednej bitky, inak predvolené).
            source = signup or self.battle or {}
            return {
                "battle": self.battle,
                "signup": signup,
                "chance_mode": source.get("chance_mode", "tier"),
                "tier_weights": dict(source.get("tier_weights")
                                     or DEFAULT_TIER_WEIGHTS),
            }

    # ------------------------------------------------------------ stav
    def status(self, now: float | None = None) -> dict:
        now = time.time() if now is None else now
        with self._lock:
            active = self.active
            winner = dict(self._winner) if self._winner else None
            winner_messages = [dict(m) for m in self._winner_messages]
            result = {
                "active": None,
                "history": list(reversed(self.history[-20:])),
                # Panel víťaza + režim šancí aj na vrchnej úrovni,
                # aby ich dashboard našiel aj po stop() giveaway.
                "chance_mode": (active.get("chance_mode", "tier")
                                if active else "tier"),
                "tier_weights": dict(
                    (active.get("tier_weights") if active else None)
                    or DEFAULT_TIER_WEIGHTS),
                "winner": winner,
                "winner_messages": winner_messages,
            }
            if active:
                result["active"] = {
                    "prize": active["prize"], "keyword": active["keyword"],
                    "open": self._is_open(now),
                    "ends_at": active["ends_at"],
                    "seconds_left": (max(0, int(active["ends_at"] - now))
                                     if active["ends_at"] else None),
                    "min_points": active["min_points"],
                    "subs_only": active["subs_only"],
                    "chance_mode": active.get("chance_mode", "tier"),
                    "tier_weights": dict(active.get("tier_weights")
                                         or DEFAULT_TIER_WEIGHTS),
                    "sub_weight": active.get("sub_weight", 1.0),
                    "entrants": sorted(
                        (self._entrant_view(e, active)
                         for e in active["entrants"].values()),
                        key=lambda e: e["user"].lower()),
                    "winners": list(active["winners"]),
                    "winner": winner,
                    "winner_messages": winner_messages,
                }
            return result
