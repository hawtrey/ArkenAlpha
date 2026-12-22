# 0004. Adopt the EA's own orders by their comment

- Status: Accepted
- Date: 2026-12-22

## Context

An open grid basket must keep being managed after a terminal restart, a changed magic number, or a new instance of the
EA. Matching on the magic number alone would orphan the basket in those cases. A basket left with no stop loss and no
manager is the worst failure a grid can have.

## Decision

Every order carries the `InpContact` input as its comment. `IsAdopted()` in `Positions.mqh` treats a position on the
chart's symbol with that comment as the EA's own, even when its magic differs. Manual positions (magic 0) are tracked
but never adopted.

## Consequences

- Open baskets survive restarts and magic changes.
- The order comment is part of the EA's identity. Changing `InpContact` while a basket is open orphans that basket, so
  the default stays fixed.
- Two copies of the EA on the same symbol and account with the same comment would adopt each other's orders. Run one
  instance per symbol and account.
