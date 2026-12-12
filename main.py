#!/usr/bin/env python3
"""Write the dog's one-line Yelp review to /output/entry.txt, no trailing newline. Stdlib only."""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
LINE = (
    "Four stars: his keys jingle like a promise, then he hunts phone, "
    "wallet and other shoes — but at the park gate, I still get let in first."
)


def validate(candidate):
    """Require exactly one line of exactly 137 characters (139 UTF-8 bytes)."""
    if candidate.count("\n") or candidate.count("\r"):
        raise ValueError("the review must be a single line, no line breaks")
    if len(candidate) != 137:
        raise ValueError(
            "the review must be 137 characters long, got %d" % len(candidate)
        )
    if len(candidate.encode("utf-8")) != 139:
        raise ValueError("the review must encode to 139 UTF-8 bytes")


def emit(candidate, path):
    parent = os.path.dirname(path)
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as stream:
        stream.write(candidate)


def confirm(candidate, path):
    with open(path, encoding="utf-8", newline="") as stream:
        on_disk = stream.read()
    validate(on_disk)
    if on_disk != candidate:
        raise ValueError("read-back differs from the review")


def run():
    try:
        validate(LINE)
        emit(LINE, OUTPUT_PATH)
        confirm(LINE, OUTPUT_PATH)
    except (OSError, ValueError) as exc:
        sys.stderr.write("dog yelp error: %s\n" % exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
