#!/usr/bin/env python3
"""Telegram notifier. Follows the newest Experts log and sends the events that matter.

It runs OUTSIDE the terminal on purpose: the EA makes no network calls. Reads logs only, never touches the EA.

    set TELEGRAM_BOT_TOKEN=123:abc   (from @BotFather)
    set TELEGRAM_CHAT_ID=-100...     (chat or channel id)
    python tools/notifier.py             follow the log and send
    python tools/notifier.py --dry-run   print what would be sent
    python tools/notifier.py --replay 20  show the last 20 events as messages (dry run)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mtlog import Event, day_of, find_logs_dir, parse_line, read_text  # noqa: E402

FILL_RE = re.compile(r"(BUY|SELL)\s+([\d.]+)\s+@\s+([\d.]+)")
EXIT_RE = re.compile(r"^(.*?)\s+\|.*?\|\s+(\d+)\s+orders?\s+([\d.]+)\s+lots\s+\|\s+net\s+([+-][\d.]+)\s+(\w+)\s+\|\s+equity\s+([\d.]+)")
INTERESTING = {"FILL", "GRID", "EXIT", "WARN", "HALT", "STOP", "ADOPT", "REJECT", "FAIL", "NEWS", "RESUME"}


class Formatter:
    """Turns log events into short English messages. One basket is announced once, grid levels as updates."""

    def __init__(self) -> None:
        self.open_basket = False

    def format(self, ev: Event) -> str | None:
        if ev.tag == "FILL":
            m = FILL_RE.search(ev.text)
            if not m:
                return None
            if not self.open_basket:
                self.open_basket = True
                return f"Basket opened: {m.group(1)} {m.group(2)} lots @ {m.group(3)}"
            return None
        if ev.tag == "GRID":
            return "Grid: " + ev.text.split("|")[0].strip() + (" | " + ev.text.split("|")[-1].strip() if "|" in ev.text else "")
        if ev.tag == "EXIT":
            m = EXIT_RE.match(ev.text)
            self.open_basket = False
            if not m:
                return "Basket closed: " + ev.text
            icon = "+" if float(m.group(4)) >= 0 else "-"
            return f"Basket closed ({icon}) {m.group(4)} {m.group(5)} | {m.group(1)} | {m.group(2)} order{"" if m.group(2) == "1" else "s"}, {m.group(3)} lots | equity {m.group(6)}"
        if ev.tag == "NEWS" and "in 15 min" not in ev.text and "released" not in ev.text and "next:" in ev.text:
            return None
        if ev.tag in {"WARN", "HALT", "STOP", "ADOPT", "REJECT", "FAIL", "RESUME", "NEWS"}:
            return f"{ev.tag}: {ev.text}"
        return None


def send(token: str, chat: str, text: str) -> None:
    data = urllib.parse.urlencode({"chat_id": chat, "text": text[:4000], "disable_web_page_preview": "true"}).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage", data=data)
    with urllib.request.urlopen(req, timeout=15) as r:
        if not json.load(r).get("ok"):
            raise RuntimeError("Telegram rejected the message")


def newest_log(logs: Path) -> Path | None:
    files = [p for p in logs.glob("*.log") if day_of(p)]
    return max(files, key=lambda p: p.name) if files else None


def replay(logs: Path, n: int) -> list[str]:
    fmt, out = Formatter(), []
    for path in sorted(p for p in logs.glob("*.log") if day_of(p))[-3:]:
        day = day_of(path)
        if day is None:
            continue
        for line in read_text(path).splitlines():
            ev = parse_line(line, day)
            if ev and ev.tag in INTERESTING and (m := fmt.format(ev)):
                out.append(f"{ev.ts:%m-%d %H:%M} {m}")
    return out[-n:]


def follow(logs: Path, dry: bool, interval: float) -> None:
    token, chat = os.getenv("TELEGRAM_BOT_TOKEN", ""), os.getenv("TELEGRAM_CHAT_ID", "")
    if not dry and not (token and chat):
        sys.exit("Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID, or use --dry-run.")
    fmt, current, seen = Formatter(), None, 0
    print("following", logs, "(dry run)" if dry else "")
    while True:
        path = newest_log(logs)
        day = day_of(path) if path else None
        if path is None or day is None:
            time.sleep(interval)
            continue
        lines = read_text(path).splitlines()
        if path != current:
            current, seen = path, len(lines)          # start at the end of a new file: no backlog flood
        for line in lines[seen:]:
            ev = parse_line(line, day)
            if ev and ev.tag in INTERESTING and (msg := fmt.format(ev)):
                text = f"ArkenAlpha | {msg}"
                print(datetime.now().strftime("%H:%M:%S"), text)
                if not dry:
                    try:
                        send(token, chat, text)
                    except (urllib.error.URLError, RuntimeError, OSError) as exc:
                        print("send failed:", exc, file=sys.stderr)
        seen = len(lines)
        time.sleep(interval)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--logs", type=Path, default=find_logs_dir())
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--replay", type=int, metavar="N")
    p.add_argument("--interval", type=float, default=5.0)
    a = p.parse_args()
    if a.replay:
        print("\n".join(replay(a.logs, a.replay)))
        return 0
    try:
        follow(a.logs, a.dry_run, a.interval)
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
