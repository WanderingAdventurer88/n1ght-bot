"""Nastavenia aplikácie: upozornenia, tray, autostart, manuálna kontrola."""
import pathlib
import unittest
from unittest import mock

from n1ght_stream_bot import desktop, updater
from n1ght_stream_bot.config import DEFAULT_CONFIG, _merge

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = (ROOT / "static" / "index.html").read_text(encoding="utf-8")


class AppSettingsTests(unittest.TestCase):
    def test_defaults(self):
        app = DEFAULT_CONFIG["app"]
        self.assertTrue(app["update_notifications"])
        self.assertTrue(app["minimize_to_tray"])

    def test_old_config_gets_defaults(self):
        merged = _merge(DEFAULT_CONFIG, {"app": {"theme": "neon"}})
        self.assertTrue(merged["app"]["update_notifications"])
        self.assertTrue(merged["app"]["minimize_to_tray"])

    def test_notifications_toggle(self):
        cfg = {"app": {"update_notifications": False}}
        with mock.patch.object(updater, "load_config", return_value=cfg):
            self.assertFalse(updater.notifications_enabled())
        cfg["app"]["update_notifications"] = True
        with mock.patch.object(updater, "load_config", return_value=cfg):
            self.assertTrue(updater.notifications_enabled())

    def test_minimize_to_tray_toggle(self):
        desktop.set_minimize_to_tray(False)
        self.assertFalse(desktop._minimize_to_tray)
        desktop.set_minimize_to_tray(True)
        self.assertTrue(desktop._minimize_to_tray)

    def test_autostart_logic_non_windows(self):
        # Skutočný zápis do registrov overí Ladislav na Windowse;
        # mimo Windowsu musí funkcia bezpečne odmietnuť.
        if desktop.os.name != "nt":
            ok, _ = desktop.set_autostart(True)
            self.assertFalse(ok)
            self.assertFalse(desktop.autostart_enabled())

    def test_settings_ui_and_manual_check(self):
        for text in ("⚙️ Nastavenia aplikácie",
                     "app-update-notifications",
                     "app-minimize-tray",
                     "app-autostart",
                     "Skontrolovať aktualizácie",
                     "checkUpdate(true)",
                     "Je dostupná nová verzia",
                     "Máš najnovšiu verziu"):
            self.assertIn(text, INDEX)


if __name__ == "__main__":
    unittest.main()


class _FakeEvent:
    def __init__(self):
        self.handlers = []
    def __iadd__(self, handler):
        self.handlers.append(handler)
        return self


class _FakeWindow:
    def __init__(self):
        self.events = type("E", (), {"closing": _FakeEvent()})()
        self.hidden = False
    minimized = False
    def minimize(self):
        self.minimized = True
    def hide(self):
        self.hidden = True
    def show(self):
        self.hidden = False
    def destroy(self):
        pass


def _fake_webview(start):
    window = _FakeWindow()
    module = type("W", (), {})()
    module.create_window = lambda *a, **k: window
    module.start = start
    module.windows = [window]
    return module, window


class DesktopWindowTests(unittest.TestCase):
    def test_window_returning_immediately_falls_back(self):
        # Regresia 1.1.0: GUI slučka sa vrátila hneď po štarte,
        # open_window to bralo ako zavretie a celý proces skončil
        # bez okna, tray aj servera.
        module, _ = _fake_webview(lambda **k: None)
        with mock.patch.dict("sys.modules", {"webview": module}):
            self.assertFalse(desktop.open_window("http://x"))

    def test_window_open_long_enough_is_normal_close(self):
        module, _ = _fake_webview(lambda **k: None)
        with mock.patch.dict("sys.modules", {"webview": module}), \
                mock.patch.object(desktop, "_MIN_WINDOW_SECONDS", 0):
            self.assertTrue(desktop.open_window("http://x"))

    def test_tray_failure_x_quits_app(self):
        # Regresia 2.1.2027: pystray v exe chýbala, X len
        # minimalizovalo na lištu a appka nešla vypnúť inak než
        # cez Správcu úloh. Bez tray musí X appku ukončiť.
        module, window = _fake_webview(lambda **k: None)
        with mock.patch.dict("sys.modules", {"webview": module}), \
                mock.patch.object(desktop, "_MIN_WINDOW_SECONDS", 0), \
                mock.patch.object(desktop, "_start_tray",
                                  return_value=False):
            self.assertTrue(desktop.open_window(
                "http://x", minimize_to_tray=True))
            closing = window.events.closing.handlers[0]
            self.assertTrue(closing())  # X okno zavrie
            self.assertFalse(window.minimized)
            self.assertTrue(desktop._intentional_quit)

    def test_x_hides_to_tray_when_tray_works(self):
        module, window = _fake_webview(lambda **k: None)
        with mock.patch.dict("sys.modules", {"webview": module}), \
                mock.patch.object(desktop, "_MIN_WINDOW_SECONDS", 0), \
                mock.patch.object(desktop, "_start_tray",
                                  return_value=True):
            self.assertTrue(desktop.open_window(
                "http://x", minimize_to_tray=True))
            closing = window.events.closing.handlers[0]
            self.assertFalse(closing())  # X okno nezavrie
            self.assertTrue(window.hidden)  # schová sa do tray

    def test_native_tray_no_pystray_needed(self):
        # Tray je natívna cez Win32, CI pystray neinštaluje.
        source = (ROOT / "n1ght_stream_bot" / "desktop.py").read_text(
            encoding="utf-8")
        self.assertIn("Shell_NotifyIconW", source)
        spec = (ROOT / "n1ght-bot.spec").read_text(encoding="utf-8")
        self.assertNotIn('"pystray"', spec)

    def test_tray_menu_labels_exact(self):
        # Ladislav 2.1.2027: pravý klik v tray = hore N1GHT Bot
        # (otvorí), pod tým Vypnúť.
        with mock.patch("n1ght_stream_bot.config.load_config",
                        return_value={"app": {"language": "sk"}}):
            self.assertEqual(desktop._tray_labels(),
                             ("N1GHT Bot", "Vypnúť"))
        source = (ROOT / "n1ght_stream_bot" / "desktop.py").read_text(
            encoding="utf-8")
        self.assertIn("WM_SETICON", source)

    def test_quit_button_in_settings(self):
        self.assertIn("Ukončiť aplikáciu", INDEX)
        self.assertIn("quitApp()", INDEX)
        self.assertIn("/api/shutdown", INDEX)


