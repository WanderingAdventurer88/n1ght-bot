"""Plánovač streamov: zoznam plánovaných streamov a oznámenia pred nimi.

Stav sa ukladá do stream-schedule.json vedľa appky:

    {"version": 1,
     "streams": [{"id": "a1b2c3d4e5f6", "title": "Večerný stream",
                  "starts_at": "2027-01-02T19:00:00+01:00",
                  "platforms": ["kick", "twitch"],
                  "announce_offsets_minutes": [1440, 60, 10],
                  "announced_offsets_minutes": [1440],
                  "message": "", "enabled": true,
                  "created_at": "2027-01-01T12:00:00+01:00"}]}

"announced_offsets_minutes" je stav odoslaných oznámení – vďaka nemu
sa žiadne oznámenie nepošle dvakrát, ani po reštarte bota.

API pre dashboard aj bot loop (modulové funkcie aj trieda
StreamScheduler(path) s rovnakými metódami bez base_dir):

    add_stream(title, starts_at, offsets=None, platforms=None,
               message="", base_dir=None) -> dict (vytvorený stream)
    update_stream(stream_id, base_dir=None, **polia) -> dict | None
    remove_stream(stream_id, base_dir=None) -> bool
    list_streams(include_past=False, now=None, base_dir=None) -> list
    due_announcements(now=None, base_dir=None) -> list[dict]
    mark_sent(stream_id, offset_minutes, base_dir=None) -> bool
    prune_past(days=30, now=None, base_dir=None) -> int

Bot loop typicky každú minútu zavolá due_announcements(), pošle
"message" z každej položky (do chatu / na Discord – to rieši volajúci)
a potom mark_sent(stream_id, offset_minutes). due_announcements()
samo nič nemení, takže keď odoslanie zlyhá, oznámenie ostane splatné.

starts_at / now môžu byť datetime, epoch alebo ISO reťazec
("2027-01-02T19:00", aj "2027-01-02 19:00"); čas bez zóny sa berie
ako lokálny čas počítača.
"""
from __future__ import annotations

import json
import os
import threading
import uuid
from datetime import datetime, timedelta
from pathlib import Path

from .config import ROOT

SCHEDULE_PATH = Path(os.environ.get(
    "N1GHT_STREAM_SCHEDULE", ROOT / "stream-schedule.json"))

# Predvolené oznámenia: deň pred, hodinu pred a 10 minút pred streamom.
DEFAULT_OFFSETS_MINUTES = (1440, 60, 10)
MAX_OFFSET_MINUTES = 7 * 24 * 60  # najviac týždeň pred streamom
# Oznámenie má zmysel aj chvíľu po začiatku (offset 0 = "práve začína",
# prípadne bot bol pri splatnosti vypnutý); neskôr už je zbytočné.
GRACE_AFTER_START_MINUTES = 15


def _to_datetime(value) -> datetime:
    """datetime / epoch / ISO reťazec -> aware datetime (lokálna zóna)."""
    if value is None:
        return datetime.now().astimezone()
    if isinstance(value, datetime):
        dt = value
    elif isinstance(value, (int, float)):
        dt = datetime.fromtimestamp(value).astimezone()
    else:
        dt = datetime.fromisoformat(
            str(value).strip().replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=datetime.now().astimezone().tzinfo)
    return dt


def _clean_offsets(offsets) -> list[int]:
    """Platné offsety v minútach: celé čísla 0..týždeň, bez duplicít,
    od najväčšieho po najmenší."""
    if offsets is None:
        offsets = DEFAULT_OFFSETS_MINUTES
    cleaned = set()
    for offset in offsets:
        try:
            offset = int(offset)
        except (TypeError, ValueError):
            continue
        if 0 <= offset <= MAX_OFFSET_MINUTES:
            cleaned.add(offset)
    return sorted(cleaned, reverse=True)


def _clean_platforms(platforms) -> list[str]:
    out = []
    for platform in platforms or []:
        name = str(platform).strip().lower()
        if name and name not in out:
            out.append(name[:32])
    return out


def render_message(stream: dict, offset_minutes: int) -> str:
    """Text oznámenia; vlastná šablóna streamu alebo predvolený text.

    V šablóne sa nahrádza {title}, {time} (HH:MM), {date} (DD.MM.YYYY),
    {minutes} (offset) a {platforms}.
    """
    starts = _to_datetime(stream.get("starts_at"))
    values = {
        "title": str(stream.get("title") or "Stream"),
        "time": f"{starts:%H:%M}",
        "date": f"{starts:%d.%m.%Y}",
        "minutes": str(offset_minutes),
        "platforms": ", ".join(stream.get("platforms") or []),
    }
    template = str(stream.get("message") or "").strip()
    if template:
        text = template
        for key, value in values.items():
            text = text.replace("{" + key + "}", value)
        return text.strip()
    if offset_minutes == 0:
        return f"🔴 Práve začína stream: {values['title']}!"
    if offset_minutes >= 1440 and offset_minutes % 1440 == 0:
        days = offset_minutes // 1440
        when = "Zajtra" if days == 1 else f"O {days} dni"
        return (f"🔔 {when} o {values['time']} začína stream: "
                f"{values['title']}")
    if offset_minutes >= 60 and offset_minutes % 60 == 0:
        hours = offset_minutes // 60
        when = "o hodinu" if hours == 1 else f"o {hours} hodiny"
        return (f"🔔 Stream {values['title']} začína {when} "
                f"({values['time']})!")
    return (f"🔔 O {offset_minutes} minút začína stream: "
            f"{values['title']} ({values['time']})!")


