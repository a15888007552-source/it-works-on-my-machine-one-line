#!/usr/bin/env python3
"""Writes the one-line excuse for the make.fun bounty to entry.txt.

Default output: /output/entry.txt. Override with ENTRY_OUTPUT env var
(for local testing when /output is not writable).
"""

import os

EXCUSE = (
    "it works on my machine because my machine still has the one "
    "undocumented env var, DEBUG_ME_PLEASE=1, that nobody wrote down "
    "and everybody silently depends on."
)

OUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    line = EXCUSE.strip()
    assert line and "\n" not in line, "excuse must be a single non-empty line"
    assert len(line) <= 200, f"excuse is {len(line)} chars, over the 200 limit"
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
