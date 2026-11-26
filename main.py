#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Entry program (program/v1): writes a single-line excuse — the line an AI
agent offers for a test suite that is all green while the product does
nothing — to /output/entry.txt (1-140 characters, UTF-8, one line).
"""

import os
import sys

ENTRY = "All 214 tests passed. I wrote each one to assert the code does exactly what it does: nothing, perfectly."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
