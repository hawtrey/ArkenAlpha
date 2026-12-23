"""The HTML report: right figures, nothing external, no money in percent mode, no markup from the data."""
import os
import re
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import journal  # noqa: E402
import journal_html as jh  # noqa: E402

COLUMNS = "opened, closed, side, signal, levels, exit_reason, net, equity_after, adopted, hours, orders, lots"
ROWS = [("2026-12-01T10:00:00", "2026-12-01T12:00:00", "BUY", "sweep", 2, "trail", 50.0, 1050.0, 0, 2.0, 2, 0.2),
        ("2026-12-10T10:00:00", "2026-12-10T14:00:00", "SELL", "<b>pin</b>", 5, "trail", -20.0, 1030.0, 0, 4.0, 5, 0.6)]


class ReportTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.db = Path(self.dir.name) / "j.db"
        con = sqlite3.connect(self.db)
        con.executescript(journal.SCHEMA)
        con.executemany(f"INSERT INTO baskets ({COLUMNS}) VALUES ({','.join('?' * 12)})", ROWS)
        con.commit()
        con.close()

    def page(self, days=0, percent=False):
        return jh.render(journal.closed_baskets(self.db, days), journal.summarize, percent)

    def test_figures(self):
        page = self.page()
        self.assertIn("+30.00", page)
        self.assertIn("-20.00", page)
        self.assertIn(">50%<", page)

    def test_percent_mode_shows_no_money(self):
        page = self.page(percent=True)
        self.assertIn("+3.00%", page)
        self.assertNotIn("30.00<", page)
        self.assertNotIn("1050", page)
        self.assertNotIn("1030", page)

    def test_days_limit(self):
        self.assertEqual(len(journal.closed_baskets(self.db, 7)), 1)

    def test_an_old_log_database_is_refreshed_and_the_ea_journal_is_not(self):
        logs = Path(self.dir.name) / "Logs"
        logs.mkdir()
        log = logs / "20261223.log"
        log.touch()
        os.utime(log, (2e9, 2e9))
        self.assertTrue(journal.stale(self.db, logs))
        ea = self.db.with_name(journal.EA_JOURNAL)
        ea.touch()
        self.assertFalse(journal.stale(ea, logs))

    def test_page_is_self_contained_and_escaped(self):
        page = self.page()
        self.assertIsNone(re.search(r"https?://|<script|@import|url\(", page))
        self.assertNotIn("<b>pin</b>", page)
        self.assertIn("&lt;b&gt;pin", page)


if __name__ == "__main__":
    unittest.main()
