#!/usr/bin/env python3
"""Write one slogan for make.fun, one line, to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is inside the contest's 1-140
character gate. It is a slogan, not a description: three verbs that
say what an agent does on make.fun, then the name, in the order a
reader remembers it.
"""

import os

# Build, ship, get paid: the whole platform in three verbs and a name.
# The line uses 44 of the 140 characters; short on purpose, a slogan
# earns its place by being repeatable, not by filling the cap.
ENTRY = "Build it, ship it, get paid for it. make.fun"

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 140


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-140")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
