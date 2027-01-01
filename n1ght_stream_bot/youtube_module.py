"""YouTube modul: komentáre pod videami, moderovanie, nové videá.

Beží nad YouTube Data API v3 s rovnakým Google pripojením ako
live chat (scope youtube.force-ssl, tokeny len lokálne v .env).
Čo API reálne vie (overené v dokumentácii Google):

- ``commentThreads.list`` s ``allThreadsRelatedToChannelId``
  a ``moderationStatus`` (published / heldForReview / likelySpam)
  vráti komentáre zo všetkých videí kanála; 1 jednotka kvóty.
- ``comments.setModerationStatus`` (50 jednotiek) vie komentár
  schváliť (published), podržať na kontrolu (heldForReview)
  alebo skryť (rejected; voliteľne aj zablokovať autora).
  Musí to autorizovať majiteľ kanála/videa.
- ``comments.delete`` (50 jednotiek) vie zmazať len vlastný
  komentár autora – cudzie komentáre sa mažú skrytím (rejected).
  ``comments.markAsSpam`` YouTube už nepodporuje, preto ho
  modul nepoužíva; spam sa rieši podržaním/skrytím.
- Nové videá: ``channels.list`` (contentDetails) -> playlist
  uploads -> ``playlistItems.list``; ``videos.list`` so
  ``status`` ukáže aj uploadStatus/rejectionReason
  (napr. copyright, claim) pri posledných videách.
- Strike/copyright upozornenia: verejné Data API majiteľovi
  kanála neposkytuje zoznam strike-ov, Content ID nárokov,
  dôvodov ani lehôt na odvolanie. ``auditDetails``
  (overallGoodStanding, copyrightStrikesGoodStanding…)
  vyžaduje špeciálny scope youtubepartner-channel-audit,
  ktorý sa udeľuje len v rámci partnerského auditu a po
  rozhodnutí (alebo 2 týždňoch) sa ruší – na trvalé sledovanie
  sa nehodí a modul ho zámerne nežiada. Jediný nepriamy signál
  v bežnom API je ``status.longUploadsStatus`` (disallowed môže
  znamenať aj strike, ale nie je to dôkaz) a rejectionReason
  pri zamietnutom videu. Skutočný stav je len v YouTube Studio.

Kvóta: predvolene 10 000 jednotiek denne pre projekt (reset
o polnoci Pacific Time), zdieľaná s live chatom. Jedna kontrola
modulu stojí typicky ~6 jednotiek (kanál + uploads + videá +
3 zoznamy komentárov), moderovanie 50 za akciu.

Bez pripojeného Google účtu modul nič nevolá. Prvá kontrola len
nastaví východiskový stav (staré komentáre/videá nehlási),
ďalšie hlásia len nové. Stav (videné ID) sa ukladá lokálne do
youtube-module.json vedľa appky; texty komentárov sa
neukladajú, držia sa len v pamäti do ďalšej kontroly.
"""
from __future__ import annotations

import json
import logging
import re
import threading
import time
from pathlib import Path
from urllib.parse import urlencode

from .config import ROOT, env
from .http_util import request_json
from .oauth import refresh_if_stale

log = logging.getLogger("n1ght-stream-bot")

API = "https://www.googleapis.com/youtube/v3"
STATE_PATH = ROOT / "youtube-module.json"

# Kvótové náklady podľa oficiálnej tabuľky Google (jednotky).
QUOTA_COSTS = {
    "channels.list": 1,
    "playlistItems.list": 1,
    "videos.list": 1,
    "commentThreads.list": 1,
    "comments.setModerationStatus": 50,
    "comments.delete": 50,
}

MODERATION_ACTIONS = ("published", "heldForReview", "rejected")
AUTO_ACTIONS = ("heldForReview", "rejected")

DEFAULT_SETTINGS = {
    "enabled": False,
    "check_interval_minutes": 15,
    "notify_new_comments": True,
    "notify_new_videos": True,
    "auto_moderation": False,
    "auto_action": "heldForReview",
    "banned_words": [],
    "block_links": False,
    "max_videos": 10,
}


