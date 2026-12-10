# SOL Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![Rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/jawaddevisser-coder/makefun-micro-sol-tomorrow/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![Reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/jawaddevisser-coder/makefun-micro-sol-tomorrow/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

One sentence, one exact SOL/USD call for tomorrow, one catalyst. Entry for the
[make.fun bounty "SOL Tomorrow: The Sharpest One-Line Call"](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4).

## The call

> SOL closes tomorrow at $57.80 as longs trapped by two failed $62 reclaims capitulate, letting perp sellers drive the breakdown through $59.50 support.

## How it works

`main.py` (Python 3, standard library only) writes that single sentence to
`/output/entry.txt`. The call is fixed at build time from the market read on
10 December 2026: SOL near $59.60–59.90, down ~11% on the week, below every
major daily moving average, after buyers twice failed to hold above $62 —
so the sharp call is a breakdown driven by capitulating trapped longs, not a
generic bounce.

See [STRATEGY.md](STRATEGY.md) for the full reasoning.
