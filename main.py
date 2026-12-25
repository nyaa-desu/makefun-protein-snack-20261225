#!/usr/bin/env python3
"""One Bowl, Five Minutes: Best High-Protein Snack.

Writes the single recipe line to /output/entry.txt (or argv[1]).
"""

import os
import sys

LINE = (
    "Swirl 200g Greek yogurt with 100g cottage cheese (32g protein) "
    "in a bowl; top with cucumber, tomatoes, chili crisp, lemon, "
    "peanuts — creamy, crunchy, fiery, 3 minutes, no cooking."
)


def main() -> None:
    if "\n" in LINE or not (1 <= len(LINE) <= 180):
        raise ValueError("recipe line must be one line of 1-180 characters")
    if LINE != LINE.strip():
        raise ValueError("recipe line must not have surrounding whitespace")
    target = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
