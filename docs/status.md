# Status

Which version to run, what is known not to be perfect, and what comes next.

## Versions

| Version | State | Runs on |
|---|---|---|
| 3.14 | Newest, see the [changelog](../CHANGELOG.md) | MetaTrader 5 build 5000 or newer, hedging account, BTCUSD |
| 3.13 and older | Keep working. Fixes go to the newest version only | The same |

Settings files of older versions load in the newest one. How to change version: [Update](getting-started.md#update).

## Known limits

| What | When | What it means for you |
|---|---|---|
| Exits need the terminal | Stealth mode, the default | With the terminal off or offline nobody closes the basket |
| Waiting phone alerts can be lost | Several were waiting at the moment the EA is removed | Only the oldest one is still sent. The Experts log has them all |
| The mark of the first order appears late | The EA starts before the broker sends a price | It is drawn on the first tick. No order is affected |
| The journal is one file per terminal | Two accounts are used in the same terminal | Reports count both. Use one terminal for each account |
| Two copies with different magic numbers | Both on the same account and symbol | Each one adopts the orders of the other. The EA warns about it. Run one |
| No result from the Strategy Tester | Always, until it has been done with real ticks | See the [evidence table](validation.md#evidence) |

Something else? [Troubleshooting](troubleshooting.md), then an [issue](https://github.com/hawtrey/ArkenAlpha/issues/new/choose).

## Next

The order of the work and what each step has to show is in the [roadmap](validation.md#roadmap).

[Back to the main page](../README.md)
