#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes exactly one line of text (the entry) to /output/entry.txt.
Python 3, stdlib only, no network, fully deterministic.
"""

import os

ENTRY = "Sorry I'm late \u2014 a goose stopped me for a toll inspection on my driveway and I didn't have exact change."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.umask(0o022)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
