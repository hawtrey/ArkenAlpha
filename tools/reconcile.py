#!/usr/bin/env python3
"""Settled result per position from a deal export, compared with the journal estimate. Read-only.

    python tools/reconcile.py Files/gp_journal.sqlite deals.csv

For each closed basket: trading result, swap, commission and fees, one after the other down to the settled net. A basket that cannot be
settled says which position stops it and shows the deals behind it. Charges that belong to no basket are listed at the end.
"""
import argparse
import csv
import re
import sqlite3
import sys
from bisect import bisect_right
from collections import defaultdict
from datetime import datetime
from decimal import Decimal
from pathlib import Path

TRADE_TYPES = {"buy", "sell"}
OUT_ENTRIES = {"out", "out_by"}


def _trades(deals: list[dict]):
    """Buy and sell deals, each ticket once (duplicates from re-exports are dropped)."""
    seen: set[str] = set()
    for d in deals:
        ticket = str(d["ticket"])
        if ticket in seen or str(d["type"]).lower() not in TRADE_TYPES:
            continue
        seen.add(ticket)
        yield d


def _cash(d: dict) -> float:
    return sum(float(d.get(k) or 0) for k in ("profit", "commission", "swap", "fee"))


def settle(deals: list[dict]) -> dict[str, dict]:
    """Confirm a hedging position is closed only when known entry and exit volumes balance."""
    pos: dict[str, dict] = defaultdict(lambda: {"net": 0.0, "closed": False, "deals": 0})
    remaining: dict[str, Decimal] = defaultdict(Decimal)
    uncertain: set[str] = set()
    for d in _trades(deals):
        pid = str(d["position"])
        p = pos[pid]
        p["net"] += _cash(d)
        p["deals"] += 1
        entry = str(d["entry"]).lower()
        raw = str(d.get("volume", "")).strip()
        if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", raw):
            uncertain.add(pid)
            continue
        volume = Decimal(raw)
        if volume <= 0 or (entry != "in" and entry not in OUT_ENTRIES):
            uncertain.add(pid)
            continue
        remaining[pid] += volume if entry == "in" else -volume
    for pid, p in pos.items():
        p["closed"] = pid not in uncertain and remaining[pid] == 0
    return {k: {**v, "net": round(v["net"], 2)} for k, v in pos.items()}


PARTS = {"profit": "trading result", "swap": "swap", "commission": "commission", "fee": "fees"}


def bridge(deals: list[dict], ids: set[str]) -> dict[str, float]:
    """The steps from the trading result to the net of these positions."""
    own = [d for d in _trades(deals) if str(d["position"]) in ids]
    return {name: round(sum(float(d.get(key) or 0) for d in own), 2) for key, name in PARTS.items()}


