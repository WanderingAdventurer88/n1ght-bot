"""Testy navigačných šípok späť/dopredu/domov (1.7.6)."""
import unittest
from pathlib import Path
from unittest import mock

from n1ght_stream_bot import dashboard, i18n

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / "static" / "index.html").read_text(encoding="utf-8")


class NavigationArrowsTest(unittest.TestCase):
    def test_header_has_back_forward_home(self):
        for element_id in ("nav-back", "nav-forward", "nav-home"):
            self.assertIn(f'id="{element_id}"', INDEX)
        self.assertIn('onclick="navBack()"', INDEX)
        self.assertIn('onclick="navForward()"', INDEX)
        self.assertIn('onclick="navHome()"', INDEX)
        # Šípky sú v hlavičke, viditeľné na každej obrazovke.
        header = INDEX.split("</header>")[0]
        self.assertIn("nav-arrows", header)

    def test_history_stack_and_persistence(self):
        self.assertIn("let navHistory=[],navIndex=-1", INDEX)
        self.assertIn("function navBack()", INDEX)
        self.assertIn("function navForward()", INDEX)
        self.assertIn("function navHome(){showTab('prehlad');}", INDEX)
        # História prežije OAuth presmerovanie von a späť.
        self.assertIn("sessionStorage.getItem('n1ght-nav-history')", INDEX)
        self.assertIn("sessionStorage.setItem('n1ght-nav-history'", INDEX)
        # Nový krok odreže vetvu dopredu, duplicitný krok sa nepridáva.
        self.assertIn("navHistory=navHistory.slice(0,navIndex+1)", INDEX)
        self.assertIn("name!==navHistory[navIndex]", INDEX)
        # Tlačidlá sa vypínajú na koncoch histórie.
        self.assertIn("back.disabled=navIndex<=0", INDEX)
        self.assertIn("forward.disabled=navIndex>=navHistory.length-1",
                      INDEX)

    def test_oauth_result_page_has_back_and_home(self):
        with mock.patch.object(dashboard, "load_config",
                               return_value={"app": {"language": "sk"}}):
            page = dashboard._oauth_result_page(True, "OK").decode()
        self.assertIn('href="/#setup"', page)
        self.assertIn('href="/#prehlad"', page)
        self.assertIn("O krok späť", page)
        self.assertIn("Domov na hlavnú obrazovku", page)

    def test_labels_translated_in_all_languages(self):
        for language in ("en", "cs", "de", "pl", "hu", "es", "fr"):
            for label in ("O krok späť", "O krok dopredu",
                          "Domov na hlavnú obrazovku"):
                self.assertNotEqual(i18n.t(label, language), label,
                                    f"{language}: {label}")


if __name__ == "__main__":
    unittest.main()
