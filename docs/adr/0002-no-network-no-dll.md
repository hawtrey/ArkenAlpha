# 0002. The EA makes no network call and imports no DLL

- Status: Accepted
- Date: 2026-12-22

## Context

The EA runs inside a trading terminal with access to a funded account. Network calls and DLL imports widen what the EA
can do far beyond trading. They also need the terminal's "Allow DLL imports" and WebRequest allow-list settings, which
many users rightly refuse.

## Decision

The EA code contains no `WebRequest`, `SocketCreate` or `#import`. The build checks fail if one appears.
Anything that needs the network, such as Telegram alerts, lives in `tools/`. Those tools read the EA's output files
(`MQL5/Files/gp_status.json`, the journal database and the Experts logs) and never write back to the terminal.

## Consequences

- The EA runs with default terminal security settings.
- A bug or compromise in a network tool cannot place or change an order.
- Features that need outside data, such as a news calendar, use what MT5 already provides natively.
