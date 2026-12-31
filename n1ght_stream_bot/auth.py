"""Prihlasovanie do dashboardu heslom (pre verejne dostupný dashboard).

Lokálna desktopová appka heslo nepotrebuje. Prihlasovanie platí pre
prístup cez tunel (mobil) a v server režime (N1GHT_SERVER_MODE=1) –
rozlíšenie lokálny/vzdialený prístup robí dashboard.py. Heslo pre
mobil si Ladislav nastaví lokálne na PC (Setup → 📱 Ovládanie
z mobilu), vzdialene sa prvé heslo nastaviť nedá.
V server režime bez hesla dashboard najprv ponúkne vytvorenie hesla
chránené jednorazovým setup kódom zo súboru vedľa .env – kód Ladislavovi
odovzdá Jozif, heslo si zvolí sám a nikam ho neposiela.

Heslo sa ukladá len ako PBKDF2 hash. Session cookie je podpísaná HMAC
tajomstvom z .env; zmena hesla tajomstvo rotuje, takže staré session
prestanú platiť. Kick webhook /webhook/kick a OAuth callbacky heslo
nepotrebujú (webhook overuje podpis, callback jednorazový state).
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import os
import secrets
import threading
import time
from pathlib import Path

from . import secrets_store
from .config import server_mode

COOKIE_NAME = "n1ght_session"
SESSION_SECONDS = 30 * 24 * 3600
MIN_PASSWORD_LENGTH = 8
_PBKDF2_ITERATIONS = 200_000
_MAX_FAILURES = 5
_LOCK_SECONDS = 300

_lock = threading.Lock()
_failures: dict[str, tuple[int, float]] = {}  # kľúč -> (počet, zamknuté do)


# --------------------------------------------------------------- heslo
def _hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt,
                                  _PBKDF2_ITERATIONS)
    return "pbkdf2${}${}${}".format(
        _PBKDF2_ITERATIONS,
        base64.b64encode(salt).decode(),
        base64.b64encode(digest).decode())


def _verify_hash(password: str, stored: str) -> bool:
    try:
        scheme, iterations, salt_b64, digest_b64 = stored.split("$", 3)
        if scheme != "pbkdf2":
            return False
        digest = hashlib.pbkdf2_hmac(
            "sha256", password.encode(), base64.b64decode(salt_b64),
            int(iterations))
        return hmac.compare_digest(
            digest, base64.b64decode(digest_b64))
    except (ValueError, TypeError):
        return False


def password_is_set() -> bool:
    return bool(os.environ.get("DASHBOARD_PASSWORD_HASH", "").strip()
                or os.environ.get("DASHBOARD_PASSWORD", "").strip())


def auth_required() -> bool:
    """Prihlasovanie platí pri nastavenom hesle alebo v server režime."""
    return password_is_set() or server_mode()


def check_password(password: str) -> bool:
    stored_hash = os.environ.get("DASHBOARD_PASSWORD_HASH", "").strip()
    if stored_hash:
        return _verify_hash(password, stored_hash)
    plain = os.environ.get("DASHBOARD_PASSWORD", "").strip()
    if plain:
        return hmac.compare_digest(password, plain)
    return False


def set_password(password: str) -> tuple[bool, str]:
    if len(password) < MIN_PASSWORD_LENGTH:
        return False, (f"Heslo musí mať aspoň {MIN_PASSWORD_LENGTH} znakov.")
    secrets_store.save_values({
        "DASHBOARD_PASSWORD_HASH": _hash_password(password),
        "DASHBOARD_PASSWORD": "",
        # Rotácia tajomstva zneplatní všetky doterajšie session.
        "DASHBOARD_SESSION_SECRET": secrets.token_hex(32),
    })
    _clear_setup_code()
    return True, "Heslo dashboardu je nastavené."


# ----------------------------------------------------------- setup kód
def _setup_code_path() -> Path:
    return secrets_store.ENV_PATH.parent / "dashboard-setup-code.txt"


def ensure_setup_code() -> str:
    """V server režime bez hesla vytvorí (alebo vráti) jednorazový kód."""
    if password_is_set() or not server_mode():
        return ""
    path = _setup_code_path()
    try:
        existing = path.read_text(encoding="utf-8").strip()
        if existing:
            return existing
    except OSError:
        pass
    code = "-".join(secrets.token_hex(2).upper() for _ in range(3))
    try:
        path.write_text(code + "\n", encoding="utf-8")
        path.chmod(0o600)
    except OSError:
        pass
    return code


def check_setup_code(code: str) -> bool:
    expected = ensure_setup_code()
    return bool(expected) and hmac.compare_digest(
        (code or "").strip().upper(), expected.upper())


def _clear_setup_code() -> None:
    try:
        _setup_code_path().unlink()
    except OSError:
        pass


# -------------------------------------------------------------- session
def _session_secret() -> bytes:
    secret = os.environ.get("DASHBOARD_SESSION_SECRET", "").strip()
    if not secret:
        secret = secrets.token_hex(32)
        secrets_store.save_values({"DASHBOARD_SESSION_SECRET": secret})
    return secret.encode()


def make_session_cookie() -> str:
    expires = int(time.time()) + SESSION_SECONDS
    payload = f"v1.{expires}"
    signature = hmac.new(_session_secret(), payload.encode(),
                         hashlib.sha256).hexdigest()
    return f"{payload}.{signature}"


def session_valid(cookie_value: str) -> bool:
    try:
        version, expires, signature = (cookie_value or "").split(".", 2)
        if version != "v1" or int(expires) < time.time():
            return False
    except (ValueError, TypeError):
        return False
    expected = hmac.new(_session_secret(), f"v1.{expires}".encode(),
                        hashlib.sha256).hexdigest()
    return hmac.compare_digest(signature, expected)


def cookie_header(value: str, *, secure: bool, max_age: int) -> str:
    parts = [f"{COOKIE_NAME}={value}", "Path=/", f"Max-Age={max_age}",
             "HttpOnly", "SameSite=Lax"]
    if secure:
        parts.append("Secure")
    return "; ".join(parts)


def parse_cookies(header: str) -> dict[str, str]:
    cookies = {}
    for part in (header or "").split(";"):
        if "=" in part:
            key, value = part.split("=", 1)
            cookies[key.strip()] = value.strip()
    return cookies


# --------------------------------------------------------- rate limiting
def login_locked(key: str) -> int:
    """Koľko sekúnd ešte trvá zámok po opakovaných zlých pokusoch."""
    with _lock:
        _count, locked_until = _failures.get(key, (0, 0.0))
        return max(0, int(locked_until - time.time()))


def record_failure(key: str) -> None:
    with _lock:
        count, _locked = _failures.get(key, (0, 0.0))
        count += 1
        locked_until = (time.time() + _LOCK_SECONDS
                        if count >= _MAX_FAILURES else 0.0)
        _failures[key] = (count, locked_until)


def record_success(key: str) -> None:
    with _lock:
        _failures.pop(key, None)
