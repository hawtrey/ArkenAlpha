"""The product page: every file it names exists, nothing comes from another server, and the demo figures say so."""
import re
import unittest
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"
SITE = "https://hawtrey.github.io/ArkenAlpha/"          # where GitHub Pages serves the folder docs
PAGE = (DOCS / "index.html").read_text(encoding="utf-8")


class SiteTest(unittest.TestCase):
    def test_every_file_and_anchor_exists(self):
        for name in re.findall(r'(?:src|srcset|content)="(img/[^"]+)"', PAGE.replace(SITE, "")) + re.findall(r'<link[^>]+href="([^"]+)"', PAGE.replace(f'href="{SITE}"', "")):
            self.assertTrue((DOCS / name).is_file(), name)
        for anchor in re.findall(r'href="#([^"]+)"', PAGE):
            self.assertIn(f'id="{anchor}"', PAGE)

    def test_nothing_is_loaded_from_elsewhere(self):
        self.assertEqual(re.findall(r'(?:src|srcset)="https?:[^"]+"|<script|<iframe|@import', PAGE + (DOCS / "site.css").read_text(encoding="utf-8")), [])

    def test_the_results_name_the_demo_account(self):
        results = PAGE[PAGE.index('id="results"'):PAGE.index('id="basket"')]
        self.assertIn("on a demo account", results)
        self.assertIn("Past results do not guarantee future results", results)

    def test_the_first_message_holds_the_line_of_the_eula(self):
        line = re.search(r"I accept the ArkenAlpha EULA\..*No refunds\.", (DOCS.parent / "EULA.md").read_text(encoding="utf-8"))
        self.assertIsNotNone(line)
        self.assertIn(line.group(), PAGE)

    def test_the_figures_match_the_readme(self):
        readme = (DOCS.parent / "README.md").read_text(encoding="utf-8")
        cells = r"<h2>[^<]*</h2><sub>[^<]*</sub>"
        self.assertEqual(re.findall(cells, PAGE), re.findall(cells, readme)[:3])


    def test_the_keyboard_goes_through_the_page_in_the_order_it_is_read(self):
        self.assertNotIn("tabindex", PAGE)
        at = [PAGE.index(x) for x in ('class="skip"', 'href="#results">Results', 'class="button"', 'id="basket"', 'id="keys"', 'id="plans"', 'class="msg"', "<summary>")]
        self.assertEqual(at, sorted(at))
        css = (DOCS / "site.css").read_text(encoding="utf-8")
        self.assertIn("a:focus-visible, summary:focus-visible { outline", css)
        self.assertNotRegex(css, r"outline:\s*(0|none)|\border:\s*-?\d")

    def test_the_drawing_is_also_told_in_words(self):
        self.assertEqual(PAGE.count('aria-describedby="steps"'), 2)
        steps = PAGE[PAGE.index('id="steps"'):PAGE.index("</ol>", PAGE.index('id="steps"'))]
        self.assertEqual(steps.count("<h3>"), 4)

    def test_what_to_check_stands_before_the_price(self):
        self.assertLess(PAGE.index("Check these four before you buy"), PAGE.index('class="price"'))


if __name__ == "__main__":
    unittest.main()
