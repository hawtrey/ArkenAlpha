# Getting started

From the file you received to a bot that is ready, in about ten minutes. Use a **demo account** first.

## Before you start

| You need | Where to check |
|---|---|
| MetaTrader 5, build 5000 or newer | *Help > About* |
| A **hedging** account | *Tools > Options > Server*, or ask your broker |
| The symbol `BTCUSD` | *View > Market Watch* |
| `ArkenAlpha.ex5` built for this account number and broker | The build runs on no other account |

## Install

1. In MetaTrader 5 open *File > Open Data Folder*.
2. Copy `ArkenAlpha.ex5` into `MQL5/Experts/`.
3. In the *Navigator*, right-click *Expert Advisors* and choose *Refresh*.
4. Open a `BTCUSD` chart on **M15**.
5. Drag **ArkenAlpha** onto the chart. In the *Common* tab tick **Allow Algo Trading**, then press *OK*.
6. Turn on the **Algo Trading** button of the toolbar.

## Check that it runs

The cockpit appears on the left of the chart. Key `X` moves it to the right when the chart is wide enough.

| Look at | It should say |
|---|---|
| State, top right of the cockpit | `SCANNING`, or `WAITING` while a filter holds it back |
| The sentence under it | `Scanning, next decision in ...`, or `Waiting for` and the reason |
| `Est. loss, L8 + 1 step` | The loss if a basket reaches level 8 and moves one more step. Look at the percent before you go on |
| Tab `BOT`, row `Licence` | Your plan and the days left |
| *Toolbox > Experts* | `[BOOT] ARKENALPHA v...` and no `[HALT]` line |

**You are done when** the state is `SCANNING` or `WAITING` in gold or orange and the Experts tab shows no `[HALT]` line. A red state means that no order
can be sent: the sentence names what is off.

**Checkpoint of the first session.** Write these three down, they are the first thing support asks for:

- the version in the header of the cockpit, the same as in the `[BOOT] ARKENALPHA v...` line,
- the kind of account: `hedging` at the end of that same line,
- the state: `SCANNING` or `WAITING`.

It may take hours until the first basket opens. That is normal: it waits for a signal. `CRYPTO` may say `Optional feed, not set up`: the bot does not need it.
Press `H` for the tour of the cockpit and `K` for every key.

## Set the size

The start lot decides almost everything. On `BTCUSD` many brokers have a minimum lot of 0.10 or 0.01.

1. Open the inputs with **F7**.
2. Set `Lot mode` to *Risk based* and `Risk percent` to what you accept to lose if a basket reaches level 8.
3. Press *OK* and read `Est. loss, L8 + 1 step` again. On a small account the minimum lot can risk more than you asked for: the row shows the real figure.

The estimated loss at level 8 is not the most a basket can lose. The default grid goes on to 31 orders and **has no stop loss**.
`Equity stop on` closes everything at a loss you choose. It is off by default.

## Alerts on your phone

1. Install the MetaTrader 5 app and copy your **MetaQuotes ID** from *Settings > Chats and messages*.
2. In the terminal open *Tools > Options > Notifications*, paste the ID, tick *Enable Push notifications* and press *Test*.

You get a message when a basket opens or closes, at 5 and 10 percent drawdown, and 15 minutes before high-impact USD news.
The switch `QUIET` in the tab `BOT` keeps the messages of the night for one summary in the morning. A warning never waits.

## Keep it running

Exits are virtual: the EA closes the basket itself. If the terminal is off or offline, **nobody closes it**.
For live trading use a VPS, or the virtual hosting of MetaTrader (right-click the account, *Register a Virtual Server*).

## Your first week

| Day | Do | You are fine when |
|---|---|---|
| 1 | Install on a demo account, set the size, press `H` for the tour | The three points of the checkpoint are right |
| 2 | Close MetaTrader and open it again, see [the second day](troubleshooting.md#the-second-day-after-a-restart) | The start card says what it took over |
| 3 | Let a basket open. Move the mouse over each row of `OPEN BASKET` | You can say where the next order and the breakeven are |
| 4 | Press `W` and read what the account loses if price runs 5, 10 and 20 percent against the basket | You accept that figure, or you lower the size |
| 5 | Try `CLOSE ALL TRADES` on the demo: one click arms it, the second closes | The button returns to `NO OPEN TRADES` |
| 6 | Look at the tab `RESULTS` and, if you like, make the [trade report](tools.md) | The figures match the history of the terminal, apart from costs |
| 7 | Decide where it will run: a VPS, or the virtual hosting of MetaTrader | The terminal stays on without your computer |

A week shows that it runs. It does not show that it earns: a few baskets say little about a grid.

## Update

1. Copy the new `ArkenAlpha.ex5` over the old one.
2. Remove the EA from the chart and attach it again. An open basket is found and managed on.
3. A card beside the cockpit names the version and says whether it took over your open basket.

Something does not work? See [Troubleshooting](troubleshooting.md). Every input is explained in the [inputs reference](reference/inputs.md).

[Back to the main page](../README.md)
