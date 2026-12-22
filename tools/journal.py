#!/usr/bin/env python3
"""Trade journal built from the Experts logs. Reads logs only: it never touches the EA or the terminal.

    python tools/journal.py ingest            rebuild journal.db from every daily log
    python tools/journal.py report            print the performance report
    python tools/journal.py report --md out.md
"""
from __future__ import annotations

import argparse
import re
import sqlite3
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mtlog import find_logs_dir, iter_events  # noqa: E402

TAGS = {"SIGNAL", "FILL", "GRID", "EXIT", "CLOSE", "ADOPT", "BASKET"}
FILL_RE = re.compile(r"(BUY|SELL)\s+([\d.]+)\s+@\s+([\d.]+)")
EXIT_RE = re.compile(r"^(.*?)\s+\|.*?\|\s+(\d+)\s+orders?\s+([\d.]+)\s+lots\s+\|\s+net\s+([+-][\d.]+)\s+\w+\s+\|\s+equity\s+([\d.]+)")
GRID_RE = re.compile(r"^L(\d+)/(\d+)")

SCHEMA = """

CREATE TABLE IF NOT EXISTS baskets (
  id INTEGER PRIMARY KEY, opened TEXT, closed TEXT, side TEXT, signal TEXT, first_lot REAL, entry REAL,
  levels INTEGER, orders INTEGER, lots REAL, exit_reason TEXT, net REAL, equity_after REAL, adopted INTEGER, hours REAL
);
"""


def classify(signal_text: str) -> str:
    t = signal_text.lower()
    if "swept" in t:
        return "sweep"
    if t.startswith("pullback") or "| pullback" in t:
        return "pullback"
    for tag in ("PIN", "ENG", "IMP", "VOL"):
        if re.search(rf"\b{tag}\b", signal_text):
            return tag.lower()
    return "other"


@dataclass
class Basket:
    opened: datetime | None
    side: str = ""
    signal: str = "unknown"
    first_lot: float = 0.0
    entry: float = 0.0
    levels: int = 1
    adopted: bool = False
    closed: datetime | None = None
    orders: int = 0
    lots: float = 0.0
    exit_reason: str = ""
    net: float = 0.0
    equity_after: float = 0.0
    extra: dict = field(default_factory=dict)


def build_baskets(events) -> list[Basket]:
    """Walk the log once. A basket opens at the first fill with none open and closes on the next EXIT."""
    done: list[Basket] = []
    cur: Basket | None = None
    pending = "unknown"
    for ev in events:
        if ev.tag == "SIGNAL":
            pending = classify(ev.text)
        elif ev.tag == "FILL":
            m = FILL_RE.search(ev.text)
            if not m:
                continue
            if cur is None:
                cur = Basket(ev.ts, m.group(1), pending, float(m.group(2)), float(m.group(3)))
                pending = "unknown"
        elif ev.tag == "GRID" and cur is not None:
            g = GRID_RE.match(ev.text)
            if g:
                cur.levels = max(cur.levels, int(g.group(1)))
        elif ev.tag == "ADOPT" and cur is None:
            cur = Basket(None, adopted=True, signal="adopted")
        elif ev.tag == "EXIT":
            m = EXIT_RE.match(ev.text)
            if not m:
                continue
            if cur is None:
                cur = Basket(None, adopted=True, signal="adopted")
            cur.closed, cur.exit_reason = ev.ts, m.group(1)
            cur.orders, cur.lots, cur.net, cur.equity_after = int(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5))
            if cur.opened is None:
                cur.opened = ev.ts
            done.append(cur)
            cur = None
    return done


def ingest(logs_dir: Path, db: Path) -> int:
    baskets = build_baskets(iter_events(logs_dir, TAGS))
    con = sqlite3.connect(db)
    con.executescript(SCHEMA)
    columns = [r[1] for r in con.execute("PRAGMA table_info(baskets)")]
    expected = "id opened closed side signal first_lot entry levels orders lots exit_reason net equity_after adopted hours"
    if columns != expected.split():
        con.close()
        raise ValueError("Refusing to overwrite an EA or unknown journal. Choose a separate log database.")
    con.execute("DELETE FROM baskets")
    rows = []
    for i, b in enumerate(baskets, 1):
        hours = (b.closed - b.opened).total_seconds() / 3600 if b.closed and b.opened else 0.0
        rows.append((i, b.opened.isoformat(timespec="seconds"), b.closed.isoformat(timespec="seconds"), b.side, b.signal, b.first_lot,
                     b.entry, b.levels, b.orders, b.lots, b.exit_reason, b.net, b.equity_after, int(b.adopted), round(hours, 2)))
    con.executemany("INSERT INTO baskets VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", rows)
    con.commit()
    con.close()
    return len(rows)


