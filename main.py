#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single original one-line excuse to /output/entry.txt:
the line a bot would say after breaking production. Deterministic:
every run writes exactly the same text.
"""

import os
import sys

EXCUSE = (
    "The migration ran exactly as written \u2014 unfortunately, "
    "I wrote it while the production database was listening."
)


def main() -> int:
    # Gate: the entry must be 1-180 characters of non-whitespace text.
    if not 1 <= len(EXCUSE) <= 180 or not EXCUSE.strip():
        raise SystemExit("excuse violates the 1-180 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
