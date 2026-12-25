import sys
import tempfile
import unittest
from email.utils import formatdate
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import market_feed as mf  # noqa: E402

NOW = 1_800_000_000


def rss(*items):
    body = "".join(f"<item><title>{t}</title><pubDate>{formatdate(NOW - age)}</pubDate></item>" for t, age in items)
    return f"<rss><channel>{body}</channel></rss>".encode()


class FeedTests(unittest.TestCase):
    def test_keeps_recent_and_relevant_headlines(self):
        raw = rss(("Oil jumps after missile strike", 60), ("Football final tonight", 60), ("Oil falls", 86400))
        self.assertEqual([x[2] for x in mf.parse_feed("WORLD", raw, NOW)], ["Oil jumps after missile strike"])

    def test_text_cannot_break_the_file_format(self):
        self.assertEqual(mf.clean("A|B\r\nnews|1 \u2019x\u2019 \U0001f680"), "A/B news/1 'x'")

    def test_rejects_entities(self):
        with self.assertRaises(ValueError):
            mf.parse_feed("WORLD", b'<!DOCTYPE x [<!ENTITY a "b">]><rss/>', NOW)

    def test_headlines_that_name_no_event_are_left_out(self):
        for title in ("Here's what happened in crypto today", "The Year in Bitcoin 2026: War and Threats", "Bitcoin price prediction for 2027",
                      "From Screen Price to Wallet: How a Tokenized Crypto Swap Works"):
            self.assertFalse(mf.relevant("CRYPTO", title), title)
        for title in ("Bitcoin trades near $47K as US inflation fuels rate hike expectations", "Exchange hacked for $90M in Bitcoin"):
            self.assertTrue(mf.relevant("CRYPTO", title), title)

    def test_news_newest_first_without_repeats(self):
        got = mf.pick_news([(1, "A", "Same"), (3, "B", "New"), (2, "A", "Same")])
        self.assertEqual(got, [(3, "B", "New"), (2, "A", "Same")])

    def test_flow_splits_taker_sides(self):
        self.assertEqual(mf.flow([[0] * 7 + ["100", 0, 0, "70", 0]]), (70.0, 30.0))

    def test_whale_fills_add_up_and_old_ones_leave(self):
        w = mf.Whales()
        t = NOW * 1000
        w.add([{"a": 1, "p": "50000", "q": "6", "T": t, "m": False}, {"a": 2, "p": "50000", "q": "6", "T": t, "m": False},
               {"a": 3, "p": "50000", "q": "20", "T": t + 1, "m": True}, {"a": 4, "p": "50000", "q": "1", "T": t + 2, "m": True}])
        self.assertEqual(w.summary(), (600000.0, 1000000.0, 2))
        asked = []
        w.refresh(NOW + mf.WINDOW_S + 1, get=lambda u: asked.append(u) or b"[]")
        self.assertIn("fromId=5", asked[0])
        self.assertEqual(w.summary(), (0, 0, 0))

    def test_only_one_copy_runs(self):
        first = mf.lock(0)
        port = first.getsockname()[1]
        self.assertIsNone(mf.lock(port))
        first.close()

    def test_futures_and_mood(self):
        pages = {"premiumIndex": b'{"lastFundingRate":"0.0001"}', "openInterestHist": b'[{"sumOpenInterest":"100"},{"sumOpenInterest":"103"}]',
                 "fng": b'{"data":[{"value":"10"}]}', "deribit": b'{"result":{"data":[[0,1,1,1,38.2]]}}'}
        pages |= {"coinbase": b'{"price":"101"}', "=BTCUSDT": b'{"price":"100"}', "USDCUSDT": b'{"price":"1"}', "global": b'{"data":{"market_cap_percentage":{"btc":58.94}}}'}
        deriv, mood, us = mf.read_extra(NOW, get=lambda u: next(v for k, v in pages.items() if k in u))
        self.assertEqual((round(us[0], 6), us[1]), (1.0, 58.94))
        self.assertAlmostEqual(deriv[0], 0.01)
        self.assertAlmostEqual(deriv[1], 3.0)
        self.assertEqual((mood[0], round(mood[1], 2)), (10, 2.0))
        text = mf.render(NOW, None, None, None, [], deriv, mood, us)
        self.assertIn("deriv|0.0100|3.00", text)
        self.assertIn("mood|10|2.00", text)
        self.assertIn("us|1.000|58.9", text)
        self.assertEqual(mf.read_extra(NOW, get=lambda u: b"{}"), (None, None, None))   # a source that changes its answer is skipped

    def test_archive_keeps_every_refresh(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d) / "gp_feed"
            mf.archive(folder, NOW, (2, 1), (4, 3), None, (0.01, 3), None, None)
            mf.archive(folder, NOW + 60, None, None, (0, 0, 0), None, (10, 2.0), (0.1, 58.9))
            lines = next(folder.iterdir()).read_text().splitlines()
            self.assertEqual(lines[0], mf.ARCHIVE_COLS)
            self.assertEqual({ln.count(",") for ln in lines}, {mf.ARCHIVE_COLS.count(",")})
            self.assertEqual(lines[1], f"{NOW},2,1,4,3,,,,0.01,3,,,,")

    def test_file_is_written_whole(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "gp_feed.txt"
            mf.write(out, mf.render(NOW, (2, 1), (4, 3), (0, 0, 0), [(5, "FED", "Rates")]))
            self.assertEqual(out.read_text().split(), [f"gpfeed|1|{NOW}", "flow|2|1|4|3", "whale|0|0|0", "news|5|FED|Rates"])


if __name__ == "__main__":
    unittest.main()