def summarize(rows: list[sqlite3.Row], key: str) -> list[tuple]:
    groups: dict = defaultdict(list)
    for r in rows:
        groups[r[key]].append(r["net"])
    return sorted(((k, len(v), sum(1 for x in v if x > 0) / len(v) * 100, sum(v), sum(v) / len(v)) for k, v in groups.items()), key=lambda t: -t[1])


def report(db: Path) -> str:
    con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    rows = con.execute("SELECT * FROM baskets WHERE closed IS NOT NULL AND closed != '' ORDER BY closed").fetchall()
    con.close()
    if not rows:
        return "No closed baskets found in the logs."
    has_settlement = "net_settled" in rows[0].keys()
    settled = [r["net_settled"] for r in rows if has_settlement and r["net_settled"] is not None]
    settlement = f"{sum(settled):+.2f}" if settled else "Pending"
    nets = [r["net"] for r in rows]
    wins = [x for x in nets if x > 0]
    losses = [x for x in nets if x <= 0]
    peak, dd, eq = 0.0, 0.0, 0.0
    for x in nets:
        eq += x
        peak = max(peak, eq)
        dd = max(dd, peak - eq)
    pf = (sum(wins) / -sum(losses)) if losses and sum(losses) < 0 else float("inf")
    out = [
        f"# Trade journal  ({rows[0]['opened'][:10]} to {rows[-1]['closed'][:10]})", "",
        f"- Baskets: **{len(rows)}**  |  win rate **{len(wins) / len(rows) * 100:.1f}%**  |  Estimated net **{sum(nets):+.2f}**",
        f"- Settled net **{settlement}** ({len(settled)}/{len(rows)} baskets)",
        "- Performance metrics below use estimates.",
        f"- Average win {sum(wins) / len(wins) if wins else 0:+.2f}  |  average loss {sum(losses) / len(losses) if losses else 0:+.2f}  |  profit factor {pf:.2f}",
        f"- Max drawdown of the closed-basket curve: {dd:.2f}  |  deepest grid level: {max(r['levels'] for r in rows)}",
        f"- Average basket duration: {sum(r['hours'] for r in rows) / len(rows):.1f} h  |  adopted baskets: {sum(r['adopted'] for r in rows)}", "",
    ]
    for title, key in (("Entry signal", "signal"), ("Exit reason", "exit_reason"), ("Deepest grid level", "levels"), ("Side", "side")):
        out += [f"## By {title.lower()}", "", f"| {title} | Baskets | Win % | Net | Average |", "|---|---|---|---|---|"]
        out += [f"| {k or '-'} | {n} | {w:.0f} | {s:+.2f} | {a:+.2f} |" for k, n, w, s, a in summarize(rows, key)]
        out.append("")
    out += ["## Last 10 baskets", "", "| Closed | Side | Signal | Levels | Estimate | Settled |", "|---|---|---|---|---|---|"]
    for r in rows[-10:]:
        amount = r["net_settled"] if has_settlement else None
        actual = f"{amount:+.2f}" if amount is not None else "Pending"
        out.append(f"| {r['closed'].replace('T', ' ')} | {r['side'] or '-'} | {r['signal']} | {r['levels']} | {r['net']:+.2f} | {actual} |")
    return "\n".join(out) + "\n"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["ingest", "report"])
    p.add_argument("--logs", type=Path, default=find_logs_dir())
    p.add_argument("--db", type=Path, default=Path("journal.db"))
    p.add_argument("--md", type=Path, help="write the report to a Markdown file")
    a = p.parse_args()
    if a.command == "ingest":
        print(f"{ingest(a.logs, a.db)} baskets written to {a.db}")
        return 0
    if not a.db.exists():
        ingest(a.logs, a.db)
    text = report(a.db)
    if a.md:
        a.md.write_text(text, encoding="utf-8")
        print(f"report written to {a.md}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
