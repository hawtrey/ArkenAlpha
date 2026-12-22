# 0003. Trade journal in the terminal's native SQLite

- Status: Accepted
- Date: 2026-12-22

## Context

Judging a grid EA needs more than the account history: the depth each basket reached, its worst drawdown (MAE), the
reason it closed. Parsing the Experts logs for this is fragile, and log files rotate.

## Decision

`Journal.mqh` writes one row per basket to `MQL5/Files/gp_journal.sqlite` using MQL5's built-in `Database*` functions.
The journal only writes: it never feeds a trading decision. Worst-drawdown updates are written at most every 15 seconds.
`tools/journal.py report` reads the database and falls back to the logs when it is absent.

## Consequences

- No DLL or external library is needed (see [ADR 0002](0002-no-network-no-dll.md)).
- A journal failure cannot change trading behaviour.
- The database holds account data, so it is never committed (the repository checks reject `*.sqlite`).
