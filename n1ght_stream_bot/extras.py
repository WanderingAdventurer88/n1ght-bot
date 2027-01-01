"""Podpora, spätná väzba a TikTok príprava (verzia 1.6.0).

Podpora (Ko-fi/Patreon) je predvolene vypnutá a bez účtu – používateľ
si vyplní vlastné odkazy, appka žiadny účet nevymýšľa. Export pre
hlásenie chyby nikdy neobsahuje tokeny ani heslá (citlivé riadky sa
redigujú). TikTok nemá oficiálne live-chat API pre botov, preto modul
len pripraví nastavenie a jasne vysvetlí limity, nič nepredstiera.
"""
from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urlparse

from . import __version__
from .config import ROOT

GITHUB_REPO = "https://github.com/WanderingAdventurer88/n1ght-bot"
ISSUES_URL = GITHUB_REPO + "/issues/new"
RELEASES_URL = GITHUB_REPO + "/releases"
CHANGELOG_URL = GITHUB_REPO + "/blob/main/CHANGELOG.md"

_SUPPORT_HOSTS = {
    "kofi_url": {"ko-fi.com", "www.ko-fi.com"},
    "patreon_url": {"patreon.com", "www.patreon.com"},
}


def normalize_support(raw: dict | None) -> dict:
    """Validované nastavenie podpory; neplatné odkazy sa zahodia."""
    raw = raw if isinstance(raw, dict) else {}
    out = {"enabled": bool(raw.get("enabled")),
           "kofi_url": "", "patreon_url": "",
           "label": str(raw.get("label") or "Podporiť tvorbu")[:60]}
    for key, hosts in _SUPPORT_HOSTS.items():
        url = str(raw.get(key) or "").strip()
        if not url:
            continue
        parsed = urlparse(url)
        if parsed.scheme == "https" and \
                (parsed.hostname or "").lower() in hosts and \
                parsed.path.strip("/"):
            out[key] = url
    if not (out["kofi_url"] or out["patreon_url"]):
        out["enabled"] = False
    return out


def support_links(config: dict | None) -> list[dict]:
    """Odkazy na podporu, ktoré sa majú ukázať (prázdne = nič)."""
    support = normalize_support((config or {}).get("support"))
    if not support["enabled"]:
        return []
    links = []
    if support["kofi_url"]:
        links.append({"name": "Ko-fi", "url": support["kofi_url"]})
    if support["patreon_url"]:
        links.append({"name": "Patreon", "url": support["patreon_url"]})
    return links


_SECRET_RE = re.compile(
    r"(?i)(token|secret|password|heslo|api[_-]?key|authorization|"
    r"bearer|client_secret|access_token|refresh_token)\s*[:=]\s*\S+")


def sanitize_log(text: str) -> str:
    """Odstráni hodnoty tajomstiev z logu pred exportom."""
    return _SECRET_RE.sub(r"\1=<skryté>", text or "")


def feedback_export(base_dir: Path | None = None,
                    log_lines: int = 300) -> bytes:
    """Textový export na hlásenie chyby: verzia + posledné logy.

    Tokeny a heslá sa redigujú, config ani .env sa neprikladajú.
    """
    base = base_dir or ROOT
    parts = [f"N1GHT Bot {__version__} – export na hlásenie chyby",
             "Tokeny a heslá v tomto súbore nie sú (redigované).",
             f"GitHub issues: {ISSUES_URL}", ""]
    log_path = base / "logs" / "n1ght-bot.log"
    try:
        lines = log_path.read_text(
            encoding="utf-8", errors="replace").splitlines()
    except OSError:
        lines = []
    parts.append("--- posledné logy ---")
    parts.extend(sanitize_log("\n".join(lines[-log_lines:]))
                 .splitlines() or ["(log je prázdny)"])
    return ("\n".join(parts) + "\n").encode("utf-8")


_USERNAME_RE = re.compile(r"^[A-Za-z0-9._]{2,24}$")


def normalize_tiktok(raw: dict | None) -> dict:
    raw = raw if isinstance(raw, dict) else {}
    username = str(raw.get("username") or "").strip().lstrip("@")
    if not _USERNAME_RE.match(username):
        username = ""
    return {"enabled": bool(raw.get("enabled")) and bool(username),
            "username": username}


def tiktok_status(config: dict | None) -> dict:
    """Stav TikTok prípravy s jasnými limitmi oficiálneho API."""
    settings = normalize_tiktok((config or {}).get("tiktok"))
    username = settings["username"]
    return {
        "enabled": settings["enabled"],
        "username": username,
        "profile_url": (f"https://www.tiktok.com/@{username}"
                        if username else ""),
        "live_url": (f"https://www.tiktok.com/@{username}/live"
                     if username else ""),
        "connected": False,
        "detail": (
            "TikTok nemá oficiálne live-chat API pre botov, preto "
            "bot zatiaľ nevie čítať ani písať do TikTok live chatu. "
            "Appka má pripravené nastavenie účtu a odkazy; skutočné "
            "pripojenie bude možné až s oficiálnym API alebo "
            "overeným partner prístupom a treba ho otestovať "
            "naživo pri streame."),
    }
