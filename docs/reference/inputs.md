# Inputs reference

Every input of GoldPulse5, in the order of the inputs dialog. The build checks fail if an input is missing here or its default differs from the source.

On BTCUSD, 1 pip = $1.00 of price. Inputs that break a rule are rejected at start with a message in the Experts log.

## 1. Grid

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpProfile` | Profile | `GP_PROFILE_CUSTOM` | Custom uses the step, multiplier and max orders below. Conservative and Aggressive replace them (see the README). |
| `InpLotMode` | Lot mode | `GP_LOT_FIXED` | Fixed uses the start lot. Risk based sizes the start lot from the risk percent. |
| `InpLot` | Start lot | `0.10` | Lot of the first order of a basket when lot mode is Fixed. |
| `InpRiskPct` | Risk percent | `10.0` | Risk based mode: largest start lot whose loss stays inside this share of the balance at level 8 plus one more step. Never below the broker minimum lot. |
| `InpMultiplier` | Lot multiplier | `1.21` | Each new grid level opens the previous lot times this value. |
| `InpStep` | Grid step pips | `500.0` | Distance against the basket before the next level opens. |
| `InpMaxTrades` | Max orders | `31` | Most orders one basket can hold. |

## 2. Take profit

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpTakeProfit` | Basket TP pips | `15000.0` | Basket target, measured from the basket break-even. |
| `InpStealthTP` | Stealth mode | `true` | On: no TP or SL is placed on the server and the EA closes the basket itself. Off: the TP is set on every order. |

## 3. Trailing

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpTrailingStop` | Trailing on | `true` | Basket trailing stop. |
| `InpTrailingStart` | Trailing start pips | `100.0` | Profit from break-even that arms the trailing stop. |
| `InpTrailingStep` | Trailing gap pips | `80.0` | Distance the stop follows behind price. It only advances. Must be smaller than the start. |

## 4. Targets

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpDailyTarget` | Daily target on | `false` | Once realised profit for the day reaches the target, close any open basket and stop trading until the next day. |
| `InpDailyProfit` | Daily target money | `100.0` | Daily target in account currency. |
| `InpFloatingTarget` | Floating target on | `false` | Close the basket once its floating profit reaches the floating target. |
| `InpFloatingProfit` | Floating target money | `500.0` | Floating target in account currency. |

## 5. Risk

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpEquityStop` | Equity stop on | `false` | Close everything when the basket loss exceeds a share of peak equity. |
| `InpEquityRiskPct` | Equity stop percent | `20.0` | That share, 0 to 100. Peak equity resets when the account is flat. |

## 6. Signal

Thresholds are multiples of the average bar range over the swing bars, so they scale with volatility.

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpSweepLookback` | Swing bars | `10` | Bars that define the swing high and low. 3 or more. |
| `InpMaxPER` | Max efficiency | `0.65` | Skip when net move divided by total bar range is above this (a parabolic leg). |
| `InpPenCapMult` | Max sweep depth | `1.20` | Deepest break of the swing extreme still read as a sweep, not a breakout. |
| `InpSizeCapMult` | Max candle size | `3.00` | Skip signal bars larger than this, usually news candles. |
| `InpCloseBull` | Buy close level | `0.60` | A buy needs the signal bar to close at or above this point of its range (0 low, 1 high). |
| `InpCloseBear` | Sell close level | `0.40` | A sell needs the close at or below this point of the range. |
| `InpMinSweepTicks` | Min sweep ticks | `2` | Smallest break of the swing extreme, in ticks. |
| `InpMaxPriorImpulse` | Max prior move | `4.0` | Skip when the move into the sweep is larger than this. |

## 7. Filters

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpMaxSpread` | Max spread pips | `50.0` | No new basket above this spread. 0 turns it off. |
| `InpFilterSideway` | Sideways filter on | `true` | No new basket when the market is flat. |
| `InpSidewayBars` | Sideways bars | `4` | Bars measured by the sideways filter. |
| `InpSidewayMinPips` | Sideways min pips | `15.0` | Range over those bars below which the market counts as flat. |
| `InpOpenRangePips` | Min from daily open | `1.0` | Price must be at least this far from the daily open. 0 turns the daily range filter off. |
| `InpMaxDailyRange` | Max from daily open | `20000.0` | And no further than this beyond that point. 0 turns the filter off. |

## 8. Schedule

Hours are server time. The end hour is inclusive; 0 and 24 mean all day.

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpStartHour` | Start hour | `0` | First trading hour, 0 to 24. |
| `InpEndHour` | End hour | `23` | Last trading hour, 0 to 24. |
| `InpTradeFriday` | Trade Friday | `true` | Allow new baskets on Friday. |
| `InpFridayHour` | Friday last hour | `20` | Last Friday hour for a new basket. |
| `InpTradeWeekend` | Trade weekend | `true` | Allow new baskets on Saturday and Sunday. |

## 9. Execution

| Input | Label | Default | What it does |
|---|---|---|---|
| `InpMagic` | Magic number | `101111` | Identifies this EA's orders. Must be above 0. |
| `InpSlippage` | Slippage points | `10` | Largest accepted slippage per order. |
| `InpPush` | Push alerts | `true` | Mobile push alerts through the MetaQuotes ID. |
| `InpContact` | Order comment | `"t.me/arkenmq5"` | Comment on every order. The EA adopts its own orders by it after a restart or a magic change, and also adopts the comment of older builds, `"t.me/ivanchodev27"` ([ADR 0004](../adr/0004-adoption-by-order-comment.md)). Do not change it while a basket is open. |
