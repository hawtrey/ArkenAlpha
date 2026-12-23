#!/usr/bin/env python3
"""Market feed for the chart: BTC taker flow, large trades and headlines, written to MQL5/Files/gp_feed.txt.

It runs OUTSIDE the terminal on purpose: the EA makes no network calls, it only reads that file. Display only,
no entry or exit depends on it. Public sources, no key, no account.

    python tools/market_feed.py            refresh every minute until closed
    python tools/market_feed.py --once     one refresh
    python tools/market_feed.py --dry-run  print the file instead of writing it
"""
from __future__ import annotations

import argparse
import http.client
import json
import os
import re
import socket
import sys
import time
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "Files" / "gp_feed.txt"
BINANCE = "https://api.binance.com/api/v3/"
AGENT = "Mozilla/5.0 (compatible; rss-reader)"
MAX_BYTES = 3_000_000
EVERY_S = 60
LOCK_PORT = 47615         # held on localhost while it runs: a second copy sees it and leaves
NEWS_EVERY_S = 300
WHALE_USD = 500_000      # one order, all its fills in the same millisecond added up
WINDOW_S = 3600
NEWS_MAX = 8
NEWS_AGE_S = 12 * 3600
FEEDS = (
    ("CRYPTO", "https://cointelegraph.com/rss"),
    ("CRYPTO", "https://decrypt.co/feed"),
    ("FED", "https://www.federalreserve.gov/feeds/press_all.xml"),
    ("SEC", "https://www.sec.gov/news/pressreleases.rss"),
    ("WORLD", "https://feeds.bbci.co.uk/news/world/rss.xml"),
    ("MACRO", "https://feeds.bbci.co.uk/news/business/rss.xml"),
)
# what moves BTC; a headline from a general source without any of these is left out
BTC = re.compile(r"\b(bitcoin|btc|crypto(?!graph)\w*|stablecoins?|etfs?|binance|coinbase|blackrock|microstrategy|tether|whales?|halving|hack(ed|ers?)?|exploit)\b", re.I)
MACRO = re.compile(r"\b(fed|federal reserve|fomc|powell|interest rates?|rate (cut|hike)s?|inflation|cpi|recession|tariffs?|sanctions?|treasury|"
                   r"dollar|stocks?|markets?|oil|opec|central banks?|ecb|war|invasion|missiles?|airstrikes?|ceasefire|nuclear|default|shutdown)\b", re.I)


# digests, explainers and lists: words that name no event
FILLER = re.compile(r"\b(here's what|what happened|(year|month|week|day) in|in review|round-?up|recap|newsletter|podcast|price predictions?|explained|"
                    r"explainer|how (a|to)|what (is|are)|(top|best) \d+|opinion|sponsored)\b", re.I)


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=15) as r:
        return r.read(MAX_BYTES)


