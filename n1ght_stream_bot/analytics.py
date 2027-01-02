"""Štatistiky streamu: zaznamenávanie udalostí a agregácia pre dashboard.

Udalosti sa pripisujú (append) do analytics-events.jsonl vedľa appky –
jeden JSON objekt na riadok. Ukladajú sa len mená z chatu a počty,
žiadne texty správ ani iné osobné údaje:

    {"ts": "2027-01-01T19:05:00+01:00", "type": "chat_message",
     "platform": "twitch", "user": "divak", "count": 1}
    {"ts": ..., "type": "command", "platform": "kick",
     "user": "divak", "command": "discord", "count": 1}
    {"ts": ..., "type": "followers_snapshot", "platform": "twitch",
     "value": 1234}
    {"ts": ..., "type": "viewers_snapshot", "platform": "twitch",
     "value": 42}

API:
    record_event(event_type, platform="", user="", command="",
                 value=None, count=1, timestamp=None, base_dir=None)
    record_chat_message(platform, user, ...)   # skratky
    record_command(platform, user, command, ...)
    record_followers(platform, count, ...)
    record_viewers(platform, count, ...)
    summary(days=30, base_dir=None, top_limit=10, now=None) -> dict
    prune(older_than_days=365, base_dir=None) -> int  # zmazané udalosti

Alebo trieda AnalyticsStore(path) s metódami record()/summary()/prune().
Zápis nikdy nesmie zhodiť bota – chyby súboru record_* len prehltnú
a vrátia False (True = zapísané).
"""
from __future__ import annotations

import json
import os
import threading
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

from .config import ROOT

ANALYTICS_PATH = Path(os.environ.get(
    "N1GHT_ANALYTICS", ROOT / "analytics-events.jsonl"))

EVENT_TYPES = ("chat_message", "command", "followers_snapshot",
               "viewers_snapshot", "follow", "sub", "raid",
               "stream_start", "stream_end")


def _to_datetime(timestamp) -> datetime:
    """datetime / epoch / ISO reťazec -> aware datetime (lokálna zóna)."""
    if timestamp is None:
        return datetime.now().astimezone()
    if isinstance(timestamp, datetime):
        dt = timestamp
    elif isinstance(timestamp, (int, float)):
        dt = datetime.fromtimestamp(timestamp).astimezone()
    else:
        dt = datetime.fromisoformat(str(timestamp).replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=datetime.now().astimezone().tzinfo)
    return dt


def _clean_user(user) -> str:
    return str(user or "").strip().lstrip("@").strip()[:64]


def _clean_command(command) -> str:
    return str(command or "").strip().lstrip("!").strip().lower()[:64]


