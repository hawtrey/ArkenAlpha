"""What must never be in this repository: the source or a build of the EA, account data, money beside a percentage."""
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN = re.compile(r"\.(mq[45h]|mqh|ex[45]|zip|rar|7z|sqlite|db|log|set)$", re.I)


class PublicContentTest(unittest.TestCase):
    def test_no_source_build_or_account_file(self):
        files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
        self.assertGreater(len(files), 20)
        self.assertEqual([f for f in files if FORBIDDEN.search(f)], [])

    def test_results_are_percent_only(self):
        for page in [ROOT / "README.md", *(ROOT / "docs/i18n").glob("README.*.md")]:
            headline = re.findall(r"<h2>([^<]*)</h2>", page.read_text(encoding="utf-8"))
            self.assertEqual(len(headline), 4, page.name)
            money = [h for h in headline[:3] if re.search(r"EUR|USD|€|欧元", h)]          # the fourth cell is the price
            self.assertEqual(money, [], page.name)


if __name__ == "__main__":
    unittest.main()
