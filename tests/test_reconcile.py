import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import reconcile  # noqa: E402


def deal(ticket, position, type_, entry, profit=0.0, commission=0.0, swap=0.0, fee=0.0, volume=1, time=""):
    return {"ticket": ticket, "position": position, "type": type_, "entry": entry, "time": time,
            "volume": volume, "profit": profit, "commission": commission, "swap": swap, "fee": fee}


D1, D2 = "2026.01.05", "2026.01.06"
# Position 10: buy 1.0 on D1, partial exit 0.4 on D1, rest 0.6 on D2 after an overnight swap and a fee.
POS10 = [deal(101, "10", "buy", "in", commission=-3.00, volume="1.0", time=D1 + " 10:00"),
         deal(102, "10", "sell", "out", profit=20.00, commission=-1.20, volume="0.4", time=D1 + " 15:00"),
         deal(103, "10", "sell", "out", profit=30.00, commission=-1.80, swap=-2.50, fee=-0.50, volume="0.6", time=D2 + " 09:00")]
# Position 11: sell 0.5 opened while 10 is open, closed in one deal on D2.
POS11 = [deal(111, "11", "sell", "in", commission=-1.50, volume="0.5", time=D1 + " 11:00"),
         deal(112, "11", "buy", "out", profit=-8.00, commission=-1.50, swap=-1.00, volume="0.5", time=D2 + " 10:00")]
# Hand model of Positions.mqh:UpdateDailyHistoryCache (not a test of MQL5): every exit deal takes the position's
# whole commission and DEAL_FEE is left out. D1 rebuild: 20 - 4.20 = 15.80. D2 rebuild: deal 103 = 30 - 6.00 - 2.50 = 21.50,
# deal 112 = -8 - 3.00 - 1.00 = -12.00, so dayProfit(D2) = 9.50; deal 102 is recomputed as 20 - 6.00 = 14.00.
EA_DAY_PROFIT = {D1: 15.80, D2: 9.50}
EA_TOTAL_AFTER_D2 = 14.00 + 21.50 - 12.00


class SettleTest(unittest.TestCase):
    def test_commission_counts_once_with_partial_exits(self):
        deals = [deal(1, "10", "buy", "in", commission=-1.0),
                 deal(2, "10", "sell", "out", profit=5.0, commission=-0.5, volume='0.4'),
                 deal(3, "10", "sell", "out", profit=7.0, commission=-0.5, volume='0.6')]
        self.assertEqual(reconcile.settle(deals)["10"], {"net": 10.0, "closed": True, "deals": 3})

    def test_duplicate_deals_and_balance_are_ignored(self):
        deals = [deal(1, "10", "buy", "in"), deal(2, "10", "sell", "out", profit=4.0), deal(2, "10", "sell", "out", profit=4.0),
                 deal(9, "0", "balance", "in", profit=1000.0)]
        res = reconcile.settle(deals)
        self.assertEqual(res["10"]["net"], 4.0)
        self.assertNotIn("0", res)

    def test_partial_exit_and_duplicate_do_not_close_position(self):
        entry = deal(1, "10", "buy", "in", volume="1.0")
        partial = deal(2, "10", "sell", "out", volume="0.4", profit=4)
        trades = [entry, partial, partial]
        self.assertEqual(reconcile.settle(trades)["10"], {"net": 4.0, "closed": False, "deals": 2})
        trades.append(deal(3, "10", "sell", "out_by", volume="0.6"))
        self.assertTrue(reconcile.settle(trades)["10"]["closed"])

    def test_short_position_exact_decimal_volume(self):
        trades = [deal(1, "10", "sell", "in", volume="0.3"),
                  deal(2, "10", "buy", "out", volume="0.1"),
                  deal(3, "10", "buy", "out", volume="0.2")]
        self.assertTrue(reconcile.settle(trades[::-1])["10"]["closed"])

    def test_incomplete_or_invalid_volume_never_confirms_close(self):
        for v in (None, "", 0, -1, "bad", "NaN", "Infinity", 1.1):
            with self.subTest(volume=v):
                trades = [deal(1, "10", "buy", "in"), deal(2, "10", "sell", "out", volume=v)]
                self.assertFalse(reconcile.settle(trades)["10"]["closed"])
        self.assertFalse(reconcile.settle([deal(1, "10", "sell", "out")])["10"]["closed"])

    def test_reversal_and_malformed_lots_are_unconfirmed(self):
        for entry, volume in (("inout", "10"), ("out", "1_0")):
            trades = [deal(1, "10", "buy", "in", volume=10), deal(2, "10", "sell", entry, volume=volume)]
            self.assertFalse(reconcile.settle(trades)["10"]["closed"])

    def test_open_position_is_not_closed(self):
        self.assertFalse(reconcile.settle([deal(1, "10", "buy", "in")])["10"]["closed"])


