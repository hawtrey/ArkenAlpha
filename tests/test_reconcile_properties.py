import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import reconcile  # noqa: E402


def make_deals(rng: random.Random):
    deals, ticket = [], 0
    for pos in range(rng.randint(1, 6)):
        exits = rng.randint(1, 3)
        part = rng.randint(1, 5)
        for entry, vol in [("in", part * exits)] + [("out", part)] * exits:
            ticket += 1
            deals.append({"ticket": ticket, "position": str(pos), "type": rng.choice(["buy", "sell"]), "entry": entry,
                          "volume": f"{vol / 10:.1f}", "profit": round(rng.uniform(-50, 50), 2),
                          "commission": round(rng.uniform(-3, 0), 2), "swap": round(rng.uniform(-1, 1), 2),
                          "fee": round(rng.uniform(-1, 0), 2)})
    return deals


class ReconcilePropertiesTest(unittest.TestCase):
    def test_invariants_over_random_exports(self):
        rng = random.Random(20261222)
        for _ in range(300):
            deals = make_deals(rng)
            base = reconcile.settle(deals)
            shuffled = deals[:]
            rng.shuffle(shuffled)
            self.assertEqual(base, reconcile.settle(shuffled), "order must not matter")
            self.assertEqual(base, reconcile.settle(deals + rng.sample(deals, k=min(3, len(deals)))), "duplicates count once")
            total = round(sum(sum(float(d[k]) for k in ("profit", "commission", "swap", "fee")) for d in deals), 2)
            self.assertAlmostEqual(sum(v["net"] for v in base.values()), total, places=1)
            self.assertTrue(all(v["closed"] for v in base.values()))


if __name__ == "__main__":
    unittest.main()
