#!/usr/bin/env python3
"""Write one funny alarm-clock excuse to /output/entry.txt.

The joke: the clock insists it did ring at 7:00 — the owner simply
absorbed the alarm into a dream, casting the clock as a fire truck,
and slept through the whole parade.
"""

import sys
from pathlib import Path

# The clock's alibi, in its own voice: it rang on time, and the owner
# rewrote the alarm into a dream instead of waking up to it.
LINE = (
    "I did ring at 7:00 — you just cast me as a fire truck in your "
    "dream and slept through the entire parade, sirens and all."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> int:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