class DailyAccountingTest(unittest.TestCase):
    """Hand-calculated amounts; cash = sum of deals per day, accrual = confirmed position net on its last deal's day."""

    def test_invalid_server_time_rejects_daily_summary(self):
        for stamp in ("", None, "2026.02.29 09:00", "2026.01.05 24:00", "2026.01.05 garbage"):
            with self.subTest(stamp=stamp), self.assertRaisesRegex(ValueError, "ticket 101"):
                reconcile.by_day([dict(POS10[0], time=stamp)])

    def test_daily_bar_boundaries_override_midnight(self):
        bars = [D1 + " 01:00", D2 + " 01:00"]
        trades = [dict(POS10[0], time=D2 + " 00:59:59"), dict(POS10[1], time=D2 + " 01:00")]
        self.assertEqual(reconcile.by_day(trades, bars), {D1: {"cash": -3.0, "accrual": 0.0},
                                                         D2: {"cash": 18.8, "accrual": 0.0}})
        for invalid in ([], bars[::-1], bars[1:]):
            with self.assertRaises(ValueError):
                reconcile.by_day(trades, invalid)

    def test_server_midnight_with_milliseconds(self):
        trades = [dict(POS10[0], time=D1 + " 23:59:59.999"), dict(POS10[1], time=D2 + " 00:00:00")]
        self.assertEqual(reconcile.by_day(trades), {D1: {"cash": -3.0, "accrual": 0.0},
                                                    D2: {"cash": 18.8, "accrual": 0.0}})

    def test_partial_exits_on_two_days(self):
        # net = -3.00 + 20.00 - 1.20 + 30.00 - 1.80 - 2.50 - 0.50 = 41.00
        self.assertEqual(reconcile.settle(POS10)["10"], {"net": 41.0, "closed": True, "deals": 3})
        self.assertEqual(reconcile.by_day(POS10), {D1: {"cash": 15.80, "accrual": 0.0},    # -3.00 + 20.00 - 1.20
                                                   D2: {"cash": 25.20, "accrual": 41.0}})  # 30 - 1.80 - 2.50 - 0.50

    def test_second_simultaneous_position(self):
        deals = sorted(POS10 + POS11, key=lambda d: d["time"])
        settled = reconcile.settle(deals)
        self.assertEqual(settled["11"], {"net": -12.0, "closed": True, "deals": 2})  # -1.50 - 8.00 - 1.50 - 1.00
        days = reconcile.by_day(deals)
        self.assertEqual(days, {D1: {"cash": 14.30, "accrual": 0.0},    # 15.80 - 1.50
                                D2: {"cash": 14.70, "accrual": 29.0}})  # 25.20 - 10.50 ; 41.00 - 12.00
        self.assertAlmostEqual(sum(v["cash"] for v in days.values()), sum(v["accrual"] for v in days.values()))

    def test_ea_model_differs_from_both_bases(self):
        days = reconcile.by_day(POS10 + POS11)
        # 29.00 - 23.50 = 5.50: commission 6.00 of position 10 counted twice, fee 0.50 omitted
        self.assertAlmostEqual(sum(v["accrual"] for v in days.values()) - EA_TOTAL_AFTER_D2, 5.50)
        for day, ea in EA_DAY_PROFIT.items():
            with self.subTest(day=day):
                self.assertNotAlmostEqual(days[day]["accrual"], ea)
        self.assertAlmostEqual(days[D1]["cash"] - EA_DAY_PROFIT[D1], -1.50)  # only the entry commission of 11 differs
        self.assertAlmostEqual(days[D2]["cash"] - EA_DAY_PROFIT[D2], 5.20)   # 4.20 duplicated + 0.50 fee + 1.50 of 11 on D1

    def test_entry_only_commission(self):
        deals = [deal(1, "20", "buy", "in", commission=-2.00, volume="1.0", time=D1 + " 10:00"),
                 deal(2, "20", "sell", "out", profit=4.00, volume="0.5", time=D1 + " 12:00"),
                 deal(3, "20", "sell", "out", profit=6.00, volume="0.5", time=D2 + " 12:00")]
        self.assertEqual(reconcile.settle(deals)["20"]["net"], 8.0)  # the EA model gives 4 - 2 + 6 - 2 = 6.00
        self.assertEqual(reconcile.by_day(deals), {D1: {"cash": 2.0, "accrual": 0.0}, D2: {"cash": 6.0, "accrual": 8.0}})

    def test_swap_and_fee_on_entry_and_exit(self):
        deals = [deal(1, "30", "buy", "in", commission=-1.00, fee=-0.25, volume="0.2", time=D1 + " 23:00"),
                 deal(2, "30", "sell", "out", profit=3.00, commission=-1.00, swap=-0.40, fee=-0.25, volume="0.2", time=D2 + " 01:00")]
        self.assertEqual(reconcile.settle(deals)["30"]["net"], 0.10)  # -1.25 + 3.00 - 1.65
        self.assertEqual(reconcile.by_day(deals), {D1: {"cash": -1.25, "accrual": 0.0}, D2: {"cash": 1.35, "accrual": 0.10}})

    def test_duplicates_and_restart_export(self):
        before_restart = POS10[:2] + POS11[:1]
        self.assertEqual(reconcile.by_day(before_restart), {D1: {"cash": 14.30, "accrual": 0.0}})  # nothing accrued yet
        self.assertFalse(reconcile.settle(before_restart)["10"]["closed"])
        overlapping = before_restart + POS10 + POS11 + POS10[2:]  # second export repeats every earlier ticket
        self.assertEqual(reconcile.by_day(overlapping), reconcile.by_day(POS10 + POS11))
        self.assertEqual(reconcile.settle(overlapping), reconcile.settle(POS10 + POS11))

    def test_unconfirmed_position_has_cash_but_no_accrual(self):
        deals = POS10[:2] + POS11
        self.assertEqual(reconcile.by_day(deals), {D1: {"cash": 14.30, "accrual": 0.0}, D2: {"cash": -10.50, "accrual": -12.0}})


