#!/usr/bin/env python3
"""Monday, Reviewed in One Line.

Writes a single one-line, one-star-style review of Monday to
/output/entry.txt. The line is the whole entry: short, concrete
and mean, like a product review written by someone whose coffee
machine just died.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 \u2014 Arrived early, broke the coffee machine, "
    "booked a stand-up about yesterday's stand-up, and CC'd my boss "
    "on my own sigh. Would give zero stars if the form allowed it."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