def why_open(deals: list[dict], pid: str) -> tuple[str, list[dict]]:
    """Why this position does not count as settled, and its rows of the export."""
    rows = [d for d in _trades(deals) if str(d["position"]) == pid]
    if not rows:
        return "not in the export", []
    odd = [d for d in rows if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", str(d.get("volume", "")).strip()) or str(d["entry"]).lower() not in {"in", *OUT_ENTRIES}]
    if odd:
        return f"ticket {odd[0]['ticket']} has no usable volume or direction", rows
    went = {side: sum((Decimal(str(d["volume"]).strip()) for d in rows if (str(d["entry"]).lower() == "in") == side), Decimal()) for side in (True, False)}
    return f"{went[True]} lots in and {went[False]} out", rows


def unmatched(deals: list[dict], ids: set[str]) -> list[dict]:
    """Money in the export that belongs to no basket: other positions, and charges that are not a trade. Deposits are left out."""
    seen: set[str] = set()
    out = []
    for d in deals:
        ticket, kind = str(d["ticket"]), str(d["type"]).lower()
        if ticket in seen or kind in {"balance", "credit"} or (kind in TRADE_TYPES and str(d["position"]) in ids):
            continue
        seen.add(ticket)
        if round(_cash(d), 2):
            out.append(d)
    return out


def _server_time(value: str, source: str) -> datetime:
    stamp = str(value).strip()
    for fmt in ("%Y.%m.%d %H:%M", "%Y.%m.%d %H:%M:%S", "%Y.%m.%d %H:%M:%S.%f", "%Y.%m.%d"):
        try:
            return datetime.strptime(stamp, fmt)
        except ValueError:
            continue
    raise ValueError(f"Invalid server time for {source}: {stamp!r}")


def by_day(deals: list[dict], daily_opens: list[str] | None = None) -> dict[str, dict]:
    """Group by server dates or a complete chronological series of D1 opens covering the export."""
    bars = [_server_time(t, "D1 open") for t in daily_opens or []]
    if daily_opens is not None and (not bars or bars != sorted(set(bars))):
        raise ValueError("Expected strictly increasing D1 opening times")
    settled = settle(deals)
    cash: dict[str, float] = defaultdict(float)
    last: dict[str, str] = {}
    for d in _trades(deals):
        stamp = _server_time(d.get("time", ""), f"ticket {d['ticket']}")
        if bars:
            index = bisect_right(bars, stamp) - 1
            if index < 0:
                raise ValueError("Deal precedes first supplied D1 bar")
            stamp = bars[index]
        day = stamp.strftime("%Y.%m.%d")
        cash[day] += _cash(d)
        pid = str(d["position"])
        last[pid] = max(last.get(pid, day), day)
    accrual: dict[str, float] = defaultdict(float)
    for pid, p in settled.items():
        if p["closed"]:
            accrual[last[pid]] += p["net"]
    return {k: {"cash": round(cash[k], 2), "accrual": round(accrual[k], 2)} for k in sorted(cash)}


def compare(db: Path, settled: dict[str, dict]) -> list[dict]:
    con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    try:
        rows = con.execute("SELECT id, net, pos_ids FROM baskets WHERE status = 'closed'").fetchall()
    finally:
        con.close()
    out = []
    for r in rows:
        ids = [i for i in (r["pos_ids"] or "").split(",") if i]
        known = [settled[i] for i in ids if i in settled and settled[i]["closed"]]
        complete = bool(ids) and len(known) == len(ids)
        net = round(sum(k["net"] for k in known), 2)
        out.append({"id": r["id"], "positions": ids, "estimate": r["net"], "settled": net if complete else None,
                    "gap": round(net - r["net"], 2) if complete else None})
    return out


def row(d: dict) -> str:
    return (f"ticket {d['ticket']} position {d['position'] or '-'} {d['type']} {d['entry']} {d.get('volume') or '-'} lots, "
            + ", ".join(f"{name} {float(d.get(key) or 0):+.2f}" for key, name in PARTS.items() if float(d.get(key) or 0)))


def text(deals: list[dict], baskets: list[dict]) -> list[str]:
    out, settled, mine = [], settle(deals), {i for b in baskets for i in b["positions"]}
    for b in baskets:
        if b["settled"] is not None:
            steps = "  ".join(f"{name} {v:+.2f}" for name, v in bridge(deals, set(b["positions"])).items())
            out.append(f"Basket {b['id']}: {steps}  = settled {b['settled']:+.2f}  (journal {b['estimate']:+.2f}, difference {b['gap']:+.2f})")
            continue
        out.append(f"Basket {b['id']}: not settled, journal {b['estimate']:+.2f}" + ("" if b["positions"] else ", the journal has no position numbers for it"))
        for pid in b["positions"]:
            if not settled.get(pid, {}).get("closed"):
                why, rows = why_open(deals, pid)
                out += [f"  position {pid}: {why}", *(f"    {row(d)}" for d in rows)]
    loose = unmatched(deals, mine)
    if loose:
        out += [f"In no basket: {sum(map(_cash, loose)):+.2f}", *(f"  {row(d)}" for d in loose)]
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("db", type=Path)
    ap.add_argument("deals_csv", type=Path, help="hedging CSV: ticket,position,type,entry,volume,profit,commission,swap,fee "
                    "(plain decimal lots required to confirm closure)")
    args = ap.parse_args()
    with args.deals_csv.open(newline="", encoding="utf-8") as f:
        deals = list(csv.DictReader(f))
    print("\n".join(text(deals, compare(args.db, settle(deals)))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
