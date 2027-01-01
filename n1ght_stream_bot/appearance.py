"""Vzhľad dashboardu: témy, rozloženia a vlastné pozadie.

Téma (farby) a rozloženie (usporiadanie) sú nezávislé – každé
rozloženie funguje s každou témou. Vlastné pozadie je buď gradient
z dvoch farieb, alebo obrázok: lokálny súbor nahraný z dashboardu
(uložený vedľa appky v priečinku ``backgrounds``) alebo https URL
bez prihlasovacích údajov a bez query stringu (v ňom by mohol byť
token – ten do configu nepatrí). Všetko sa validuje tu, dashboard
ani CSS nikdy nedostanú neoverený vstup.
"""
from __future__ import annotations

import base64
import binascii
import json
import re
from pathlib import Path
from urllib.parse import urlparse

from .config import ROOT

THEMES = ("moderny", "neon", "minimal", "kokpit",
          "ocean", "les", "zapad", "retro", "fialova", "cervena")
LAYOUTS = ("sidebar", "kokpit", "minimal", "gaming", "kompaktne")

BACKGROUND_TYPES = ("none", "gradient", "image")
MAX_BACKGROUND_BYTES = 5 * 1024 * 1024  # 5 MB nahraný obrázok
BACKGROUND_DIRNAME = "backgrounds"

_HEX = re.compile(r"#[0-9a-fA-F]{6}")
# Názov lokálneho súboru pozadia: len bezpečné znaky + prípona obrázka.
_LOCAL_NAME = re.compile(
    r"[A-Za-z0-9][A-Za-z0-9._-]{0,80}\.(png|jpe?g|webp|gif)", re.I)
_IMAGE_TYPES = {
    ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
    ".webp": "image/webp", ".gif": "image/gif",
}
# Magické bajty formátov – prípona sama nestačí.
_MAGIC = (
    (b"\x89PNG\r\n\x1a\n", ".png"),
    (b"\xff\xd8\xff", ".jpg"),
    (b"GIF87a", ".gif"),
    (b"GIF89a", ".gif"),
)


def normalize_theme(value) -> str:
    theme = str(value or "").strip().lower()
    return theme if theme in THEMES else "moderny"


def normalize_layout(value) -> str:
    layout = str(value or "").strip().lower()
    return layout if layout in LAYOUTS else "sidebar"


def _hex(value, default: str) -> str:
    text = str(value or "").strip()
    return text.lower() if _HEX.fullmatch(text) else default


def validate_background_url(value) -> str | None:
    """Bezpečná https URL obrázka, inak None.

    Bez používateľa/hesla v URL, bez query a fragmentu (tokeny),
    bez úvodzoviek a spätných lomítok (CSS injekcia).
    """
    url = str(value or "").strip()
    if not url or len(url) > 500:
        return None
    if any(ch in url for ch in "\"'\\<>() \t\r\n"):
        return None
    try:
        parsed = urlparse(url)
    except ValueError:
        return None
    if parsed.scheme != "https" or not parsed.hostname:
        return None
    if parsed.username or parsed.password or parsed.query \
            or parsed.fragment:
        return None
    return url


def normalize_background(raw) -> dict:
    """Nastavenie pozadia z configu/requestu do bezpečného tvaru.

    Vráti dict s kľúčmi type/image_url/image_file/color1/color2/angle.
    Neplatné hodnoty padajú na predvolené, typ "image" bez platného
    obrázka sa mení na "none".
    """
    raw = raw if isinstance(raw, dict) else {}
    kind = str(raw.get("type") or "none").strip().lower()
    if kind not in BACKGROUND_TYPES:
        kind = "none"
    image_url = validate_background_url(raw.get("image_url")) or ""
    image_file = str(raw.get("image_file") or "").strip()
    if not _LOCAL_NAME.fullmatch(image_file) or ".." in image_file:
        image_file = ""
    if kind == "image" and not image_url and not image_file:
        kind = "none"
    try:
        angle = int(raw.get("angle", 135))
    except (TypeError, ValueError):
        angle = 135
    return {
        "type": kind,
        "image_url": image_url,
        "image_file": image_file,
        "color1": _hex(raw.get("color1"), "#0a0a0c"),
        "color2": _hex(raw.get("color2"), "#e11d48"),
        "angle": max(0, min(360, angle)),
    }


def background_from_config(config: dict | None) -> dict:
    app = (config or {}).get("app") or {}
    return normalize_background(app.get("background"))


def background_css(background: dict) -> str:
    """CSS pre :root premenné pozadia (prázdne = téma rozhoduje)."""
    bg = normalize_background(background)
    if bg["type"] == "gradient":
        return (":root{--bg-image:linear-gradient("
                f"{bg['angle']}deg,{bg['color1']},{bg['color2']});"
                "--bg-size:auto}")
    if bg["type"] == "image":
        url = bg["image_url"] or f"/api/background/file/{bg['image_file']}"
        # URL je validovaná (bez úvodzoviek), json.dumps ju aj tak
        # bezpečne zabalí do CSS reťazca.
        return (f":root{{--bg-image:url({json.dumps(url)});"
                "--bg-size:cover}")
    return ""


def background_dir(base_dir: Path | str | None = None) -> Path:
    base = Path(base_dir) if base_dir is not None else ROOT
    return base / BACKGROUND_DIRNAME


def save_background_image(data_base64: str, filename: str = "",
                          base_dir: Path | str | None = None
                          ) -> tuple[bool, str, str]:
    """Uloží nahraný obrázok pozadia. Vráti (ok, správa, názov súboru).

    Kontroluje veľkosť a skutočný formát podľa magických bajtov;
    názov súboru si volí appka (pozadie.<prípona>), takže cesta
    z requestu sa nikdy nepoužije.
    """
    text = str(data_base64 or "").strip()
    if "," in text[:64] and text[:5].lower() == "data:":
        text = text.split(",", 1)[1]
    try:
        raw = base64.b64decode(text, validate=True)
    except (binascii.Error, ValueError):
        return False, "Obrázok sa nepodarilo prečítať.", ""
    if not raw:
        return False, "Obrázok je prázdny.", ""
    if len(raw) > MAX_BACKGROUND_BYTES:
        return False, "Obrázok je príliš veľký (max 5 MB).", ""
    ext = ""
    for magic, candidate in _MAGIC:
        if raw.startswith(magic):
            ext = candidate
            break
    if not ext and raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
        ext = ".webp"
    if not ext:
        return False, ("Podporované sú len obrázky PNG, JPG, WebP "
                       "a GIF."), ""
    folder = background_dir(base_dir)
    folder.mkdir(parents=True, exist_ok=True)
    name = f"pozadie{ext}"
    # Staré pozadie v inom formáte zmaž, nech sa nehromadia súbory.
    for old in folder.glob("pozadie.*"):
        if old.name != name:
            old.unlink(missing_ok=True)
    tmp = folder / (name + ".tmp")
    tmp.write_bytes(raw)
    tmp.replace(folder / name)
    return True, "Obrázok pozadia uložený.", name


def background_file_path(name: str,
                         base_dir: Path | str | None = None
                         ) -> tuple[Path, str] | None:
    """(cesta, content-type) lokálneho pozadia, inak None."""
    name = str(name or "").strip()
    if not _LOCAL_NAME.fullmatch(name) or ".." in name:
        return None
    path = background_dir(base_dir) / name
    if not path.is_file():
        return None
    return path, _IMAGE_TYPES.get(path.suffix.lower(), "image/png")
