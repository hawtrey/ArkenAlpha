<div align="center">

<a id="top"></a>

<img src="docs/img/social-preview.png" alt="ArkenAlpha: adaptive grid engine for BTCUSD on MetaTrader 5" width="100%">

<h3>Adaptive grid engine for BTCUSD on MetaTrader 5</h3>

<p>One basket at a time, a grid step that follows volatility, virtual exits and a full in-chart cockpit.</p>

**English** &nbsp;|&nbsp; [Español](docs/i18n/README.es.md) &nbsp;|&nbsp; [Português](docs/i18n/README.pt-BR.md) &nbsp;|&nbsp; [Русский](docs/i18n/README.ru.md) &nbsp;|&nbsp; [简体中文](docs/i18n/README.zh-CN.md)

<br>

[![CI](https://img.shields.io/github/actions/workflow/status/hawtrey/ArkenAlpha/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/hawtrey/ArkenAlpha/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-3.11-2ea44f?style=flat-square)](CHANGELOG.md)
[![Platform](https://img.shields.io/badge/MetaTrader-5-0b5394?style=flat-square)](#get-arkenalpha)
[![Language](https://img.shields.io/badge/MQL5-native-6f42c1?style=flat-square)](#how-it-works)
[![Symbol](https://img.shields.io/badge/BTCUSD-M15-f7931a?style=flat-square&logo=bitcoin&logoColor=white)](#get-arkenalpha)
[![Licence](https://img.shields.io/badge/EA-licensed-555?style=flat-square)](EULA.md)
[![Tools](https://img.shields.io/badge/tools-MIT-2ea44f?style=flat-square)](LICENSE)
[![Telegram](https://img.shields.io/badge/Telegram-@arkenmq5-26a5e4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

[![Get ArkenAlpha on Telegram](https://img.shields.io/badge/Get_ArkenAlpha-@arkenmq5-26a5e4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

<table>
<tr>
<td align="center" width="25%"><h2>+1,312 EUR</h2><sub>net profit, closed baskets</sub></td>
<td align="center" width="25%"><h2>+18.3%</h2><sub>account growth since 19 Dec 2026</sub></td>
<td align="center" width="25%"><h2>29 / 29</h2><sub>baskets closed in profit</sub></td>
<td align="center" width="25%"><h2>99 EUR</h2><sub>per month, or 399 EUR for life</sub></td>
</tr>
</table>

<sub>Forward test on a demo account, updated 23 Dec 2026. <a href="#forward-test">See the chart</a></sub>

**[Forward test](#forward-test)** &nbsp;·&nbsp;
**[Get ArkenAlpha](#get-arkenalpha)** &nbsp;·&nbsp;
**[How it works](#how-it-works)** &nbsp;·&nbsp;
**[Simulation results](#simulation-results)** &nbsp;·&nbsp;
**[Configuration](#configuration)** &nbsp;·&nbsp;
**[Tools](#open-tools)** &nbsp;·&nbsp;
**[Roadmap](#roadmap)**

</div>

<br>

| Symbol | Account | Terminal | Footprint |
|:---:|:---:|:---:|:---:|
| BTCUSD, tuned for M15 | Hedging, demo first | MetaTrader 5 build 5000+ | No DLL imports, no HTTP requests |

**ArkenAlpha** is a native MQL5 Expert Advisor for BTCUSD on a hedging account. It manages one basket at a
time, adjusts the distance between entries as volatility changes and tracks exits inside MetaTrader 5.

This repository is the public home of the project: documentation, the open tools that run beside the EA,
issues and discussions. The EA itself is distributed as a licensed build, see [Get ArkenAlpha](#get-arkenalpha).

## Forward test

The current build trading BTCUSD on real market prices. Every closed basket is plotted as account growth in percent.

<div align="center">
<img src="docs/img/demo-equity.svg" alt="Forward test, 19 to 23 December 2026: 29 baskets closed, all in profit, plus 18.3 percent" width="100%">
</div>

<sub>Demo account, estimated net before swap and commission. Past results do not guarantee future results.</sub>

## Get ArkenAlpha

Each build is compiled for its owner: it runs only on the one trading account it was made for and needs no internet
connection, no activation server and no DLL.

| Plan | Price | What you get |
|---|:---:|---|
| **Monthly** | **99 EUR** per month | A build for your account that runs until the end date, with every update released during that time. Renew to keep going. |
| **Lifetime** | **399 EUR** one payment | A build for your account with no end date, plus every future update. |

1. Message [@arkenmq5](https://t.me/arkenmq5) on Telegram with the plan and your MetaTrader 5 account number (one account per licence), plus the acceptance line from the [EULA](EULA.md). No refunds.
2. Pay through Wise (card, bank transfer or Wise balance, from any country) and you receive `ArkenAlpha.ex5` built for that account.
3. Copy it into your terminal's `MQL5/Experts/` folder, attach **ArkenAlpha** to a BTCUSD chart and allow algo trading.

Example first message:

```text
Hi, I'd like ArkenAlpha, Monthly plan.
Account: 12345678
Broker: <your broker>
I accept the ArkenAlpha EULA. I ask for delivery to start now and understand that I lose my right of withdrawal once the build is delivered. No refunds.
```

Lifetime costs about the same as four months of Monthly. When a monthly build reaches its end date the EA opens no new basket and keeps
managing an open basket until it closes, so nothing is left unattended. On an account the build was not made for,
the EA refuses to start and says so in the Experts log. Terms of use: [EULA.md](EULA.md).

> **Requirements:** MetaTrader 5 build 5000 or newer, a **hedging** account, symbol `BTCUSD` (tuned for M15) and
> algo trading enabled. Defaults are set for BTCUSD and no `.set` files are needed. For mobile alerts, add your
> MetaQuotes ID in *Tools > Options > Notifications*.

> [!WARNING]
> **Use a demo account first.** The default grid has no stop loss. A sustained adverse move can exhaust the account.
> Virtual exits require the EA to keep running and receiving ticks. [Real-tick validation is pending](#status-and-validation).

### Questions before you buy

<details>
<summary><b>Which broker and account do I need?</b></summary>

Any MetaTrader 5 broker that offers `BTCUSD` on a **hedging** account. The EA checks both when it starts and refuses to run otherwise. A low spread helps: by default it skips entries when the spread is above 50 pips.

</details>

<details>
<summary><b>How much capital do I need?</b></summary>

There is no fixed minimum, because it depends on your broker's minimum lot. Set `Lot mode` to *Risk based* and the cockpit shows `Risk at L8`, the real exposure, before the first trade. Start on a demo account.

</details>

<details>
<summary><b>Do I need a VPS?</b></summary>

For live trading, yes. Exits are virtual, so the terminal must stay on and connected. A VPS close to your broker's server or the MetaTrader built-in virtual hosting both work.

</details>

<details>
<summary><b>Does it need internet access or an activation server?</b></summary>

No. The licence is compiled into your build. The EA makes no web requests and loads no DLL.

</details>

<details>
<summary><b>What happens when a monthly licence ends?</b></summary>

The EA stops opening new baskets and keeps managing an open basket until it closes. The cockpit shows the end date and turns amber in the last seven days. Renew and you receive a new build.

</details>

<details>
<summary><b>Can I change account or broker?</b></summary>

Yes. Message [@arkenmq5](https://t.me/arkenmq5) with the new account number and you receive a build for it. A build never runs on two accounts.

</details>

<details>
<summary><b>Can I share or resell my copy?</b></summary>

No. Each build is locked to one account, and the [EULA](EULA.md) forbids copying, sharing and resale.

</details>

<details>
<summary><b>How do updates arrive?</b></summary>

Each new version is sent to you privately on Telegram as a build for your account. Monthly plans get the updates released during the paid period, Lifetime gets every future update. See the [changelog](CHANGELOG.md).

</details>

<details>
<summary><b>Can I get a refund?</b></summary>

No. Every build is compiled for your account and delivered at once, so all sales are final. Before paying you send the acceptance line from the [EULA](EULA.md), which includes this. Try the demo account and the Strategy Tester first.

</details>

<details>
<summary><b>Can I backtest it first?</b></summary>

Yes. The Strategy Tester is always allowed, on any account and with no end date.

</details>

## The cockpit

<p align="center">
  <img src="docs/img/cockpit.png" alt="ArkenAlpha cockpit beside the BTCUSD M15 chart" width="100%">
</p>

[Open the portrait view](docs/img/cockpit-vertical.png) · Demo account amounts are masked.

<details>
<summary><b>Read the dashboard and chart overlays</b></summary>

- **Scales to any screen.** All drawing is in logical pixels and a scale layer converts them using the DPI the terminal
  reports. The factor is re-checked every second, so dragging the chart to another monitor rebuilds the cockpit.
- **Risk at a glance.** The frame turns **orange** above 5 percent drawdown or one third of the grid, and **red** above
  10 percent or two thirds. Bars show drawdown and grid depth.
- **Chart overlays.** Major swing levels with HH/HL/LH/LL pills, the entry mark with its reason, BE / TP / TRAIL pills,
  the next three grid levels with their lot, and the level where the trailing stop arms.
- **Market zones.** H1 ranges with their value area and volume profile (tick volume). A range is drawn faintly while it forms and
  gets the name ACCUMULATION or DISTRIBUTION only after the break is confirmed. Zones are visual, no entry depends on them.
- **Context.** Previous day high and low, day open, the EMA 400 / 800 trend pair, and a band from break-even to the price.
- **Optional market feed.** BTC taker flow, large trades and headlines, collected by [`tools/market_feed.py`](tools/market_feed.py) outside the EA.
- **Floating P&L sparkline** and a **last-baskets strip** with a running total.
- **Candle countdown**, **USD high-impact news** box, fold on header click (remembered across restarts).
- **Licence row** with the plan and the days left.

</details>

## Features

| Area | Detail |
|---|---|
| Entries | Three signal families, one priority order |
| Profiles | Custom, Conservative, Aggressive, plus a **risk based lot** that sizes the start lot from the balance. The cockpit shows `Risk at L8` |
| Alerts | Push notifications to the mobile app: basket opened and closed, drawdown 5 and 10 percent, USD news in 15 minutes |
| Validation | Every input is range-checked at start with a message that names the input, the allowed range and the value received |
| Safety | Hedging and BTCUSD checks, spread, session and sideways filters, optional daily and floating targets and equity stop |
| Footprint | No direct HTTP requests or DLL imports. The EA writes the `gp_status.json` snapshot and the `gp_journal.sqlite` trade journal |

## How it works

```mermaid
flowchart LR
    T([Tick]) --> S[Scan positions]
    S --> B{Basket open?}
    B -- no --> F[Filters: session, spread, sideways]
    F --> G[Signal: sweep, reversal candle, pullback]
    G --> O[Open first order]
    B -- yes --> X{Exit check}
    X -- exit triggered --> C[Close basket]
    X -- hold --> L{Grid step reached and filters pass?}
    C --> W([Wait])
    L -- yes --> A[Add level: lot x multiplier]
    L -- no --> W
    O --> W
    A --> W
```

```mermaid
stateDiagram-v2
    [*] --> Scanning
    Scanning --> Open: signal passes the filters
    Open --> Open: price moves one step, add a level
    Open --> Trailing: profit above breakeven by the start distance
    Trailing --> Closed: price falls back by the gap
    Open --> Closed: virtual take profit, daily or floating target, equity stop
    Closed --> Scanning: flat, state reset
    note right of Open
        One basket, one breakeven,
        no stop loss
    end note
```

<details>
<summary><b>Signals, structure and grid in detail</b></summary>

- **Signals, in priority order:** liquidity sweep; reversal candle at a structural floor or ceiling (pin bar, engulfing,
  impulse reversal, volume climax); pullback inside the trend.
- **Structure:** an ATR zig-zag (1.5 ATR) over the last 400 closed bars gives trend, leg, retracement, floor and ceiling.
  Every threshold is a multiple of ATR or of the average range.
- **Grid:** level `n` uses `lot x multiplier^n`, floored to the broker lot step. Spacing is `step x VolScale`, with
  `VolScale = sqrt(ATR now / mean ATR of 500 bars)` clamped to 0.5-2. Take profit and trailing are **not** scaled.
- **Exit:** one lot-weighted breakeven for the basket, a virtual take profit and trailing stop, closed biggest lot first.
- **Recovery:** rebuilds the basket after a terminal restart and **adopts** the EA's own orders if the magic number
  changed (they carry the EA comment).

</details>

## Simulation results

One lever was consistent across four years of simulation: **making the grid step follow volatility**.

<div align="center">
<img src="docs/img/adaptive-step.png" alt="Maximum drawdown, fixed step versus adaptive step, 2023 to 2026" width="80%">
</div>

The entry signals, on the other hand, **showed no statistically significant edge over random entries**
(915,000 parameter combinations passed a robust test about as often as random twins). Risk is decided by the grid,
which is why the project invests in the grid, the cockpit and the risk controls rather than in more signals.

## Configuration

<details>
<summary><b>Inputs and defaults</b></summary>

| Group | Defaults |
|---|---|
| 1 Grid | profile custom, lot mode fixed, start lot 0.10, risk percent 10, multiplier 1.21, step 500 pips, max 31 orders |
| 2 Take profit | basket TP 15000 pips, stealth on |
| 3 Trailing | on, start 100 pips, gap 80 pips |
| 4 Targets | daily and floating targets off |
| 5 Risk | equity stop off (20 percent) |
| 6 Signal | sweep window and thresholds in multiples of the average range |
| 7 Filters | max spread 50, sideways filter on |
| 8 Schedule | 24 h, weekends on |
| 9 Execution | magic 101111, slippage 10 points, push alerts on, order comment |

| Profile | Step | Multiplier | Max orders |
|---|---|---|---|
| Custom | your inputs | your inputs | your inputs |
| Conservative | 900 pips | 1.10 | 31 |
| Aggressive | 400 pips | 1.27 | 31 |

`Lot mode = Risk based` picks the largest start lot whose loss stays inside `Risk percent` of the balance if the basket
reaches level 8 and price then moves one more step against it. It never goes below the broker minimum lot, so on small
accounts the `Risk at L8` row shows the real exposure of the minimum lot.

> [!NOTE]
> In simulation the profiles are **not** monotonic in risk. Capping the order count (12-15) or widening the step made
> the worst year (2024) *worse*, because a stuck basket with no stop loss cannot average.

</details>

Every input, its default and what it does: [docs/reference/inputs.md](docs/reference/inputs.md).

## Position scope

- On the chart symbol, the EA tracks positions with its magic number, magic 0 (including manual positions)
  and positions with another magic number whose comment matches the EA contact. Matching comments can cause
  positions from another EA to be adopted. Other symbols are excluded.
- Manual positions affect basket metrics and daily results. Automatic basket exits can close **manual positions**
  as well as bot positions. Broker-side TP adjustments apply only to positions classified as bot positions.
- The trade journal (`MQL5/Files/gp_journal.sqlite`) and `tools/reconcile.py` keep only bot and adopted positions:
  a manual position can be managed with a basket yet never appears in that basket's journal row or settlement.
- **CLOSE ALL TRADES** attempts to close all tracked positions and cancel pending orders on this symbol with
  the EA magic number or magic 0. Check remaining positions and orders in the terminal after pressing it.

## Status and validation

- Compiles with **0 errors and 0 warnings**, and every module also compiles on its own.
- **Never validated in the MetaTrader 5 Strategy Tester with real ticks.**
- Simulations use 2.08 million M1 bars (2023-2026), ignore swap and commission and use bars, not ticks.
- Entry signals show no proven edge. See [Simulation results](#simulation-results).

## Open tools

Everything here is MIT licensed, runs **outside** the EA, reads its logs or local files and never changes trading
behaviour. Python 3.12, standard library only.

| Tool | What it does |
|---|---|
| [`tools/journal.py`](tools/journal.py) | Prints the trade report from the EA journal or builds it from the Experts logs; reports by entry signal, exit reason, grid depth and side |
| [`tools/notifier.py`](tools/notifier.py) | Telegram notifier: basket opened and closed, warnings. Runs beside the terminal, so the EA keeps making no network calls |
| [`tools/market_feed.py`](tools/market_feed.py) | BTC flow, large trades and headlines for the cockpit, from public sources. Writes one local file the EA reads, display only |
| [`tools/reconcile.py`](tools/reconcile.py) | Compares the settled result per position from a deal export with the journal estimate, read-only |
| [`tools/mtlog.py`](tools/mtlog.py) | Experts log reader shared by the journal and the notifier |

```bash
python tools/journal.py report                 # trade report
python tools/notifier.py --dry-run             # print what would be sent
python tools/market_feed.py --dry-run          # print the market feed once
python -m unittest discover -s tests           # tests
```

Pull requests to the tools and the docs are welcome: read [CONTRIBUTING.md](CONTRIBUTING.md). The reasons behind
the fixed rules (no network, journal, order comment) are recorded as [architecture decisions](docs/adr/README.md).

## Security

The EA uses the terminal for calendar data and optional push alerts. It imports no DLLs and makes no network call,
the licence check included. Its local files (`gp_status.json`, `gp_journal.sqlite`) and the Experts log hold account
state: keep them local and mask amounts before sharing. See [SECURITY.md](SECURITY.md).

## Roadmap

| Priority | Work | Acceptance criteria |
|---|---|---|
| 1 | Reconcile the SQLite journal | Compare a closed demo basket with the Experts log. Match order count, exit reason and net result. Keep raw account data local. |
| 2 | Establish an MT5 baseline | Run the Strategy Tester on an isolated demo terminal with real ticks. Record commit, terminal build, symbol specification, dates, costs and tick coverage. |
| 3 | Check simulator fidelity | Replay the same period. Compare entry times, grid depth, exits and peak drawdown. Explain differences before tuning. |
| 4 | Test margin controls | Test insufficient margin, spread spikes, interrupted closes and restarts. Verify exits remain available when new orders are blocked. |
| 5 | Evaluate robustness | Freeze parameters before testing unseen periods. Compare fixed and adaptive spacing after costs and publish aggregate results including losing periods. |

## Community

[Discussions](https://github.com/hawtrey/ArkenAlpha/discussions) · [Support](SUPPORT.md) ·
[Code of conduct](CODE_OF_CONDUCT.md) · [Contributing](CONTRIBUTING.md) · [Cite](CITATION.cff) ·
Telegram [@arkenmq5](https://t.me/arkenmq5)

## Contributors

<a href="https://github.com/hawtrey/ArkenAlpha/graphs/contributors"><img src="https://contrib.rocks/image?repo=hawtrey/ArkenAlpha" alt="Contributors"></a>

New here? Pick an issue labelled [good first issue](https://github.com/hawtrey/ArkenAlpha/labels/good%20first%20issue) and read [CONTRIBUTING.md](CONTRIBUTING.md) before you open a pull request.

## Licence

The tools, tests and documentation in this repository are released under the [MIT licence](LICENSE).
The ArkenAlpha EA is proprietary and licensed per customer under the [EULA](EULA.md).
Release history in [CHANGELOG.md](CHANGELOG.md).

<div align="center">

<sub>Trading leveraged products carries a high risk of loss. Simulated results do not guarantee future results.</sub>

<br>

**[Back to top](#top)**

</div>
