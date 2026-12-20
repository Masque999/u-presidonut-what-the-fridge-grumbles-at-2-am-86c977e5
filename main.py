#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM — one-line entry generator.

Writes a single refrigerator complaint (at most 139 characters) to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys

LINE = (
    "You only open me at 2 AM to stare, sigh, and close me — "
    "I'm a fridge, not a streaming service with leftovers."
)
MAX_CHARS = 139


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise RuntimeError("read-back mismatch")
    print(f"wrote {out_path}: {len(LINE)} chars")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
