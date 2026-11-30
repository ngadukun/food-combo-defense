#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line -- make.fun entry.

One line, under 200 characters, arguing for crushed salt-and-vinegar
crisps on vanilla ice cream: sharp vinegar and salt against sweet
cream, crunch against smooth, cold against cold -- and nerve.
"""

import os

LINE = (
    "Crushed salt-and-vinegar crisps on vanilla ice cream: "
    "the vinegar cuts the cream, the salt makes the sweet sing, "
    "and crunch is the backbone vanilla never knew it needed."
)

MAX_CHARS = 200


def main() -> None:
    assert len(LINE) < MAX_CHARS, (
        f"line is {len(LINE)} chars, must be under {MAX_CHARS}"
    )
    assert "\n" not in LINE, "the entry must be a single line"
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
