"""The trade report as one HTML file: no script, no font, no request, so it opens anywhere and can be attached to a message.

    python tools/journal.py report --html week.html --days 7
    python tools/journal.py report --html public.html --percent      no money, only percent of the starting equity
"""
from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from datetime import date, datetime, timedelta
from html import escape
from statistics import median
from typing import Any

W, H, PAD = 960, 260, 28
LEFT = 74                       # room for the figures of the scale
SIGNALS = {"pin": "pin bar", "eng": "engulfing", "imp": "impulse reversal", "vol": "volume climax"}
CSS = """
:root{color-scheme:dark}*{box-sizing:border-box}
body{margin:0;background:#0b0d13;color:#eceff6;font:15px/1.5 "Segoe UI",system-ui,sans-serif}
main{max-width:1040px;margin:0 auto;padding:40px 24px}
h1{margin:0;color:#e0b634;font-size:30px;font-weight:600}h2{margin:40px 0 10px;font-size:18px;font-weight:600}
p{margin:4px 0;color:#a8b0c2;max-width:74ch}.lead{margin-top:18px;color:#eceff6;font-size:19px;line-height:1.45}
.kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;margin:28px 0;background:#282e40;border:1px solid #282e40}
@media(max-width:640px){.kpi{grid-template-columns:repeat(2,1fr)}}
.kpi div{padding:16px;background:#161922}.kpi b{display:block;font-size:24px;font-weight:600;font-variant-numeric:tabular-nums}
.kpi div>span{display:block;color:#a8b0c2;font-size:13px}
.wrap{overflow-x:auto}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th{color:#a8b0c2;font-weight:400}th,td{padding:7px 10px;border-bottom:1px solid #1f2432;text-align:right;white-space:nowrap}
th:first-child,td:first-child{text-align:left}
.up{color:#64daa2}.down{color:#ff6b6b}svg{width:100%;height:auto;display:block}
svg text{fill:#a8b0c2;font:13px "Segoe UI",system-ui,sans-serif;font-variant-numeric:tabular-nums}svg .v{fill:#eceff6;font-weight:600}
@media print{:root{color-scheme:light}body{background:#fff;color:#111}p,th,.kpi div>span{color:#444}.lead{color:#111}.kpi div{background:#fff}.up{color:#0a6b43}.down{color:#b3261e}svg text,svg .v{fill:#333}main{max-width:none;padding:0}.wrap{overflow:visible}thead{display:table-header-group}tr,.kpi,svg{break-inside:avoid}h2{break-after:avoid}th,td{padding:4px 6px;font-size:12px}}
"""
UP, DOWN, GOLD, GRID = "#64daa2", "#ff6b6b", "#e0b634", "#282e40"
Show = Callable[[float], str]
Row = dict[str, Any]


def tone(v: float) -> str:
    return "up" if v > 0 else "down" if v < 0 else ""


def steps(lo: float, hi: float) -> list[float]:
    """At most seven round figures that cover lo to hi, zero among them when it lies between."""
    raw = max(hi - lo, 0.01) / 5
    power = 10.0 ** math.floor(math.log10(raw))
    size = next(k * power for k in (1, 2, 2.5, 5, 10) if k * power >= raw * (1 - 1e-9))
    return [k * size for k in range(math.floor(lo / size + 1e-9), math.ceil(hi / size - 1e-9) + 1)] if hi > lo else [0.0, size]


def scale(values: Sequence[float], show: Show) -> tuple[Callable[[float], float], str]:
    """Height of a value, and the drawn scale."""
    marks = steps(min(0.0, *values), max(0.0, *values))
    lo, hi = marks[0], marks[-1]

    def y(v: float) -> float:
        return H - PAD - (v - lo) / (hi - lo) * (H - 2 * PAD)

    names = [show(m) for m in marks]
    if all(".00" in n for n in names):
        names = [n.replace(".00", "") for n in names]
    return y, "".join(f'<line x1="{LEFT}" x2="{W - PAD}" y1="{y(m):.1f}" y2="{y(m):.1f}" stroke="{"#5a647e" if m == 0 else GRID}"/>'
                      f'<text x="{LEFT - 10}" y="{y(m) + 4:.1f}" text-anchor="end">{escape(n)}</text>' for m, n in zip(marks, names))


def svg(label: str, body: str, height: int = H) -> str:
    return f'<svg viewBox="0 0 {W} {height}" role="img" aria-label="{escape(label)}">{body}</svg>'


