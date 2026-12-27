# The cockpit

<p align="center">
  <img src="img/cockpit.png" alt="ArkenAlpha cockpit beside the BTCUSD M15 chart" width="100%">
</p>

The real interface with an example basket. Account amounts are masked. [See the panel with no orders open](img/cockpit-vertical.png)

## Read the dashboard and chart overlays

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
- **Optional market feed.** BTC taker flow, large trades and headlines, collected by [`tools/market_feed.py`](../tools/market_feed.py) outside the EA.
- **Floating P&L sparkline** and a **last-baskets strip** with a running total.
- **It says why it waits.** `Waiting for` names the filter that holds back a new basket, and the state turns red when algo trading is off or the terminal is offline. With a basket open the whole frame does.
- **CLOSE ALL needs two clicks**, so a slip does not close a basket.
- **Candle countdown**, **USD high-impact news** box, fold on header click (remembered across restarts).
- **Licence row** with the plan and the days left.

[Back to the main page](../README.md#the-cockpit)
