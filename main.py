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

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(line: str) -> str:
    """Enforce the competition's gate: one line, 1-200 chars, not blank."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
