"""Testy: outro texty (len N1GHT, jednotné číslo), socials rotátor
widget a tri tlačidlá ZAPNUT/VYPNUT/AKTUALIZOVAT."""
import http.client
import json
import threading
import unittest
from collections import deque
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock

from n1ght_stream_bot import bot as bot_module
from n1ght_stream_bot.config import DEFAULT_CONFIG
from n1ght_stream_bot.dashboard import make_handler
from n1ght_stream_bot.outro import OutroManager
from _ensure_icons import ensure_icons

ensure_icons()

ROOT = Path(__file__).resolve().parent.parent


class OutroTextTest(unittest.TestCase):
    def test_len_n1ght_bez_mesiacov_a_jednotne_cislo(self):
        html = (ROOT / "static" / "outro.html").read_text(encoding="utf-8")
        self.assertIn('<div class="logo">N1GHT</div>', html)
        self.assertIn("ĎAKUJEM ZA DNEŠNÝ STREAM", html)
        self.assertNotIn("🌙", html)
        self.assertNotIn("ĎAKUJEME", html)
        self.assertNotIn("Ďakujeme", html)


class SocialsWidgetTest(unittest.TestCase):
    def test_default_config(self):
        cfg = DEFAULT_CONFIG["socials_widget"]
        self.assertEqual(cfg["networks"],
                         ["kick", "youtube", "tiktok", "instagram",
                          "discord"])
        self.assertEqual(cfg["handle"], "")
        self.assertGreaterEqual(cfg["interval_seconds"], 2)

    def test_ikony_existuju(self):
        for name in ("kick", "youtube", "tiktok", "instagram", "discord"):
            icon = ROOT / "static" / "icons" / f"{name}.png"
            self.assertTrue(icon.is_file(), name)
            self.assertEqual(icon.read_bytes()[:8],
                             b"\x89PNG\r\n\x1a\n", name)

    def test_http_tok(self):
        bot = bot_module.N1ghtStreamBot.__new__(bot_module.N1ghtStreamBot)
        bot.config = json.loads(json.dumps(DEFAULT_CONFIG))
        bot.logs = deque(maxlen=50)
        bot.adapters = {}
        bot.interactive = mock.Mock()
        bot._stop = threading.Event()
        bot.tunnel = mock.Mock()
        bot.tunnel.status.return_value = {"running": False}
        bot.outro = OutroManager()
        bot._rebuild_engines()
        server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(bot))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        port = server.server_address[1]
        try:
            def get(path):
                conn = http.client.HTTPConnection("127.0.0.1", port,
                                                  timeout=5)
                conn.request("GET", path)
                resp = conn.getresponse()
                body = resp.read()
                conn.close()
                return resp.status, body

            status, body = get("/socials")
            self.assertEqual(status, 200)
            self.assertIn(b"", body)
            status, body = get("/api/socials/config")
            self.assertEqual(status, 200)
            data = json.loads(body)
            self.assertIn("kick", data["networks"])
            self.assertEqual(data["handle"], "")
            for name in ("kick", "discord"):
                status, body = get(f"/icons/{name}.png")
                self.assertEqual(status, 200, name)
                self.assertTrue(body.startswith(b"\x89PNG"), name)
            status, _ = get("/icons/../.env")
            self.assertIn(status, (400, 403, 404))
            status, _ = get("/icons/zlo.png")
            self.assertEqual(status, 404)
        finally:
            server.shutdown()
            server.server_close()


class TriTlacidlaTest(unittest.TestCase):
    def test_subory_existuju_a_su_ascii_crlf(self):
        for name in ("ZAPNUT.bat", "VYPNUT.bat", "AKTUALIZOVAT.bat",
                     "aktualizovat.ps1"):
            data = (ROOT / name).read_bytes()
            self.assertTrue(data, name)
            data.decode("ascii")  # bez diakritiky, cmd/PS 5.1 to nerozbije
            self.assertIn(b"\r\n", data, name)

    def test_zapnut_vypnut_volaju_existujuce_skripty(self):
        self.assertIn("start-windows.bat",
                      (ROOT / "ZAPNUT.bat").read_text())
        self.assertIn("stop-windows.bat",
                      (ROOT / "VYPNUT.bat").read_text())

    def test_aktualizacia_je_bezpecna(self):
        ps1 = (ROOT / "aktualizovat.ps1").read_text()
        # Záloha a obnova chránených súborov, hľadanie zipu v Stiahnutých,
        # vypnutie pred prepísaním a zapnutie po ňom.
        for needle in ("'.env'", "'config.json'", "'points.json'",
                       "zaloha-", "Downloads", "Expand-Archive",
                       "stop-windows.ps1", "start-windows.bat",
                       "main.py"):
            self.assertIn(needle, ps1, needle)
        bat = (ROOT / "AKTUALIZOVAT.bat").read_text()
        # Skript sa kopíruje do TEMP, aby sa neprepísal sám počas behu.
        self.assertIn("%TEMP%", bat)
        self.assertIn("aktualizovat.ps1", bat)



class AktualizaciaOknoTest(unittest.TestCase):
    def test_bat_vzdy_caka_na_enter(self):
        bat = (ROOT / "AKTUALIZOVAT.bat").read_text()
        # Okno sa nesmie zavriet samo - ani pri chybe.
        self.assertIn("pause", bat)
        self.assertIn("errorlevel", bat)
        # AppDir bez koncoveho lomitka (inak sa rozbije citovanie).
        self.assertIn('set "APPDIR=%~dp0"', bat)

    def test_ps1_loguje_a_overuje_verziu(self):
        ps1 = (ROOT / "aktualizovat.ps1").read_text()
        for needle in ("aktualizacia.log", "try {", "catch",
                       "/api/status", "__version__", "HOTOVO"):
            self.assertIn(needle, ps1, needle)
        # Chyby nesmu skoncit potichu bez hlasky.
        self.assertIn("CHYBA", ps1)

    def test_jedno_tlacidlo_vypne_aktualizuje_zapne(self):
        ps1 = (ROOT / "aktualizovat.ps1").read_text()
        # Krok 1: vypnutie a cakanie na uplne vypnutie pred kopirovanim
        # (port aj PID proces), pri zaseknuti taskkill, inak stop.
        for needle in ("Krok 1/3", "Krok 2/3", "Krok 3/3",
                       "Wait-BotStopped", "Test-BotPort",
                       "Get-BotProcessId", "taskkill",
                       "Bot je uplne vypnuty"):
            self.assertIn(needle, ps1, needle)
        # Vypnutie musi byt pred kopirovanim novych suborov.
        self.assertLess(ps1.index("--- Krok 1/3"),
                        ps1.index("Kopirujem nove subory"))
        # Krok 3: zapnutie a overenie novej verzie cez dashboard,
        # pri inej verzii jeden restart navyse.
        self.assertIn("Wait-DashboardVersion", ps1)
        self.assertIn("skusam restart", ps1)


if __name__ == "__main__":
    unittest.main()
