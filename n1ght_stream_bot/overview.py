"""Sumár do Prehľadu: streamy, followeri, chat, body, giveaway.

Zbiera len dáta, ktoré appka už má lokálne: analytiku
(analytics-events.jsonl), body, históriu giveaway, plánovač
streamov a outro udalosti. Videá z platforiem appka zatiaľ neťahá –
keď žiadne dáta nie sú, vráti ``has_data=False`` a dashboard ukáže
jasný prázdny stav namiesto vymyslených čísel.
"""
from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path

from . import analytics, scheduler


def _giveaway_stats(history: list, days: int, now: datetime) -> dict:
    rows = [h for h in (history or []) if isinstance(h, dict)]
    since = now - timedelta(days=days)
    recent = []
    in_period = 0
    for row in rows:
        when = None
        for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
            try:
                when = datetime.strptime(str(row.get("time") or ""), fmt)
                break
            except ValueError:
                continue
        if when is not None and when.replace(
                tzinfo=now.tzinfo) >= since:
            in_period += 1
        recent.append({
            "prize": str(row.get("prize") or ""),
            "winner": str(row.get("winner") or ""),
            "platform": str(row.get("platform") or ""),
            "entrants": int(row.get("entrants") or 0),
            "time": str(row.get("time") or ""),
        })
    return {"total": len(rows), "in_period": in_period,
            "recent": recent[-5:][::-1]}


def _points_stats(balances: list) -> dict:
    rows = [(str(p), str(u), int(v)) for p, u, v in (balances or [])]
    return {
        "total": sum(v for _, _, v in rows),
        "users": len(rows),
        "top": [{"platform": p, "user": u, "points": v}
                for p, u, v in rows[:5]],
    }


def _followers_stats(summary: dict) -> dict:
    latest = summary.get("followers_latest") or {}
    series = summary.get("followers_series") or []
    delta = 0
    by_platform: dict[str, list] = {}
    for row in series:
        by_platform.setdefault(row["platform"], []).append(row)
    for rows in by_platform.values():
        if len(rows) >= 2:
            delta += rows[-1]["followers"] - rows[0]["followers"]
    return {"latest": latest, "total": sum(latest.values()),
            "delta": delta, "series": series}


def build_overview(bot=None, days: int = 30,
                   base_dir: Path | str | None = None,
                   now: datetime | None = None) -> dict:
    """Prehľadový sumár pre dashboard (GET /api/overview)."""
    days = max(1, min(365, int(days or 30)))
    now = now or datetime.now().astimezone()
    summary = analytics.summary(days=days, base_dir=base_dir, now=now)
    totals = summary.get("totals") or {}
    events = summary.get("event_totals") or {}

    balances, history, outro_counts = [], [], {}
    interactive = getattr(bot, "interactive", None)
    points = getattr(interactive, "points", None)
    if points is not None and hasattr(points, "all_balances"):
        try:
            balances = points.all_balances()
        except Exception:
            balances = []
    giveaway = getattr(interactive, "giveaway", None)
    if giveaway is not None:
        history = getattr(giveaway, "history", []) or []
    outro = getattr(bot, "outro", None)
    if outro is not None and hasattr(outro, "status"):
        try:
            outro_counts = (outro.status() or {}).get("counts") or {}
        except Exception:
            outro_counts = {}

    # Posledné/plánované streamy z plánovača + stream_start udalosti.
    try:
        planned = scheduler.list_streams(
            include_past=True, now=now, base_dir=base_dir)
    except Exception:
        planned = []
    streams = []
    for row in planned:
        starts = str(row.get("starts_at") or "")
        streams.append({
            "title": str(row.get("title") or ""),
            "starts_at": starts,
            "platforms": list(row.get("platforms") or []),
            "upcoming": starts >= now.isoformat(timespec="seconds"),
            "source": "scheduler",
        })
    for row in summary.get("recent_streams") or []:
        streams.append({
            "title": row.get("title") or "",
            "starts_at": row.get("ts") or "",
            "platforms": [row["platform"]] if row.get("platform")
            else [],
            "upcoming": False,
            "source": "analytics",
        })
    streams.sort(key=lambda r: r["starts_at"], reverse=True)

    youtube_stats = {"connected": False, "has_data": False,
                     "videos": []}
    yt = getattr(bot, "youtube_module", None)
    if yt is not None and hasattr(yt, "overview_stats"):
        try:
            youtube_stats = yt.overview_stats()
        except Exception:
            pass
    followers = _followers_stats(summary)
    points_stats = _points_stats(balances)
    giveaway_stats = _giveaway_stats(history, days, now)
    viewers_series = summary.get("viewers_series") or []
    has_data = bool(
        totals.get("chat_messages") or totals.get("commands")
        or followers["total"] or points_stats["users"]
        or giveaway_stats["total"] or streams
        or any(events.values()) or outro_counts
        or youtube_stats.get("has_data"))
    return {
        "days": days,
        "since": summary.get("since"),
        "until": summary.get("until"),
        "has_data": has_data,
        "kpi": {
            "chat_messages": totals.get("chat_messages", 0),
            "commands": totals.get("commands", 0),
            "unique_chatters": totals.get("unique_chatters", 0),
            "followers": followers["total"],
            "followers_delta": followers["delta"],
            "follows": events.get("follow", 0),
            "subs": events.get("sub", 0),
            "raids": events.get("raid", 0),
            "streams": events.get("stream_start", 0),
            "max_viewers": max((r.get("viewers", 0)
                                for r in viewers_series), default=0),
            "points_total": points_stats["total"],
            "points_users": points_stats["users"],
            "giveaways": giveaway_stats["in_period"],
            "giveaways_total": giveaway_stats["total"],
        },
        "daily": summary.get("daily") or [],
        "daily_events": summary.get("daily_events") or [],
        "followers": followers,
        "viewers_series": viewers_series,
        "by_platform": summary.get("by_platform") or {},
        "top_chatters": summary.get("top_chatters") or [],
        "top_commands": summary.get("top_commands") or [],
        "points": points_stats,
        "giveaway": giveaway_stats,
        "streams": streams[:8],
        "outro_counts": outro_counts,
        "youtube": youtube_stats,
    }