class StreamScheduler:
    """Plánované streamy uložené v jednom JSON súbore.

    Každá operácia číta súbor znova, takže dashboard a bot loop môžu
    mať vlastné inštancie a neuvidia zastaraný stav.
    """

    def __init__(self, path: Path | str | None = None):
        self.path = Path(path) if path is not None else SCHEDULE_PATH
        self._lock = threading.Lock()

    # ------------------------------------------------------------ súbor
    def _load(self) -> list[dict]:
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            return []
        streams = data.get("streams") if isinstance(data, dict) else data
        if not isinstance(streams, list):
            return []
        return [s for s in streams
                if isinstance(s, dict) and s.get("id") and s.get("starts_at")]

    def _save(self, streams: list[dict]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(self.path.suffix + ".tmp")
        tmp.write_text(json.dumps(
            {"version": 1, "streams": streams},
            ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(self.path)

    # ------------------------------------------------------------ CRUD
    def add_stream(self, title: str, starts_at, offsets=None,
                   platforms=None, message: str = "") -> dict:
        """Pridá plánovaný stream; vráti uložený záznam (vrátane id).

        ValueError pri prázdnom názve alebo neplatnom čase.
        """
        title = str(title or "").strip()[:200]
        if not title:
            raise ValueError("Stream musí mať názov.")
        starts = _to_datetime(starts_at)  # ValueError pri zlom formáte
        stream = {
            "id": uuid.uuid4().hex[:12],
            "title": title,
            "starts_at": starts.isoformat(timespec="seconds"),
            "platforms": _clean_platforms(platforms),
            "announce_offsets_minutes": _clean_offsets(offsets),
            "announced_offsets_minutes": [],
            "message": str(message or "").strip()[:500],
            "enabled": True,
            "created_at": datetime.now().astimezone().isoformat(
                timespec="seconds"),
        }
        with self._lock:
            streams = self._load()
            streams.append(stream)
            self._save(streams)
        return dict(stream)

    def update_stream(self, stream_id: str, **fields) -> dict | None:
        """Upraví stream (title, starts_at, offsets, platforms, message,
        enabled). Zmena času začiatku resetuje odoslané oznámenia,
        aby sa pre nový termín poslali znova. None = stream neexistuje."""
        with self._lock:
            streams = self._load()
            for stream in streams:
                if stream.get("id") != stream_id:
                    continue
                if "title" in fields:
                    title = str(fields["title"] or "").strip()[:200]
                    if not title:
                        raise ValueError("Stream musí mať názov.")
                    stream["title"] = title
                if "starts_at" in fields:
                    starts = _to_datetime(fields["starts_at"])
                    if starts != _to_datetime(stream["starts_at"]):
                        stream["starts_at"] = starts.isoformat(
                            timespec="seconds")
                        stream["announced_offsets_minutes"] = []
                if "offsets" in fields:
                    stream["announce_offsets_minutes"] = _clean_offsets(
                        fields["offsets"])
                if "platforms" in fields:
                    stream["platforms"] = _clean_platforms(
                        fields["platforms"])
                if "message" in fields:
                    stream["message"] = str(
                        fields["message"] or "").strip()[:500]
                if "enabled" in fields:
                    stream["enabled"] = bool(fields["enabled"])
                self._save(streams)
                return dict(stream)
        return None

    def remove_stream(self, stream_id: str) -> bool:
        with self._lock:
            streams = self._load()
            kept = [s for s in streams if s.get("id") != stream_id]
            if len(kept) == len(streams):
                return False
            self._save(kept)
            return True

    def list_streams(self, include_past: bool = False,
                     now=None) -> list[dict]:
        """Streamy zoradené podľa začiatku; predvolene len budúce
        (vrátane práve bežiacich v grace okne po začiatku)."""
        moment = _to_datetime(now)
        horizon = moment - timedelta(
            minutes=GRACE_AFTER_START_MINUTES)
        streams = []
        for stream in self._load():
            try:
                starts = _to_datetime(stream["starts_at"])
            except (ValueError, TypeError):
                continue
            if include_past or starts >= horizon:
                streams.append(dict(stream))
        return sorted(streams, key=lambda s: s["starts_at"])

    # ------------------------------------------------------------ oznámenia
    def due_announcements(self, now=None) -> list[dict]:
        """Oznámenia splatné v čase `now`, ktoré ešte neboli odoslané.

        Každá položka: {key, stream_id, title, starts_at, platforms,
        offset_minutes, minutes_until, message, superseded_offsets}.

        Ak bot nebežal a splatných je viac offsetov naraz (napr. 1440
        aj 60), vráti sa len najmenší (najaktuálnejší) a väčšie sú
        v superseded_offsets – mark_sent ich označí tiež, takže chat
        nedostane dve oznámenia naraz. Po začiatku streamu (+ grace
        15 min) už oznámenia splatné nie sú. Nič sa tu nemení.
        """
        moment = _to_datetime(now)
        due = []
        for stream in self._load():
            if not stream.get("enabled", True):
                continue
            try:
                starts = _to_datetime(stream["starts_at"])
            except (ValueError, TypeError):
                continue
            if moment > starts + timedelta(
                    minutes=GRACE_AFTER_START_MINUTES):
                continue
            announced = set(stream.get("announced_offsets_minutes") or [])
            pending = [o for o in _clean_offsets(
                stream.get("announce_offsets_minutes"))
                if o not in announced
                and starts - timedelta(minutes=o) <= moment]
            if not pending:
                continue
            offset = min(pending)
            due.append({
                "key": f"{stream['id']}:{offset}",
                "stream_id": stream["id"],
                "title": stream.get("title", ""),
                "starts_at": stream["starts_at"],
                "platforms": list(stream.get("platforms") or []),
                "offset_minutes": offset,
                "minutes_until": max(
                    0, round((starts - moment).total_seconds() / 60)),
                "message": render_message(stream, offset),
                "superseded_offsets": sorted(
                    o for o in pending if o != offset),
            })
        return sorted(due, key=lambda a: a["starts_at"])

    def mark_sent(self, stream_id: str, offset_minutes: int) -> bool:
        """Označí oznámenie ako odoslané (aj všetky väčšie offsety toho
        istého streamu – sú prekonané). False = stream neexistuje."""
        offset = int(offset_minutes)
        with self._lock:
            streams = self._load()
            for stream in streams:
                if stream.get("id") != stream_id:
                    continue
                announced = set(
                    stream.get("announced_offsets_minutes") or [])
                announced.update(
                    o for o in _clean_offsets(
                        stream.get("announce_offsets_minutes"))
                    if o >= offset)
                announced.add(offset)
                stream["announced_offsets_minutes"] = sorted(
                    announced, reverse=True)
                self._save(streams)
                return True
        return False

    def prune_past(self, days: int = 30, now=None) -> int:
        """Zmaže streamy, ktoré začali pred viac než `days` dňami."""
        cutoff = _to_datetime(now) - timedelta(days=max(0, int(days)))
        with self._lock:
            streams = self._load()
            kept = []
            for stream in streams:
                try:
                    starts = _to_datetime(stream["starts_at"])
                except (ValueError, TypeError):
                    continue
                if starts >= cutoff:
                    kept.append(stream)
            removed = len(streams) - len(kept)
            if removed:
                self._save(kept)
            return removed


# ------------------------------------------------------------ modulové API
_schedulers: dict[str, StreamScheduler] = {}
_schedulers_lock = threading.Lock()


def _scheduler(base_dir: Path | str | None = None) -> StreamScheduler:
    path = (Path(base_dir) / "stream-schedule.json"
            if base_dir is not None else SCHEDULE_PATH)
    with _schedulers_lock:
        scheduler = _schedulers.get(str(path))
        if scheduler is None:
            scheduler = _schedulers[str(path)] = StreamScheduler(path)
        return scheduler


def add_stream(title: str, starts_at, offsets=None, platforms=None,
               message: str = "",
               base_dir: Path | str | None = None) -> dict:
    return _scheduler(base_dir).add_stream(
        title, starts_at, offsets=offsets, platforms=platforms,
        message=message)


def update_stream(stream_id: str, base_dir: Path | str | None = None,
                  **fields) -> dict | None:
    return _scheduler(base_dir).update_stream(stream_id, **fields)


def remove_stream(stream_id: str,
                  base_dir: Path | str | None = None) -> bool:
    return _scheduler(base_dir).remove_stream(stream_id)


def list_streams(include_past: bool = False, now=None,
                 base_dir: Path | str | None = None) -> list[dict]:
    return _scheduler(base_dir).list_streams(
        include_past=include_past, now=now)


def due_announcements(now=None,
                      base_dir: Path | str | None = None) -> list[dict]:
    return _scheduler(base_dir).due_announcements(now=now)


def mark_sent(stream_id: str, offset_minutes: int,
              base_dir: Path | str | None = None) -> bool:
    return _scheduler(base_dir).mark_sent(stream_id, offset_minutes)


def prune_past(days: int = 30, now=None,
               base_dir: Path | str | None = None) -> int:
    return _scheduler(base_dir).prune_past(days=days, now=now)
