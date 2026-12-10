import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.images = []
        self.forms = set()
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "img" and attrs.get("src"):
            self.images.append(attrs["src"])
        if tag == "form" and attrs.get("id"):
            self.forms.add(attrs["id"])

class SiteSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.parser = SiteParser()
        cls.parser.feed(cls.html)

    def test_core_sections_and_chat_controls_exist(self):
        for element_id in ("home", "support", "campus", "contact", "messages", "question", "form"):
            self.assertIn(element_id, self.parser.ids)
        self.assertIn("form", self.parser.forms)

    def test_local_gallery_assets_exist(self):
        self.assertGreaterEqual(len(self.parser.images), 6)
        for image in self.parser.images:
            self.assertTrue((ROOT / image).is_file(), f"Missing gallery asset: {image}")

    def test_safe_text_rendering_is_used(self):
        self.assertIn("body.textContent=text", self.html)
        self.assertNotIn("innerHTML", self.html)

if __name__ == "__main__":
    unittest.main()
