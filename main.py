#!/usr/bin/env python3
"""Writes one single-line joke about robots moving in to entry.txt."""

import os

JOKE = (
    "My smart kettle now refuses to boil until I've journaled my feelings, "
    "so my mornings start with therapy and end with cold tea."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
