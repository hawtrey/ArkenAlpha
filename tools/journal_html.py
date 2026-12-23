"""The trade report as one HTML file: no script, no font, no request, so it opens anywhere and can be attached to a message.

    python tools/journal.py report --html week.html --days 7
    python tools/journal.py report --html public.html --percent      no money, only percent of the starting equity
"""
from __future__ import annotations

import sqlite3
from collections.abc import Callable, Sequence
from html import escape

W, H, PAD = 960, 260, 28
SIGNALS = {"pin": "pin bar", "eng": "engulfing", "imp": "impulse reversal", "vol": "volume climax"}
CSS = """
:root{color-scheme:dark}*{box-sizing:border-box}
body{margin:0;background:#0b0d13;color:#eceff6;font:15px/1.5 "Segoe UI",system-ui,sans-serif}
main{max-width:1040px;margin:0 auto;padding:40px 24px}
h1{margin:0;color:#e0b634;font-size:30px;font-weight:600}h2{margin:36px 0 10px;font-size:17px;font-weight:600}
p{margin:4px 0;color:#a8b0c2}
.kpi{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1px;margin:28px 0;background:#282e40;border:1px solid #282e40}
.kpi div{padding:16px;background:#161922}.kpi b{display:block;font-size:24px;font-weight:600;font-variant-numeric:tabular-nums}
.kpi div>span{color:#a8b0c2;font-size:13px}
.wrap{overflow-x:auto}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th{color:#a8b0c2;font-weight:400}th,td{padding:7px 10px;border-bottom:1px solid #1f2432;text-align:right;white-space:nowrap}
th:first-child,td:first-child{text-align:left}
.up{color:#64daa2}.down{color:#ff6b6b}svg{width:100%;height:auto;display:block}
"""


def tone(v: float) -> str:
    return "up" if v > 0 else "down" if v < 0 else ""


def curve(values: Sequence[float], show: Callable[[float], str]) -> str:
    """Running total after every basket, with the zero line."""
    total, points = 0.0, [0.0]
    for v in values:
        total += v
        points.append(total)
    lo, hi = min(points), max(points)
    span = (hi - lo) or 1.0
    xy = [(PAD + i * (W - 2 * PAD) / (len(points) - 1), H - PAD - (p - lo) / span * (H - 2 * PAD)) for i, p in enumerate(points)]
    zero = H - PAD - (0 - lo) / span * (H - 2 * PAD)
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Running total of the closed baskets: {escape(show(total))}">'
            f'<line x1="{PAD}" x2="{W - PAD}" y1="{zero:.1f}" y2="{zero:.1f}" stroke="#282e40"/>'
            f'<polyline points="{line}" fill="none" stroke="#e0b634" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<circle cx="{xy[-1][0]:.1f}" cy="{xy[-1][1]:.1f}" r="4" fill="#e0b634"/></svg>')


def table(head: Sequence[str], rows: Sequence[Sequence[str]]) -> str:
    """Cells are ready HTML: escape text before it gets here."""
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><tr>{"".join(f"<th>{h}</th>" for h in head)}</tr>{body}</table></div>'


def render(rows: Sequence[sqlite3.Row], groups: Callable[[Sequence[sqlite3.Row], str], list[tuple]], percent: bool) -> str:
    start = rows[0]["equity_after"] - rows[0]["net"]
    if percent and start <= 0:
        raise ValueError("no starting equity, percent cannot be computed")

    def show(v: float) -> str:
        shown = round(v / start * 100 if percent else v, 2)
        text = f"{shown:+,.2f}" if shown else "0.00"
        return text + ("%" if percent else "")

    def money(v: float) -> str:
        return f'<span class="{tone(v)}">{show(v)}</span>'

    nets = [r["net"] for r in rows]
    wins = [v for v in nets if v > 0]
    total, peak, fall = 0.0, 0.0, 0.0
    for v in nets:
        total += v
        peak = max(peak, total)
        fall = max(fall, peak - total)
    kpi = [(money(sum(nets)), "Net, estimated"), (str(len(rows)), "Baskets"), (f"{len(wins) / len(rows) * 100:.0f}%", "Closed in profit"),
           (money(-fall), "Largest fall between closes"), (str(max(r["levels"] for r in rows)), "Deepest grid level"),
           (f"{sum(r['hours'] for r in rows) / len(rows):.1f} h", "Average length")]
    parts = [f"<h1>ArkenAlpha</h1><p>Closed baskets, {escape(rows[0]['opened'][:10])} to {escape(rows[-1]['closed'][:10])}</p>",
             '<div class="kpi">' + "".join(f"<div><b>{v}</b><span>{n}</span></div>" for v, n in kpi) + "</div>",
             "<h2>Running total</h2>", curve(nets, show)]
    for title, key in (("Entry signal", "signal"), ("Exit reason", "exit_reason"), ("Deepest grid level", "levels"), ("Side", "side")):
        body = [(escape(SIGNALS.get(k, str(k or "-"))), str(n), f"{w:.0f}%", money(s), money(a)) for k, n, w, s, a in groups(rows, key)]
        parts += [f"<h2>By {title.lower()}</h2>", table((title, "Baskets", "Won", "Net", "Average"), body)]
    last = [(escape(r["closed"].replace("T", " ")[:16]), escape(r["side"] or "-"), escape(SIGNALS.get(r["signal"], r["signal"])), str(r["levels"]), money(r["net"])) for r in rows[-10:]]
    parts += ["<h2>Last baskets</h2>", table(("Closed", "Side", "Signal", "Levels", "Net"), last),
              "<p>Floating losses between closes are not in these figures. Net is an estimate before the final swap and commission.</p>"]
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f"<title>ArkenAlpha report</title><style>{CSS}</style></head><body><main>{''.join(parts)}</main></body></html>")
