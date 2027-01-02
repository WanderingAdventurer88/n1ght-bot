"""Testy prepínania jazyka SK/EN (dashboard, bot, patch notes)."""
import ast
import html
import json
import re
import unittest
from pathlib import Path

from n1ght_stream_bot import dashboard, i18n, patch_notes
from n1ght_stream_bot.config import DEFAULT_CONFIG, load_config, save_config
from n1ght_stream_bot.locales.en import TRANSLATIONS as EN

ROOT = Path(__file__).resolve().parent.parent


class LanguageConfigTest(unittest.TestCase):
    def test_default_is_english(self):
        # Čerstvo stiahnutá appka štartuje v angličtine,
        # angličtina je prvá v zozname s vlajkami.
        self.assertEqual(i18n.ui_language(DEFAULT_CONFIG), "en")
        self.assertEqual(i18n.bot_language(DEFAULT_CONFIG), "en")
        self.assertEqual(i18n.ui_language({}), "en")
        self.assertEqual(i18n.normalize("fr"), "fr")
        self.assertEqual(i18n.normalize("xx"), "en")
        self.assertEqual(list(i18n.LANGUAGES)[0], "en")
        self.assertIn("🇬🇧", i18n.LANGUAGES["en"])
        self.assertIn("🇸🇰", i18n.LANGUAGES["sk"])
        # Zdrojový jazyk textov ostáva slovenčina.
        self.assertEqual(i18n.SOURCE_LANGUAGE, "sk")
        self.assertEqual(i18n.t("Prehľad", "sk"), "Prehľad")
        self.assertEqual(i18n.t("Prehľad", "en"), "Overview")
        self.assertEqual(i18n.normalize("en-US"), "en")

    def test_bot_language_same_or_separate(self):
        cfg = {"app": {"language": "en", "bot_language": "same"}}
        self.assertEqual(i18n.bot_language(cfg), "en")
        cfg["app"]["bot_language"] = "sk"
        self.assertEqual(i18n.bot_language(cfg), "sk")
        cfg = {"app": {"language": "sk", "bot_language": "en"}}
        self.assertEqual(i18n.ui_language(cfg), "sk")
        self.assertEqual(i18n.bot_language(cfg), "en")

    def test_choice_survives_save_and_load(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            cfg = load_config(path)
            cfg["app"]["language"] = "en"
            cfg["app"]["bot_language"] = "sk"
            save_config(cfg, path)
            loaded = load_config(path)
            self.assertEqual(i18n.ui_language(loaded), "en")
            self.assertEqual(i18n.bot_language(loaded), "sk")
            # Config bez jazyka dostane predvolenú angličtinu.
            path.write_text(json.dumps({"bot_name": "X"}),
                            encoding="utf-8")
            self.assertEqual(i18n.ui_language(load_config(path)), "en")


class TranslateTest(unittest.TestCase):
    def test_missing_translation_falls_back_to_slovak(self):
        self.assertEqual(i18n.t("Tento text preklad nemá", "en"),
                         "Tento text preklad nemá")
        self.assertEqual(i18n.t("Prehľad", "sk"), "Prehľad")
        self.assertEqual(i18n.t("Prehľad", "en"), "Overview")

    def test_template_values(self):
        self.assertEqual(
            i18n.t("Verzia bota: {version}", "en", version="1.2"),
            "Bot version: 1.2")
        # Chýbajúca hodnota nechá zástupný znak, nič nerozbije.
        self.assertIn("{version}",
                      i18n.t("Verzia bota: {version}", "en"))

    def test_translate_message_patterns_and_user_text(self):
        self.assertEqual(
            i18n.translate_message("Verzia bota: 1.1.0", "en"),
            "Bot version: 1.1.0")
        # Vlastný text používateľa sa nemení.
        self.assertEqual(
            i18n.translate_message("Moja vlastná správa", "en"),
            "Moja vlastná správa")
        self.assertEqual(i18n.translate_message("Prehľad", "sk"),
                         "Prehľad")


class DictionaryCompletenessTest(unittest.TestCase):
    def test_no_empty_translations(self):
        empty = [key for key, value in EN.items() if not value.strip()]
        self.assertEqual(empty, [])

    def test_dashboard_ui_strings_covered(self):
        source = (ROOT / "static" / "index.html").read_text(
            encoding="utf-8")
        body = source[source.find("<body>"):]
        markup = body[:body.find("<script>")]
        texts = set()
        for raw in re.findall(r">([^<>]+)<", markup):
            text = re.sub(r"\s+", " ", html.unescape(raw)).strip()
            if text:
                texts.add(text)
        for attr in ("placeholder", "title", "aria-label", "alt"):
            for raw in re.findall(attr + r'="([^"]+)"', markup):
                texts.add(html.unescape(raw).strip())
        missing = sorted(text for text in texts if text not in EN)
        self.assertEqual(missing, [])

    def test_bot_template_literals_covered(self):
        modules = ("features", "giveaway", "greetings", "bot",
                   "discord_module", "clips", "sound_alerts", "engine")
        missing = []
        for name in modules:
            tree = ast.parse((ROOT / "n1ght_stream_bot"
                              / f"{name}.py").read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if (isinstance(node, ast.Call)
                        and isinstance(node.func, ast.Attribute)
                        and node.func.attr == "t" and node.args
                        and isinstance(node.args[0], ast.Constant)
                        and isinstance(node.args[0].value, str)
                        and node.args[0].value not in EN):
                    missing.append((name, node.args[0].value))
        self.assertEqual(missing, [])

    def test_patch_notes_covered_and_translated(self):
        for entry in patch_notes.PATCH_NOTES:
            for key, label in patch_notes.CATEGORIES:
                self.assertIn(label, EN)
                for item in entry.get(key) or []:
                    self.assertIn(item, EN)
        cfg = {"app": {"language": "en",
                       "seen_patch_notes_version": "2026.12.31.2"}}
        state = patch_notes.state(cfg, has_existing_data=True)
        self.assertTrue(state["show"])
        labels = [c["label"] for e in state["notes"]
                  for c in e["categories"]]
        self.assertIn("✨ Added", labels)
        items = [i for e in state["notes"] for c in e["categories"]
                 for i in c["items"]]
        self.assertTrue(any("language" in i.lower() for i in items))


class DashboardInjectionTest(unittest.TestCase):
    def test_inject_i18n(self):
        page = b"<head><!--N1GHT-I18N--></head>"
        cfg = {"app": {"language": "en", "bot_language": "same"}}
        out = dashboard._inject_i18n(page, cfg).decode()
        self.assertIn("window.__N1GHT_I18N__", out)
        self.assertIn('"language": "en"', out)
        self.assertIn("Overview", out)
        # Bez značky sa stránka nemení.
        self.assertEqual(dashboard._inject_i18n(b"<head></head>", cfg),
                         b"<head></head>")

    def test_translate_payload_only_user_visible_keys(self):
        data = {"message": "Uložené ✅", "name": "Uložené ✅",
                "nested": [{"label": "Prehľad"}]}
        out = dashboard._translate_payload(data, "en")
        self.assertEqual(out["message"], "Saved ✅")
        self.assertEqual(out["name"], "Uložené ✅")  # dáta sa neprekladajú
        self.assertEqual(out["nested"][0]["label"], "Overview")
        self.assertEqual(dashboard._translate_payload(data, "sk"), data)


class BundledDictionaryTest(unittest.TestCase):
    """Regresia 1.1.0-1.1.3: slovník chýbal v .exe.

    i18n načítaval locales dynamicky cez import_module, čo
    PyInstaller nevidí, takže v zabalenej appke bol slovník
    prázdny a prepnutie do angličtiny nič nespravilo.
    """

    def test_i18n_imports_dictionary_statically(self):
        source = (ROOT / "n1ght_stream_bot" / "i18n.py").read_text(
            encoding="utf-8")
        self.assertNotIn("import_module(", source)
        self.assertIn("from .locales import en", source)
        self.assertIn("from .locales import cs", source)
        self.assertIn("from .locales import de", source)
        self.assertIn("from .locales import pl", source)
        self.assertIn("from .locales import hu", source)
        self.assertIn("from .locales import es", source)
        self.assertIn("from .locales import fr", source)
        self.assertGreater(len(i18n.translations("en")), 1000)

    def test_spec_bundles_locales(self):
        spec = (ROOT / "n1ght-bot.spec").read_text(encoding="utf-8")
        self.assertIn("n1ght_stream_bot.locales.en", spec)


class NewLanguagesTest(unittest.TestCase):
    def test_czech_and_german(self):
        for code in ("cs", "de"):
            self.assertIn(code, i18n.LANGUAGES)
            self.assertGreater(len(i18n.translations(code)), 1000)
            cfg = {"app": {"language": code, "bot_language": "same"}}
            self.assertEqual(i18n.ui_language(cfg), code)
            self.assertEqual(i18n.bot_language(cfg), code)
        self.assertEqual(i18n.t("Nastavenia", "cs"), "Nastavení")
        self.assertEqual(i18n.t("Nastavenia", "de"), "Einstellungen")
        # Rovnaké kľúče ako angličtina.
        from n1ght_stream_bot.locales.cs import TRANSLATIONS as CS
        from n1ght_stream_bot.locales.de import TRANSLATIONS as DE
        self.assertEqual(set(CS), set(EN))
        self.assertEqual(set(DE), set(EN))

    def test_polish_and_hungarian(self):
        for code in ("pl", "hu"):
            self.assertIn(code, i18n.LANGUAGES)
            self.assertGreater(len(i18n.translations(code)), 1000)
            cfg = {"app": {"language": code, "bot_language": "same"}}
            self.assertEqual(i18n.ui_language(cfg), code)
            self.assertEqual(i18n.bot_language(cfg), code)
        self.assertEqual(i18n.normalize("pl-PL"), "pl")
        self.assertEqual(i18n.normalize("hu_HU"), "hu")
        self.assertEqual(i18n.t("Nastavenia", "pl"), "Ustawienia")
        self.assertEqual(i18n.t("Nastavenia", "hu"), "Beállítások")
        self.assertEqual(i18n.t("Prehľad", "pl"), "Przegląd")
        self.assertEqual(i18n.t("Prehľad", "hu"), "Áttekintés")
        # Rovnaké kľúče (aj poradie) ako čeština/nemčina, žiadne
        # prázdne preklady a zástupné znaky sedia so zdrojom.
        from n1ght_stream_bot.locales.cs import TRANSLATIONS as CS
        from n1ght_stream_bot.locales.hu import TRANSLATIONS as HU
        from n1ght_stream_bot.locales.pl import TRANSLATIONS as PL
        self.assertEqual(list(PL), list(CS))
        self.assertEqual(list(HU), list(CS))
        for dictionary in (PL, HU):
            self.assertEqual(
                [k for k, v in dictionary.items() if not v.strip()], [])
            for key, value in dictionary.items():
                self.assertEqual(
                    sorted(re.findall(r"\{[A-Za-z_][A-Za-z0-9_]*\}", key)),
                    sorted(re.findall(r"\{[A-Za-z_][A-Za-z0-9_]*\}",
                                      value)),
                    key)
        # Šablóna s hodnotami a hotová správa v chate.
        self.assertEqual(
            i18n.t("Verzia bota: {version}", "pl", version="1.3.0"),
            "Wersja bota: 1.3.0")
        self.assertEqual(
            i18n.translate_message("Verzia bota: 1.3.0", "hu"),
            "Bot verzió: 1.3.0")
        # Kvíz: 40 otázok v každom jazyku, odpovede fungujú aj
        # bez diakritiky.
        from n1ght_stream_bot import quiz
        for code in ("pl", "hu"):
            questions = quiz.questions_for(code)
            self.assertEqual(len(questions), 40)
            for question, answers in questions:
                self.assertTrue(question.strip())
                self.assertTrue(answers)
                self.assertTrue(quiz.is_correct(answers[0], answers))
        self.assertTrue(quiz.is_correct(
            "Paryz", quiz.questions_for("pl")[1][1]))
        self.assertTrue(quiz.is_correct(
            "Parizs", quiz.questions_for("hu")[1][1]))
        self.assertTrue(quiz.is_correct(
            "pletwal blekitny", quiz.questions_for("pl")[9][1]))

    def test_settings_category_and_new_themes(self):
        index = (ROOT / "static" / "index.html").read_text(
            encoding="utf-8")
        self.assertIn('data-tab="nastavenia"', index)
        self.assertIn('id="panel-nastavenia"', index)
        self.assertIn("Pripojenie platforiem", index)
        for theme in ("ocean", "les", "zapad", "retro"):
            self.assertIn(f'data-theme-option="{theme}"', index)
            self.assertIn(f'html[data-theme="{theme}"]', index)
            self.assertEqual(dashboard.normalize_theme(theme), theme)
        self.assertEqual(len(dashboard.THEMES), 10)


if __name__ == "__main__":
    unittest.main()


class SpanishFrenchTest(unittest.TestCase):
    def test_spanish_and_french(self):
        from n1ght_stream_bot import quiz
        from n1ght_stream_bot.locales.cs import TRANSLATIONS as CS
        from n1ght_stream_bot.locales.es import TRANSLATIONS as ES
        from n1ght_stream_bot.locales.fr import TRANSLATIONS as FR
        for code, dictionary in (("es", ES), ("fr", FR)):
            self.assertIn(code, i18n.LANGUAGES)
            self.assertGreater(len(i18n.translations(code)), 1000)
            self.assertEqual(list(dictionary), list(CS))
            self.assertEqual(
                [k for k, v in dictionary.items() if not v.strip()], [])
            questions = quiz.questions_for(code)
            self.assertEqual(len(questions), 40)
            for question, answers in questions:
                self.assertTrue(question.strip())
                self.assertTrue(quiz.is_correct(answers[0], answers))
        self.assertEqual(i18n.normalize("es-ES"), "es")
        self.assertEqual(i18n.normalize("fr_FR"), "fr")
        self.assertEqual(i18n.t("Nastavenia", "es"), "Ajustes")
        self.assertEqual(i18n.t("Nastavenia", "fr"), "Réglages")

class HeaderAndInstallerLanguageTest(unittest.TestCase):
    def test_header_clean_language_right_with_flags(self):
        page = (ROOT / "static" / "index.html").read_text(
            encoding="utf-8")
        header = page[page.index("<header>"):page.index("</header>")]
        # Preč text o ovládaní aj výber témy z hornej lišty.
        self.assertNotIn("ovládanie pre Kick", header)
        self.assertNotIn("theme-select", page)
        # Jazyk vpravo, za stavom, angličtina prvá s vlajkou.
        self.assertLess(header.index('id="header-status"'),
                        header.index('id="lang-select"'))
        self.assertLess(header.index('value="en"'),
                        header.index('value="sk"'))
        self.assertIn("🇬🇧 English", header)
        self.assertIn("🇸🇰 Slovenčina", header)
        # Témy ostávajú v Nastaveniach.
        self.assertIn("data-theme-option", page)

    def test_installer_language_choice_saved(self):
        import tempfile
        from n1ght_stream_bot import installer
        self.assertEqual(installer.INSTALL_LANGUAGES[0],
                         ("en", "🇬🇧 English"))
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            installer.write_language_choice(folder, "sk")
            data = json.loads((folder / "config.json").read_text(
                encoding="utf-8"))
            self.assertEqual(data["app"]["language"], "sk")
            # Existujúce nastavenia sa zachovajú.
            data["bot_name"] = "X"
            (folder / "config.json").write_text(
                json.dumps(data), encoding="utf-8")
            installer.write_language_choice(folder, "de")
            data = json.loads((folder / "config.json").read_text(
                encoding="utf-8"))
            self.assertEqual(data["app"]["language"], "de")
            self.assertEqual(data["bot_name"], "X")
            installer.write_language_choice(folder, "xx")
            data = json.loads((folder / "config.json").read_text(
                encoding="utf-8"))
            self.assertEqual(data["app"]["language"], "en")

