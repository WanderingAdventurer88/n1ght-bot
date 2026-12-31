"""Vygeneruje ikony appky a dashboardu (CI build).

Binárne ikony nie sú v repozitári, preto ich GitHub Actions
vyrobí pred PyInstaller buildom: čierno-červené N1GHT logo
a jednoduché ikony sietí pre socials widget.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BLACK = (10, 10, 12, 255)
RED = (225, 29, 72, 255)
WHITE = (245, 245, 248, 255)


def _font(size: int):
    for name in ("arialbd.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def logo(size: int) -> Image.Image:
    img = Image.new("RGBA", (size, size), BLACK)
    draw = ImageDraw.Draw(img)
    # Červený oblúk dole ako žiara loga.
    draw.ellipse([-size * 0.3, size * 0.45, size * 1.3, size * 1.5],
                  fill=(120, 10, 35, 255))
    draw.ellipse([-size * 0.2, size * 0.58, size * 1.2, size * 1.45],
                  fill=RED)
    font = _font(int(size * 0.52))
    draw.text((size / 2, size * 0.42), "N", font=font, fill=WHITE,
              anchor="mm", stroke_width=max(1, size // 64),
              stroke_fill=BLACK)
    return img


def network_icon(letter: str, color) -> Image.Image:
    size = 128
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([4, 4, size - 4, size - 4], radius=28,
                           fill=color)
    draw.text((size / 2, size / 2), letter, font=_font(64),
              fill=WHITE, anchor="mm")
    return img


def main() -> None:
    static = ROOT / "static"
    (static / "icons").mkdir(parents=True, exist_ok=True)
    for size, name in ((192, "icon-192.png"), (512, "icon-512.png"),
                       (512, "icon-maskable-512.png")):
        logo(size).save(static / name)
    logo(256).save(ROOT / "n1ght-bot.ico",
                   sizes=[(16, 16), (24, 24), (32, 32), (48, 48),
                          (64, 64), (128, 128), (256, 256)])
    networks = {
        "kick": ("K", (83, 252, 24, 255)),
        "twitch": ("T", (145, 70, 255, 255)),
        "youtube": ("▶", (255, 0, 0, 255)),
        "tiktok": ("♪", (20, 20, 20, 255)),
        "instagram": ("◎", (225, 48, 108, 255)),
        "discord": ("D", (88, 101, 242, 255)),
    }
    for name, (letter, color) in networks.items():
        network_icon(letter, color).save(static / "icons" / f"{name}.png")
    print("Ikony vygenerované.")


if __name__ == "__main__":
    main()
