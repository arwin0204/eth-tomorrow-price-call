#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 (make.fun, program/v1).

Writes a single short ETH forecast for the next day to /output/entry.txt.

The forecast is fully deterministic: it is assembled from fixed constants
(a price call, a causal mechanism grounded in the 4-5 Dec 2026 flush, and a
checkable invalidation level). No clock, no randomness, no network, no
environment input. Two runs produce byte-identical output.

Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters, not only
white space. This program asserts that before writing.
"""

import os
import sys

# --- The forecast, in parts ---------------------------------------------
# Anchor: ETH traded near $1,300 on 5 Dec 2026 after a 16% two-day flush
# to an intraday low of $1,243, with a record $3.76B of crypto positions
# liquidated on 4 Dec and net outflows from US spot ETH ETFs on 3 Dec.
# The 7-day range going into the flush was $1,422-$1,710, so $1,420-$1,450
# is the breakdown zone the bounce aims back at.

CALL = "Call: ETH bounces to $1,450 tomorrow, from ~$1,300."

THESIS = (
    "The 4-5 Dec flush was a liquidation cascade, not a thesis change: "
    "a record $3.76B of positions were liquidated as ETH fell 16% to "
    "$1,243, and US spot ETH ETFs saw net outflows, so the selling was "
    "forced deleveraging, which exhausts itself."
)

MECHANISM = (
    "With leveraged longs wiped out and shorts now crowded below $1,300, "
    "spot buyers defend the round-number level and short-covering pushes "
    "price back toward $1,420-$1,450, the breakdown zone."
)

INVALIDATION = (
    "Wrong if: ETH closes the day below $1,243 \u2014 a fresh low means "
    "forced selling is still running."
)

ENTRY = " ".join([CALL, THESIS, MECHANISM, INVALIDATION])

MIN_CHARS = 1
MAX_CHARS = 600


def build_entry() -> str:
    """Assemble the forecast text and validate it against the gate."""
    text = ENTRY.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, gate requires %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def output_path() -> str:
    """The grader reads /output/entry.txt; fall back to ./output locally."""
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        probe = open(primary, "a", encoding="utf-8")
        probe.close()
        return primary
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> int:
    text = build_entry()
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
