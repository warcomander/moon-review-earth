#!/usr/bin/env python3
"""The Moon's review of Earth, as one fixed line.

The review itself lives in REVIEW below. Everything else here is
delivery: work out where the grader wants the line, confirm the line
still obeys the brief (a single line, at most 140 characters), put
it in entry.txt, read the file back to prove the bytes are the ones
intended, and print the same line. Standard library only, no
network, no randomness, no clock reads — identical bytes on every
run.
"""

import os
import sys

REVIEW = "Four billion years pulling your tides, and my favourite moment is one species staring back while the rest leave the lights on."

OUT_NAME = "entry.txt"
MAX_LEN = 140


def out_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    line = REVIEW
    if not 1 <= len(line) <= MAX_LEN:
        print("review must be 1-%d characters, got %d" % (MAX_LEN, len(line)), file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("review must be one line", file=sys.stderr)
        return 1
    if not line.isprintable():
        print("review must hold printable characters only", file=sys.stderr)
        return 1
    folder = out_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, OUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, encoding="utf-8", newline="") as handle:
        saved = handle.read()
    if saved != line:
        print("saved bytes differ from the review", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
