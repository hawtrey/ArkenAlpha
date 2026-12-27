# Validation

What has been measured, what has not, and what comes next.

## Evidence

Every result on the public pages carries one of these labels.

| Label | What it is | Account and prices | Costs | Status |
|---|---|---|---|---|
| **F1** | Forward test, the growth chart of the main page | Demo account, live prices, since 19 Dec 2026 | Estimated before swap and commission | Running. Closed baskets only, a few days. The build changed during the test: since 26 Dec it is 3.14, with new rules for some entries, the trailing and the smallest grid step. 3.15 of 27 Dec trades the same |
| **S1** | Grid step that follows volatility, against a fixed one | Simulation on M1 bars, 2023 to 2026 | Without swap and commission | Consistent in the four years |
| **S2** | Entry signals against random entries | Simulation on M1 bars, 2023 to 2026 | Without swap and commission | No proven edge |
| **T1** | Strategy Tester with real ticks | | | **Not done yet** |

A demo account fills orders without a real counterparty, and a simulation on bars does not see what happens inside a minute.

## Status and validation

- Compiles with **0 errors and 0 warnings**, and every module also compiles on its own.
- **Never validated in the MetaTrader 5 Strategy Tester with real ticks.**
- Simulations use 2.08 million M1 bars (2023-2026), ignore swap and commission and use bars, not ticks.
- Entry signals show no proven edge. See [Simulation results](#simulation-results).

## Simulation results

**S1.** One lever was consistent across four years of simulation: **making the grid step follow volatility**.
It was measured with a step between half and twice the input. Since 3.14 the step is never under the input.

<div align="center">
<img src="img/adaptive-step.png" alt="Maximum drawdown, fixed step versus adaptive step, 2023 to 2026" width="80%">
</div>

**S2.** The entry signals, on the other hand, **showed no statistically significant edge over random entries**
(915,000 parameter combinations passed a robust test about as often as random twins). Risk is decided by the grid,
which is why the project invests in the grid, the cockpit and the risk controls rather than in more signals.

## Roadmap

| Priority | Work | Acceptance criteria |
|---|---|---|
| 1 | Reconcile the SQLite journal | Compare a closed demo basket with the Experts log. Match order count, exit reason and net result. Keep raw account data local. |
| 2 | Establish an MT5 baseline | Run the Strategy Tester on an isolated demo terminal with real ticks. Record commit, terminal build, symbol specification, dates, costs and tick coverage. |
| 3 | Check simulator fidelity | Replay the same period. Compare entry times, grid depth, exits and peak drawdown. Explain differences before tuning. |
| 4 | Test margin controls | Test insufficient margin, spread spikes, interrupted closes and restarts. Verify exits remain available when new orders are blocked. |
| 5 | Evaluate robustness | Freeze parameters before testing unseen periods. Compare fixed and adaptive spacing after costs and publish aggregate results including losing periods. |

[Back to the main page](../README.md)
