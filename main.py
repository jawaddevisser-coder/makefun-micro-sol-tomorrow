#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow (11 December 2026) plus the single catalyst behind it.

The call is fixed at build time from the market read on 10 December 2026:
SOL traded near $59.60-59.90, down about 11% on the week and 27% on the
month, below every major daily moving average, after buyers twice failed
to hold a move above $62. The call is therefore a breakdown, not a bounce:
trapped longs capitulate and perp sellers press price through $59.50
support toward $57.80.
"""

import os

ENTRY = (
    "SOL closes tomorrow at $57.80 as longs trapped by two failed $62 "
    "reclaims capitulate, letting perp sellers drive the breakdown "
    "through $59.50 support."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
