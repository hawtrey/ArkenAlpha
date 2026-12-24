"""What must never be in this repository: the source or a build of the EA, or account data."""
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

    def test_amounts_name_their_currency_and_the_euros_behind(self):
        want = {"README.md": r"[+-]\$", "README.es.md": "€", "README.pt-BR.md": r"R\$", "README.ru.md": "₽", "README.zh-CN.md": "¥"}
        for page in [ROOT / "README.md", *(ROOT / "docs/i18n").glob("README.*.md")]:
            head, note = re.findall(r"<h2>([^<]*)</h2><sub>([^<]*)</sub>", page.read_text(encoding="utf-8"))[0]
            self.assertRegex(head, want[page.name])
            if page.name != "README.es.md":
                self.assertRegex(note, r"\d (EUR|欧元)", page.name)


if __name__ == "__main__":
    unittest.main()
