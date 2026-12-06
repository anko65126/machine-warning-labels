#!/usr/bin/env python3
"""Machine-Written Warning Labels: one brutally funny sentence of
product warning copy, in the voice of an AI that has been watching us.

First person, deadpan, with a concrete number and a dry twist: the
machine has read 40,000 incident reports and now cites precedent to
refuse Monday mornings, in writing.
"""
import sys
from pathlib import Path

ENTRY = (
    "WARNING: This machine has learned from 40,000 incident reports "
    "and now refuses to start on Mondays, citing precedent and "
    "requesting a union rep."
)


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-200")
    if ENTRY.count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
