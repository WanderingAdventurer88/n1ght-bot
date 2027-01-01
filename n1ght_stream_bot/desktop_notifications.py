"""Notifikácie do Windows pri follow, sub a raide.

Na Windowse sa ukáže toast cez vstavané Windows.UI.Notifications
(PowerShell, bez ďalších knižníc). Text ide cez premenné prostredia,
nie do skriptu, takže meno diváka nemôže nič injektovať. Mimo
Windowsu (server režim, Linux) sa notifikácia len zapíše do logu –
bezpečný fallback, nič nepadá.

Nastavenie v configu: ``desktop_notifications`` =
{enabled, follow, sub, raid}. Duplicitná udalosť toho istého
človeka (webhook + EventSub, follow/unfollow spam) sa v krátkom
okne neopakuje.
"""
from __future__ import annotations

import logging
import os
import subprocess
import threading
import time

from .greetings import parse_follow, parse_raid
from .i18n import t, ui_language
from .outro import parse_event as parse_outro_event

log = logging.getLogger("n1ght-stream-bot")

KINDS = ("follow", "sub", "raid")
DEDUP_SECONDS = 120

_TITLES = {
    "follow": "💜 Nový follow",
    "sub": "🔥 Nový sub",
    "raid": "🚨 Raid",
    "test": "🔔 N1GHT Bot – test",
}

# Toast cez PowerShell; titulok/text číta z env premenných.
_TOAST_SCRIPT = (
    "$ErrorActionPreference='Stop';"
    "[Windows.UI.Notifications.ToastNotificationManager,"
    "Windows.UI.Notifications,ContentType=WindowsRuntime]|Out-Null;"
    "$tpl=[Windows.UI.Notifications.ToastTemplateType]::ToastText02;"
    "$xml=[Windows.UI.Notifications.ToastNotificationManager]"
    "::GetTemplateContent($tpl);"
    "$texts=$xml.GetElementsByTagName('text');"
    "$texts.Item(0).AppendChild($xml.CreateTextNode("
    "$env:N1GHT_TOAST_TITLE))|Out-Null;"
    "$texts.Item(1).AppendChild($xml.CreateTextNode("
    "$env:N1GHT_TOAST_BODY))|Out-Null;"
    "$toast=[Windows.UI.Notifications.ToastNotification]::new($xml);"
    "[Windows.UI.Notifications.ToastNotificationManager]"
    "::CreateToastNotifier('N1GHT Bot').Show($toast)"
)


def settings_from_config(config: dict | None) -> dict:
    raw = (config or {}).get("desktop_notifications") or {}
    if not isinstance(raw, dict):
        raw = {}
    return {
        "enabled": raw.get("enabled", True) is not False,
        "follow": raw.get("follow", True) is not False,
        "sub": raw.get("sub", True) is not False,
        "raid": raw.get("raid", True) is not False,
    }


def parse_stream_event(platform: str, event_type: str,
                       payload: dict) -> dict | None:
    """Z udalosti platformy vytiahne {kind, user, detail} alebo None.

    kind je follow | sub | raid (gift/resub sa počítajú ako sub).
    """
    platform = str(platform or "").strip().lower()
    event_type = str(event_type or "")
    payload = payload or {}
    raid = parse_raid(platform, payload) \
        if "raid" in event_type.lower() or "host" in event_type.lower() \
        else None
    if raid:
        viewers = raid.get("viewers") or 0
        detail = f"{viewers} divákov" if viewers else ""  # preklad v UI
        return {"kind": "raid", "user": raid.get("user") or "?",
                "detail": detail}
    follow = parse_follow(platform, payload) \
        if "follow" in event_type.lower() else None
    if follow:
        return {"kind": "follow", "user": follow.get("user") or "?",
                "detail": ""}
    outro = parse_outro_event(platform, event_type, payload)
    if outro and outro["action"] in ("sub", "resub", "gift"):
        return {"kind": "sub", "user": outro["user"],
                "detail": outro.get("detail") or ""}
    if outro and outro["action"] == "follow":
        return {"kind": "follow", "user": outro["user"], "detail": ""}
    return None


def _send_windows_toast(title: str, body: str) -> tuple[bool, str]:
    env = {**os.environ, "N1GHT_TOAST_TITLE": title[:120],
           "N1GHT_TOAST_BODY": body[:300]}
    kwargs = {}
    if os.name == "nt":
        kwargs["creationflags"] = getattr(
            subprocess, "CREATE_NO_WINDOW", 0)
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive",
             "-Command", _TOAST_SCRIPT],
            env=env, timeout=15, capture_output=True, text=True,
            **kwargs)
    except (OSError, subprocess.SubprocessError) as exc:
        return False, f"toast sa nepodarilo spustiť: {exc}"
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()[:200]
        return False, f"toast zlyhal: {detail or result.returncode}"
    return True, "toast zobrazený"


