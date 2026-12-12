import unittest
from pathlib import Path

from deploy.render_english import render_english


class EnglishDocumentTests(unittest.TestCase):
    def test_root_snapshot_and_language_switch(self):
        template = (Path(__file__).resolve().parents[1] / "index.html").read_text()
        page = render_english(template)
        self.assertIn('<html lang="en">', page)
        self.assertIn('src="../snapshot.js"', page)
        self.assertIn('href="../snapshot.json"', page)
        self.assertIn('const english = true;', page)
        self.assertIn("href='../?view=", page)
        self.assertIn("href='?view=faq&amp;lang=en'", page)
        self.assertNotIn("Chargement de", page)
        self.assertIn("Content-Security-Policy", page)
        with self.assertRaises(ValueError):
            render_english(template.replace("snapshot.js", "renamed.js"))
