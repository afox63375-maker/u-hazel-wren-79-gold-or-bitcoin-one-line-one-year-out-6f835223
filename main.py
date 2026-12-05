#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out -- make.fun entry.

Writes exactly one line of plain text to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt). Standard library only, deterministic,
no network access. The line picks gold as the better store of value a year
from today, on the evidence of Bitcoin's leveraged unwind in early
December 2026 versus gold's steady supply growth and central-bank demand.
"""

import os

LINE = (
    "Gold: Bitcoin fell ~30% in a week as leveraged longs unwound; "
    "gold grows ~1.5% a year while central banks keep buying "
    "\u2014 slow, but steadier."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8, 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
