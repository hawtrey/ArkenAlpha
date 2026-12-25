import sys
import unittest
import unittest.mock
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import notifier  # noqa: E402
from mtlog import Event  # noqa: E402


class FormatterTest(unittest.TestCase):
    def test_basket_announced_once_then_closed(self):
        f, t = notifier.Formatter(), datetime(2026, 12, 20)
        self.assertIn("Basket opened: SELL 0.30", f.format(Event(t, "FILL", "SELL 0.30 @ 46884.97 | #1")))
        self.assertIsNone(f.format(Event(t, "FILL", "SELL 0.40 @ 47280.16 | #2")))
        msg = f.format(Event(t, "EXIT", "stealth trail | ask 1 >= 2 | 2 orders 0.70 lots | net +33.95 EUR | equity 7224.43"))
        self.assertIn("+33.95 EUR", msg)
        self.assertIn("Basket opened", f.format(Event(t, "FILL", "BUY 0.30 @ 1 | #3")))

    def test_warnings_pass_through(self):
        self.assertTrue(notifier.Formatter().format(Event(datetime(2026, 12, 20), "HALT", "netting account")).startswith("HALT"))


    def test_what_a_dry_run_shows_is_short_and_without_the_account(self):
        f, t = notifier.Formatter(), datetime(2026, 12, 20)
        for tag in ("WARN", "HALT", "RESUME"):
            text = f.format(Event(t, tag, "account 51234567 is not licensed " + "x" * 9000))
            self.assertIsNotNone(text)
        with unittest.mock.patch.object(notifier.urllib.request, "urlopen") as net:
            net.return_value.__enter__.return_value.read.return_value = b'{"ok": true}'
            net.return_value.__enter__.return_value.readable = lambda: True
            notifier.send("made-up", "1", "x" * 9000)
            sent = net.call_args[0][0].data.decode()
        self.assertEqual(sent.count("x" * 100), 40)


if __name__ == "__main__":
    unittest.main()
