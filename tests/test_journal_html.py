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

    def test_likely_range(self):
        for (won, n), (lo, hi) in {(13, 13): (77.2, 100.0), (5, 10): (23.7, 76.3), (0, 4): (0.0, 49.0)}.items():
            got = journal.likely(won, n)
            self.assertAlmostEqual(got[0], lo, 1)
            self.assertAlmostEqual(got[1], hi, 1)
        page = jh.render(journal.closed_baskets(self.db), journal.summarize, False, likely=journal.likely)
        self.assertIn("Likely between", page)

    def test_open_loss_of_the_ea_journal(self):
        con = sqlite3.connect(self.db)
        if "mae" not in [c[1] for c in con.execute("PRAGMA table_info(baskets)")]:
            con.execute("ALTER TABLE baskets ADD COLUMN mae REAL")
        con.execute("UPDATE baskets SET mae = -77 WHERE id = 1")
        con.commit()
        con.close()
        self.assertIn("-77.00", self.page())
        self.assertNotIn("-77.00", self.page(percent=True))
        self.assertIn("-7.70%", self.page(percent=True))                  # of the 1000 the account had when it opened
        self.assertIn("one basket was 8% of the account down", self.page())

    def test_fills_beside_the_ones_before(self):
        rows = journal.closed_baskets(self.db)
        page = jh.render(rows, journal.summarize, False, fills=[("in", 4, 0.5, 43.0, 14.0)], fills_before=[("in", 30, None, 40.0, None)])
        self.assertIn("Opening before", page)
        self.assertIn("+0.5 pips", page)

    def test_after_exit_only_with_its_figures(self):
        self.assertNotIn("After the exit", self.page())
        con = sqlite3.connect(self.db)
        for name, value in (("after_best", 300), ("after_worst", 120), ("after_end", 80)):
            con.execute(f"ALTER TABLE baskets ADD COLUMN {name} REAL")
            con.execute(f"UPDATE baskets SET {name} = {value} WHERE id = 1")
        con.commit()
        con.close()
        self.assertIn("further in favour in 1 of 1", self.page())
        self.assertIn("+80", self.page())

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