class AnalyticsStore:
    """Append-only JSONL úložisko udalostí + agregácia."""

    def __init__(self, path: Path | str | None = None):
        self.path = Path(path) if path is not None else ANALYTICS_PATH
        self._lock = threading.Lock()

    # ------------------------------------------------------------ zápis
    def record(self, event_type: str, platform: str = "",
               user: str = "", command: str = "",
               value: int | float | None = None, count: int = 1,
               timestamp=None, title: str = "") -> bool:
        """Zapíše jednu udalosť. False = nezapísané (chyba súboru/vstupu)."""
        event_type = str(event_type or "").strip().lower()
        if not event_type:
            return False
        try:
            event: dict = {
                "ts": _to_datetime(timestamp).isoformat(timespec="seconds"),
                "type": event_type[:48],
                "platform": str(platform or "").strip().lower()[:32],
            }
            user = _clean_user(user)
            if user:
                event["user"] = user
            command = _clean_command(command)
            if command:
                event["command"] = command
            title = str(title or "").strip()[:200]
            if title:
                event["title"] = title
            if value is not None:
                event["value"] = int(value)
            count = int(count)
            if count != 1:
                event["count"] = max(1, count)
            line = json.dumps(event, ensure_ascii=False)
        except (TypeError, ValueError, OverflowError):
            return False
        try:
            with self._lock:
                self.path.parent.mkdir(parents=True, exist_ok=True)
                with self.path.open("a", encoding="utf-8") as fh:
                    fh.write(line + "\n")
        except OSError:
            return False
        return True

    def record_chat_message(self, platform: str, user: str,
                            timestamp=None) -> bool:
        return self.record("chat_message", platform=platform, user=user,
                           timestamp=timestamp)

    def record_command(self, platform: str, user: str, command: str,
                       timestamp=None) -> bool:
        return self.record("command", platform=platform, user=user,
                           command=command, timestamp=timestamp)

    def record_followers(self, platform: str, count: int,
                         timestamp=None) -> bool:
        return self.record("followers_snapshot", platform=platform,
                           value=count, timestamp=timestamp)

    def record_viewers(self, platform: str, count: int,
                       timestamp=None) -> bool:
        return self.record("viewers_snapshot", platform=platform,
                           value=count, timestamp=timestamp)

    # ------------------------------------------------------------ čítanie
    def _events(self):
        """Všetky udalosti ako (datetime, dict); poškodené riadky preskočí."""
        try:
            lines = self.path.read_text(encoding="utf-8").splitlines()
        except OSError:
            return
        for line in lines:
            line = line.strip()
            if not line:
                continue
            try:
                event = json.loads(line)
                ts = _to_datetime(event["ts"])
            except (ValueError, KeyError, TypeError):
                continue
            if isinstance(event, dict):
                yield ts, event

    def summary(self, days: int = 30, top_limit: int = 10,
                now=None) -> dict:
        """Agregácia za posledných `days` dní (vrátane dneška) pre dashboard.

        Vráti dict:
          days, since, until (ISO dátumy),
          totals: {chat_messages, commands, unique_chatters, events},
          by_platform: {platforma: {chat_messages, commands}},
          top_chatters: [{user, platform, messages}]  (najaktívnejší),
          top_commands: [{command, count}],
          daily: [{date, chat_messages, commands, unique_chatters}]
                 – všetky dni v rozsahu, aj nulové (body pre graf),
          followers_series: [{date, platform, followers}]
                 – posledný snapshot dňa,
          viewers_series: [{date, platform, viewers, last}]
                 – viewers = denné maximum, last = posledný snapshot,
          followers_latest / viewers_latest: {platforma: hodnota}
                 – najnovší snapshot bez ohľadu na rozsah dní.
        """
        days = max(1, int(days))
        top_limit = max(1, int(top_limit))
        today = _to_datetime(now).date()
        since = today - timedelta(days=days - 1)

        totals = {"chat_messages": 0, "commands": 0, "events": 0}
        by_platform: dict[str, dict] = defaultdict(
            lambda: {"chat_messages": 0, "commands": 0})
        chatters: Counter = Counter()          # (platforma, user_lower)
        chatter_names: dict[tuple, str] = {}   # zobrazené meno
        all_chatters: set[tuple] = set()
        commands: Counter = Counter()
        daily: dict[date, dict] = {}
        followers_day: dict[tuple[date, str], tuple[datetime, int]] = {}
        viewers_day: dict[tuple[date, str], dict] = {}
        followers_latest: dict[str, tuple[datetime, int]] = {}
        viewers_latest: dict[str, tuple[datetime, int]] = {}
        # Follow/sub/raid/stream udalosti pre prehľadový sumár.
        event_totals = {"follow": 0, "sub": 0, "raid": 0,
                        "stream_start": 0, "stream_end": 0}
        daily_events: dict[date, dict] = {}
        recent_streams: list[dict] = []
        hourly = [0] * 24          # správy podľa hodiny dňa
        weekday = [0] * 7          # správy podľa dňa v týždni (Po=0)
        prev = {"chat_messages": 0, "commands": 0, "follow": 0,
                "sub": 0, "raid": 0, "stream_start": 0}
        prev_since = since - timedelta(days=days)
        viewers_values: list[int] = []

        for ts, event in self._events():
            platform = str(event.get("platform") or "")
            etype = str(event.get("type") or "")
            value = event.get("value")
            # Najnovšie snapshoty sledujeme bez ohľadu na rozsah.
            if isinstance(value, (int, float)) and platform:
                target = (followers_latest
                          if etype == "followers_snapshot"
                          else viewers_latest
                          if etype == "viewers_snapshot" else None)
                if target is not None and (
                        platform not in target
                        or ts >= target[platform][0]):
                    target[platform] = (ts, int(value))

            day = ts.date()
            if prev_since <= day < since:
                count0 = event.get("count", 1)
                count0 = int(count0) if isinstance(
                    count0, (int, float)) else 1
                key0 = {"chat_message": "chat_messages",
                        "command": "commands"}.get(etype, etype)
                if key0 in prev:
                    prev[key0] += count0
                continue
            if day < since or day > today:
                continue
            totals["events"] += 1
            count = event.get("count", 1)
            count = int(count) if isinstance(count, (int, float)) else 1
            bucket = daily.setdefault(day, {
                "chat_messages": 0, "commands": 0, "chatters": set()})

            if etype == "chat_message":
                totals["chat_messages"] += count
                by_platform[platform]["chat_messages"] += count
                bucket["chat_messages"] += count
                hourly[ts.hour] += count
                weekday[day.weekday()] += count
                user = _clean_user(event.get("user"))
                if user:
                    key = (platform, user.casefold())
                    chatters[key] += count
                    chatter_names.setdefault(key, user)
                    all_chatters.add(key)
                    bucket["chatters"].add(key)
            elif etype == "command":
                totals["commands"] += count
                by_platform[platform]["commands"] += count
                bucket["commands"] += count
                command = _clean_command(event.get("command"))
                if command:
                    commands[command] += count
            elif etype == "followers_snapshot" \
                    and isinstance(value, (int, float)):
                key = (day, platform)
                if key not in followers_day \
                        or ts >= followers_day[key][0]:
                    followers_day[key] = (ts, int(value))
            elif etype in event_totals:
                event_totals[etype] += count
                bucket_events = daily_events.setdefault(day, {
                    "follows": 0, "subs": 0, "raids": 0, "streams": 0})
                key = {"follow": "follows", "sub": "subs",
                       "raid": "raids"}.get(etype)
                if key:
                    bucket_events[key] += count
                if etype == "stream_start":
                    bucket_events["streams"] += count
                    recent_streams.append({
                        "ts": ts.isoformat(timespec="seconds"),
                        "platform": platform,
                        "title": str(event.get("title") or "")[:200]})
            elif etype == "viewers_snapshot" \
                    and isinstance(value, (int, float)):
                entry = viewers_day.setdefault(
                    (day, platform), {"max": int(value), "last": int(value),
                                      "ts": ts})
                viewers_values.append(int(value))
                entry["max"] = max(entry["max"], int(value))
                if ts >= entry["ts"]:
                    entry["last"], entry["ts"] = int(value), ts

        daily_rows = []
        for offset in range(days):
            day = since + timedelta(days=offset)
            bucket = daily.get(day)
            daily_rows.append({
                "date": day.isoformat(),
                "chat_messages": bucket["chat_messages"] if bucket else 0,
                "commands": bucket["commands"] if bucket else 0,
                "unique_chatters": len(bucket["chatters"]) if bucket else 0,
            })

        def _change(current: int, previous: int):
            if not previous:
                return None
            return round((current - previous) / previous * 100, 1)

        platform_rows = []
        total_platform_messages = sum(
            v["chat_messages"] for v in by_platform.values()) or 1
        for platform, values in sorted(
                by_platform.items(),
                key=lambda item: -item[1]["chat_messages"]):
            if not platform:
                continue
            platform_rows.append({
                "platform": platform, **values,
                "share_percent": round(
                    values["chat_messages"]
                    / total_platform_messages * 100, 1)})
        best_day = max(daily_rows,
                       key=lambda r: r["chat_messages"], default=None)
        followers_delta_by_platform = {}
        _fp: dict[str, list] = {}
        for row in followers_day.items():
            _fp.setdefault(row[0][1], []).append(row)
        for platform, rows in _fp.items():
            rows.sort()
            if len(rows) >= 2:
                followers_delta_by_platform[platform] = \
                    rows[-1][1][1] - rows[0][1][1]
        insights = {
            "previous": prev,
            "change_percent": {
                "chat_messages": _change(
                    totals["chat_messages"], prev["chat_messages"]),
                "commands": _change(
                    totals["commands"], prev["commands"]),
                "follow": _change(event_totals["follow"],
                                  prev["follow"]),
                "sub": _change(event_totals["sub"], prev["sub"]),
            },
            "hourly": [{"hour": h, "chat_messages": hourly[h]}
                       for h in range(24)],
            "weekday": [{"weekday": d, "chat_messages": weekday[d]}
                        for d in range(7)],
            "platforms": platform_rows,
            "best_day": best_day,
            "avg_messages_per_day": round(
                totals["chat_messages"] / days, 1),
            "commands_per_100_messages": round(
                totals["commands"] * 100
                / totals["chat_messages"], 1)
            if totals["chat_messages"] else 0,
            "viewers_avg": round(
                sum(viewers_values) / len(viewers_values), 1)
            if viewers_values else 0,
            "viewers_max": max(viewers_values, default=0),
            "followers_delta_by_platform":
                followers_delta_by_platform,
            "has_data": bool(totals["events"]),
        }
        return {
            "insights": insights,
            "days": days,
            "since": since.isoformat(),
            "until": today.isoformat(),
            "totals": {**totals, "unique_chatters": len(all_chatters)},
            "by_platform": dict(by_platform),
            "top_chatters": [
                {"user": chatter_names[key], "platform": key[0],
                 "messages": n}
                for key, n in chatters.most_common(top_limit)],
            "top_commands": [
                {"command": name, "count": n}
                for name, n in commands.most_common(top_limit)],
            "daily": daily_rows,
            "followers_series": [
                {"date": day.isoformat(), "platform": platform,
                 "followers": value}
                for (day, platform), (_, value)
                in sorted(followers_day.items())],
            "viewers_series": [
                {"date": day.isoformat(), "platform": platform,
                 "viewers": entry["max"], "last": entry["last"]}
                for (day, platform), entry
                in sorted(viewers_day.items())],
            "event_totals": event_totals,
            "daily_events": [
                {"date": (since + timedelta(days=offset)).isoformat(),
                 **daily_events.get(since + timedelta(days=offset),
                                    {"follows": 0, "subs": 0,
                                     "raids": 0, "streams": 0})}
                for offset in range(days)],
            "recent_streams": recent_streams[-10:][::-1],
            "followers_latest": {p: v for p, (_, v)
                                 in followers_latest.items()},
            "viewers_latest": {p: v for p, (_, v)
                               in viewers_latest.items()},
        }

    def prune(self, older_than_days: int = 365, now=None) -> int:
        """Zmaže udalosti staršie než daný počet dní; vráti počet zmazaných."""
        cutoff = _to_datetime(now).date() - timedelta(
            days=max(1, int(older_than_days)))
        kept, removed = [], 0
        for ts, event in self._events():
            if ts.date() < cutoff:
                removed += 1
            else:
                kept.append(event)
        if removed:
            with self._lock:
                tmp = self.path.with_suffix(self.path.suffix + ".tmp")
                tmp.write_text("".join(
                    json.dumps(e, ensure_ascii=False) + "\n" for e in kept),
                    encoding="utf-8")
                tmp.replace(self.path)
        return removed