class CompareTest(unittest.TestCase):
    def test_gap_and_incomplete_basket(self):
        with tempfile.TemporaryDirectory() as d:
            db = Path(d) / "j.sqlite"
            con = sqlite3.connect(db)
            con.execute("CREATE TABLE baskets(id INTEGER PRIMARY KEY, net REAL, pos_ids TEXT, status TEXT)")
            con.execute("INSERT INTO baskets VALUES(1, 12.0, '10,11', 'closed')")
            con.execute("INSERT INTO baskets VALUES(2, 3.0, '12', 'closed')")
            con.commit()
            con.close()
            settled = reconcile.settle([deal(1, "10", "buy", "in"), deal(2, "10", "sell", "out", profit=6.0),
                                        deal(3, "11", "buy", "in"), deal(4, "11", "sell", "out", profit=5.0)])
            res = {r["id"]: r for r in reconcile.compare(db, settled)}
            self.assertEqual((res[1]["settled"], res[1]["gap"]), (11.0, -1.0))
            self.assertIsNone(res[2]["settled"])
            settled.update(reconcile.settle([deal(5, "11", "buy", "in"), deal(6, "11", "sell", "out", volume=0.4)]))
            row = next(r for r in reconcile.compare(db, settled) if r["id"] == 1)
            self.assertIsNone(row["settled"])
            self.assertIsNone(row["gap"])

    def test_incomplete_basket_then_restart_with_full_history(self):
        with tempfile.TemporaryDirectory() as d:
            db = Path(d) / "j.sqlite"
            con = sqlite3.connect(db)
            con.execute("CREATE TABLE baskets(id INTEGER PRIMARY KEY, net REAL, pos_ids TEXT, status TEXT)")
            con.execute("INSERT INTO baskets VALUES(1, ?, '10,11', 'closed')", (EA_TOTAL_AFTER_D2,))
            con.commit()
            con.close()
            row = reconcile.compare(db, reconcile.settle(POS10 + POS11[:1]))[0]
            self.assertEqual((row["settled"], row["gap"]), (None, None))
            row = reconcile.compare(db, reconcile.settle(POS10 + POS11 + POS10))[0]
            self.assertEqual((row["estimate"], row["settled"], row["gap"]), (23.5, 29.0, 5.5))


    def test_manual_trade_and_restart_leave_the_basket_unchanged(self):
        # Fictitious: a manual position 99 opened between the EA deals, then a restart re-exports everything.
        manual = [deal(901, "99", "buy", "in", commission=-0.70, volume="0.2", time=D1 + " 12:00"),
                  deal(902, "99", "sell", "out", profit=-40.00, commission=-0.70, volume="0.2", time=D2 + " 09:30")]
        with tempfile.TemporaryDirectory() as d:
            db = Path(d) / "j.sqlite"
            con = sqlite3.connect(db)
            con.execute("CREATE TABLE baskets(id INTEGER PRIMARY KEY, net REAL, pos_ids TEXT, status TEXT)")
            con.execute("INSERT INTO baskets VALUES(1, ?, '10,11', 'closed')", (EA_TOTAL_AFTER_D2,))
            con.commit()
            con.close()
            alone = reconcile.compare(db, reconcile.settle(POS10 + POS11))
            mixed = POS10[:2] + manual[:1] + POS11 + manual[1:] + POS10[2:]
            after_restart = mixed + mixed[::-1]
            self.assertEqual(reconcile.compare(db, reconcile.settle(after_restart)), alone)
            self.assertEqual(reconcile.settle(after_restart)["99"], {"net": -41.40, "closed": True, "deals": 2})
            unresolved = [dict(x, position="") if x["ticket"] == 112 else x for x in after_restart]
            row = reconcile.compare(db, reconcile.settle(unresolved))[0]
            self.assertEqual((row["settled"], row["gap"]), (None, None))  # unresolved identifier stays pending
            told = "\n".join(reconcile.text(unresolved, [row]))
            self.assertIn("position 11: 0.5 lots in and 0 out", told)
            self.assertIn("ticket 111 position 11", told)
            self.assertIn("ticket 112 position -", told)                  # the row nobody claims is shown too

    def test_bridge_adds_up_and_loose_charges_stay_visible(self):
        charge = deal(500, "", "commission", "in", profit=-0.75)
        deals = [*POS10, *POS11, POS10[0], charge, charge, deal(1, "", "balance", "in", profit=1000.0)]
        self.assertEqual(reconcile.bridge(deals, {"10", "11"}), {"trading result": 42.0, "swap": -3.5, "commission": -9.0, "fees": -0.5})       # 29.00, as settled
        told = "\n".join(reconcile.text(deals, [{"id": 1, "positions": ["10", "11"], "estimate": 23.5, "settled": 29.0, "gap": 5.5}]))
        self.assertIn("trading result +42.00  swap -3.50  commission -9.00  fees -0.50  = settled +29.00", told)
        self.assertIn("In no basket: -0.75", told)
        self.assertNotIn("1000", told)
        self.assertEqual(reconcile.why_open(deals, "77")[0], "not in the export")
        self.assertIn("no usable volume", reconcile.why_open([deal(1, "9", "buy", "in", volume="")], "9")[0])


if __name__ == "__main__":
    unittest.main()
