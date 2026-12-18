#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — make.fun entry.

One line a grandma would send: back in her day there was no Wi-Fi,
just a wooden spoon, and somehow that connected just fine.
"""

import os

ONE_LINER = (
    "Back in my day we didn't have Wi-Fi, "
    "we had a wooden spoon and it connected just fine."
)

CHAR_LIMIT = 120


def check_line(line):
    """Make sure the line fits the bounty and is not blank."""
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(line)} characters, over the {CHAR_LIMIT} limit"
        )


def save_entry():
    check_line(ONE_LINER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ONE_LINER)
    # Read it back to prove what landed on disk is exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    if written != ONE_LINER:
        raise ValueError("entry.txt does not match the one-liner")
    print(f"entry saved ({len(ONE_LINER)} chars): {ONE_LINER}")


if __name__ == "__main__":
    save_entry()
