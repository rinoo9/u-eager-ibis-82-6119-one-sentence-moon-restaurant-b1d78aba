#!/usr/bin/env python3
"""One-sentence moon restaurant review for make.fun.

Writes a single-sentence review to /output/entry.txt.
Stdlib only, no network, deterministic output.
Verified: LINE is 210 chars, exactly one sentence (one trailing period).
"""

import os

LINE = (
    "The bill itemised every breath of oxygen, the waiter charged extra "
    "for the Earthrise view, and I tipped him in moon dust because my "
    "card had already floated out of my wallet and joined the breadsticks "
    "in orbit."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
