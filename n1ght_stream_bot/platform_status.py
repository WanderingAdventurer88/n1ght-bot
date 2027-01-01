"""Prehľadný stav platforiem pre Prehľad aj Pripojenie platforiem.

Jedno miesto, ktoré zhrnie Kick, Twitch, YouTube, Discord a tunel
do jednotných riadkov: stav (pripojený / nepripojený / chyba),
detail, čo treba spraviť a akcia pre tlačidlo v dashboarde.
Hodnoty tokenov sem nikdy nepatria – len príznaky, či sú vyplnené.

Vstupom sú obyčajné dict-y (config, status adaptéra, tunel,
Discord), takže sa to dá testovať bez siete aj bez bežiaceho bota.
Texty sú slovenské zdrojové reťazce pre i18n (frontend ich preloží
cez trText, rovnako ako ostatné stavové texty z /api/status).
"""
from __future__ import annotations

# Akcie, ktoré dashboard pozná (tlačidlá v stave platforiem):
# connect:<platforma> | diagnostics | start_tunnel | open_setup |
# open_discord | open_youtube | enable:<platforma> | none

LABELS = {
    "kick": "Kick",
    "twitch": "Twitch",
    "youtube": "YouTube",
    "discord": "Discord",
    "tunnel": "Tunel (ngrok)",
}

ICONS = {
    "kick": "🟢",
    "twitch": "🟣",
    "youtube": "▶️",
    "discord": "💬",
    "tunnel": "🌐",
}


def _row(key: str, state: str, detail: str, action_text: str = "",
         action: str = "none", enabled: bool | None = None,
         channel: str = "", url: str = "") -> dict:
    return {
        "id": key,
        "label": LABELS[key],
        "icon": ICONS[key],
        "state": state,  # connected | disconnected | error
        "state_label": {
            "connected": "pripojený",
            "disconnected": "nepripojený",
            "error": "chyba",
        }[state],
        "enabled": enabled,
        "detail": detail,
        "action_text": action_text,
        "action": action,
        "channel": channel,
        "url": url,
    }


def _chat_platform(key: str, config: dict, adapter_status: str,
                   has_token: bool) -> dict:
    label = LABELS[key]
    platform_cfg = (config.get("platforms") or {}).get(key) or {}
    enabled = bool(platform_cfg.get("enabled"))
    channel = str(platform_cfg.get("channel") or "").strip()
    status = str(adapter_status or "").strip()
    low = status.lower()

    if "refresh" in low and "zlyhal" in low:
        return _row(
            key, "error", status,
            f"Znova klikni Pripojiť {label} v Pripojení platforiem "
            f"a potvrď oprávnenia.",
            f"connect:{key}", enabled)
    if not has_token or low.startswith("nepripojen"):
        return _row(
            key, "disconnected",
            status or f"{label} zatiaľ nie je pripojený.",
            f"Vyplň {label} Client ID a Secret v Pripojení "
            f"platforiem, ulož Setup a klikni Pripojiť {label}.",
            f"connect:{key}", enabled)
    if "chýba verejná url" in low:
        return _row(
            key, "error", status,
            "Spusti tunel v Pripojení platforiem a zaregistruj "
            "Kick webhooky, inak Kick správy do bota neprídu.",
            "start_tunnel", enabled)
    if "zlyhal" in low or "chyba" in low:
        return _row(
            key, "error", status,
            "Otvor diagnostiku v Pripojení platforiem a pozri Logy; "
            "často pomôže znova kliknúť Pripojiť "
            f"{label} a dať botovi moderátora v kanáli.",
            "diagnostics", enabled)
    # Pripojený (pripravený / čaká na livestream / EventSub beží).
    detail = status or f"{label} je pripojený."
    if not enabled:
        return _row(
            key, "connected", detail,
            f"{label} je pripojený, ale vypnutý – bot jeho príkazy "
            f"ignoruje. Zapni ho tlačidlom Zapnúť.",
            f"enable:{key}", enabled, channel=channel)
    return _row(key, "connected", detail, "", "none", enabled,
                channel=channel)


