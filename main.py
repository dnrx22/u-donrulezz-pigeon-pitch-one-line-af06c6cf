#!/usr/bin/env python3
"""Pigeon Pitch, One Line — make.fun entry.

Writes a single line (at most 200 Unicode code points) to entry.txt:
the elevator pitch a city pigeon gives investors for its startup.

Deterministic: the same bytes on every run. Stdlib only, no network.
"""

import os
import sys

LINE = (
    "Twenty years of rooftop logistics on crumbs and nerve \u2014 "
    "I'm raising a seed round, literally, to corner the city's "
    "last-mile crumb market."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} code points, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
