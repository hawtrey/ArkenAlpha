<div align="center">

<a id="top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/hero-dark.webp">
  <img src="docs/img/hero-light.webp" alt="ArkenAlpha, adaptive grid engine for BTCUSD on MetaTrader 5: a grid step that follows volatility, one exit for the whole basket, the risk before the first trade, no DLL and no web requests" width="100%">
</picture>

<h3>Adaptive grid engine for BTCUSD on MetaTrader 5</h3>

<p>One basket at a time, a grid step that follows volatility, virtual exits and a full in-chart cockpit.</p>

**English** &nbsp;|&nbsp; [Español](docs/i18n/README.es.md) &nbsp;|&nbsp; [Português](docs/i18n/README.pt-BR.md) &nbsp;|&nbsp; [Русский](docs/i18n/README.ru.md) &nbsp;|&nbsp; [简体中文](docs/i18n/README.zh-CN.md)

<br>

[![CI](https://img.shields.io/github/actions/workflow/status/hawtrey/ArkenAlpha/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/hawtrey/ArkenAlpha/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-3.15-2ea44f?style=flat-square)](CHANGELOG.md)
[![Platform](https://img.shields.io/badge/MetaTrader-5-0b5394?style=flat-square)](#get-arkenalpha)
[![Symbol](https://img.shields.io/badge/BTCUSD-M15-f7931a?style=flat-square&logo=bitcoin&logoColor=white)](#get-arkenalpha)
[![Licence](https://img.shields.io/badge/EA-licensed-555?style=flat-square)](EULA.md)

[![Get ArkenAlpha on Telegram](https://img.shields.io/badge/Get_ArkenAlpha-@arkenmq5-26a5e4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

<table>
<tr>
<td align="center" valign="top" width="25%"><h2>+$2,370</h2><sub>est. profit before swap and commission, +2,216 EUR at the rate of 24 Dec</sub></td>
<td align="center" valign="top" width="25%"><h2>+31.0%</h2><sub>closed-basket growth since 19 Dec 2026</sub></td>
<td align="center" valign="top" width="25%"><h2>53 / 54</h2><sub>baskets closed in profit</sub></td>
<td align="center" valign="top" width="25%"><h2>99 EUR</h2><sub>per month, or 399 EUR for life</sub></td>
</tr>
</table>

<sub>Forward test on a demo account, closed baskets only, before swap and commission, updated 26 Dec 2026. <a href="#forward-test">See the chart</a></sub>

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

## One basket, from the first order to the exit

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/img/basket-still.webp">
  <img src="docs/img/basket.webp" alt="Animation: a first buy order, two more as price falls one grid step each time, the breakeven that moves closer, and the trailing stop that closes the three orders" width="100%">
</picture>

<sub>Real BTCUSD candles of 15 December 2026, played again with an example basket. The step of the grid, the lots and the trailing stop are the ones the EA uses. The entry was chosen for the example, so this is not a result.</sub>

## Forward test

ArkenAlpha trading BTCUSD on real market prices. Every closed basket is plotted as account growth in percent.

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/demo-equity.svg">
  <img src="docs/img/demo-equity-light.svg" alt="Forward test, 19 to 26 December 2026: 53 of 54 baskets closed in profit, +31.0 percent" width="100%">
</picture>
</div>

<sub>Demo account, closed baskets only, estimated net before swap and commission. Evidence [F1](docs/validation.md#evidence). Past results do not guarantee future results.</sub>

## The cockpit

Small windows on the real interface, with an example basket and the amounts masked.

<table>
<tr>
<td width="33%" valign="top"><img src="docs/img/feature/risk.webp" alt="" width="100%"><br><b>Risk comes first</b><br><sub>Result, grid level and the estimated loss at level 8, above everything else.</sub></td>
<td width="33%" valign="top"><img src="docs/img/feature/basket.webp" alt="" width="100%"><br><b>The open basket</b><br><sub>Breakeven, next order, trailing stop and target, each with its distance.</sub></td>
<td width="33%" valign="top"><img src="docs/img/feature/exit.webp" alt="" width="100%"><br><b>The exit on the chart</b><br><sub>Where the trailing stop arms, the breakeven and how far away they are.</sub></td>
</tr>
<tr>
<td width="33%" valign="top"><img src="docs/img/feature/zone.webp" alt="" width="100%"><br><b>Zones with volume</b><br><sub>H1 ranges and where most of the volume traded. Visual, no entry depends on them.</sub></td>
<td width="33%" valign="top"><img src="docs/img/feature/market.webp" alt="" width="100%"><br><b>The market in words</b><br><sub>Spread, volatility against the last 28 days, trend and H4 levels.</sub></td>
<td width="33%" valign="top"><img src="docs/img/feature/news.webp" alt="" width="100%"><br><b>News before it hits</b><br><sub>High impact USD events, the time left and how much they usually move.</sub></td>
</tr>
</table>

[The whole screen](docs/img/cockpit.png) · [With no orders open](docs/img/cockpit-vertical.png) · [Every part explained](docs/cockpit.md)

## Get ArkenAlpha

Each build is compiled for its owner: it runs only on the one trading account it was made for. The licence works offline,
with no activation server and no DLL. To trade, MetaTrader 5 has to stay open and connected to your broker.

| Plan | Price | What you get |
|---|:---:|---|
| **Monthly** | **99 EUR** per month | A build for your account that runs until the end date, with every update released during that time. Renew to keep going. |
| **Lifetime** | **399 EUR** one payment | A build for your account with no end date, plus every future update. |

1. Message [@arkenmq5](https://t.me/arkenmq5) on Telegram with the plan, your MetaTrader 5 account number and its server name, like `YourBroker-Live` (one account per licence), plus the acceptance line from the [EULA](EULA.md). No refunds.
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

Yes. Message [@arkenmq5](https://t.me/arkenmq5) with the new account number and server name and you receive a build for it. A build never runs on two accounts.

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
| [The cockpit](docs/cockpit.md) | Every part of the panel and the chart |
| [How it works](docs/how-it-works.md) | The tick pipeline, signals, structure, grid and exits |
| [Configuration](docs/configuration.md) | Defaults, profiles, risk based lot and which positions the EA manages |
| [Inputs reference](docs/reference/inputs.md) | Every input with its default and what it does |
| [Validation](docs/validation.md) | Simulation results, limits and roadmap |
| [Open tools](docs/tools.md) | Trade report, Telegram notifier, market feed and more, MIT licensed |
| [Security](.github/SECURITY.md) | What the EA writes and how to report a problem |
| [Changelog](CHANGELOG.md) | Every version |

## Community

[Discussions](https://github.com/hawtrey/ArkenAlpha/discussions) · [Support](.github/SUPPORT.md) ·
[Code of conduct](.github/CODE_OF_CONDUCT.md) · [Contributing](.github/CONTRIBUTING.md) · [Cite](CITATION.cff) ·
Telegram [@arkenmq5](https://t.me/arkenmq5)

## Contributors

<a href="https://github.com/hawtrey/ArkenAlpha/graphs/contributors"><img src="https://contrib.rocks/image?repo=hawtrey/ArkenAlpha" alt="Contributors"></a>

New here? Pick an issue labelled [good first issue](https://github.com/hawtrey/ArkenAlpha/labels/good%20first%20issue) and read [CONTRIBUTING.md](.github/CONTRIBUTING.md) before you open a pull request.

## Licence

The tools, tests and documentation in this repository are released under the [MIT licence](LICENSE).
The ArkenAlpha EA is proprietary and licensed per customer under the [EULA](EULA.md).
Release history in [CHANGELOG.md](CHANGELOG.md).

<div align="center">

<sub>Trading leveraged products carries a high risk of loss. Simulated results do not guarantee future results.</sub>

<br>

**[Back to top](#top)**

</div>
