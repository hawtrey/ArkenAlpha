# Security policy

## Supported versions

| Version | Supported |
|---|---|
| 3.x | yes |
| earlier | no |

## What the software does and does not do

- It makes **no network calls**: no `WebRequest`, no sockets, no activation server. The licence is checked offline. News comes from the terminal's own economic calendar.
- It imports **no DLLs** and runs no external processes.
- It writes only to the terminal's `MQL5/Files` folder: the `gp_status.json` snapshot and the `gp_journal.sqlite` trade
  journal. Two development hooks act only when their file exists: `gp_shot.req` saves `gp_shot.png`, `gp_scale.txt`
  forces a UI scale. These files and the Experts log hold account state: do not attach them to public issues.
- It reads and trades only the symbol it is attached to. It manages its own orders (its magic number, or its order
  comment under another magic) **and manual positions (magic 0)**: automatic exits and the CLOSE ALL button close those
  manual positions too. Shared magic numbers or matching order comments can also bring another EA's positions into scope.

## The only official source

- This repository and its releases hold **no EA**: no source and no `.ex5`. The `Source code` files that GitHub adds to a release are only
  the documents and tools you see here.
- A licensed build comes from one place, [@arkenmq5](https://t.me/arkenmq5) on Telegram, and runs on one account.
- An `ArkenAlpha.ex5` from anywhere else is not ours. Do not run it, and tell us.
- We never ask for the password of your trading account.

## Reporting a vulnerability

Please **do not open a public issue** for a security problem.
Use the "Report a vulnerability" button on the Security tab (GitHub private vulnerability reporting) or contact
the author privately on Telegram, [t.me/arkenmq5](https://t.me/arkenmq5).
Include the build of the terminal, the steps to reproduce and the impact.

## Safe use

- Run a new build on a **demo account** first.
- Use a hedging account and keep the magic number and order comment unique per instance.
- A grid has no stop loss by design. Size the lot and the maximum number of orders for the capital you can lose.
- Never commit credentials, account numbers, `.set` files with private data or logs. The repository's
  `.gitignore` already excludes logs and compiled files.
- Share screenshots only after masking account amounts and numbers.
