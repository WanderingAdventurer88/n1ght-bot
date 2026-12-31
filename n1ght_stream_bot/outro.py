"""Outro titulky: poďakovanie za follow/sub/gift/donate ako vo filme.

Bot počas streamu zaznamenáva udalosti z Kicku (webhooky) a Twitchu
(EventSub) do outro-events.json vedľa aplikácie. Na konci streamu
Ladislav v dashboarde (kategória 🧩 Widgety) klikne „Prehrať outro“
a OBS widget /outro prehrá rolujúce titulky s menami a akciami.
Zoznam sa dá resetovať (nový stream) a donate/vďaku, ktorá neprišla
cez bota, vie pridať aj ručne.
"""
from __future__ import annotations

import json
import os
import threading
import time
from pathlib import Path

from .config import ROOT

EVENTS_PATH = Path(os.environ.get("N1GHT_OUTRO_EVENTS",
                                  ROOT / "outro-events.json"))
MAX_EVENTS = 500

# Akcia -> (nadpis sekcie v titulkoch, popis pri mene)
ACTIONS = {
    "follow": ("Noví followeri", "follow"),
    "sub": ("Noví subovia", "sub"),
    "resub": ("Obnovené suby", "resub"),
    "gift": ("Darované suby", "gift sub"),
    "kicks": ("KICKs", "KICKs"),
    "donate": ("Donaty", "donate"),
    "thanks": ("Špeciálne poďakovanie", ""),
}
# Poradie sekcií v titulkoch (od najväčšej podpory).
SECTION_ORDER = ["donate", "gift", "kicks", "sub", "resub", "follow",
                 "thanks"]


def _username(obj) -> str:
    if isinstance(obj, dict):
        return str(obj.get("username") or obj.get("user_name")
                   or obj.get("name") or "").strip()
    return ""


def parse_event(platform: str, event_type: str,
                payload: dict) -> dict | None:
    """Z platformovej udalosti vytiahne {user, action, detail}."""
    payload = payload or {}
    user = detail = ""
    action = None
    if platform == "kick":
        if event_type == "channel.followed":
            action, user = "follow", _username(payload.get("follower"))
        elif event_type == "channel.subscription.new":
            action, user = "sub", _username(payload.get("subscriber"))
        elif event_type == "channel.subscription.renewal":
            action, user = "resub", _username(payload.get("subscriber"))
        elif event_type == "channel.subscription.gifts":
            action, user = "gift", _username(payload.get("gifter"))
            giftees = payload.get("giftees") or []
            if len(giftees) > 1:
                detail = f"{len(giftees)}× gift sub"
            elif giftees:
                detail = f"gift sub pre @{_username(giftees[0])}"
        elif event_type == "kicks.gifted":
            action = "kicks"
            user = _username(payload.get("sender")) or _username(
                payload.get("gifter"))
            gift = payload.get("gift") or {}
            amount = gift.get("amount") or payload.get("amount")
            name = gift.get("name") or ""
            detail = " ".join(str(x) for x in (amount, name) if x) \
                or "KICKs"
    elif platform == "twitch":
        user = str(payload.get("user_name") or "").strip()
        if event_type == "channel.follow":
            action = "follow"
        elif event_type == "channel.subscribe":
            action = "gift" if payload.get("is_gift") else "sub"
            tier = str(payload.get("tier") or "")
            if tier in ("2000", "3000"):
                detail = f"Tier {tier[0]}"
        elif event_type == "channel.subscription.gift":
            action = "gift"
            total = payload.get("total")
            if total:
                detail = f"{total}× gift sub"
        elif event_type == "channel.cheer":
            action, detail = "kicks", f"{payload.get('bits', '')} bits"
    if not action or not user or user == "?":
        return None
    return {"platform": platform, "user": user, "action": action,
            "detail": detail}


class OutroManager:
    def __init__(self, events_path: Path | None = None):
        self.events_path = events_path or EVENTS_PATH
        self._lock = threading.Lock()
        self.events: list[dict] = self._load()
        self._play_seq = 0
        self._playing: dict | None = None

    # ------------------------------------------------------------ súbor
    def _load(self) -> list[dict]:
        if self.events_path.exists():
            try:
                data = json.loads(
                    self.events_path.read_text(encoding="utf-8"))
                if isinstance(data, list):
                    return [e for e in data if isinstance(e, dict)]
            except (ValueError, OSError):
                pass
        return []

    def _save(self) -> None:
        tmp = self.events_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.events, ensure_ascii=False,
                                  indent=2), encoding="utf-8")
        tmp.replace(self.events_path)

    # ------------------------------------------------------- zaznamenanie
    def record(self, platform: str, event_type: str,
               payload: dict) -> dict | None:
        """Zaznamená udalosť z platformy; duplicity do minúty ignoruje."""
        parsed = parse_event(platform, event_type, payload)
        if not parsed:
            return None
        return self._append(parsed)

    def add_manual(self, user: str, action: str,
                   detail: str = "") -> tuple[bool, str]:
        user = str(user or "").strip().lstrip("@")
        if not user:
            return False, "Vyplň meno."
        if action not in ACTIONS:
            action = "thanks"
        self._append({"platform": "manual", "user": user,
                      "action": action,
                      "detail": str(detail or "").strip()})
        return True, f"Pridané do outro titulkov: @{user}."

    def _append(self, event: dict) -> dict | None:
        now = time.time()
        with self._lock:
            for old in reversed(self.events[-20:]):
                if (old.get("platform") == event["platform"]
                        and old.get("user") == event["user"]
                        and old.get("action") == event["action"]
                        and now - float(old.get("ts", 0)) < 60):
                    return None  # webhook/EventSub duplikát
            event = {**event, "ts": now}
            self.events.append(event)
            self.events = self.events[-MAX_EVENTS:]
            self._save()
            return event

    # ------------------------------------------------------------ prehranie
    def play(self) -> tuple[bool, str]:
        with self._lock:
            self._play_seq += 1
            self._playing = {"seq": self._play_seq,
                             "started_at": time.time(),
                             "events": list(self.events)}
            count = len(self.events)
        if count:
            return True, (f"Outro titulky sa prehrávajú v OBS widgete "
                          f"({count} mien).")
        return True, ("Outro sa prehráva, ale zoznam je zatiaľ prázdny – "
                      "titulky ukážu len poďakovanie.")

    def reset(self) -> tuple[bool, str]:
        with self._lock:
            count = len(self.events)
            self.events = []
            self._save()
        return True, (f"Zoznam outro titulkov vymazaný ({count} mien). "
                      f"Nový stream, čistý štít.")

    def state(self) -> dict:
        """Stav pre OBS widget /outro (polling)."""
        with self._lock:
            playing = self._playing
            return {"seq": playing["seq"] if playing else 0,
                    "events": playing["events"] if playing else []}

    def status(self) -> dict:
        """Zhrnutie pre dashboard."""
        with self._lock:
            events = list(self.events)
        counts: dict[str, int] = {}
        for event in events:
            counts[event.get("action", "")] = \
                counts.get(event.get("action", ""), 0) + 1
        return {"count": len(events), "counts": counts,
                "recent": events[-15:][::-1]}
