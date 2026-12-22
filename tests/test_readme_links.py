"""Every README (English and translations) links only to files and anchors that exist."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS = [ROOT / "README.md", *sorted((ROOT / "docs" / "i18n").glob("README.*.md"))]
LINK = re.compile(r"(?:\]\(|src=\"|href=\")([^)\"\s]+)")
FENCE = re.compile(r"```.*?```", re.S)


def anchors(text):
    found = set(re.findall(r'<a id="([^"]+)"', text))
    for heading in re.findall(r"^#{1,6} (.+)$", FENCE.sub("", text), re.M):
        found.add(re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-"))
    return found


class ReadmeLinks(unittest.TestCase):
    def test_translations_exist(self):
        self.assertEqual(len(DOCS), 5)

    def test_links_and_anchors_resolve(self):
        for doc in DOCS:
            text = doc.read_text(encoding="utf-8")
            own = anchors(text)
            for target in LINK.findall(FENCE.sub("", text)):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                path, _, frag = target.partition("#")
                with self.subTest(doc=doc.name, target=target):
                    if path:
                        self.assertTrue((doc.parent / path).resolve().exists(), target)
                    elif frag:
                        self.assertIn(frag, own)

    def test_language_bar_links_every_translation(self):
        for doc in DOCS:
            text = doc.read_text(encoding="utf-8")
            for other in DOCS:
                if other != doc:
                    with self.subTest(doc=doc.name, other=other.name):
                        self.assertIn(other.name, text)


if __name__ == "__main__":
    unittest.main()
