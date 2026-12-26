# Troubleshooting

Start with the cockpit: the state at the top right and the sentence that starts with `Waiting for` or `Trading is off` name the reason in most cases.
The details are in *Toolbox > Experts*, one line per event, with a tag in brackets.

## The EA does not start

| Line in the log | Cause | What to do |
|---|---|---|
| `[HALT] ... is not BTCUSD` | Wrong chart | Attach it to a `BTCUSD` chart |
| `[HALT] account ... is not licensed for this build` | The build belongs to another account | Log in to the licensed account, or ask for a new build on [Telegram](https://t.me/arkenmq5) |
| `[HALT] netting account, the grid needs a hedging account` | Account type | Open a hedging account with your broker |
| `[CONFIG] ...` then `[HALT] invalid inputs` | An input is out of range | The `[CONFIG]` line names the input, the range and the value |

## The second day, after a restart

Exits are virtual, so what happens after a restart matters. This is what a good one looks like.

| It was | What you see | What it means |
|---|---|---|
| Without a basket | The start card says `No open basket to take over` | Ready. It scans as before |
| With a basket | The start card says `Took over the open BUY basket`, with the orders and the breakeven. The log has `[RESUME]` | It manages the basket on. The trailing level it had saved is read back, and the target is worked out again |
| With a basket, on a slow start | `Looking for an open basket` for up to a minute, then the line above | MetaTrader lists the orders a little after the chart. The saved level waits for them |

The card also says how long the EA was off and how far price went in that time. While it was off nobody closed the basket.

If the orders are there and after a minute the card still names no basket, check that the chart is the same symbol and that `Magic number`
has not been changed. Then [ask](#ask-for-help).

## It runs but opens nothing

| `Waiting for` | Meaning | What to do |
|---|---|---|
| `signal` | Everything is ready | Nothing. It can take hours |
| `valid licence` | The plan ended | Renew on [Telegram](https://t.me/arkenmq5). An open basket is still managed |
| `session to open` | Outside your hours | `Start hour`, `End hour`, `Open or add to baskets on Friday`, `Open or add to baskets on weekends` |
| `daily range` | Price is too close to the daily open, or too far | `Min pips from daily open`, `Max pips from daily open` |
| `lower spread` | Spread above the limit | Wait, or raise `Max spread pips` |
| `market to move` | The sideways filter sees a flat market | Wait, or turn `Sideways filter on` off |

A red state means that no order can be sent, not even a close. With a basket open the frame is red too.

| The sentence says | Meaning | What to do |
|---|---|---|
| `Trading is off: turn on Algo Trading` | Off in the terminal | Press **Algo Trading** in the toolbar |
| `Trading is off: allow Algo Trading in the EA` | Off for this EA | **F7**, *Common*, tick *Allow Algo Trading* |
| `Trading is off: not allowed by the broker` | The account may not trade, or not with an EA | Ask your broker. An investor password also causes it |
| `No connection with the broker` | The terminal is offline | Check the internet and the bottom right corner of the terminal |

## Orders and exits

| What you see | Cause |
|---|---|
| Orders without TP or SL in the terminal | Stealth mode. The EA closes the basket itself, so it must keep running |
| `[ADOPT]` | Its own orders under another magic number were found and are managed again |
| `[RESUME]` | It started with an open basket and took over |
| `[REJECT] ... free margin after trade` | Not enough margin for the next level. The order was not sent |
| `[RETRY]`, `[FAIL]` | The broker refused the order. The line gives the reason |
| `[CLOSE] ... left, retry next tick` | Some orders are still open. It tries again by itself |
| Your manual orders were closed too | Manual orders on `BTCUSD` belong to the basket. See [Configuration](configuration.md#position-scope) |

`CLOSE ALL TRADES` needs two clicks. The first one arms it for five seconds.

## The chart

| What you see | What to do |
|---|---|
| Panel too large or too small | It follows the screen scaling of Windows. A chart that is too low gets a shorter panel |
| Panel folded | Click its header |
| `Optional feed, not set up` or `Feed silent for` in `CRYPTO` | The bot does not need it. To see the data, start [`tools/market_feed.py`](../tools/market_feed.py) beside the terminal |
| `Calendar still loading` in `NEWS` | The terminal is still loading its economic calendar. It retries every two minutes |
| An old version in the header | Remove the EA from the chart and attach it again |

## No messages on the phone

`[PUSH] disabled: set your MetaQuotes ID` in the log, or `Phone not set up` in the tab `BOT`, means the ID is missing. Set it as in [Getting started](getting-started.md#alerts-on-your-phone),
then attach the EA again.

## Ask for help

Send the version, the build of the terminal and the lines around the problem. **Remove account numbers and amounts.**
[Telegram](https://t.me/arkenmq5) for licences, [issues](https://github.com/hawtrey/ArkenAlpha/issues/new/choose) for bugs,
[discussions](https://github.com/hawtrey/ArkenAlpha/discussions) for questions.

[Back to the main page](../README.md)
