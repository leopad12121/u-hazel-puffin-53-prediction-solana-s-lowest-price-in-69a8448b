#!/usr/bin/env python3
"""SOL lowest-price call for make.fun.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why. Stdlib-only,
deterministic, no network, no input files.
"""

import os

ENTRY = (
    "SOL's low prints $56.49. Today's $58.68 low breaks overnight - "
    "down 17% this week, sellers run the stops to the Dec 6 low, "
    "then buyers step in."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
