"""Testy aktualizácií cez GitHub Releases (mock odpovede)."""
import unittest

from n1ght_stream_bot import updater


def fake_release(tag="v1.1.0"):
    return {
        "tag_name": tag,
        "html_url": "https://github.com/WanderingAdventurer88/"
                    "n1ght-bot/releases/tag/" + tag,
        "body": "Nová verzia",
        "assets": [
            {"name": "N1GHT-Bot.exe",
             "browser_download_url": "https://example.com/N1GHT-Bot.exe",
             "size": 123,
             "digest": "sha256:" + "a" * 64},
            {"name": "N1GHT-Bot.exe.sha256",
             "browser_download_url": "https://example.com/sum"},
        ],
    }


class VersionTests(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(updater.parse_version("v1.1.0"), (1, 1, 0))
        # Staré dátumové verzie sa mapujú na sémantické.
        self.assertEqual(updater.parse_version("v2026.12.31.2"),
                         (1, 0, 0))
        self.assertEqual(updater.parse_version("v2026.12.31.3"),
                         (1, 1, 0))

    def test_is_newer(self):
        self.assertTrue(updater.is_newer("1.1.0", "1.0.0"))
        # Prechod zo starej dátumovej verzie na sémantickú.
        self.assertTrue(updater.is_newer("1.1.0", "2026.12.31.2"))
        self.assertTrue(updater.is_newer("2026.12.31.3",
                                         "2026.12.31.2"))
        self.assertFalse(updater.is_newer("1.0.0", "2026.12.31.2"))
        self.assertFalse(updater.is_newer("1.1.0", "1.1.0"))
        self.assertEqual(updater.parse_version("v2026.12.31.4"),
                         (1, 1, 1))
        self.assertTrue(updater.is_newer("2026.12.31.4",
                                         "2026.12.31.3"))

    def test_transitional_tags_map_to_semver(self):
        # Regresia 1.1.2: tagy v2026.12.31.5/.6 (verzia 1.1.2)
        # neboli v mapovaní, porovnali sa ako (2026, 12, 31, 6)
        # a appka si vlastný release ponúkala donekonečna.
        self.assertEqual(updater.parse_version("v2026.12.31.5"),
                         (1, 1, 2))
        self.assertEqual(updater.parse_version("v2026.12.31.6"),
                         (1, 1, 2))
        self.assertFalse(updater.is_newer("2026.12.31.6", "1.1.2"))
        self.assertFalse(updater.is_newer("2026.12.31.5", "1.1.2"))
        self.assertFalse(updater.is_newer("2026.12.31.6", "1.1.3"))
        self.assertTrue(updater.is_newer("2026.12.31.6", "1.1.1"))
        # Od 1.1.3 normálne semver tagy.
        self.assertTrue(updater.is_newer("1.1.3", "1.1.2"))
        self.assertFalse(updater.is_newer("1.1.3", "1.1.3"))
        self.assertTrue(updater.is_newer("1.1.4", "1.1.3"))
        # Zobrazenie: prechodový tag ako verzia appky vnútri.
        self.assertEqual(updater.display_version("v2026.12.31.6"),
                         "1.1.2")
        self.assertEqual(updater.display_version("v1.1.3"), "1.1.3")

    def test_own_transitional_release_no_banner(self):
        # Presný scenár z logu 1.1.2027: aktuálna 1.1.2,
        # najnovší release tag v2026.12.31.6 = tá istá verzia.
        state = updater.check_for_update(
            fetch=lambda url: fake_release("v2026.12.31.6"))
        # Aktuálna verzia v kóde je už 1.1.3, banner nesmie byť.
        self.assertFalse(state["update_available"])
        self.assertEqual(state["latest"], "1.1.2")

    def test_helper_waits_for_all_app_processes(self):
        # Regresia 1.1.0: helper kopíroval .exe, kým ho ešte držal
        # PyInstaller bootloader, a nová kópia narazila na bežiacu.
        self.assertIn("$_.Path -eq $TargetExe", updater._PS_APPLY)
        self.assertIn("update.log", updater._PS_APPLY)

    def test_helper_kills_leftovers_and_swaps_by_rename(self):
        # Regresia 2.1.2027: appka sa pri aktualizácii vypla, ale
        # nová verzia sa nezapla a po ručnom zapnutí bola stále
        # stará. Zvyškový proces (okno/tray) držal .exe zamknuté
        # a kopírovanie cez neho vždy zlyhalo.
        self.assertIn("Stop-Process -Id $proc.Id -Force",
                      updater._PS_APPLY)
        self.assertIn("Move-Item $TargetExe $backup",
                      updater._PS_APPLY)
        self.assertIn("Move-Item $NewExe $TargetExe",
                      updater._PS_APPLY)
        # Relaunch bez inštalačného dialógu a overenie, že
        # dashboard novej verzie naozaj počúva na porte.
        self.assertIn("'--no-install'", updater._PS_APPLY)
        self.assertIn("Test-PortListening", updater._PS_APPLY)
        self.assertIn("new version is running", updater._PS_APPLY)

    def test_helper_handshake_marker(self):
        # Appka sa smie vypnúť, až keď helper zapíše značku do
        # update.log; inak aktualizácia zlyhá a stará verzia beží.
        self.assertIn("$Marker", updater._PS_APPLY)
        self.assertIn("Update helper started $Marker",
                      updater._PS_APPLY)


class CheckTests(unittest.TestCase):
    def setUp(self):
        updater._state.update({"latest": None,
                               "update_available": False,
                               "error": None})
        updater._release_cache = None

    def test_newer_release_sets_banner_state(self):
        state = updater.check_for_update(
            fetch=lambda url: fake_release("v9.9.9"))
        self.assertTrue(state["update_available"])
        self.assertEqual(state["latest"], "9.9.9")
        self.assertIn("releases/tag", state["release_url"])

    def test_same_version_no_banner(self):
        from n1ght_stream_bot import __version__
        state = updater.check_for_update(
            fetch=lambda url: fake_release("v" + __version__))
        self.assertFalse(state["update_available"])

    def test_offline_keeps_app_running(self):
        def boom(url):
            raise OSError("offline")
        state = updater.check_for_update(fetch=boom)
        self.assertFalse(state["update_available"])
        self.assertIn("zlyhala", state["error"])

    def test_parse_release_assets(self):
        release = updater.parse_release(fake_release())
        self.assertEqual(release["version"], "1.1.0")
        self.assertEqual(release["digest"], "a" * 64)
        self.assertTrue(release["checksum_url"].endswith("/sum"))

    def test_apply_requires_frozen_app(self):
        ok, message = updater.apply_update()
        self.assertFalse(ok)
        self.assertIn("N1GHT-Bot.exe", message)


if __name__ == "__main__":
    unittest.main()


class ApplyFallbackTests(unittest.TestCase):
    def test_latest_download_fallback_urls(self):
        # Keď GitHub API zlyhá, aktualizácia sťahuje priamo
        # najnovší release bez API – nesmie potichu nič nerobiť.
        self.assertTrue(updater.LATEST_DOWNLOAD.endswith(
            "/releases/latest/download/N1GHT-Bot.exe"))
        self.assertEqual(updater.LATEST_CHECKSUM,
                         updater.LATEST_DOWNLOAD + ".sha256")

    def test_is_windows_exe_rejects_html(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as d:
            fake = Path(d) / "N1GHT-Bot.exe"
            fake.write_bytes(b"<html>404</html>" * 100000)
            self.assertFalse(updater._is_windows_exe(fake))
            real = Path(d) / "real.exe"
            real.write_bytes(b"MZ" + b"\0" * (1024 * 1024))
            self.assertTrue(updater._is_windows_exe(real))

    def test_apply_no_newer_version_message(self):
        # API odpovedá a novšia verzia nie je: konkrétna hláška,
        # nie ticho.
        from unittest import mock
        from n1ght_stream_bot import __version__
        updater._release_cache = {
            "version": __version__,
            "asset_url": "https://example.com/N1GHT-Bot.exe"}
        with mock.patch.object(updater.sys, "frozen", True,
                               create=True):
            ok, message = updater.apply_update()
        self.assertFalse(ok)
        self.assertIn("najnovšiu verziu", message)
        self.assertEqual(updater.status()["last_error"], message)


class SmokeTestTests(unittest.TestCase):
    """Regresia 2.1.2027: po aktualizácii na 1.7.6 vyskočilo
    Failed to load Python DLL ...\\_MEI...\\python312.dll a appka
    sa nezapla. Nová verzia sa musí overiť pred výmenou a
    pomocník musí zaseknutý štart ukončiť, skúsiť znova a
    nakoniec vrátiť zálohu."""

    def test_smoke_test_success_and_retry(self):
        import subprocess as sp
        import tempfile
        from pathlib import Path
        from unittest import mock
        calls = []

        def fake_run(*args, **kwargs):
            calls.append((args, kwargs))
            if len(calls) == 1:
                raise sp.TimeoutExpired(cmd=args[0], timeout=90)
            return sp.CompletedProcess(
                args[0], 0, stdout=b"N1GHT Bot 9.9.9 smoke OK\n")

        with tempfile.TemporaryDirectory() as d:
            exe = Path(d) / "N1GHT-Bot.exe"
            exe.write_bytes(b"MZ")
            with mock.patch.object(updater.subprocess, "run",
                                   side_effect=fake_run), \
                    mock.patch.object(updater.time, "sleep"):
                ok, detail = updater._smoke_test_new_exe(exe)
        self.assertTrue(ok)
        self.assertIn("smoke OK", detail)
        self.assertEqual(len(calls), 2)
        # Rozbaľovanie mimo systémového Temp.
        env = calls[0][1]["env"]
        self.assertTrue(env["TMP"].endswith("runtime"))
        self.assertEqual(env["TMP"], env["TEMP"])

    def test_smoke_test_failure_after_attempts(self):
        import subprocess as sp
        import tempfile
        from pathlib import Path
        from unittest import mock
        with tempfile.TemporaryDirectory() as d:
            exe = Path(d) / "N1GHT-Bot.exe"
            exe.write_bytes(b"MZ")
            bad = sp.CompletedProcess(
                [str(exe)], 1, stdout=b"Failed to load Python DLL")
            with mock.patch.object(updater.subprocess, "run",
                                   return_value=bad), \
                    mock.patch.object(updater.time, "sleep"):
                ok, detail = updater._smoke_test_new_exe(
                    exe, attempts=2)
        self.assertFalse(ok)
        self.assertIn("kód 1", detail)

    def test_helper_retries_and_restores_backup(self):
        ps = updater._PS_APPLY
        self.assertIn("$env:TMP = $runtimeDir", ps)
        self.assertIn("Relaunch attempt $attempt of 3", ps)
        self.assertIn("Stop-AppProcesses", ps)
        self.assertIn("New version failed to start, "
                      "restoring backup exe", ps)
        self.assertIn("previous version restored", ps)

    def test_main_has_smoke_test_mode(self):
        from pathlib import Path
        main = (Path(__file__).resolve().parent.parent
                / "main.py").read_text(encoding="utf-8")
        self.assertIn('"--smoke-test"', main)
        self.assertIn("smoke OK", main)

