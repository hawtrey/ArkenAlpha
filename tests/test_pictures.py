"""A picture may show the account, and no test can read it. So every one is looked at once and its hash is written down here.

    python tests/test_pictures.py    print the list again, after looking at the new ones
"""
import hashlib
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIST = ROOT / "docs/img/SEEN.txt"


def pictures() -> dict[str, str]:
    files = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
    return {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in sorted(files) if re.search(r"\.(png|webp|jpe?g|gif)$", f, re.I) and (ROOT / f).is_file()}


def listing() -> str:
    return "".join(f"{h}  {f}\n" for f, h in pictures().items())


class PicturesTest(unittest.TestCase):
    def test_every_picture_was_looked_at(self):
        self.assertEqual(LIST.read_text(encoding="utf-8"), listing(), "look at the new picture, then run python tests/test_pictures.py")

    def test_the_result_charts_hold_no_amount(self):
        charts = [ROOT / "docs/img/demo-equity.svg", *(ROOT / "docs/img/site").glob("*.svg")]
        self.assertGreater(len(charts), 1)
        for f in charts:
            words = " ".join(re.findall(r"<text[^>]*>([^<]*)<", f.read_text(encoding="utf-8")))
            self.assertNotRegex(words, r"EUR|USD\b(?<!BTCUSD)|[€$]|\d[.,]\d{3}", f.name)


if __name__ == "__main__":
    LIST.write_text(listing(), encoding="utf-8", newline="\n")
    print(f"{len(pictures())} pictures listed")
