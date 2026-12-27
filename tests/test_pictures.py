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


def size(raw: bytes) -> tuple[int, int]:
    """Width and height from the first bytes of a WebP or PNG file, or from the view box of an SVG."""
    if raw[:4] == b"\x89PNG":
        return int.from_bytes(raw[16:20]), int.from_bytes(raw[20:24])
    if raw[8:12] == b"WEBP" and raw[12:16] == b"VP8X":
        return int.from_bytes(raw[24:27], "little") + 1, int.from_bytes(raw[27:30], "little") + 1
    if raw[8:12] == b"WEBP" and raw[12:16] == b"VP8L":
        bits = int.from_bytes(raw[21:25], "little")
        return (bits & 0x3FFF) + 1, (bits >> 14 & 0x3FFF) + 1
    if raw[8:12] == b"WEBP":
        return int.from_bytes(raw[26:28], "little") & 0x3FFF, int.from_bytes(raw[28:30], "little") & 0x3FFF
    box = re.search(rb'viewBox="0 0 (\d+) (\d+)"', raw)
    assert box, "unknown picture"
    return int(box[1]), int(box[2])


class PicturesTest(unittest.TestCase):
    def test_the_page_reserves_the_right_room(self):
        """Width and height beside each picture have its real shape, so nothing jumps while it loads, and it says what it shows."""
        page = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        tags = re.findall(r'<(img|source) ([^>]*(?:src|srcset)="(img/[^"]+)"[^>]*)>', page)
        self.assertGreater(len(tags), 6)
        for kind, tag, name in tags:
            with self.subTest(name):
                w, h = (int(re.search(rf'\b{side}="(\d+)"', tag)[1]) for side in ("width", "height"))
                real = size((ROOT / "docs" / name).read_bytes())
                self.assertAlmostEqual(w / h, real[0] / real[1], delta=0.02)
                if kind == "img" and "logo" not in name:
                    self.assertRegex(tag, r'alt="[^"]{20,}"')


    def test_every_picture_was_looked_at(self):
        self.assertEqual(LIST.read_text(encoding="utf-8"), listing(), "look at the new picture, then run python tests/test_pictures.py")

    def test_the_result_charts_hold_no_amount(self):
        charts = [*(ROOT / "docs/img").glob("*.svg"), *(ROOT / "docs/img/site").glob("*.svg")]
        self.assertGreater(len(charts), 1)
        for f in charts:
            words = " ".join(re.findall(r"<text[^>]*>([^<]*)<", f.read_text(encoding="utf-8")))
            self.assertNotRegex(words, r"EUR|USD\b(?<!BTCUSD)|[€$]|\d[.,]\d{3}", f.name)


if __name__ == "__main__":
    LIST.write_text(listing(), encoding="utf-8", newline="\n")
    print(f"{len(pictures())} pictures listed")
