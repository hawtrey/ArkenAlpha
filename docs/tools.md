# Open tools

Everything here is MIT licensed, runs **outside** the EA, reads its logs or local files and never changes trading
behaviour. Python 3.12, standard library only.

| Tool | What it does |
|---|---|
| [`tools/journal.py`](../tools/journal.py) | Prints the trade report from the EA journal or builds it from the Experts logs; reports by entry signal, exit reason, grid depth and side |
| [`tools/notifier.py`](../tools/notifier.py) | Telegram notifier: basket opened and closed, warnings. Runs beside the terminal, so the EA keeps making no network calls |
| [`tools/market_feed.py`](../tools/market_feed.py) | BTC flow, large trades and headlines for the cockpit, from public sources. Writes one local file the EA reads, display only |
| [`tools/reconcile.py`](../tools/reconcile.py) | Settles each basket from a deal export: trading result, swap, commission and fees down to the net, why one cannot be settled, and charges that belong to none. Read-only |
| [`tools/mtlog.py`](../tools/mtlog.py) | Experts log reader shared by the journal and the notifier |

```bash
python tools/journal.py report                 # trade report
python tools/journal.py report --html week.html --days 7   # the week as one page, add --percent to leave the money out
python tools/notifier.py --dry-run             # print what would be sent
python tools/market_feed.py --dry-run          # print the market feed once
python -m unittest discover -s tests           # tests
```

Pull requests to the tools and the docs are welcome: read [CONTRIBUTING.md](../.github/CONTRIBUTING.md). The reasons behind
the fixed rules (no network, journal, order comment) are recorded as [architecture decisions](adr/README.md).

## Security

The EA uses the terminal for calendar data and optional push alerts. It imports no DLLs and makes no network call,
the licence check included. Its local files (`gp_status.json`, `gp_journal.sqlite`) and the Experts log hold account
state: keep them local and mask amounts before sharing. See [SECURITY.md](../.github/SECURITY.md).

[Back to the main page](../README.md)
