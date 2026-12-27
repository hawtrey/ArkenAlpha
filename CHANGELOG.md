# Changelog

All notable changes to this project are documented here.

## 3.15 - 2026-12-27

For MetaTrader 5 build 5000 or newer. [Install](docs/getting-started.md#install) · [Update](docs/getting-started.md#update) · [Known limits](docs/status.md#known-limits)

Nothing changes in how the bot trades. Old .set files keep working.

### Fixed
- The box with news, crypto and results stays under the cockpit while a basket is open. In 3.14 it became a strip of one line. The filters stand in its tab `MORE` for as long as the basket is open.

### Documentation
- An animation of one basket, from the first order to the exit: real candles played again with an example basket.
- A new front page in light and dark, six windows on the cockpit, and [a page that explains every part of it](docs/cockpit.md).
- Contributing, support, security and conduct now live in the folder `.github`.

## 3.14 - 2026-12-26

For MetaTrader 5 build 5000 or newer. [Install](docs/getting-started.md#install) · [Update](docs/getting-started.md#update) · [Known limits](docs/status.md#known-limits)

This version changes how the bot trades. Old .set files keep working.

### Trading
- **Exits.** The trailing stop sizes itself. Your two inputs are the base for the quieter half of the last 28 days, and from there both grow with the market, up to half as much again.
- **Grid.** The distance between orders is never under your input `Grid step`. It still opens up to twice as wide in a wild market, and now from the first tick after a start.
- **Entries.** At a top or a floor the four-hour average of 200 has a say in the side, also for a sweep made by a strong candle. During the hour after H1 leaves an imbalance, a signal against it is traded with it. Two inputs, on by default. No entry is lost, some change side.
- **Orders.** When the broker does not answer, the bot looks whether the order was filled before it sends it again.
- A change of timeframe with a basket open keeps the trailing stop that was armed, and an exit that was cut in half is finished after a restart.

### Added
- Imbalances of H1, M15 and M5, the nearest open swing of H4 above and below, and where the last push began.
- The cockpit says if the market is `QUIET`, `NORMAL` or `WILD` against its last 28 days.
- `RESULTS` has six pages: also how the baskets of each entry and of each kind of market ended, and what a rule under study would have done.
- Replay goes back, pauses and jumps to the end. The card of a closed basket gives its average exit price and who closed it.
- The dot of every order says the price asked, the pips lost or won and the time the fill took.
- The first sentence says which way and how many pips to the next order and to the trailing stop, and why adding is paused.

### Changed
- Nothing on the chart stands on something else: names, cards, the ruler and the levels take the place that hides the least.
- Every distance has its unit, and the pills of a basket have three columns: name, price and details.
- The frame is red while a basket is open and no order can be sent, and the sentence says how to turn trading on.
- `Est. loss, L8 + 1 step` says what it counts, and `Orders won` replaces `Win rate`.
- Private mode also hides the drawdown in percent and the money of the ruler.

### Fixed
- At the change of day the result of yesterday no longer counts for the daily target if the history cannot be read.
- Playing again an old basket without its orders in the history could stop the bot.
- A basket that closes while the terminal is off keeps its result in the journal when the deals tell it.
- A news alert is sent also when the calendar arrives late, with the minutes that are left.
- Two copies of the bot with different magic numbers are warned about.

## 3.13 - 2026-12-25

For MetaTrader 5 build 5000 or newer. [Install](docs/getting-started.md#install) · [Update](docs/getting-started.md#update) · [Known limits](docs/status.md#known-limits)

### Added
- The cockpit on the left or on the right, and up to three figures of your choice pinned to its top.
- `RESULTS` has three pages: the month, today hour by hour and the latest baskets. A click plays a closed basket again on the chart, order by order.
- Volume at each price of the day and of the week, and the candles of the next timeframe around these. Off until you ask, the bot does not use them.
- A zone whose edge changed its role carries a mark, and a click on a candle reads that candle.
- Alerts have a level: a warning goes first and says NOW, the others travel together. Quiet hours at night and sounds are off until you turn them on.
- Zones that something else deletes from the chart come back within seconds.
- The start card says what was read back from the run before and what was worked out again.
- `journal.py`: the report says the interval it covers, the days without a log and how many fills could be measured. `reconcile.py` shows the way from the trading result to the settled net and why a basket cannot be settled.
- [Status](docs/status.md) with the known limits, a guide for the first week and one for the second day.
- A click on the chart says what is there: the life of a zone, what a line is and how far price is from it, why the basket opened.
- Four studies, off until you ask: sessions, volume weighted price, open gaps and resting liquidity. The bot does not use them.
- Keys to leave only the candles, undo the last look and make everything larger or smaller. `CRYPTO` shows how much BTC moves in each hour.
- With a basket open, one sentence says how far the next order and the trailing stop are, and every price of the basket shows its distance.
- Every input says its unit and what it does. Old .set files keep working.
- A wrong input opens a window that lists what to correct, and the start card names inputs that contradict each other.
- Every order is asked to close once, and CLOSE ALL says what is still open.
- The bot decides before it paints or writes to the phone.
- One box with tabs under the cockpit, or a strip on low charts: `NEWS`, `CRYPTO`, `RESULTS` and `BOT`. `RESULTS` has a calendar of the month and the deepest open loss of a closed basket.
- On a low chart whole blocks of the cockpit move to the tab `MORE`. Nothing shrinks or disappears.
- A card explains every figure under the mouse, and key `K` lists every key.
- Key `W`: what the account would lose if price ran 5, 10 or 20 percent against the basket. It only counts.
- Themes, views, private mode, a ruler and the cockpit as one bar. What you choose survives a restart.
- A bracket from the price to the next order while the basket is losing, with the distance that is left.
- The latest zones of H4 and D1 as thin rails beside the price scale.
- Closed baskets as a point on the chart, with the result in the tip. A click shows the line from the first order.
- A tour on the first start, and after every start a card that says which build is running and whether it took over an open basket.
- The mark of the brand in the header, and dates that name their month.
- When the terminal paints slowly the cockpit rests, so the EA is back at the prices sooner.
- Two messages a day to the phone: result, open basket, next event.
- Market feed: funding, open interest, mood, US premium and headlines with source and age. Digests and explainers are left out.
- `journal.py report --html`: the report as one page to read or send, `--days` for a period, `--percent` without money.
- [Getting started](docs/getting-started.md) and [Troubleshooting](docs/troubleshooting.md).
- `Waiting for` in the cockpit names what holds back a new basket. The state turns red when algo trading is off or the terminal is offline.
- CLOSE ALL TRADES asks for a second click, and the button shows how many trades it closes.
- Name and time of each USD event beside its line on the chart.

### Changed
- `Est. loss at level 8` replaces `Risk at level 8`: it is a projection, not what is lost now.
- The open basket comes first in the cockpit.
- Stronger zones, smoother averages and a volume profile with separate rows and a bright busiest price.
- Each language shows the net profit in its own currency, with the amount in euros and the date of the rate.
- Money with thousands separators, days left beside the licence, and a green that stands apart from the red for colour-blind users.
- New icon that stays legible at small sizes and a new cover image.
- Shorter cockpit: the risk at level 8 sits under the headline with its own bar, basket figures appear only while orders are open, and the header shows version, symbol and timeframe.
- Zone names take the spot that hides the least and older zones are fainter. News waits read `6d 19h`.
- The main page is shorter: technical detail moved to its own pages, in all five languages. The risk notes now have their own section.

## 3.12 - 2026-12-23

### Added
- Market zones on the chart: H1 ranges with value area and volume profile, named only after a confirmed break, plus trend lines and the size of the move that followed.
- Previous day high and low, day open, EMA 400 / 800 pair, current price on the scale and a break-even band.
- Cockpit headline with the floating P&L and the grid level, a compact panel for low charts, H4 / D1 state.
- `tools/market_feed.py`: optional BTC flow, large trades and headlines, collected outside the EA. The EA only reads the local file.

### Changed
- The order comment is no longer an input: it is fixed in the build, so an open basket cannot be orphaned by changing it.
- A liquidity sweep against the EMA 400 / 800 trend is traded with the trend. No entry is skipped.
- Cockpit images rebuilt with the ArkenAlpha name and the new chart. Amounts stay masked.

### Fixed
- Chart lines keep their colour when a new zone is drawn over them.

## 3.11 - 2026-12-22

### Added
- Offline licence: each customer build is locked to its accounts and an end date (or lifetime); after the end date no new basket opens and an open basket is still managed. The cockpit shows the licence. No network call is involved.
- `gp_status.json` gains a `perf` block: cockpit render count and last, average and peak render time in microseconds.
- Trade journal inside the EA: every basket is written to `Files/gp_journal.sqlite` (native SQLite, write-only, no network, no effect on trading). Read it with `python tools/journal.py report`.
- `tools/reconcile.py`: settled result per position and per day from a deal export, compared with the journal estimate.
- gitleaks pre-commit hook and a 65% coverage floor for `tools/` in CI.
- README in Spanish, Portuguese, Russian and Simplified Chinese with a language bar, a redesigned header. A test checks every README link and anchor.
- README cockpit image rebuilt: larger panel, recent chart, masked amounts. Contributors section and good first issues.
- Inputs reference (`docs/reference/inputs.md`), and architecture decision records in `docs/adr`.
- Community bots: a welcome message for first-time contributors, a weekly stale sweep for unlabelled items, and Dependabot updates for pre-commit hooks.

### Changed
- Cockpit palette: every colour is a named `UI_` token in `Ui.mqh`; six reds and five oranges became one red, one orange and one amber edge.
- Docs: module diagram and lists include Journal, Status and Notify; the position scope (manual trades, CLOSE ALL) is documented.

### Fixed
- Journal start-up no longer logs `duplicate column name` errors: columns are added only when missing.
- Level tags fit between the panel, the price axis, the news box and the candle timer.
- Cockpit layers refresh after tracked exits with chart history enabled.
- Cockpit layers also refresh after a new entry, because MT5 redraws its history marks then and they covered the panel.
- Site: favicon, canonical link, social preview tags, `robots.txt`, `sitemap.xml` and a 404 page.
- Site redesign: a live grid ladder that spreads with volatility, dark and light themes, a verification section, system fonts only and a strict content security policy.

## 3.10 - 2026-12-20

### Added
- Profiles (Custom, Conservative, Aggressive) and a risk based lot mode with the exposure shown as `Risk at L8`.
- Push notifications: basket opened and closed, drawdown 5 and 10 percent, news in 15 minutes.
- Chart: next three grid levels with their lot, and the level where the trailing stop arms.
- Cockpit: last-baskets strip with running total, profile and risk rows. The fold state is remembered.
- Input validation with ranges and explicit messages.

### Changed
- The cockpit scales automatically to the screen, DPI and chart size (`CGfx` layer, re-checked every second).
- Every `.mqh` compiles standalone.
- News come from the terminal's economic calendar (no `WebRequest`, no URL input).
- Grid parameters are resolved once into effective values (`g_step`, `g_mult`, `g_maxN`, `g_lot`).

## 3.00 - 2026-12-20

Complete rewrite in native MQL5 (`CTrade`, modules), BTCUSD only.

### Added
- Market structure engine (ATR zig-zag): trend, leg, retracement, floor and ceiling.
- Entries beyond the liquidity sweep: reversal candles at floors and ceilings, pullbacks in the trend.
- Volatility-adaptive grid step (`VolScale`).
- Cockpit rebuilt on `CCanvas`: gradients, glow, state pill, drawdown and depth bars, floating P&L sparkline,
  risk-coloured frame, fold on header click, candle countdown pill, news box.
- Swing-level map (red segments with HH/HL/LH/LL pills), entry marks, BE / TP / TRAIL pills.
- Economic calendar from the terminal (USD, high impact).
- Adoption of the EA's own orders after a magic number change; restart recovery.
- EA icon and professional description.

### Changed
- Inputs reorganised into 9 groups with short English names.
- One-line event log with fixed tags.
- Defaults tuned for BTCUSD (lot 0.10, step 500, TP 15000 pips, trailing 100/80).

### Removed
- Multi-symbol support, `.set` files, arrows and dots for every candle pattern.

The original single-file EA is kept for reference.
