<div align="center">

<a id="top"></a>

<img src="docs/img/social-preview.png" alt="ArkenAlpha: adaptive grid engine for BTCUSD on MetaTrader 5" width="100%">

<h3>Adaptive grid engine for BTCUSD on MetaTrader 5</h3>

<p>One basket at a time, a grid step that follows volatility, virtual exits and a full in-chart cockpit.</p>

**English** &nbsp;|&nbsp; [Español](docs/i18n/README.es.md) &nbsp;|&nbsp; [Português](docs/i18n/README.pt-BR.md) &nbsp;|&nbsp; [Русский](docs/i18n/README.ru.md) &nbsp;|&nbsp; [简体中文](docs/i18n/README.zh-CN.md)

<br>

[![CI](https://img.shields.io/github/actions/workflow/status/hawtrey/ArkenAlpha/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/hawtrey/ArkenAlpha/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-3.14-2ea44f?style=flat-square)](CHANGELOG.md)
[![Platform](https://img.shields.io/badge/MetaTrader-5-0b5394?style=flat-square)](#get-arkenalpha)
[![Language](https://img.shields.io/badge/MQL5-native-6f42c1?style=flat-square)](docs/how-it-works.md)
[![Symbol](https://img.shields.io/badge/BTCUSD-M15-f7931a?style=flat-square&logo=bitcoin&logoColor=white)](#get-arkenalpha)
[![Licence](https://img.shields.io/badge/EA-licensed-555?style=flat-square)](EULA.md)
[![Tools](https://img.shields.io/badge/tools-MIT-2ea44f?style=flat-square)](LICENSE)
[![Telegram](https://img.shields.io/badge/Telegram-@arkenmq5-26a5e4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

[![Get ArkenAlpha on Telegram](https://img.shields.io/badge/Get_ArkenAlpha-@arkenmq5-26a5e4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

<table>
<tr>
<td align="center" valign="top" width="25%"><h2>+$2,370</h2><sub>est. profit before swap and commission, +2,216 EUR at the rate of 24 Dec</sub></td>
<td align="center" valign="top" width="25%"><h2>+31.0%</h2><sub>closed-basket growth since 19 Dec 2026</sub></td>
<td align="center" valign="top" width="25%"><h2>53 / 54</h2><sub>baskets closed in profit</sub></td>
<td align="center" valign="top" width="25%"><h2>99 EUR</h2><sub>per month, or 399 EUR for life</sub></td>
</tr>
</table>

<sub>Forward test on a demo account, updated 26 Dec 2026. <a href="#forward-test">See the chart</a></sub>

**[Website](https://hawtrey.github.io/ArkenAlpha/)** &nbsp;·&nbsp;
**[Forward test](#forward-test)** &nbsp;·&nbsp;
**[Get ArkenAlpha](#get-arkenalpha)** &nbsp;·&nbsp;
**[The cockpit](#the-cockpit)** &nbsp;·&nbsp;
**[What to know first](#what-to-know-first)** &nbsp;·&nbsp;
**[Documentation](#documentation)**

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

ArkenAlpha trading BTCUSD on real market prices. Every closed basket is plotted as account growth in percent.

<div align="center">
<img src="docs/img/demo-equity.svg" alt="Forward test, 19 to 26 December 2026: 53 of 54 baskets closed in profit, +31.0 percent" width="100%">
</div>

<sub>Demo account, closed baskets only, estimated net before swap and commission. Evidence [F1](docs/validation.md#evidence). Past results do not guarantee future results.</sub>

## Get ArkenAlpha

Each build is compiled for its owner: it runs only on the one trading account it was made for and needs no internet
connection, no activation server and no DLL.

| Plan | Price | What you get |
|---|:---:|---|
| **Monthly** | **99 EUR** per month | A build for your account that runs until the end date, with every update released during that time. Renew to keep going. |
| **Lifetime** | **399 EUR** one payment | A build for your account with no end date, plus every future update. |

1. Message [@arkenmq5](https://t.me/arkenmq5) on Telegram with the plan and your MetaTrader 5 account number (one account per licence), plus the acceptance line from the [EULA](EULA.md). No refunds.
2. Pay through Wise (card, bank transfer or Wise balance, from any country) and you receive `ArkenAlpha.ex5` built for that account.
3. Copy it into your terminal's `MQL5/Experts/` folder, attach **ArkenAlpha** to a BTCUSD chart and allow algo trading. Step by step in [Getting started](docs/getting-started.md).

Example first message:

```text
Hi, I'd like ArkenAlpha, Monthly plan.
Account: 12345678
Broker: <your broker>
I accept the ArkenAlpha EULA. I ask for delivery to start now and understand
that I lose my right of withdrawal once the build is delivered. No refunds.
```

Lifetime costs about the same as four months of Monthly. When a monthly build reaches its end date the EA opens no new basket and keeps
managing an open basket until it closes, so nothing is left unattended. On an account the build was not made for,
the EA refuses to start and says so in the Experts log. Terms of use: [EULA.md](EULA.md).

> **Requirements:** MetaTrader 5 build 5000 or newer, a **hedging** account, symbol `BTCUSD` (tuned for M15) and
> algo trading enabled. Defaults are set for BTCUSD and no `.set` files are needed. For mobile alerts, add your
> MetaQuotes ID in *Tools > Options > Notifications*.

> [!WARNING]
> **Use a demo account first.** The default grid has no stop loss. A sustained adverse move can exhaust the account.
> Virtual exits require the EA to keep running and receiving ticks. [Real-tick validation is pending](docs/validation.md).

### Questions before you buy

<details>
<summary><b>Which broker and account do I need?</b></summary>

Any MetaTrader 5 broker that offers `BTCUSD` on a **hedging** account. The EA checks both when it starts and refuses to run otherwise. A low spread helps: by default it skips entries when the spread is above 50 pips.

</details>

<details>
<summary><b>How much capital do I need?</b></summary>

There is no fixed minimum, because it depends on your broker's minimum lot. Set `Lot mode` to *Risk based* and the cockpit shows `Est. loss, L8 + 1 step`, what the account would lose there, before the first trade. Start on a demo account.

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

The real interface with an example basket. Account amounts are masked. [See the panel with no orders open](docs/img/cockpit-vertical.png)

<details>
<summary><b>Read the dashboard and chart overlays</b></summary>

- **What matters comes first.** Floating P&L, grid level and the estimated loss at level 8 sit on top. The open basket comes next, only while there are orders.
- **One size on every chart.** On a low chart whole blocks move to the tab `MORE`, nothing shrinks or disappears.
- **One box with tabs.** News, crypto, results of the month and the facts of the bot.
- **Your layout.** The cockpit on the left or on the right, and up to three figures pinned to its top.
- **Any closed basket, again.** `RESULTS` has the month, today hour by hour, the latest baskets, and how they ended by entry and by market. A click plays one on the chart, order by order.
- **The next order in sight.** A bracket joins the price and the next order while the basket is losing.
- **Every key on a card.** Key `K` lists them: views, themes, ruler, private mode, what if price runs.
- **Nothing on top of anything.** Names, cards and the ruler take the spot that hides the fewest candles, and older zones are fainter than the current one.
- **Scales to any screen.** All drawing is in logical pixels and a scale layer converts them using the DPI the terminal
  reports. The factor is re-checked every second, so dragging the chart to another monitor rebuilds the cockpit.
- **Risk at a glance.** The frame turns **orange** above 5 percent drawdown or one third of the grid, and **red** above
  10 percent or two thirds. Bars show drawdown and grid depth.
- **Chart overlays.** Major swing levels with HH/HL/LH/LL pills, the entry mark with its reason, BE / TP / TRAIL pills,
  the next three grid levels with their lot, and the level where the trailing stop arms.
- **Market zones.** H1 ranges with their value area and volume profile (tick volume). A range is drawn faintly while it forms and
  gets the name ACCUMULATION or DISTRIBUTION only after the break is confirmed. Zones are visual, no entry depends on them.
- **Context.** Previous day high and low, day open, the nearest open swing of H4 above and below, the EMA 400 / 800 trend pair, and a band from break-even to the price.
- **Imbalances.** Prices of H1, M15 and M5 that a strong candle jumped over and nobody traded since. They shrink as price comes in and leave when filled.
- **Quiet, normal or wild.** The cockpit compares the market now with its last 28 days, and `RESULTS` shows how baskets ended in each.
- **Optional market feed.** BTC taker flow, large trades and headlines, collected by [`tools/market_feed.py`](tools/market_feed.py) outside the EA.
- **Floating P&L sparkline** and a **last-baskets strip** with a running total.
- **It says why it waits.** `Waiting for` names the filter that holds back a new basket, and the state turns red when algo trading is off or the terminal is offline. With a basket open the whole frame does.
- **CLOSE ALL needs two clicks**, so a slip does not close a basket.
- **Candle countdown**, **USD high-impact news** box, fold on header click (remembered across restarts).
- **Licence row** with the plan and the days left.

</details>

## Features

| Area | Detail |
|---|---|
| Entries | Three signal families, one priority order, with the four-hour average and fresh H1 imbalances to choose the side |
| Exits | Virtual trailing stop that grows by itself, up to half as much again, when the market is wilder than usual |
| Profiles | Custom, Conservative, Aggressive, plus a **risk based lot** that sizes the start lot from the balance. The cockpit shows `Est. loss, L8 + 1 step` |
| Alerts | Push notifications to the mobile app: basket opened and closed, drawdown 5 and 10 percent, USD news in 15 minutes. Warnings go first, quiet hours at night and sounds are optional |
| Validation | Every input is range-checked at start with a message that names the input, the allowed range and the value received |
| Safety | Hedging and BTCUSD checks, spread, session and sideways filters, optional daily and floating targets and equity stop |
| Footprint | No direct HTTP requests or DLL imports. The EA writes the `gp_status.json` snapshot and the `gp_journal.sqlite` trade journal |

## What to know first

- **The default grid has no stop loss.** A sustained move against the basket can empty the account.
- **The entries have no proven edge** over random ones in simulation. The grid decides the result and the risk.
- **It has never been validated in the Strategy Tester with real ticks.** The forward test above is a demo account and covers a few days.

The cockpit shows the risk before the first trade. [What has been measured and what has not](docs/validation.md).

## Documentation

| Page | What you find there |
|---|---|
| [Getting started](docs/getting-started.md) | Install, first checks, size, phone alerts, the first week, updates |
| [Status](docs/status.md) | Versions, known limits and what comes next |
| [Troubleshooting](docs/troubleshooting.md) | What each message means and what to do |
| [How it works](docs/how-it-works.md) | The tick pipeline, signals, structure, grid and exits |
| [Configuration](docs/configuration.md) | Defaults, profiles, risk based lot and which positions the EA manages |
| [Inputs reference](docs/reference/inputs.md) | Every input with its default and what it does |
| [Validation](docs/validation.md) | Simulation results, limits and roadmap |
| [Open tools](docs/tools.md) | Trade report, Telegram notifier, market feed and more, MIT licensed |
| [Security](SECURITY.md) | What the EA writes and how to report a problem |
| [Changelog](CHANGELOG.md) | Every version |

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
