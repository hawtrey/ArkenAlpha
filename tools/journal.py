#!/usr/bin/env python3
"""Trade journal built from the Experts logs. Reads logs only: it never touches the EA or the terminal.

    python tools/journal.py ingest            rebuild journal.db from every daily log
    python tools/journal.py report            print the performance report
    python tools/journal.py report --md out.md
    python tools/journal.py report --html week.html --days 7     one page to read or send, --percent leaves the money out
"""
from __future__ import annotations

import argparse
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import journal_html  # noqa: E402
from mtlog import day_of, find_logs_dir, iter_events, reading  # noqa: E402

EA_JOURNAL = "gp_journal.sqlite"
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


def ingest(logs_dir: Path, db: Path, seen: Counter | None = None) -> int:
    baskets = build_baskets(iter_events(logs_dir, TAGS, seen))
    con = sqlite3.connect(db)
    con.executescript(SCHEMA)
    columns = [r[1] for r in con.execute("PRAGMA table_info(baskets)")]
    expected = "id opened closed side signal first_lot entry levels orders lots exit_reason net equity_after adopted hours"
    if columns != expected.split():
        con.close()
        raise ValueError("Refusing to overwrite an EA or unknown journal. Choose a separate log database.")
    con.execute("DELETE FROM baskets")
    rows: list[tuple] = []
    for b in baskets:
        if b.closed is None:
            continue
        opened = b.opened or b.closed                  # the log may start in the middle of a basket
        hours = (b.closed - opened).total_seconds() / 3600
        rows.append((len(rows) + 1, opened.isoformat(timespec="seconds"), b.closed.isoformat(timespec="seconds"), b.side, b.signal, b.first_lot,
                     b.entry, b.levels, b.orders, b.lots, b.exit_reason, b.net, b.equity_after, int(b.adopted), round(hours, 2)))
    con.executemany("INSERT INTO baskets VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", rows)
    con.commit()
    con.close()
    return len(rows)


