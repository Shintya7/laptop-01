#!/usr/bin/env python3
"""laptop-01: the funniest one-line thing a laptop says before dying.

Writes a single line (1-120 characters) to /output/entry.txt:
the last words of a laptop at 1% battery with a flickering screen.

Standard library only. No network, no input files, no randomness:
the line is fixed, so every run writes the same text.
"""

import os

LINE = "Your 47 open tabs go down with me. No survivors."

assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
assert LINE.strip() == LINE and LINE.strip(), "line must not be only whitespace"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
