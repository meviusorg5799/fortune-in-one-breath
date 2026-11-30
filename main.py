#!/usr/bin/env python3
"""Write the fortune-cookie line to the output directory.

Reads entry.txt beside this script, validates it (non-empty, a single
line, at most 80 characters), and writes it with a trailing newline to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when that variable
is not set. Deterministic: same input, same bytes, every run.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 80


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.txt"
    if not source.is_file():
        print(
            f"error: fortune source file missing: expected entry.txt beside main.py at {source}",
            file=sys.stderr,
        )
        return 1

    text = source.read_text(encoding="utf-8")
    line = text.strip()
    if not line:
        print(
            "error: entry.txt is empty after stripping whitespace; expected 1-80 characters on one line",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print(
            "error: entry.txt must contain exactly one line with no embedded newline characters",
            file=sys.stderr,
        )
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry.txt is {len(line)} characters; gate limit is {MAX_CHARS} characters maximum",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
