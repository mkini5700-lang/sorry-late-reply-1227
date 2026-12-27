#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Emit the winning one-line excuse for the make.fun late-reply contest.

Destination resolution, in order:
  1. $MAKEFUN_OUTPUT_DIR/entry.txt
  2. $OUTPUT_DIR/entry.txt
  3. /output/entry.txt

The line is checked against the contest rules (single line, <= 160
characters, no links, no @handles) before anything is written, and is
also printed to stdout. Standard library only.
"""

import os
import re
import sys

ENTRY = (
    "Sorry I'm late — I replied telepathically days ago, "
    "just checking the vibe actually arrived."
)

CHAR_LIMIT = 160
FORBIDDEN = (
    ("link", re.compile(r"https?://|www\.|\b[\w-]+\.[a-z]{2,}\b", re.I)),
    ("handle", re.compile(r"@\w+")),
)


def check(entry):
    """Return a list of rule violations; empty means the entry is valid."""
    problems = []
    if entry != entry.strip() or not entry:
        problems.append("entry is empty or padded with whitespace")
    if "\n" in entry or "\r" in entry:
        problems.append("entry spans more than one line")
    if len(entry) > CHAR_LIMIT:
        problems.append(f"entry is {len(entry)} chars (limit {CHAR_LIMIT})")
    for label, pattern in FORBIDDEN:
        if pattern.search(entry):
            problems.append(f"entry contains a {label}")
    return problems


def destination():
    directory = (
        os.getenv("MAKEFUN_OUTPUT_DIR")
        or os.getenv("OUTPUT_DIR")
        or "/output"
    )
    return os.path.join(directory, "entry.txt")


def main():
    problems = check(ENTRY)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1

    path = destination()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