# ------------------------------------------------------------ modulové API
# Jedna zdieľaná inštancia na cestu, aby zápisy z viacerých vlákien
# (bot loop + dashboard) išli cez ten istý zámok.
_stores: dict[str, AnalyticsStore] = {}
_stores_lock = threading.Lock()


def _store(base_dir: Path | str | None = None) -> AnalyticsStore:
    path = (Path(base_dir) / "analytics-events.jsonl"
            if base_dir is not None else ANALYTICS_PATH)
    with _stores_lock:
        store = _stores.get(str(path))
        if store is None:
            store = _stores[str(path)] = AnalyticsStore(path)
        return store


def record_event(event_type: str, platform: str = "", user: str = "",
                 command: str = "", value: int | float | None = None,
                 count: int = 1, timestamp=None, title: str = "",
                 base_dir: Path | str | None = None) -> bool:
    return _store(base_dir).record(
        event_type, platform=platform, user=user, command=command,
        value=value, count=count, timestamp=timestamp, title=title)


def record_chat_message(platform: str, user: str, timestamp=None,
                        base_dir: Path | str | None = None) -> bool:
    return _store(base_dir).record_chat_message(
        platform, user, timestamp=timestamp)


def record_command(platform: str, user: str, command: str,
                   timestamp=None,
                   base_dir: Path | str | None = None) -> bool:
    return _store(base_dir).record_command(
        platform, user, command, timestamp=timestamp)


def record_followers(platform: str, count: int, timestamp=None,
                     base_dir: Path | str | None = None) -> bool:
    return _store(base_dir).record_followers(
        platform, count, timestamp=timestamp)


def record_viewers(platform: str, count: int, timestamp=None,
                   base_dir: Path | str | None = None) -> bool:
    return _store(base_dir).record_viewers(
        platform, count, timestamp=timestamp)


def summary(days: int = 30, base_dir: Path | str | None = None,
            top_limit: int = 10, now=None) -> dict:
    return _store(base_dir).summary(days=days, top_limit=top_limit,
                                    now=now)


def prune(older_than_days: int = 365,
          base_dir: Path | str | None = None, now=None) -> int:
    return _store(base_dir).prune(older_than_days=older_than_days,
                                  now=now)