def curve(rows: Sequence[Row], show: Show) -> str:
    """Running total: flat between closes, one step at each of them."""
    total, points = 0.0, [0.0]
    for r in rows:
        total += r["net"]
        points.append(total)
    y, grid = scale(points, show)
    x = [LEFT + i * (W - PAD - LEFT) / (len(points) - 1) for i in range(len(points))]
    path = f"M{x[0]:.1f},{y(points[0]):.1f}" + "".join(f" H{a:.1f} V{y(p):.1f}" for a, p in zip(x[1:], points[1:]))
    dots = "".join(f'<circle cx="{a:.1f}" cy="{y(p):.1f}" r="9" fill="transparent"><title>{escape(r["closed"].replace("T", " ")[:16])}: {escape(show(r["net"]))}, total {escape(show(p))}</title></circle>'
                   for a, p, r in zip(x[1:], points[1:], rows))
    return svg(f"Running total of the closed baskets: {show(total)}", f'{grid}<path d="{path}" fill="none" stroke="{GOLD}" stroke-width="2" stroke-linejoin="round"/>'
               f'<circle cx="{x[-1]:.1f}" cy="{y(total):.1f}" r="4" fill="{GOLD}"/><text class="v" x="{x[-1]:.1f}" y="{max(14.0, y(total) - 10):.1f}" text-anchor="end">{escape(show(total))}</text>{dots}')


def by_day(rows: Sequence[Row], show: Show) -> str:
    """One column per calendar day, empty days kept: a day without a close says something too."""
    first, last = (date.fromisoformat(rows[k]["closed"][:10]) for k in (0, -1))
    days = {first + timedelta(d): [0.0, 0] for d in range((last - first).days + 1)}
    for r in rows:
        cell = days[date.fromisoformat(r["closed"][:10])]
        cell[0] += r["net"]
        cell[1] += 1
    y, grid = scale([v for v, _ in days.values()], show)
    slot = (W - PAD - LEFT) / len(days)
    wide, body = min(48.0, slot * 0.62), []
    for k, (d, (v, n)) in enumerate(days.items()):
        mid, a, b = LEFT + (k + 0.5) * slot, y(max(v, 0.0)), y(min(v, 0.0))
        tip = f"{d:%a %d %b}: {show(v)} in {n} basket{'' if n == 1 else 's'}"
        if n:
            soft = min(4.0, (b - a) / 2)
            top = f"M{mid - wide / 2:.1f},{b:.1f} V{a + soft:.1f} Q{mid - wide / 2:.1f},{a:.1f} {mid - wide / 2 + soft:.1f},{a:.1f} H{mid + wide / 2 - soft:.1f} Q{mid + wide / 2:.1f},{a:.1f} {mid + wide / 2:.1f},{a + soft:.1f} V{b:.1f} Z"
            low = f"M{mid - wide / 2:.1f},{a:.1f} V{b - soft:.1f} Q{mid - wide / 2:.1f},{b:.1f} {mid - wide / 2 + soft:.1f},{b:.1f} H{mid + wide / 2 - soft:.1f} Q{mid + wide / 2:.1f},{b:.1f} {mid + wide / 2:.1f},{b - soft:.1f} V{a:.1f} Z"
            body.append(f'<path d="{top if v >= 0 else low}" fill="{UP if v >= 0 else DOWN}"><title>{escape(tip)}</title></path>')
            if len(days) <= 10:
                body.append(f'<text class="v" x="{mid:.1f}" y="{a - 7 if v >= 0 else b + 17:.1f}" text-anchor="middle">{escape(show(v))}</text>')
        if len(days) <= 10 or d.weekday() == 0:
            body.append(f'<text x="{mid:.1f}" y="{H + 12}" text-anchor="middle">{d:%a %d}</text>')
    return svg("Result of each day", grid + "".join(body), H + 20)


