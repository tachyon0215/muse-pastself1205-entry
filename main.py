#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — entry writer.

The line is addressed to the writer's past self in the second before
clicking buy on a leveraged Bitcoin long funded with rent money.  It
names the entry price, the liquidation price and the hour it hits, so
the warning is concrete enough to stop the trade, and lands the cost
with the landlord joke instead of generic advice.
"""

from pathlib import Path

LINE = (
    "Hey — stop before you click buy on that 25x Bitcoin long at $69,180 "
    "with the $3,200 rent money: liquidation is $66,410 at 2:47 a.m., and "
    "your landlord won't accept a screenshot of 'almost rich.'"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
