"""What must never be in this repository: the source or a build of the EA, or account data."""
import re
import subprocess
import unittest
from datetime import datetime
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


    def test_every_result_names_its_date_costs_and_evidence(self):
        site, readme, chart = ((ROOT / f).read_text(encoding="utf-8") for f in ("docs/index.html", "README.md", "docs/img/demo-equity.svg"))
        day = re.search(r"to (\d+ \w+ \d{4})  \|", chart)
        self.assertIsNotNone(day)
        for name, text in (("page", site), ("README", readme)):
            with self.subTest(name):
                self.assertEqual([datetime.strptime(d, "%d %b %Y") for d in re.findall(r"updated (\d+ \w+ \d{4})\.", text)], [datetime.strptime(day[1], "%d %b %Y")])
                self.assertRegex(text, r"(?i)before swap and commission")
                self.assertIn("losed baskets only", text)
                self.assertRegex(text, r"validation\.md#evidence")
        self.assertRegex(chart, r"(?i)before swap and commission")
        evidence = (ROOT / "docs/validation.md").read_text(encoding="utf-8")
        for label in ("F1", "S1", "S2", "T1"):
            self.assertIn(f"| **{label}** |", evidence)


if __name__ == "__main__":
    unittest.main()
