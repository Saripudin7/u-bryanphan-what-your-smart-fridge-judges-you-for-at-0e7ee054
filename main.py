#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM — one line to entry.txt.

SPDX-License-Identifier: MIT
"""

import os
import sys

LINE = (
    "Fourth visit at 2 AM and the leftovers have filed a restraining order, "
    "so either commit to the cheese or close me and go back to bed."
)

# Gate guard: UTF-8 text of 1-180 characters, exactly one sentence.
assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
