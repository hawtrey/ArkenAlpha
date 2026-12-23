# Validation

What has been measured, what has not, and what comes next.

## Status and validation

- Compiles with **0 errors and 0 warnings**, and every module also compiles on its own.
- **Never validated in the MetaTrader 5 Strategy Tester with real ticks.**
- Simulations use 2.08 million M1 bars (2023-2026), ignore swap and commission and use bars, not ticks.
- Entry signals show no proven edge. See [Simulation results](#simulation-results).

## Simulation results

One lever was consistent across four years of simulation: **making the grid step follow volatility**.

<div align="center">
<img src="img/adaptive-step.png" alt="Maximum drawdown, fixed step versus adaptive step, 2023 to 2026" width="80%">
</div>

The entry signals, on the other hand, **showed no statistically significant edge over random entries**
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
