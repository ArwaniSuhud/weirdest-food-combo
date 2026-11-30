#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense (< 200 characters) of a weird food
combination to /output/entry.txt. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "Vanilla ice cream drowned in sriracha is a campfire in a snowstorm: "
    "the cold cream tames the heat, the heat wakes up the vanilla, "
    "and suddenly plain dessert tastes brave."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