def _discord_row(config: dict, discord_status: dict,
                 has_token: bool) -> dict:
    settings = config.get("discord") or {}
    enabled = bool(settings.get("enabled"))
    state_text = str((discord_status or {}).get("state") or "").strip()
    connected = bool((discord_status or {}).get("connected"))
    if connected:
        return _row("discord", "connected",
                    state_text or "Discord modul je pripojený.",
                    "", "none", enabled)
    if state_text.lower().startswith("chyba"):
        return _row(
            "discord", "error", state_text,
            "Skontroluj Discord bot token v Pripojení platforiem "
            "a či je bot pozvaný na server (kategória Discord).",
            "open_discord", enabled)
    if not has_token:
        return _row(
            "discord", "disconnected",
            state_text or "Discord modul nemá bot token.",
            "Vlož Discord Application ID a bot token v Pripojení "
            "platforiem podľa návodu v kategórii Discord.",
            "open_discord", enabled)
    if not enabled:
        return _row(
            "discord", "disconnected",
            state_text or "Discord modul je vypnutý.",
            "Zapni Discord modul v kategórii Discord a ulož "
            "nastavenia.",
            "open_discord", enabled)
    return _row(
        "discord", "disconnected",
        state_text or "Discord modul sa pripája…",
        "Ak to trvá dlhšie, skontroluj token a pozvanie bota "
        "na server v kategórii Discord.",
        "open_discord", enabled)


def _tunnel_row(config: dict, tunnel_status: dict,
                ngrok_configured: bool) -> dict:
    tunnel = tunnel_status or {}
    autostart = bool((config.get("tunnel") or {}).get("autostart", True))
    if tunnel.get("running"):
        url = str(tunnel.get("url") or "")
        return _row("tunnel", "connected", "Tunel beží.", "", "none",
                    autostart, url=url)
    error = str(tunnel.get("error") or "").strip()
    if error:
        return _row(
            "tunnel", "error", error,
            "Skontroluj ngrok statickú doménu a authtoken "
            "v Pripojení platforiem a skús tunel spustiť znova.",
            "start_tunnel", autostart)
    if not ngrok_configured:
        return _row(
            "tunnel", "disconnected",
            "Tunel nebeží a ngrok nie je nastavený.",
            "Pre Kick webhooky a mobilné ovládanie vyplň ngrok "
            "statickú doménu a authtoken v Pripojení platforiem, "
            "alebo spusti tunel ručne tlačidlom.",
            "start_tunnel", autostart)
    if not autostart:
        return _row(
            "tunnel", "disconnected",
            "Tunel nebeží (automatické spúšťanie je vypnuté).",
            "Spusti tunel tlačidlom, alebo zapni automatické "
            "spúšťanie v Pripojení platforiem.",
            "start_tunnel", autostart)
    return _row(
        "tunnel", "disconnected",
        "Tunel zatiaľ nebeží, appka ho skúša spustiť sama.",
        "Ak nenabehne, klikni Spustiť tunel a pozri Logy.",
        "start_tunnel", autostart)


def build_platform_status(config: dict | None = None,
                          adapter_statuses: dict | None = None,
                          tokens: dict | None = None,
                          discord_status: dict | None = None,
                          tunnel_status: dict | None = None,
                          ngrok_configured: bool = False) -> list[dict]:
    """Riadky stavu pre dashboard (Kick, Twitch, YouTube, Discord, tunel).

    ``tokens`` = {platforma: bool} – len či je token vyplnený,
    nikdy jeho hodnota. ``adapter_statuses`` = {platforma: text
    stavu adaptéra}.
    """
    config = config or {}
    adapter_statuses = adapter_statuses or {}
    tokens = tokens or {}
    rows = [
        _chat_platform(key, config,
                       str(adapter_statuses.get(key) or ""),
                       bool(tokens.get(key)))
        for key in ("kick", "twitch", "youtube")
    ]
    rows.append(_discord_row(config, discord_status or {},
                             bool(tokens.get("discord"))))
    rows.append(_tunnel_row(config, tunnel_status or {},
                            bool(ngrok_configured)))
    return rows


def summary(rows: list[dict]) -> dict:
    """Krátky súhrn: koľko pripojených / s chybou (pre hlavičku)."""
    return {
        "connected": sum(1 for r in rows if r["state"] == "connected"),
        "disconnected": sum(1 for r in rows
                            if r["state"] == "disconnected"),
        "error": sum(1 for r in rows if r["state"] == "error"),
        "total": len(rows),
    }
