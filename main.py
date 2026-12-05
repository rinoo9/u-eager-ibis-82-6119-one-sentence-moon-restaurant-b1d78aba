#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review - make.fun entry.

Writes one sentence to /output/entry.txt: a restaurant review of the
Moon, as if the writer had just eaten there. One sentence, 240 characters
at most, no network, deterministic - two runs write byte-identical text.
"""

import os

REVIEW = (
    "One star off because my soup floated away and the cheese course was "
    "literally the floor, but the Earthrise view from table twelve - and a "
    "waiter who moonwalks the bill to you - makes the 384,400 km trip "
    "worth every crumb."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
