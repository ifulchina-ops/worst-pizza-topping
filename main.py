#!/usr/bin/env python3
"""The Worst Pizza Topping -- make.fun entry.

Writes one funny line (under 200 characters) pitching a terrible pizza
topping to /output/entry.txt.
"""

import os

ENTRY = (
    "New topping: toothpaste and orange juice, baked onto a pizza \u2014 "
    "it tastes like brushing your teeth, then drinking OJ, "
    "except this time you paid $14 for the privilege."
)
# The gate allows 1-200 characters; this line is 165 characters.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
