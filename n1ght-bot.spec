# PyInstaller špecifikácia – jeden súbor N1GHT-Bot.exe
# Build na Windowse: dvojklik na build-windows.bat
import sys

block_cipher = None

a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=[],
    # n1ght-bot.ico aj ako dáta: appka z nej pri štarte vyrobí
    # verziovanú kópiu vedľa exe pre zástupcov (plocha, Štart,
    # pripnutý taskbar), aby Windows nedržal starú ikonu z cache.
    datas=[("static", "static"), ("n1ght-bot.ico", ".")],
    # Tray ikona je natívna cez Win32 (desktop.py), pystray
    # netreba – v CI sa neinštaluje a v exe nikdy nebola.
    hiddenimports=["webview",
                   "n1ght_stream_bot.locales.en",
                   "n1ght_stream_bot.locales.en_ui",
                   "n1ght_stream_bot.locales.en_server",
                   "n1ght_stream_bot.locales.en_bot",
                   "n1ght_stream_bot.locales.cs",
                   "n1ght_stream_bot.locales.de",
                   "n1ght_stream_bot.locales.pl",
                   "n1ght_stream_bot.locales.hu",
                   "n1ght_stream_bot.locales.es",
                   "n1ght_stream_bot.locales.fr",
                   "n1ght_stream_bot.spotify_widget",
                   "n1ght_stream_bot.quiz_es",
                   "n1ght_stream_bot.quiz_fr"],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    cipher=block_cipher,
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="N1GHT-Bot",
    debug=False,
    strip=False,
    upx=False,
    console=False,  # bez CMD okna; logy idú do logs/n1ght-bot.log a dashboardu
    icon="n1ght-bot.ico",
)
