import re
import sqlite3
import sys
import tempfile
import unittest
from collections import Counter
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import journal  # noqa: E402
import mtlog  # noqa: E402

SAMPLE = "\n".join([
    "CN\t0\t10:14:57.771\tArkenAlpha (BTCUSD,M15)\t[SIGNAL] SELL | bid 100 ask 112 spread 12.0 pips | swept 10-bar high 101, depth 0.3x, close 40%",
    "EN\t0\t10:14:58.119\tArkenAlpha (BTCUSD,M15)\t[FILL  ] SELL 0.30 @ 46884.97 | #1",
    "QK\t0\t11:03:40.622\tArkenAlpha (BTCUSD,M15)\t[GRID  ] L2/31 SELL | 389.7 pips from 1 (step 376) | lot 0.40",
    "KH\t0\t12:09:07.380\tArkenAlpha (BTCUSD,M15)\t[EXIT  ] stealth trail | ask 1 >= 2 | 2 orders 0.70 lots | net +33.95 EUR | equity 7224.43",
    "HE\t0\t13:44:57.954\tArkenAlpha (BTCUSD,M15)\t[SIGNAL] BUY | bid 1 ask 2 | pullback in uptrend | uptrend, leg down 2.3 ATR",
    "EN\t0\t13:44:58.119\tArkenAlpha (BTCUSD,M15)\t[FILL  ] BUY 0.30 @ 46534.59 | #2",
    "KH\t0\t14:09:07.380\tArkenAlpha (BTCUSD,M15)\t[EXIT  ] stealth trail | bid 1 <= 2 | 1 orders 0.30 lots | net -12.50 EUR | equity 7211.93",
])


class JournalTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        logs = Path(self.tmp.name)
        (logs / "20261220.log").write_text(SAMPLE, encoding="utf-16")

    def tearDown(self):
        self.tmp.cleanup()

    def test_parse_line(self):
        ev = mtlog.parse_line(SAMPLE.splitlines()[1], datetime(2026, 12, 20))
        self.assertEqual((ev.tag, ev.ts.hour), ("FILL", 10))

    def test_baskets(self):
        baskets = journal.build_baskets(mtlog.iter_events(Path(self.tmp.name), journal.TAGS))
        self.assertEqual(len(baskets), 2)
        self.assertEqual((baskets[0].signal, baskets[0].levels, baskets[0].net), ("sweep", 2, 33.95))
        self.assertEqual((baskets[1].signal, baskets[1].side, baskets[1].net), ("pullback", "BUY", -12.5))

    def test_report(self):
        db = Path(self.tmp.name) / "j.db"
        self.assertEqual(journal.ingest(Path(self.tmp.name), db), 2)
        self.assertIn("win rate **50.0%**", journal.report(db))
        sqlite3.connect(db).close()


if __name__ == "__main__":
    unittest.main()


