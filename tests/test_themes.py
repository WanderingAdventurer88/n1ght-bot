"""Témy vzhľadu dashboardu (pripravená aktualizácia)."""
import pathlib
import unittest

from n1ght_stream_bot import dashboard
from n1ght_stream_bot.config import DEFAULT_CONFIG, _merge

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = (ROOT / "static" / "index.html").read_text(encoding="utf-8")


class ThemeTests(unittest.TestCase):
    def test_default_theme(self):
        self.assertEqual(DEFAULT_CONFIG["app"]["theme"], "moderny")

    def test_normalize(self):
        for theme in dashboard.THEMES:
            self.assertEqual(dashboard.normalize_theme(theme), theme)
        self.assertEqual(dashboard.normalize_theme("NEON"), "neon")
        self.assertEqual(dashboard.normalize_theme("neznama"), "moderny")
        self.assertEqual(dashboard.normalize_theme(None), "moderny")

    def test_old_config_merges_theme(self):
        merged = _merge(DEFAULT_CONFIG, {"app": {"language": "en"}})
        self.assertEqual(merged["app"]["theme"], "moderny")
        merged = _merge(DEFAULT_CONFIG, {"app": {"theme": "kokpit"}})
        self.assertEqual(merged["app"]["theme"], "kokpit")

    def test_inject_theme(self):
        html = dashboard._inject_i18n(
            b'<html lang="sk"><!--N1GHT-I18N-->',
            {"app": {"theme": "neon", "language": "sk"}})
        self.assertIn(b'data-theme="neon"', html)
        self.assertIn(b'__N1GHT_THEME__="neon"', html)

    def test_dashboard_has_switcher_and_themes(self):
        # Témy sú len v Nastaveniach, nie v hornej lište.
        self.assertNotIn("theme-select", INDEX)
        for theme in dashboard.THEMES:
            self.assertIn(f'data-theme-option="{theme}"', INDEX)
        for theme in ("neon", "minimal", "kokpit"):
            self.assertIn(f'html[data-theme="{theme}"]', INDEX)
        self.assertIn("/api/theme", INDEX)
        self.assertIn("🎨 Téma vzhľadu", INDEX)


if __name__ == "__main__":
    unittest.main()
