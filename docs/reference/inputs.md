# Inputs reference

Every input of ArkenAlpha, in the order of the inputs dialog. The build checks fail if an input is missing here or its default differs from the source.

A value that breaks a rule stops the EA at the start: a window lists what to correct. Values that are valid but do nothing, or contradict each other, are named on the start card and the EA runs.

On BTCUSD, 1 pip = $1.00 of price. Inputs that break a rule are rejected at start with a message in the Experts log.

## 1. Grid

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpProfile` | Grid profile (Custom uses your values) | `GP_PROFILE_CUSTOM` | Custom uses the step, multiplier and max orders below. Conservative and Aggressive replace them (see the README). |
| `InpLotMode` | Lot mode | `GP_LOT_FIXED` | Fixed uses the start lot. Risk based sizes the start lot from the risk percent. |
| `InpLot` | Start lot (Fixed mode) | `0.10` | Lot of the first order of a basket when lot mode is Fixed. |
| `InpRiskPct` | Risk percent (Risk based mode) | `10.0` | Risk based mode: largest start lot whose loss stays inside this share of the balance at level 8 plus one more step. Never below the broker minimum lot. |
| `InpMultiplier` | Lot multiplier (Custom profile) | `1.21` | Each new grid level opens the previous lot times this value. |
| `InpStep` | Grid step (pips, Custom profile) | `500.0` | Distance against the basket before the next level opens. Never less than this, up to twice as much in a wild market. |
| `InpMaxTrades` | Max orders (Custom profile) | `31` | Most orders one basket can hold. |

## 2. Take profit

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpTakeProfit` | Basket target (pips from break-even) | `15000.0` | Basket target, measured from the basket break-even. |
| `InpStealthTP` | Stealth mode (EA closes, not the broker) | `true` | On: no TP or SL is placed on the server and the EA closes the basket itself. Off: the TP is set on the orders of the bot, never on manual ones. |

## 3. Trailing

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpTrailingStop` | Trailing on | `true` | Basket trailing stop. |
| `InpTrailingStart` | Trailing start (pips of profit, up to x1.5 when wild) | `100.0` | Profit from break-even that arms the trailing stop. The quieter half of the last 28 days uses this number, from there it grows by itself, up to one and a half times. |
| `InpTrailingStep` | Trailing gap (pips behind price, up to x1.5 when wild) | `80.0` | Distance the stop follows behind price. It only advances. Must be smaller than the start. It grows together with it. |

## 4. Targets

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpDailyTarget` | Daily profit target on | `false` | Once realised profit for the day reaches the target, close any open basket and stop trading until the next day. |
| `InpDailyProfit` | Daily profit target (account currency) | `100.0` | Daily target in account currency. |
| `InpFloatingTarget` | Open profit target on | `false` | Close the basket once its floating profit reaches the floating target. |
| `InpFloatingProfit` | Open profit target (account currency) | `500.0` | Floating target in account currency. |

## 5. Risk

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpEquityStop` | Equity stop on | `false` | Close everything when the basket loss exceeds a share of peak equity. |
| `InpEquityRiskPct` | Equity stop (percent of the peak) | `20.0` | That share, 0 to 100. Peak equity resets when the account is flat. |

## 6. Signal

Thresholds are multiples of the average bar range over the swing bars, so they scale with volatility.

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpSweepLookback` | Swing bars (closed bars looked at) | `10` | Bars that define the swing high and low. 3 or more. |
| `InpMaxPER` | Price efficiency max (1 = straight move) | `0.65` | Skip when net move divided by total bar range is above this (a parabolic leg). |
| `InpPenCapMult` | Sweep depth max (x average bar) | `1.20` | Deepest break of the swing extreme still read as a sweep, not a breakout. |
| `InpSizeCapMult` | Sweep candle size max (x average bar) | `3.00` | Skip signal bars larger than this, usually news candles. |
| `InpCloseBull` | Buy sweep: close min (0 low, 1 high) | `0.60` | A buy needs the signal bar to close at or above this point of its range (0 low, 1 high). |
| `InpCloseBear` | Sell sweep: close max (0 low, 1 high) | `0.40` | A sell needs the close at or below this point of the range. |
| `InpMinSweepTicks` | Sweep depth min (ticks) | `2` | Smallest break of the swing extreme, in ticks. |
| `InpMaxPriorImpulse` | Prior move max (x average bar) | `4.0` | Skip when the move into the sweep is larger than this. |
| `InpH1Imbalance` | Go with a fresh H1 imbalance, not against it | `true` | During the hour after a strong H1 candle leaves an imbalance, a signal against it is traded the other way. A side decided by `InpH4Reversal` stays. |
| `InpH4Reversal` | Sell tops under the H4 average, buy floors over it | `true` | At a top with price under the four-hour average of 200 the bot sells, also when the M15 trend is up. At a floor over it, it buys. The same for a sweep made by a strong candle. |

## 7. Filters

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpMaxSpread` | Max spread (pips, 0 = off) | `50.0` | No new basket above this spread. 0 turns it off. |
| `InpFilterSideway` | Sideways filter on | `true` | No new basket when the market is flat. |
| `InpSidewayBars` | Sideways filter: bars | `4` | Bars measured by the sideways filter. |
| `InpSidewayMinPips` | Sideways filter: min range (pips) | `15.0` | Range over those bars below which the market counts as flat. |
| `InpOpenRangePips` | Min gap from daily open (pips, 0 = off) | `1.0` | Price must be at least this far from the daily open. 0 turns the daily range filter off. |
| `InpMaxDailyRange` | Extra range beyond min (pips, 0 = off) | `20000.0` | And no further than this beyond that point. 0 turns the filter off. |

## 8. Schedule

Hours are server time. The end hour is inclusive, 24 means until midnight; 0 and 24 mean all day.

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpStartHour` | Start hour (server time) | `0` | First trading hour, 0 to 24. |
| `InpEndHour` | End hour incl. (server, 24 = midnight) | `23` | Last trading hour, 0 to 24. |
| `InpTradeFriday` | Open or add to baskets on Friday | `true` | Allow new baskets and new levels on Friday. Exits always work. |
| `InpFridayHour` | Friday last hour (server, inclusive) | `20` | Last Friday hour for a new basket or level. |
| `InpTradeWeekend` | Open or add to baskets on weekends | `true` | Allow new baskets and new levels on Saturday and Sunday. Exits always work. |

## 9. Execution

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpMagic` | Magic number (marks the EA's orders) | `101111` | Identifies this EA's orders. Must be above 0. |
| `InpSlippage` | Max slippage (broker points) | `10` | Largest accepted slippage per order. |
| `InpPush` | Phone alerts (MetaTrader app) | `true` | Mobile push alerts through the MetaQuotes ID. |