def depth(rows: Sequence[Row], show: Show) -> str:
    """Every basket: how deep the grid went, and what it left."""
    top = max(r["levels"] for r in rows)
    y, grid = scale([r["net"] for r in rows], show)
    placed: list[tuple[float, float]] = []
    body = []
    for r in rows:
        mid, cy = LEFT + (r["levels"] - 0.5) * (W - PAD - LEFT) / top, y(r["net"])
        half = (W - PAD - LEFT) / top / 2 - 6
        # the free place nearest to the middle; a full row starts again there
        x = next((mid + side for k in range(int(half // 6) + 1) for side in (k * 6, -k * 6) if all((mid + side - a) ** 2 + (cy - b) ** 2 >= 144 for a, b in placed)), mid)
        placed.append((x, cy))
        body.append(f'<circle cx="{x:.1f}" cy="{cy:.1f}" r="5" fill="{UP if r["net"] >= 0 else DOWN}" stroke="#0b0d13" stroke-width="2">'
                    f'<title>{escape(r["closed"].replace("T", " ")[:16])}: level {r["levels"]}, {escape(show(r["net"]))}</title></circle>')
    ticks = "".join(f'<text x="{LEFT + (k - 0.5) * (W - PAD - LEFT) / top:.1f}" y="{H + 12}" text-anchor="middle">{"level " if k == 1 else ""}{k}</text>' for k in range(1, top + 1))
    return svg("Deepest level and result of each basket", grid + ticks + "".join(body), H + 20)


def table(head: Sequence[str], rows: Sequence[Sequence[str]]) -> str:
    """Cells are ready HTML: escape text before it gets here."""
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{"".join(f'<th scope="col">{h}</th>' for h in head)}</tr></thead><tbody>{body}</tbody></table></div>'


def open_loss(r: Any, percent: bool) -> float:
    """Worst open result of a basket, in money or in percent of the account when it opened. Old databases do not have it."""
    loss, had = dict(r).get("mae") or 0.0, (r["equity_after"] or 0.0) - r["net"]
    return loss if not percent else loss / had * 100 if had > 0 else 0.0


def fill_cells(fills: Sequence[tuple], when: str) -> list[tuple]:
    return [({"in": "Opening", "out": "Closing"}.get(e, escape(str(e))) + when, str(n) if not known or known[0] == n else f"{n} ({known[0]} measured)", "-" if slip is None else f"{slip:+.1f} pips", "-" if ms is None else f"{ms:.0f} ms", "-" if sp is None else f"{sp:.1f} pips")
            for e, n, slip, ms, sp, *known in fills]


WHOLE_MIN = 228                 # minutes with a price in the four hours: fewer and the figure is marked


def refused_table(now: tuple[list[tuple[str, str, int]], int] | None, before: tuple[list[tuple[str, str, int]], int] | None) -> list[str]:
    """What the broker did not accept, beside the week before. Empty without any log."""
    if now is None:
        return []
    a, b = ({(what, why): n for what, why, n in part[0]} if part else {} for part in (now, before))
    head = "<h2>What the broker refused</h2>"
    note = f"<p>From the Experts logs of {now[1]} day{'' if now[1] == 1 else 's'}{f', {before[1]} the week before' if before else ', none of the week before'}. The logs keep the time of this computer.</p>"
    if not a and not b:
        return [head, "<p>Nothing: the logs show no refused order or close.</p>", note]
    body = [(escape(what), escape(why or "-"), str(a.get((what, why), 0)), str(b.get((what, why), 0)) if before else "-") for what, why in {**a, **b}]
    return [head, table(("What", "Reason", "This week", "Week before"), body), note]


def after_exit(rows: Sequence[Row]) -> list[str]:
    """What price did in the four hours after each close, in pips. Empty for a journal without it."""
    seen = [r for r in rows if r.get("after_end") is not None]
    if not seen:
        return []
    def part(r: Row) -> str:
        n = r.get("after_minutes")
        return "" if n is None or n >= WHOLE_MIN else f" ({n / 2.4:.0f}% of the minutes)"

    more = sum(r["after_end"] > 0 for r in seen)
    text = (f"Four hours after the close price stood further in favour in {more} of {len(seen)} and against in {sum(r['after_end'] < 0 for r in seen)}. In the middle basket it went on {median(r['after_best'] for r in seen):,.0f} pips "
            f"in favour at best and {median(r['after_worst'] for r in seen):,.0f} against at worst.")
    body = [(escape(r["closed"].replace("T", " ")[:16]), escape(r["side"] or "-"), f"{r['after_best']:,.0f}", f"{r['after_worst']:,.0f}", f'<span class="{tone(r["after_end"])}">{r["after_end"]:+,.0f}</span>{part(r)}') for r in seen]
    return ["<h2>After the exit</h2>", f"<p>{text}</p>", table(("Closed", "Side", "Went on, pips", "Went against", "After 4 hours"), body),
            "<p>A look back, not a trade that was there to take: nobody knows the best price until it has passed.</p>"]


def between(lo: float, hi: float) -> str:
    return f"{lo:.0f} to {hi:.0f}%"


def lead(rows: Sequence[Row], show: Show, before: Sequence[Row]) -> str:
    """The week in two or three sentences, from the figures alone."""
    n, won, net = len(rows), sum(r["net"] > 0 for r in rows), sum(r["net"] for r in rows)
    worst, deep = min(rows, key=lambda r: r["net"]), max(rows, key=lambda r: r["levels"])
    text = f"{n} basket{'' if n == 1 else 's'} closed, {'all' if won == n else won} in profit, for a net of {show(net)}."
    text += (f" The worst one lost {show(-worst['net']).lstrip('+')} at level {worst['levels']}." if worst["net"] < 0 else f" The deepest went to level {deep['levels']} and left {show(deep['net'])}.")
    if before:
        text += f" The period before closed {len(before)} for {show(sum(r['net'] for r in before))}."
    return text


def render(closed: Sequence[Any], groups: Callable[..., list[tuple]], percent: bool, before: Sequence[Any] = (),
           fills: Sequence[tuple] = (), title: str = "", likely: Callable[[int, int], tuple[float, float]] | None = None, fills_before: Sequence[tuple] = (),
           period: str = "", refused: Sequence[str] = ()) -> str:
    start = closed[0]["equity_after"] - closed[0]["net"]
    if percent and start <= 0:
        raise ValueError("no starting equity, percent cannot be computed")

    unit = 100 / start if percent else 1.0             # everything below is already in the unit shown, so the scales are round
    rows, before = ([{**dict(r), "net": r["net"] * unit, "mae": open_loss(r, percent)} for r in part] for part in (closed, before))
    worst = min(open_loss(r, True) for r in closed)

    def show(v: float) -> str:
        shown = round(v, 2)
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
    hours = sum(r["hours"] for r in rows) / len(rows)
    kpi = [(money(sum(nets)), "Net, estimated"), (f"{len(wins)} of {len(rows)}", "Baskets closed in profit"), (money(sum(nets) / len(rows)), "Average basket"),
           (money(min(r["mae"] for r in rows)), "Deepest open loss"),
           (money(-fall), "Largest fall between closes"), (str(max(r["levels"] for r in rows)), "Deepest grid level"), (f"{hours:.1f} h", "Average length"), (f"{max(r['hours'] for r in rows):.1f} h", "Longest basket")]
    span = f"{datetime.fromisoformat(rows[0]['opened']):%d %B} to {datetime.fromisoformat(rows[-1]['closed']):%d %B %Y}"
    parts = [f"<h1>ArkenAlpha</h1><p>{escape(title + ', ' if title else '')}{span}</p>{f'<p>{escape(period)}</p>' if period else ''}", f'<p class="lead">{escape(lead(rows, show, before))}{escape(f' On the way one basket was {-worst:.0f}% of the account down.') if worst <= -1 else ''}</p>',
             '<div class="kpi">' + "".join(f"<div><b>{v}</b><span>{n}</span></div>" for v, n in kpi) + "</div>",
             "<h2>Running total</h2>", curve(rows, show), "<h2>Result of each day</h2>", by_day(rows, show),
             "<h2>How deep each basket went</h2>", depth(rows, show)]
    for name, key in (("Entry signal", "signal"), ("Exit reason", "exit_reason"), ("Side", "side")):
        body = [(escape(SIGNALS.get(k, str(k or "-"))), str(n), f"{w:.0f}%", *([between(*likely(round(w * n / 100), n))] if likely else []), money(s), money(a)) for k, n, w, s, a in groups(rows, key)]
        parts += [f"<h2>By {name.lower()}</h2>", table((name, "Baskets", "Won", *(["Likely between"] if likely else []), "Net", "Average"), body)]
    if likely:
        parts.append("<p>Likely between: where the true share of winners is, 95 times in 100, for this many baskets. All won with few baskets still leaves a wide range. A grid wins often and loses rarely but large, so a high share alone does not say that it earns.</p>")
    if fills:
        parts += ["<h2>How the broker filled the orders</h2>", table(("Orders", "Fills", "Slip, plus is worse", "Time", "Spread"), [*fill_cells(fills, ""), *fill_cells(fills_before, " before")])]
        if fills_before:
            parts.append("<p>Before: every fill of the journal before this period.</p>")
    parts += [*refused, *after_exit(rows)]
    last = [(escape(r["closed"].replace("T", " ")[:16]), escape(r["side"] or "-"), escape(SIGNALS.get(r["signal"], r["signal"])), str(r["levels"]), f"{r['hours']:.1f} h", money(r["mae"]), money(r["net"])) for r in rows]
    parts += ["<h2>Every basket</h2>", table(("Closed", "Side", "Signal", "Levels", "Length", "Worst open", "Net"), last),
              f"<p>The charts only count closed baskets: the open loss on the way is in the column Worst open, as the journal saw it{', in percent of the account when the basket opened' if percent else ''}. Net is an estimate before the final swap and commission.</p>"]
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f"<title>ArkenAlpha report</title><style>{CSS}</style></head><body><main>{''.join(parts)}</main></body></html>")
