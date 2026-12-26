# Configuration

## Inputs and defaults

| Group | Defaults |
|---|---|
| 1 Grid | profile custom, lot mode fixed, start lot 0.10, risk percent 10, multiplier 1.21, step 500 pips (up to twice as wide in a wild market), max 31 orders |
| 2 Take profit | basket TP 15000 pips, stealth on |
| 3 Trailing | on, start 100 pips, gap 80 pips, up to 1.5 times as much in a wild market |
| 4 Targets | daily and floating targets off |
| 5 Risk | equity stop off (20 percent) |
| 6 Signal | four-hour view on, H1 imbalance on, sweep window and thresholds in multiples of the average range |
| 7 Filters | max spread 50, sideways filter on |
| 8 Schedule | 24 h, weekends on |
| 9 Execution | magic 101111, slippage 10 points, push alerts on |

| Profile | Step | Multiplier | Max orders |
|---|---|---|---|
| Custom | your inputs | your inputs | your inputs |
| Conservative | 900 pips | 1.10 | 31 |
| Aggressive | 400 pips | 1.27 | 31 |

`Lot mode = Risk based` picks the largest start lot whose loss stays inside `Risk percent` of the balance if the basket
reaches level 8 and price then moves one more step against it. It never goes below the broker minimum lot, so on small
accounts the `Est. loss, L8 + 1 step` row shows the real exposure of the minimum lot.

> [!NOTE]
> In simulation the profiles are **not** monotonic in risk. Capping the order count (12-15) or widening the step made
> the worst year (2024) *worse*, because a stuck basket with no stop loss cannot average.

Every input, its default and what it does: [docs/reference/inputs.md](reference/inputs.md).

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

[Back to the main page](../README.md)
