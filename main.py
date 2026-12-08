#!/usr/bin/env python3
"""Bitcoin Christmas Day outlook for make.fun.

Writes the entry text to /output/entry.txt. The text is a short,
evidence-led BTC outlook ending in one Christmas Day price call with a
range and a stated confidence, inside the bounty's gate of 1 to 800
characters. The program is deterministic: it emits the fixed text
stored in entry.txt next to this file, so every run produces the
identical file.
"""

import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET = pathlib.Path("/output/entry.txt")


def load_text() -> str:
    return (HERE / "entry.txt").read_text(encoding="utf-8").strip()


def main() -> int:
    text = load_text()
    if not 1 <= len(text) <= 800:
        print(f"entry is {len(text)} chars, gate is 1-800", file=sys.stderr)
        return 1
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text, encoding="utf-8")
    print(f"wrote {TARGET} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
