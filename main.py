#!/usr/bin/env python3
"""One-line review of being human for make.fun.

Writes a single sentence (25 words or fewer, 1-180 characters)
to OUTPUT_PATH, or /output/entry.txt by default.
"""

import os
import sys

ENTRY = (
    "Being human: stunning graphics, no pause button, and the tutorial "
    "never explains taxes or back pain. ★★☆☆☆"
)


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be exactly one line.")
    rating = ENTRY.rsplit(" ", 1)[-1]
    if len(rating) != 5 or any(ch not in "★☆" for ch in rating):
        raise ValueError("Entry must close with a five-star rating.")
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(f"Entry must be 1-180 characters, got {len(ENTRY)}.")
    if len(ENTRY.split()) > 25:
        raise ValueError(f"Entry must be 25 words or fewer, got {len(ENTRY.split())}.")

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
