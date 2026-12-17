#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, spoken by the pillow itself."""

import os

OUTPUT_PATH = "/output/entry.txt"

JOKE = (
    "Your Honor, I plead guilty to being comfortable, but the alarm "
    "clock had one job and it snoozed on it."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
