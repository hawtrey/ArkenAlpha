# How it works

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#161922", "primaryTextColor": "#eceff6", "primaryBorderColor": "#e0b634", "lineColor": "#8e96aa", "edgeLabelBackground": "#282e40", "tertiaryTextColor": "#eceff6", "noteBkgColor": "#282e40", "noteTextColor": "#eceff6", "noteBorderColor": "#ff9f40", "labelBoxBkgColor": "#282e40", "transitionLabelColor": "#eceff6", "transitionColor": "#8e96aa", "stateLabelColor": "#eceff6", "labelBackgroundColor": "#282e40"}}}%%
flowchart LR
    T([Tick]) --> S[Scan positions]
    S --> B{Basket open?}
    B -- no --> F[Filters: session, spread, sideways]
    F --> G[Signal: sweep, reversal candle, pullback]
    G --> O[Open first order]
    B -- yes --> X{Exit check}
    X -- exit triggered --> C[Close basket]
    X -- hold --> L{Grid step reached and filters pass?}
    C --> W([Wait])
    L -- yes --> A[Add level: lot x multiplier]
    L -- no --> W
    O --> W
    A --> W
```

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#161922", "primaryTextColor": "#eceff6", "primaryBorderColor": "#e0b634", "lineColor": "#8e96aa", "edgeLabelBackground": "#282e40", "tertiaryTextColor": "#eceff6", "noteBkgColor": "#282e40", "noteTextColor": "#eceff6", "noteBorderColor": "#ff9f40", "labelBoxBkgColor": "#282e40", "transitionLabelColor": "#eceff6", "transitionColor": "#8e96aa", "stateLabelColor": "#eceff6", "labelBackgroundColor": "#282e40"}}}%%
stateDiagram-v2
    [*] --> Scanning
    Scanning --> Open: signal passes the filters
    Open --> Open: price moves one step, add a level
    Open --> Trailing: profit above breakeven by the start distance
    Trailing --> Closed: price falls back by the gap
    Open --> Closed: virtual take profit, daily or floating target, equity stop
    Closed --> Scanning: flat, state reset
    note right of Open
        One basket, one breakeven,
        no stop loss
    end note
```

## Signals, structure and grid in detail

- **Signals, in priority order:** liquidity sweep; reversal candle at a structural floor or ceiling (pin bar, engulfing,
  impulse reversal, volume climax); pullback inside the trend.
- **Structure:** an ATR zig-zag (1.5 ATR) over the last 400 closed bars gives trend, leg, retracement, floor and ceiling.
  Every threshold is a multiple of ATR or of the average range.
- **Grid:** level `n` uses `lot x multiplier^n`, floored to the broker lot step. Spacing is `step x VolScale`, with
  `VolScale = sqrt(ATR now / mean ATR of 500 bars)` kept between 1 and 2, so it is never less than your input.
  Take profit is **not** scaled.
- **Side:** at a top or a floor the four-hour average of 200 has a say, and during the hour after H1 leaves an imbalance a signal
  against it is traded with it. Two inputs, on by default. No entry is lost, some change side.
- **Trailing:** your two inputs are the base for the quieter half of the last 28 days. From there both grow with the market, up to 1.5 times.
- **Exit:** one lot-weighted breakeven for the basket, a virtual take profit and trailing stop, closed biggest lot first.
- **Orders:** when the broker does not answer, the EA looks whether the order was filled before it sends it again.
- **Recovery:** rebuilds the basket after a terminal restart and **adopts** the EA's own orders if the magic number
  changed (they carry the EA comment).

[Back to the main page](../README.md)
