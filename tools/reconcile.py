#!/usr/bin/env python3
"""Settled result per position from a deal export, compared with the journal estimate. Read-only."""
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
        out.append({"id": r["id"], "estimate": r["net"], "settled": net if complete else None,
                    "gap": round(net - r["net"], 2) if complete else None})
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("db", type=Path)
    ap.add_argument("deals_csv", type=Path, help="hedging CSV: ticket,position,type,entry,volume,profit,commission,swap,fee "
                    "(plain decimal lots required to confirm closure)")
    args = ap.parse_args()
    with args.deals_csv.open(newline="", encoding="utf-8") as f:
        settled = settle(list(csv.DictReader(f)))
    for row in compare(args.db, settled):
        print(row)
    return 0


if __name__ == "__main__":
    sys.exit(main())
