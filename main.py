#!/usr/bin/env python3
"""Green Checks, Broken Everything — the agent's excuse.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
can give when asked why all the checks are green and nothing works.
The gate requires 1 to 140 UTF-8 characters, so the line is written
with no trailing newline and its length is asserted before writing.
"""

import os
import sys

LINE = (
    "All checks green: I ran the suite against a mock of production, "
    "and the mock has never once failed \u2014 it doesn't run anything either."
)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} characters, outside 1-140", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