def likely(won: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Range of the true hit rate in percent, 95 times in 100 (Wilson). Few baskets give a wide one, even when all won."""
    p, spread = won / n, z * z / n
    middle, half = p + spread / 2, z * (p * (1 - p) / n + spread / (4 * n)) ** 0.5
    return max(0.0, (middle - half) / (1 + spread) * 100), min(100.0, (middle + half) / (1 + spread) * 100)


def summarize(rows: Sequence[sqlite3.Row], key: str) -> list[tuple]:
    groups: dict = defaultdict(list)
    for r in rows:
        groups[r[key]].append(r["net"])
    return sorted(((k, len(v), sum(1 for x in v if x > 0) / len(v) * 100, sum(v), sum(v) / len(v)) for k, v in groups.items()), key=lambda t: -t[1])


def closed_baskets(db: Path, days: int = 0) -> list[sqlite3.Row]:
    """Closed baskets, oldest first; days limits them to that many before the last close."""
    con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    rows = con.execute("SELECT * FROM baskets WHERE closed IS NOT NULL AND closed != '' ORDER BY closed").fetchall()
    con.close()
    if days and rows:
        since = (datetime.fromisoformat(rows[-1]["closed"]) - timedelta(days=days)).isoformat()
        rows = [r for r in rows if r["closed"] >= since]
    return rows


def fill_rows(db: Path, since: str = "", until: str = "9999") -> list[tuple]:
    """(in or out, fills, slip, ms, spread, fills with a known slip), on average, between two times. Empty for a journal without that table."""
    con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        if not con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='fills'").fetchone():
            return []
        rows = con.execute("SELECT entry, COUNT(*), AVG(slip_pips), AVG(ms), AVG(spread_pips), COUNT(slip_pips) FROM fills WHERE at >= ? AND at < ? GROUP BY entry ORDER BY entry", (since, until)).fetchall()
    finally:
        con.close()
    return rows


REFUSED = {"FAIL": "Order refused", "REJECT": "Order not sent, free margin too low", "RETRY": "Order asked again", "CLOSE": "Close refused"}


def refusals(logs: Path, since: date, until: date) -> tuple[list[tuple[str, str, int]], int] | None:
    """(what, reason, times) from the Experts logs between two days, most frequent first, and how many of the days have a log. None without any.
    The reason is the text of the EA for the answer of the broker. Amounts are never taken."""
    first, last = f"{since:%Y%m%d}", f"{until:%Y%m%d}"
    days = {d for p in logs.glob("*.log") if (d := day_of(p)) and since <= d.date() < until}
    if not days:
        return None
    count: Counter = Counter()
    for ev in iter_events(logs, set(REFUSED), None, first, last):
        part = [x.strip() for x in ev.text.split("|")]
        if ev.tag == "CLOSE" and " pass " not in ev.text:
            continue
        reason = "" if ev.tag == "REJECT" else part[1] if len(part) > 1 else ""
        count[(REFUSED[ev.tag], reason)] += 1
    return [(what, reason, n) for (what, reason), n in count.most_common()], len(days)


def coverage(logs: Path, first: date, last: date) -> str:
    """The interval a report covers and how many of its days have no log. A day without one: the EA did not run, or its log is gone."""
    days = (last - first).days + 1
    have = {d.date() for p in logs.glob("*.log") if (d := day_of(p))}
    gone = [first + timedelta(k) for k in range(days) if first + timedelta(k) not in have]
    text = f"{first:%d %b %Y} to {last:%d %b %Y}, {days} day{'' if days == 1 else 's'}, server time of the broker."
    if not have:
        return text
    return text + (f" {len(gone)} without an Experts log: {', '.join(f'{d:%d %b}' for d in gone[:6])}{' and more' if len(gone) > 6 else ''}." if gone else " Every day has its Experts log.")


def fill_quality(db: Path) -> list[str]:
    """How the broker filled the orders. Positive slip is worse than asked."""
    rows = fill_rows(db)
    if not rows:
        return []
    return ["## Fills", "", "| Side of the trade | Fills | Slip, pips | Time, ms | Spread, pips |", "|---|---|---|---|---|",
            *(f"| {e} | {n}{'' if known == n else f' ({known} measured)'} | {'-' if s is None else f'{s:+.1f}'} | {'-' if ms is None else f'{ms:.0f}'} | {sp:.1f} |" for e, n, s, ms, sp, known in rows), ""]


def report(db: Path, days: int = 0, logs: Path | None = None) -> str:
    rows = closed_baskets(db, days)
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
        *([f"- Read: {span(rows, days, logs)}"] if logs else []),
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
    out += fill_quality(db)
    out += ["## Last 10 baskets", "", "| Closed | Side | Signal | Levels | Estimate | Settled |", "|---|---|---|---|---|---|"]
    for r in rows[-10:]:
        amount = r["net_settled"] if has_settlement else None
        actual = f"{amount:+.2f}" if amount is not None else "Pending"
        out.append(f"| {r['closed'].replace('T', ' ')} | {r['side'] or '-'} | {r['signal']} | {r['levels']} | {r['net']:+.2f} | {actual} |")
    return "\n".join(out) + "\n"


def span(rows: Sequence[sqlite3.Row], days: int, logs: Path) -> str:
    last = date.fromisoformat(rows[-1]["closed"][:10])
    return coverage(logs, last - timedelta(days=days) if days else date.fromisoformat(rows[0]["opened"][:10]), last)


def stale(db: Path, logs: Path) -> bool:
    """A log database older than the newest log. The journal of the EA is never rebuilt."""
    if not db.exists():
        return True
    if db.name == EA_JOURNAL:
        return False
    return any(p.stat().st_mtime > db.stat().st_mtime for p in logs.glob("*.log"))


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["ingest", "report"])
    p.add_argument("--logs", type=Path, default=find_logs_dir())
    p.add_argument("--db", type=Path, default=Path("journal.db"))
    p.add_argument("--md", type=Path, help="write the report to a Markdown file")
    p.add_argument("--html", type=Path, help="write the report as one HTML page")
    p.add_argument("--days", type=int, default=0, help="only the last N days")
    p.add_argument("--percent", action="store_true", help="HTML only: percent of the starting equity, no money")
    a = p.parse_args()
    if a.command == "ingest":
        seen: Counter = Counter()
        print(f"{ingest(a.logs, a.db, seen)} baskets written to {a.db}\n{reading(seen)}")
        return 0
    if stale(a.db, a.logs):
        ingest(a.logs, a.db)
    if a.html:
        rows = closed_baskets(a.db, a.days)
        if not rows:
            print("No closed baskets found.")
            return 1
        a.html.write_text(journal_html.render(rows, summarize, a.percent, fills=fill_rows(a.db, rows[0]["opened"]), likely=likely, period=span(rows, a.days, a.logs)), encoding="utf-8")
        print(f"report written to {a.html}")
        return 0
    text = report(a.db, a.days, a.logs)
    if a.md:
        a.md.write_text(text, encoding="utf-8")
        print(f"report written to {a.md}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