class ImportTest(unittest.TestCase):
    def test_what_was_left_out_is_counted(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "20261220.log").write_text(SAMPLE + "\nCN\t0\t10:14:57.771\tOther (EURUSD,M5)\tno tag\nhalf a li", encoding="utf-16")
            (Path(d) / "20261221.log").write_bytes(b"\x81\x8d\x90")
            seen = Counter()
            n = len(list(mtlog.iter_events(Path(d), None, seen)))
        self.assertEqual((seen["files"], seen["events"], seen["other"], seen["encoding"]), (2, n, 1, 1))
        self.assertEqual(seen["lines"], seen["events"] + seen["other"] + seen["broken"])
        self.assertIn("unknown encoding", mtlog.reading(seen))

    def test_the_interval_and_the_days_without_a_log(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertNotIn("Experts log", journal.coverage(Path(d), date(2026, 12, 20), date(2026, 12, 22)))
            for day in (20, 22):
                (Path(d) / f"202612{day}.log").touch()
            text = journal.coverage(Path(d), date(2026, 12, 20), date(2026, 12, 22))
            self.assertIn("20 Dec 2026 to 22 Dec 2026, 3 days", text)
            self.assertIn("1 without an Experts log: 21 Dec.", text)


@unittest.skipUnless((Path(__file__).resolve().parents[1] / "Experts").is_dir(), "needs the source of the EA")
class MigrationTest(unittest.TestCase):
    """The statements of the EA itself, on a journal of the first version, twice in a row."""
    MODULES = Path(__file__).resolve().parents[1] / "Experts/ArkenAlpha/Modules"

    def upgrade(self, con):
        made = 0
        for name in ("Journal.mqh", "Fills.mqh", "After.mqh"):
            text = (self.MODULES / name).read_text(encoding="utf-8-sig")
            for call in re.finditer(r'JExec\(("CREATE TABLE.*?")\);|JAddColumn\("(\w+)", "(\w+)"(?:, "(\w+)")?\)', text, re.S):
                if call[1]:
                    con.execute("".join(re.findall(r'"([^"]*)"', call[1])))
                    continue
                table = call[4] or "baskets"
                if not con.execute(f"SELECT COUNT(*) FROM pragma_table_info('{table}') WHERE name=?", (call[2],)).fetchone()[0]:
                    con.execute(f"ALTER TABLE {table} ADD COLUMN {call[2]} {call[3]}")
                    made += 1
        con.commit()
        return made

    def test_twice_keeps_every_closed_basket(self):
        con = sqlite3.connect(":memory:")
        con.execute("CREATE TABLE baskets(id INTEGER PRIMARY KEY AUTOINCREMENT, opened TEXT, closed TEXT, side TEXT, signal TEXT, first_lot REAL, entry REAL, levels INTEGER, orders INTEGER, lots REAL,"
                    "exit_reason TEXT, net REAL, equity_after REAL, adopted INTEGER, hours REAL, mae REAL, detail TEXT, status TEXT)")
        con.executemany("INSERT INTO baskets(opened, closed, side, net, status) VALUES(?, ?, 'BUY', ?, ?)", [("a", "b", 5.0, "closed"), ("c", "d", -2.0, "closed"), ("e", None, None, "open")])
        before = con.execute("SELECT id, opened, closed, side, net, status FROM baskets").fetchall()
        self.assertEqual(self.upgrade(con), 7)
        con.execute("UPDATE baskets SET net_settled = 4.5, pos_ids = '1,2' WHERE id = 1")
        self.assertEqual(self.upgrade(con), 0)
        self.assertEqual(con.execute("SELECT id, opened, closed, side, net, status FROM baskets").fetchall(), before)
        self.assertEqual(con.execute("SELECT net_settled, pos_ids, after_end FROM baskets WHERE id = 1").fetchone(), (4.5, "1,2", None))
        con.close()


class EaDatabaseTest(unittest.TestCase):
    def test_partial_settlement_coverage_is_separate_from_estimates(self):
        with tempfile.TemporaryDirectory() as d:
            db = Path(d) / "report.db"
            journal.ingest(Path(d), db)
            con = sqlite3.connect(db)
            con.execute("ALTER TABLE baskets ADD COLUMN net_settled REAL")
            con.executemany("INSERT INTO baskets(opened, closed, levels, net, net_settled, adopted, hours) "
                            "VALUES('2026-01-05','2026-01-06',1,?,?,0,1)", [(6, 0), (3, None), (2, -1)])
            con.commit()
            con.close()
            text = journal.report(db)
            self.assertIn("Estimated net **+11.00**", text)
            self.assertIn("Settled net **-1.00** (2/3 baskets)", text)
            self.assertIn("| +6.00 | +0.00 |", text)
            self.assertIn("| +3.00 | Pending |", text)

    def test_report_ignores_open_rows(self):
        with tempfile.TemporaryDirectory() as d:
            db = Path(d) / "gp_journal.sqlite"
            con = sqlite3.connect(db)
            con.execute("CREATE TABLE baskets(id INTEGER PRIMARY KEY, opened TEXT, closed TEXT, side TEXT, signal TEXT, first_lot REAL,"
                        " entry REAL, levels INTEGER, orders INTEGER, lots REAL, exit_reason TEXT, net REAL, equity_after REAL,"
                        " adopted INTEGER, hours REAL, mae REAL, detail TEXT, status TEXT)")
            con.execute("INSERT INTO baskets(opened, closed, side, signal, levels, orders, lots, exit_reason, net, adopted, hours, status)"
                        " VALUES('2026-12-21T10:00:00','2026-12-21T12:00:00','BUY','sweep',2,2,0.7,'stealth trail',25.5,0,2,'closed')")
            con.execute("INSERT INTO baskets(opened, side, signal, levels, status) VALUES('2026-12-21T13:00:00','SELL','sweep',1,'open')")
            con.commit()
            con.close()
            with self.assertRaisesRegex(ValueError, "Refusing"):
                journal.ingest(Path(d), db)
            text = journal.report(db)
            self.assertIn("25.5", text)
            self.assertNotIn("-0.0", text)
