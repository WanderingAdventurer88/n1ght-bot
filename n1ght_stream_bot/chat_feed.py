"""Prehľad chatu Kick + Twitch v jednom okne dashboardu.

Bot sem zapisuje každú prijatú správu z Kicku a Twitchu (len na
čítanie – z dashboardu sa do chatu nič neposiela). Drží sa len
v pamäti, posledných ``MAX_MESSAGES`` správ; po reštarte appky je
prehľad prázdny, kým neprídu nové správy. Testovacie správy z
testovacieho režimu majú ``test=True`` a v dashboarde sú jasne
označené ako TEST.
"""
from __future__ import annotations

import threading
import time

MAX_MESSAGES = 300
PLATFORMS = ("kick", "twitch")


class ChatFeed:
    def __init__(self, max_messages: int = MAX_MESSAGES):
        self._max = max(10, int(max_messages))
        self._lock = threading.Lock()
        self._seq = 0
        self._messages: list[dict] = []

    def add(self, platform: str, user: str, text: str,
            test: bool = False, ts: float | None = None) -> dict | None:
        platform = str(platform or "").strip().lower()
        if platform not in PLATFORMS:
            return None
        user = str(user or "?").strip()[:64] or "?"
        text = str(text or "")[:1000]
        with self._lock:
            self._seq += 1
            entry = {
                "id": self._seq,
                "ts": time.time() if ts is None else float(ts),
                "platform": platform,
                "user": user,
                "text": text,
                "test": bool(test),
            }
            self._messages.append(entry)
            del self._messages[:-self._max]
            return dict(entry)

    def messages(self, after_id: int = 0, platform: str = "",
                 limit: int = 100) -> dict:
        """Správy novšie než after_id (dashboard si ich dopĺňa)."""
        platform = str(platform or "").strip().lower()
        limit = max(1, min(self._max, int(limit or 100)))
        with self._lock:
            rows = [dict(m) for m in self._messages
                    if m["id"] > int(after_id or 0)
                    and (not platform or m["platform"] == platform)]
            last_id = self._seq
        return {"messages": rows[-limit:], "last_id": last_id,
                "count": len(rows)}

    def clear(self) -> int:
        with self._lock:
            count = len(self._messages)
            self._messages = []
            return count

    def __len__(self) -> int:
        with self._lock:
            return len(self._messages)
