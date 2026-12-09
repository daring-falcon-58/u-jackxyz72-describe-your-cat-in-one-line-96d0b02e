#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (at most 200 characters) describing a cat to
/output/entry.txt: how it looks, how it acts, what it has done.

The line: one exact detail — dead moths on the pillow at 2 a.m., guarded
like treasure, with praise already invoiced — specific enough that no
other cat could wear it.
"""

import os

LINE = (
    "She leaves dead moths on my pillow at 2 a.m., then guards them, "
    "waiting for the praise she has already invoiced."
)


def main() -> None:
    assert len(LINE) <= 200, "entry exceeds 200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