def clean(text: str) -> str:
    """One plain ASCII line: the EA draws it as is and '|' separates the fields."""
    text = text.translate(str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": "-", "|": "/"}))
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", re.sub(r"[^ -~]", " ", text)).strip()[:160]


def relevant(tag: str, title: str) -> bool:
    if FILLER.search(title):
        return False
    if tag == "CRYPTO":
        return bool(BTC.search(title) or MACRO.search(title))
    if tag == "FED":
        return bool(MACRO.search(title)) and "enforcement" not in title.lower()
    return bool(BTC.search(title) if tag == "SEC" else BTC.search(title) or MACRO.search(title))


def parse_feed(tag: str, raw: bytes, now: float) -> list[tuple[int, str, str]]:
    if b"<!ENTITY" in raw:                       # remote text: no entity expansion
        raise ValueError("feed declares entities")
    items = []
    for it in ET.fromstring(raw).iter("item"):
        title, date = clean(it.findtext("title") or ""), it.findtext("pubDate")
        if not title or not date:
            continue
        try:
            t = int(parsedate_to_datetime(date.strip()).timestamp())
        except (TypeError, ValueError):
            continue
        if now - NEWS_AGE_S <= t <= now + 300 and relevant(tag, title):
            items.append((t, tag, title))
    return items


def pick_news(items: list[tuple[int, str, str]]) -> list[tuple[int, str, str]]:
    seen, out = set(), []
    for t, tag, title in sorted(items, reverse=True):
        key = title.lower()[:60]
        if key not in seen:
            seen.add(key)
            out.append((t, tag, title))
    return out[:NEWS_MAX]


def read_news(now: float) -> list[tuple[int, str, str]]:
    def one(feed: tuple[str, str]) -> list[tuple[int, str, str]]:
        try:
            return parse_feed(feed[0], fetch(feed[1]), now)
        except (OSError, http.client.HTTPException, ValueError, ET.ParseError) as e:
            print(f"feed skipped: {feed[1]}: {e}", file=sys.stderr)
            return []
    with ThreadPoolExecutor(len(FEEDS)) as pool:
        return pick_news([x for part in pool.map(one, FEEDS) for x in part])


def flow(klines: list[list]) -> tuple[float, float]:
    """Taker buys and sells in USD over the given klines."""
    buy = sum(float(k[10]) for k in klines)
    return buy, sum(float(k[7]) for k in klines) - buy


class Whales:
    """Large market orders of the last hour, read forward by trade id so none is counted twice."""

    def __init__(self) -> None:
        self.next_id: int | None = None
        self.orders: dict[tuple[int, int], float] = {}

    def add(self, trades: list[dict]) -> None:
        for t in trades:
            key = (t["T"], -1 if t["m"] else 1)  # m: the buyer was the maker, so the taker sold
            self.orders[key] = self.orders.get(key, 0.0) + float(t["p"]) * float(t["q"])
            self.next_id = t["a"] + 1

    def refresh(self, now: float, get=fetch) -> None:
        for _ in range(120):
            where = f"fromId={self.next_id}" if self.next_id is not None else f"startTime={int((now - WINDOW_S) * 1000)}&endTime={int(now * 1000)}"
            trades = json.loads(get(f"{BINANCE}aggTrades?symbol=BTCUSDT&limit=1000&{where}"))
            self.add(trades)
            if len(trades) < 1000:
                break
        floor = (now - WINDOW_S) * 1000
        self.orders = {k: v for k, v in self.orders.items() if k[0] >= floor}

    def summary(self) -> tuple[float, float, int]:
        big = [(k[1], v) for k, v in self.orders.items() if v >= WHALE_USD]
        return sum(v for s, v in big if s > 0), sum(v for s, v in big if s < 0), len(big)


def render(now: float, f1: tuple[float, float] | None, f4: tuple[float, float] | None, whales: tuple[float, float, int] | None, news: list[tuple[int, str, str]]) -> str:
    lines = [f"gpfeed|1|{int(now)}"]
    if f1 and f4:
        lines.append(f"flow|{f1[0]:.0f}|{f1[1]:.0f}|{f4[0]:.0f}|{f4[1]:.0f}")
    if whales:
        lines.append(f"whale|{whales[0]:.0f}|{whales[1]:.0f}|{whales[2]}")
    lines += [f"news|{t}|{tag}|{title}" for t, tag, title in news]
    return "\r\n".join(lines) + "\r\n"


def write(path: Path, text: str) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(text, encoding="ascii", newline="")
    for _ in range(5):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:                  # the EA is reading it this very moment
            time.sleep(0.2)
    print("gp_feed.txt busy, next refresh retries", file=sys.stderr)


def lock(port: int = LOCK_PORT) -> socket.socket | None:
    s = socket.socket()
    try:
        s.bind(("127.0.0.1", port))
        return s
    except OSError:
        s.close()
        return None


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--once", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--out", type=Path, default=OUT)
    a = p.parse_args()
    held = None if a.once or a.dry_run else lock()
    if held is None and not (a.once or a.dry_run):
        print("market feed already running", file=sys.stderr)
        return 0
    whales, news_at = Whales(), 0.0
    news: list = []
    while True:
        now, f1, f4, w = time.time(), None, None, None
        try:
            k = json.loads(fetch(f"{BINANCE}klines?symbol=BTCUSDT&interval=5m&limit=48"))
            f1, f4 = flow(k[-12:]), flow(k)
            whales.refresh(now)
            w = whales.summary()
        except (OSError, http.client.HTTPException, ValueError, KeyError, IndexError) as e:
            print(f"market data skipped: {e}", file=sys.stderr)
        if now - news_at >= NEWS_EVERY_S:
            news, news_at = read_news(now) or news, now
        text = render(now, f1, f4, w, news)
        print(text) if a.dry_run else write(a.out, text)
        if a.once or a.dry_run:
            return 0
        time.sleep(max(1.0, EVERY_S - (time.time() - now)))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        raise SystemExit(0)
