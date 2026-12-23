# How it works

```mermaid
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
  `VolScale = sqrt(ATR now / mean ATR of 500 bars)` clamped to 0.5-2. Take profit and trailing are **not** scaled.
- **Exit:** one lot-weighted breakeven for the basket, a virtual take profit and trailing stop, closed biggest lot first.
- **Recovery:** rebuilds the basket after a terminal restart and **adopts** the EA's own orders if the magic number
  changed (they carry the EA comment).

[Back to the main page](../README.md)