class DesktopNotifier:
    """Follow/sub/raid notifikácie s dedup a bezpečným fallbackom."""

    def __init__(self, on_log=None, runner=None, is_windows=None):
        self._on_log = on_log
        # runner(title, body) -> (ok, detail); testy si vložia vlastný.
        self._runner = runner
        self._is_windows = (os.name == "nt") if is_windows is None \
            else bool(is_windows)
        self._lock = threading.Lock()
        self._seen: dict[tuple[str, str, str], float] = {}

    def _log(self, text: str) -> None:
        if self._on_log:
            self._on_log(text)
        log.info(text)

    def notify(self, kind: str, title: str, body: str) -> dict:
        """Ukáže notifikáciu (Windows toast, inde len log)."""
        if self._runner is not None:
            ok, detail = self._runner(title, body)
            return {"ok": bool(ok), "kind": kind, "shown": bool(ok),
                    "detail": detail}
        if not self._is_windows:
            self._log(f"[notifikácia] {title}: {body} "
                      "(mimo Windowsu len do logu)")
            return {"ok": True, "kind": kind, "shown": False,
                    "detail": "mimo Windowsu zapísané len do logu"}
        ok, detail = _send_windows_toast(title, body)
        if not ok:
            self._log(f"[notifikácia] {title}: {body} ({detail})")
        return {"ok": ok, "kind": kind, "shown": ok, "detail": detail}

    def notify_async(self, kind: str, title: str, body: str) -> None:
        """Toast v samostatnom vlákne – webhook nesmie čakať."""
        threading.Thread(target=self.notify, args=(kind, title, body),
                         name="desktop-notification",
                         daemon=True).start()

    def handle_event(self, platform: str, event_type: str,
                     payload: dict, config: dict | None,
                     now: float | None = None,
                     async_send: bool = True) -> dict:
        """Spracuje udalosť; vráti {kind, user, duplicate, notified}.

        kind je None, ak udalosť nie je follow/sub/raid. Duplicita
        sa hlási aj pri vypnutých notifikáciách, aby ju bot vedel
        použiť aj pre analytiku.
        """
        parsed = parse_stream_event(platform, event_type, payload)
        if not parsed:
            return {"kind": None, "user": "", "duplicate": False,
                    "notified": False}
        now = time.monotonic() if now is None else now
        key = (str(platform).lower(), parsed["kind"],
               parsed["user"].lower())
        with self._lock:
            duplicate = now - self._seen.get(key, -1e18) \
                < DEDUP_SECONDS
            if not duplicate:
                self._seen[key] = now
                # Občasné čistenie, nech dict nerastie donekonečna.
                if len(self._seen) > 500:
                    self._seen = {k: v for k, v in self._seen.items()
                                  if now - v < DEDUP_SECONDS}
        result = {"kind": parsed["kind"], "user": parsed["user"],
                  "detail": parsed["detail"], "duplicate": duplicate,
                  "notified": False}
        if duplicate:
            return result
        settings = settings_from_config(config)
        if not settings["enabled"] or not settings[parsed["kind"]]:
            return result
        title = t(_TITLES[parsed["kind"]], ui_language(config))
        body = f"@{parsed['user']} ({platform})"
        if parsed["detail"]:
            body += f" – {parsed['detail']}"
        if async_send:
            self.notify_async(parsed["kind"], title, body)
            result["notified"] = True
        else:
            result["notified"] = bool(
                self.notify(parsed["kind"], title, body)["ok"])
        return result

    def test(self, config: dict | None = None) -> dict:
        """Testovacie tlačidlo z dashboardu (aj pri vypnutých)."""
        settings = settings_from_config(config)
        language = ui_language(config)
        result = self.notify(
            "test", t(_TITLES["test"], language),
            t("Testovacia notifikácia z N1GHT Bot appky. "
              "Funguje! 🎉", language))
        result["enabled"] = settings["enabled"]
        if result["shown"]:
            result["message"] = ("Testovacia notifikácia zobrazená "
                                 "vo Windowse.")
        elif not self._is_windows and self._runner is None:
            result["message"] = ("Appka nebeží na Windowse, test sa "
                                 "zapísal len do logu. Na Windowse sa "
                                 "ukáže toast notifikácia.")
        elif result["ok"]:
            result["message"] = "Testovacia notifikácia odoslaná."
        else:
            result["message"] = ("Notifikáciu sa nepodarilo zobraziť: "
                                 + str(result["detail"]))
        if not settings["enabled"]:
            result["warning"] = ("Pozor: notifikácie sú v "
                                 "nastaveniach vypnuté.")
        return result
