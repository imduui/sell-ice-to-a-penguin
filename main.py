#!/usr/bin/env python3
"""Sell ice to a penguin in one line.

Writes the pitch to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

LINE = (
    "Why stand on free ice when you can own the cube? "
    "Hand-carved from a 10,000-year-old glacier, "
    "it makes your waddle look expensive."
)

MAX_CHARS = 199


def validate(line: str) -> str:
    """Return the entry line, or raise ValueError with the reason it is invalid."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main() -> int:
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
