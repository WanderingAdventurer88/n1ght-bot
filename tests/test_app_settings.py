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

    def test_tray_failure_keeps_window_open(self):
        module, window = _fake_webview(lambda **k: None)
        with mock.patch.dict("sys.modules", {"webview": module}), \
                mock.patch.object(desktop, "_MIN_WINDOW_SECONDS", 0), \
                mock.patch.object(desktop, "_start_tray",
                                  return_value=False):
            self.assertTrue(desktop.open_window(
                "http://x", minimize_to_tray=True))
            closing = window.events.closing.handlers[0]
            self.assertFalse(closing())  # X okno nezavrie, nezmizne
            self.assertFalse(window.hidden)