class AutostartHealTests(unittest.TestCase):
    def _heal(self, config_autostart, run_value):
        from n1ght_stream_bot import config as config_module
        cfg = {"app": {"autostart": config_autostart}}
        with mock.patch.object(desktop.os, "name", "nt"), \
                mock.patch.object(desktop, "_run_value",
                                  return_value=run_value), \
                mock.patch.object(desktop, "_startup_approved",
                                  return_value=True), \
                mock.patch.object(desktop, "_autostart_command",
                                  return_value='"C:\\novy\\N1GHT-Bot.exe" --no-browser'), \
                mock.patch.object(desktop, "_write_autostart") as write, \
                mock.patch.object(desktop, "_save_autostart_config"), \
                mock.patch.object(config_module, "load_config",
                                  return_value=cfg):
            desktop.heal_autostart()
        return write

    def test_heal_rewrites_stale_path(self):
        write = self._heal(True, '"C:\\stary\\N1GHT-Bot.exe" --no-browser')
        write.assert_called_once_with(True)

    def test_heal_respects_existing_run_key(self):
        write = self._heal(None, '"C:\\stary\\N1GHT-Bot.exe" --no-browser')
        write.assert_called_once_with(True)

    def test_heal_off_does_nothing(self):
        write = self._heal(False, '"C:\\x\\N1GHT-Bot.exe" --no-browser')
        write.assert_not_called()

    def test_heal_never_enabled_does_nothing(self):
        write = self._heal(None, None)
        write.assert_not_called()

    def test_command_target_exists(self):
        self.assertTrue(desktop._command_target_exists(
            f'"{ROOT}" --no-browser'))
        self.assertFalse(desktop._command_target_exists(
            '"C:\\neexistuje\\N1GHT-Bot.exe" --no-browser'))


class WindowProcessTests(unittest.TestCase):
    """Regresia 1.1.0/1.1.1: natívny pád okna zabil celú appku
    aj server. Okno preto beží v dcérskom procese."""

    def _run_with_code(self, code):
        child = mock.Mock()
        child.wait.return_value = code
        with mock.patch.object(desktop.subprocess, "Popen",
                               return_value=child):
            return desktop.run_window_process("http://x")

    def test_window_crash_falls_back_to_browser(self):
        self.assertEqual(self._run_with_code(1), "failed")
        self.assertEqual(
            self._run_with_code(desktop.WINDOW_EXIT_FAILED),
            "failed")

    def test_intentional_quit_shuts_down(self):
        self.assertEqual(
            self._run_with_code(desktop.WINDOW_EXIT_QUIT), "quit")

    def test_parent_closing_is_quit_not_crash(self):
        child = mock.Mock()

        def wait():
            desktop._parent_closing = True
            return 1
        child.wait.side_effect = wait
        with mock.patch.object(desktop.subprocess, "Popen",
                               return_value=child):
            self.assertEqual(
                desktop.run_window_process("http://x"), "quit")

    def test_window_start_has_no_icon_kwarg(self):
        # 1.0.0 (fungovala) volala webview.start() bez icon;
        # icon parameter prišiel v 1.1.0 a okno sa neotvorilo.
        seen = {}

        def start(**kwargs):
            seen.update(kwargs)
        module, _ = _fake_webview(start)
        with mock.patch.dict("sys.modules", {"webview": module}), \
                mock.patch.object(desktop, "_MIN_WINDOW_SECONDS", 0):
            desktop.open_window("http://x")
        self.assertEqual(seen, {})


class TrayMenuRegressionTest(unittest.TestCase):
    def test_win32_signatures_and_menu_dedupe(self):
        # Regresia 2.1.2027: pravý klik v tray neukazoval
        # N1GHT Bot / Vypnúť. Handle musia mať 64-bit podpisy
        # a menu sa nesmie otvoriť dvakrát z jedného kliku.
        import inspect
        from n1ght_stream_bot import desktop as d
        src = inspect.getsource(d)
        self.assertIn("_win32_signatures", src)
        self.assertIn("CreatePopupMenu.restype", src)
        self.assertIn("_last_menu_at", src)
        self.assertIn("SetForegroundWindow", src)
        with mock.patch("n1ght_stream_bot.config.load_config",
                        return_value={"app": {"language": "sk"}}):
            self.assertEqual(d._tray_labels(),
                             ("N1GHT Bot", "Vypnúť"))