def settings_from_config(config: dict | None) -> dict:
    raw = (config or {}).get("youtube_module") or {}
    if not isinstance(raw, dict):
        raw = {}
    out = dict(DEFAULT_SETTINGS)
    for key in ("enabled", "notify_new_comments", "notify_new_videos",
                "auto_moderation", "block_links"):
        if key in raw:
            out[key] = bool(raw.get(key))
    try:
        interval = int(raw.get("check_interval_minutes") or 15)
    except (TypeError, ValueError):
        interval = 15
    out["check_interval_minutes"] = max(5, min(1440, interval))
    try:
        max_videos = int(raw.get("max_videos") or 10)
    except (TypeError, ValueError):
        max_videos = 10
    out["max_videos"] = max(1, min(50, max_videos))
    action = str(raw.get("auto_action") or "heldForReview")
    out["auto_action"] = action if action in AUTO_ACTIONS \
        else "heldForReview"
    words = raw.get("banned_words") or []
    if isinstance(words, str):
        words = [w.strip() for w in words.split(",")]
    out["banned_words"] = [str(w).strip() for w in words
                           if str(w).strip()][:100]
    return out


def _int_or_none(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _error_reason(data: dict) -> str:
    error = (data or {}).get("error") or {}
    errors = error.get("errors") or []
    if errors and isinstance(errors[0], dict):
        return str(errors[0].get("reason") or "")
    return str(error.get("status") or "")


def _human_error(status: int, data: dict) -> str:
    reason = _error_reason(data)
    if reason in ("quotaExceeded", "dailyLimitExceeded",
                  "rateLimitExceeded"):
        return ("YouTube API kvóta na dnes je vyčerpaná (zdieľa sa "
                "s live chatom). Kontrola sa obnoví po resete kvóty "
                "o polnoci Pacific Time.")
    if status == 401 or reason in ("authError", "unauthorized"):
        return ("Google pripojenie YouTube už neplatí – znova klikni "
                "Pripojiť YouTube v Pripojení platforiem.")
    if status == 403:
        return ("YouTube API požiadavku odmietlo (HTTP 403"
                + (f", {reason}" if reason else "")
                + "). Skontroluj, či je pripojený účet majiteľom "
                  "kanála a či má YouTube Data API v3 zapnuté.")
    return f"YouTube API vrátilo HTTP {status}" + \
        (f" ({reason})" if reason else "") + "."


def comment_is_spam(text: str, settings: dict,
                    moderation_status: str = "") -> str:
    """Dôvod, prečo komentár vyzerá ako spam, alebo ''.

    Len vlastné pravidlá používateľa (zakázané slová, linky)
    a YouTube označenie likelySpam. Bežný komentár bez linku
    a zakázaných slov nikdy nepadne.
    """
    if moderation_status == "likelySpam":
        return "YouTube ho označil ako pravdepodobný spam"
    low = f" {str(text or '').lower()} "
    for word in settings.get("banned_words") or []:
        if word and word.lower() in low:
            return f"obsahuje zakázané slovo „{word}“"
    if settings.get("block_links") and re.search(
            r"https?://|www\.|\b[a-z0-9-]+\.(com|net|org|sk|cz|io|gg|xyz)\b",
            low):
        return "obsahuje odkaz"
    return ""


class YouTubeModule:
    """Kontrola komentárov/videí + moderovanie cez Data API v3.

    ``request`` sa dá v testoch nahradiť mockom:
    request(method, url, body=None) -> (http_status, data).
    ``notify(title, body)`` posiela Windows notifikáciu (alebo
    v testoch zbiera správy), ``on_log`` píše do Logov.
    """

    def __init__(self, config_provider=None, on_log=None,
                 notify=None, request=None, state_path=None):
        self._config_provider = config_provider or (lambda: {})
        self._on_log = on_log
        self._notify = notify
        self._request = request or self._api_request
        self._state_path = Path(state_path) if state_path else STATE_PATH
        self._lock = threading.Lock()
        self._state = self._load_state()
        self._comments: list[dict] = []
        self._videos: list[dict] = []
        self._channel: dict = {}
        self._last_check_at = ""
        self._last_error = ""
        self._quota_used_session = 0
        self._checking = False

    # ------------------------------------------------------------ pomocníci
    def _log(self, text: str) -> None:
        if self._on_log:
            self._on_log(text)
        log.info(text)

    def settings(self) -> dict:
        try:
            config = self._config_provider() or {}
        except Exception:
            config = {}
        return settings_from_config(config)

    @property
    def connected(self) -> bool:
        return bool(env("YOUTUBE_ACCESS_TOKEN"))

    def _api_request(self, method: str, url: str,
                     body: dict | None = None) -> tuple[int, dict]:
        token = env("YOUTUBE_ACCESS_TOKEN")
        kwargs = {"body": body} if body is not None else {}
        status, data = request_json(method, url, token=token, **kwargs)
        if status == 401 and token and refresh_if_stale("youtube", token):
            status, data = request_json(
                method, url, token=env("YOUTUBE_ACCESS_TOKEN"), **kwargs)
        return status, data

    def _call(self, method_name: str, method: str, url: str,
              body: dict | None = None) -> tuple[int, dict]:
        self._quota_used_session += QUOTA_COSTS.get(method_name, 1)
        return self._request(method, url, body)

    def _load_state(self) -> dict:
        try:
            data = json.loads(self._state_path.read_text(
                encoding="utf-8"))
        except (OSError, ValueError):
            data = {}
        if not isinstance(data, dict):
            data = {}
        return {
            "seen_comments": dict(data.get("seen_comments") or {}),
            "seen_videos": dict(data.get("seen_videos") or {}),
            "comments_initialized": bool(
                data.get("comments_initialized")),
            "videos_initialized": bool(data.get("videos_initialized")),
        }

    def _save_state(self) -> None:
        # Videné ID drž najviac 30 dní a rozumný počet, nech súbor
        # nerastie donekonečna.
        cutoff = time.time() - 30 * 24 * 3600
        for key in ("seen_comments", "seen_videos"):
            items = [(k, v) for k, v in self._state[key].items()
                     if isinstance(v, (int, float)) and v >= cutoff]
            items.sort(key=lambda item: item[1])
            self._state[key] = dict(items[-2000:])
        try:
            tmp = self._state_path.with_suffix(".tmp")
            tmp.write_text(json.dumps(self._state, ensure_ascii=False),
                           encoding="utf-8")
            tmp.replace(self._state_path)
        except OSError as exc:
            self._log(f"[youtube-modul] stav sa nepodarilo uložiť: {exc}")

    # ------------------------------------------------------------ stav
    def status(self) -> dict:
        settings = self.settings()
        if not self.connected:
            state, detail = "disconnected", (
                "YouTube modul čaká na Google pripojenie "
                "(Pripojiť YouTube v Pripojení platforiem).")
        elif self._last_error:
            state, detail = "error", self._last_error
        elif not settings["enabled"]:
            state, detail = "disconnected", (
                "YouTube modul je pripojený, ale vypnutý – zapni ho "
                "v kategórii YouTube.")
        else:
            state, detail = "connected", (
                "YouTube modul sleduje komentáre a nové videá.")
        return {
            "state": state,
            "detail": detail,
            "connected": self.connected,
            "enabled": settings["enabled"],
            "settings": settings,
            "channel": dict(self._channel),
            "comments": list(self._comments),
            "videos": list(self._videos),
            "last_check_at": self._last_check_at,
            "last_error": self._last_error,
            "quota_used_session": self._quota_used_session,
            "checking": self._checking,
        }

    def overview_stats(self) -> dict:
        """Štatistiky videí/kanála do Prehľadu (bez nového volania API).

        Bez pripojenia alebo bez dát vráti prázdny stav, žiadne
        vymyslené čísla.
        """
        videos = list(self._videos)
        return {
            "connected": self.connected,
            "enabled": self.settings()["enabled"],
            "channel_title": self._channel.get("title", ""),
            "subscriber_count": self._channel.get("subscriber_count"),
            "view_count": self._channel.get("view_count"),
            "video_count": self._channel.get("video_count"),
            "videos": [{
                "id": v.get("id", ""), "title": v.get("title", ""),
                "url": v.get("url", ""),
                "published_at": v.get("published_at", ""),
                "view_count": v.get("view_count"),
                "like_count": v.get("like_count"),
                "comment_count": v.get("comment_count"),
            } for v in videos[:5]],
            "has_data": bool(videos or
                             self._channel.get("subscriber_count")
                             is not None),
            "last_check_at": self._last_check_at,
        }

    # ------------------------------------------------------------ kontrola
    def check_now(self, manual: bool = False) -> dict:
        """Jedna kontrola: kanál, nové videá, komentáre, moderovanie.

        Bez tokenu nič nevolá a vráti jasný dôvod. ``manual=True``
        (tlačidlo v appke) kontroluje aj pri vypnutom module.
        """
        settings = self.settings()
        if not self.connected:
            message = ("YouTube nie je pripojený. Najprv v Pripojení "
                       "platforiem vyplň YouTube (Google) Client ID "
                       "a Secret, ulož Setup a klikni Pripojiť "
                       "YouTube svojím Google účtom majiteľa kanála.")
            self._last_error = ""
            return {"ok": False, "message": message,
                    "status": self.status()}
        if not settings["enabled"] and not manual:
            return {"ok": True, "skipped": True,
                    "message": "YouTube modul je vypnutý.",
                    "status": self.status()}
        with self._lock:
            if self._checking:
                return {"ok": True, "skipped": True,
                        "message": "Kontrola YouTube práve beží.",
                        "status": self.status()}
            self._checking = True
        try:
            return self._check(settings)
        finally:
            self._checking = False

    def _check(self, settings: dict) -> dict:
        errors: list[str] = []
        channel = self._fetch_channel(errors)
        new_videos = []
        if channel.get("uploads_playlist"):
            new_videos = self._fetch_videos(channel, settings, errors)
        new_comments, moderated = [], []
        if channel.get("id"):
            new_comments, moderated = self._fetch_comments(
                channel, settings, errors)
        self._last_check_at = time.strftime("%Y-%m-%d %H:%M:%S")
        self._last_error = errors[0] if errors else ""
        self._save_state()
        if errors:
            self._log("[youtube-modul] " + errors[0])
        message = (
            f"Kontrola YouTube hotová: nových komentárov "
            f"{len(new_comments)}, nových videí {len(new_videos)}"
            + (f", automaticky moderovaných {len(moderated)}"
               if moderated else "")
            + ("." if not errors else f". Chyba: {errors[0]}"))
        self._log("[youtube-modul] " + message)
        return {"ok": not errors, "message": message,
                "new_comments": len(new_comments),
                "new_videos": len(new_videos),
                "moderated": len(moderated),
                "status": self.status()}

    def _fetch_channel(self, errors: list[str]) -> dict:
        url = (f"{API}/channels?part=snippet,contentDetails,status,statistics"
               f"&mine=true")
        status, data = self._call("channels.list", "GET", url)
        if status != 200:
            errors.append(_human_error(status, data))
            return dict(self._channel)
        items = data.get("items") or []
        if not items:
            errors.append(
                "Pripojený Google účet nemá YouTube kanál. Pripoj "
                "účet, ktorý je majiteľom tvojho kanála.")
            return dict(self._channel)
        item = items[0]
        snippet = item.get("snippet") or {}
        related = ((item.get("contentDetails") or {})
                   .get("relatedPlaylists") or {})
        channel_status = item.get("status") or {}
        self._channel = {
            "id": str(item.get("id") or ""),
            "title": str(snippet.get("title") or ""),
            "custom_url": str(snippet.get("customUrl") or ""),
            "uploads_playlist": str(related.get("uploads") or ""),
            "long_uploads_status": str(
                channel_status.get("longUploadsStatus") or ""),
            "privacy_status": str(
                channel_status.get("privacyStatus") or ""),
            "subscriber_count": _int_or_none(
                (item.get("statistics") or {}).get("subscriberCount")),
            "view_count": _int_or_none(
                (item.get("statistics") or {}).get("viewCount")),
            "video_count": _int_or_none(
                (item.get("statistics") or {}).get("videoCount")),
        }
        return dict(self._channel)

    def _fetch_videos(self, channel: dict, settings: dict,
                      errors: list[str]) -> list[dict]:
        query = urlencode({
            "part": "snippet,contentDetails",
            "playlistId": channel["uploads_playlist"],
            "maxResults": settings["max_videos"]})
        status, data = self._call(
            "playlistItems.list", "GET", f"{API}/playlistItems?{query}")
        if status != 200:
            errors.append(_human_error(status, data))
            return []
        videos = []
        for item in data.get("items") or []:
            snippet = item.get("snippet") or {}
            video_id = str(((item.get("contentDetails") or {})
                            .get("videoId"))
                           or (snippet.get("resourceId") or {})
                           .get("videoId") or "")
            if not video_id:
                continue
            videos.append({
                "id": video_id,
                "title": str(snippet.get("title") or ""),
                "published_at": str(snippet.get("publishedAt") or ""),
                "url": f"https://www.youtube.com/watch?v={video_id}",
                "privacy_status": "",
                "upload_status": "",
                "rejection_reason": "",
                "failure_reason": "",
            })
        if videos:
            ids = ",".join(v["id"] for v in videos)
            status, data = self._call(
                "videos.list", "GET",
                f"{API}/videos?part=status,snippet,statistics&id={ids}")
            if status == 200:
                by_id = {str(i.get("id")): i
                         for i in data.get("items") or []}
                for video in videos:
                    item = by_id.get(video["id"]) or {}
                    vstatus = item.get("status") or {}
                    video["privacy_status"] = str(
                        vstatus.get("privacyStatus") or "")
                    video["upload_status"] = str(
                        vstatus.get("uploadStatus") or "")
                    video["rejection_reason"] = str(
                        vstatus.get("rejectionReason") or "")
                    video["failure_reason"] = str(
                        vstatus.get("failureReason") or "")
                    stats = item.get("statistics") or {}
                    video["view_count"] = _int_or_none(
                        stats.get("viewCount"))
                    video["like_count"] = _int_or_none(
                        stats.get("likeCount"))
                    video["comment_count"] = _int_or_none(
                        stats.get("commentCount"))
            else:
                errors.append(_human_error(status, data))
        self._videos = videos
        seen = self._state["seen_videos"]
        initialized = self._state["videos_initialized"]
        new = [v for v in videos if v["id"] not in seen]
        now = time.time()
        for video in videos:
            seen.setdefault(video["id"], now)
        self._state["videos_initialized"] = True
        if not initialized:
            return []  # prvá kontrola = východiskový stav, bez hlásení
        if settings["notify_new_videos"]:
            for video in new[:3]:
                self._send_notify(
                    "▶️ Nové YouTube video",
                    f"{video['title']} ({video['url']})")
        for video in new:
            self._log(f"[youtube-modul] nové video: {video['title']} "
                      f"{video['url']}")
            if video["upload_status"] == "rejected":
                self._send_notify(
                    "⚠️ YouTube video zamietnuté",
                    f"{video['title']} – dôvod podľa API: "
                    f"{video['rejection_reason'] or 'neuvedený'}. "
                    f"Detail a odvolanie nájdeš v YouTube Studio.")
        return new

    def _fetch_comments(self, channel: dict, settings: dict,
                        errors: list[str]) -> tuple[list, list]:
        comments: list[dict] = []
        for moderation in ("published", "heldForReview", "likelySpam"):
            query = urlencode({
                "part": "snippet",
                "allThreadsRelatedToChannelId": channel["id"],
                "moderationStatus": moderation,
                "order": "time",
                "maxResults": 50,
                "textFormat": "plainText"})
            status, data = self._call(
                "commentThreads.list", "GET",
                f"{API}/commentThreads?{query}")
            if status != 200:
                # Komentáre môžu byť na kanáli vypnuté – to nie je
                # chyba pripojenia, len prázdny zoznam.
                if _error_reason(data) in ("commentsDisabled",
                                           "commentThreadsDisabled"):
                    continue
                errors.append(_human_error(status, data))
                continue
            for item in data.get("items") or []:
                thread = item.get("snippet") or {}
                top = (thread.get("topLevelComment") or {})
                snippet = top.get("snippet") or {}
                comment_id = str(top.get("id") or item.get("id") or "")
                if not comment_id:
                    continue
                video_id = str(thread.get("videoId")
                               or snippet.get("videoId") or "")
                comments.append({
                    "id": comment_id,
                    "thread_id": str(item.get("id") or ""),
                    "video_id": video_id,
                    "video_url": (f"https://www.youtube.com/watch"
                                  f"?v={video_id}" if video_id else ""),
                    "author": str(snippet.get("authorDisplayName")
                                  or "?"),
                    "author_channel_id": str(
                        (snippet.get("authorChannelId") or {})
                        .get("value") or ""),
                    "text": str(snippet.get("textDisplay")
                                or snippet.get("textOriginal") or ""),
                    "like_count": int(snippet.get("likeCount") or 0),
                    "published_at": str(snippet.get("publishedAt")
                                        or ""),
                    "moderation_status": moderation,
                    "reply_count": int(thread.get("totalReplyCount")
                                       or 0),
                    "own": bool(channel.get("id") and
                                (snippet.get("authorChannelId") or {})
                                .get("value") == channel["id"]),
                })
        # Najnovšie prvé, duplicity (rovnaké ID vo viacerých
        # zoznamoch) len raz.
        unique: dict[str, dict] = {}
        for comment in comments:
            unique.setdefault(comment["id"], comment)
        comments = sorted(unique.values(),
                          key=lambda c: c["published_at"], reverse=True)
        self._comments = comments[:100]

        seen = self._state["seen_comments"]
        initialized = self._state["comments_initialized"]
        new = [c for c in comments if c["id"] not in seen]
        now = time.time()
        for comment in comments:
            seen.setdefault(comment["id"], now)
        self._state["comments_initialized"] = True
        if not initialized:
            new = []  # prvá kontrola nehlási staré komentáre

        moderated = []
        if settings["auto_moderation"]:
            for comment in comments:
                if comment["own"]:
                    continue
                if comment["moderation_status"] == "rejected":
                    continue
                reason = comment_is_spam(
                    comment["text"], settings,
                    comment["moderation_status"])
                if not reason:
                    continue
                # Už podržaný komentár netreba podržať znova.
                if (settings["auto_action"] == "heldForReview"
                        and comment["moderation_status"]
                        == "heldForReview"):
                    continue
                ok, message = self.moderate(
                    comment["id"], settings["auto_action"])
                if ok:
                    comment["moderation_status"] = \
                        settings["auto_action"]
                    moderated.append(comment["id"])
                    self._log(
                        f"[youtube-modul] komentár od "
                        f"@{comment['author']} automaticky "
                        f"{'podržaný na kontrolu' if settings['auto_action'] == 'heldForReview' else 'skrytý'} "
                        f"({reason}).")
                else:
                    errors.append(message)
        if settings["notify_new_comments"] and new:
            fresh = [c for c in new if not c["own"]]
            for comment in fresh[:5]:
                self._send_notify(
                    "💬 Nový YouTube komentár",
                    f"@{comment['author']}: "
                    f"{comment['text'][:160]}")
            if len(fresh) > 5:
                self._send_notify(
                    "💬 Nové YouTube komentáre",
                    f"Prišlo {len(fresh)} nových komentárov, "
                    f"pozri kategóriu YouTube v appke.")
            for comment in fresh:
                self._log(f"[youtube-modul] nový komentár od "
                          f"@{comment['author']}: "
                          f"{comment['text'][:120]}")
        return new, moderated

    def _send_notify(self, title: str, body: str) -> None:
        if self._notify is None:
            self._log(f"[youtube-modul] {title}: {body}")
            return
        try:
            self._notify(title, body)
        except Exception as exc:
            self._log(f"[youtube-modul] notifikácia zlyhala: {exc}")

    # ------------------------------------------------------------ moderovanie
    def moderate(self, comment_id: str, action: str,
                 ban_author: bool = False) -> tuple[bool, str]:
        """Schváli/podrží/skryje komentár (setModerationStatus)."""
        comment_id = str(comment_id or "").strip()
        if action not in MODERATION_ACTIONS:
            return False, "Neznáma akcia moderovania."
        if not comment_id:
            return False, "Chýba ID komentára."
        if not self.connected:
            return False, ("YouTube nie je pripojený – najprv klikni "
                           "Pripojiť YouTube v Pripojení platforiem.")
        query = {"id": comment_id, "moderationStatus": action}
        if ban_author and action == "rejected":
            query["banAuthor"] = "true"
        status, data = self._call(
            "comments.setModerationStatus", "POST",
            f"{API}/comments/setModerationStatus?{urlencode(query)}")
        if status in (200, 204):
            for comment in self._comments:
                if comment["id"] == comment_id:
                    comment["moderation_status"] = action
            labels = {"published": "schválený",
                      "heldForReview": "podržaný na kontrolu",
                      "rejected": "skrytý"}
            message = f"Komentár {labels[action]}."
            if ban_author and action == "rejected":
                message += " Autor je zároveň zablokovaný."
            self._log("[youtube-modul] " + message)
            return True, message
        return False, _human_error(status, data)

    def delete_comment(self, comment_id: str) -> tuple[bool, str]:
        """Zmaže vlastný komentár (API cudzie mazať nedovolí)."""
        comment_id = str(comment_id or "").strip()
        if not comment_id:
            return False, "Chýba ID komentára."
        if not self.connected:
            return False, ("YouTube nie je pripojený – najprv klikni "
                           "Pripojiť YouTube v Pripojení platforiem.")
        known = next((c for c in self._comments
                      if c["id"] == comment_id), None)
        if known is not None and not known.get("own"):
            return False, ("Cudzí komentár YouTube API zmazať "
                           "nedovolí (mazať vie len autor). Použi "
                           "Skryť – komentár zmizne z videa rovnako.")
        status, data = self._call(
            "comments.delete", "DELETE",
            f"{API}/comments?{urlencode({'id': comment_id})}")
        if status in (200, 204):
            self._comments = [c for c in self._comments
                              if c["id"] != comment_id]
            self._log("[youtube-modul] vlastný komentár zmazaný.")
            return True, "Komentár zmazaný."
        if status == 403:
            return False, ("YouTube zmazanie odmietlo – mazať sa dajú "
                           "len vlastné komentáre. Cudzí komentár "
                           "skry tlačidlom Skryť.")
        return False, _human_error(status, data)

    # ------------------------------------------------------------ beh
    def run_forever(self, stop_event: threading.Event) -> None:
        """Periodická kontrola podľa nastavení; bez tokenu čaká."""
        while not stop_event.is_set():
            settings = self.settings()
            if settings["enabled"] and self.connected:
                try:
                    self.check_now()
                except Exception as exc:  # modul nesmie zhodiť bota
                    self._last_error = f"Kontrola YouTube zlyhala: {exc}"
                    self._log("[youtube-modul] " + self._last_error)
                wait = settings["check_interval_minutes"] * 60
            else:
                wait = 60
            stop_event.wait(wait)
