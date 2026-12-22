"""Reader for the Experts log of a MetaTrader 5 terminal, shared by the journal and the notifier."""
from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterator

# "CL<TAB>0<TAB>03:44:58.637<TAB>GoldPulse5 (BTCUSD,M15)<TAB>[FILL  ] BUY 0.30 @ 46697.17 | #159584300"
LINE_RE = re.compile(r"^\S+\t\d+\t(\d\d):(\d\d):(\d\d)\.(\d+)\t[^\t]*\t\[(\w+)\s*\]\s?(.*)$")


@dataclass(frozen=True)
class Event:
    ts: datetime
    tag: str
    text: str


def find_logs_dir() -> Path:
    """MQL5/Logs next to this repository (the repository root is the MQL5 data folder)."""
    return Path(__file__).resolve().parent.parent / "Logs"


def read_text(path: Path) -> str:
    raw = path.read_bytes()
    for enc in ("utf-16", "utf-8-sig", "cp1252"):
        try:
            return raw.decode(enc)
        except UnicodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def parse_line(line: str, day: datetime) -> Event | None:
    m = LINE_RE.match(line.rstrip("\r\n"))
    if not m:
        return None
    h, mi, s, ms, tag, text = m.groups()
    ts = day.replace(hour=int(h), minute=int(mi), second=int(s), microsecond=int(ms.ljust(6, "0")[:6]))
    return Event(ts, tag.strip(), text.strip())


def day_of(path: Path) -> datetime | None:
    try:
        return datetime.strptime(path.stem, "%Y%m%d")
    except ValueError:
        return None


def iter_events(logs_dir: Path, tags: set[str] | None = None) -> Iterator[Event]:
    """All events of every daily log, oldest first. Keeps only the given tags when provided."""
    for path in sorted(logs_dir.glob("*.log")):
        day = day_of(path)
        if day is None:
            continue
        for line in read_text(path).splitlines():
            ev = parse_line(line, day)
            if ev and (tags is None or ev.tag in tags):
                yield ev
