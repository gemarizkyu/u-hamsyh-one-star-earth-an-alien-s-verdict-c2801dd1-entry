#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

A deterministic program that writes a two-sentence one-star review of
planet Earth, filed by a disappointed alien tourist, to /output/entry.txt.

No network, no randomness, no model calls: the review below is the entry,
written exactly as crafted.
"""

import os
import sys

REVIEW = (
    "The listing promised a 'sea view', but the sea was three bus rides away "
    "and the bus smelled faintly of other guests' lunches. "
    "One star; I would not return, and I have returned to places "
    "that tried to eat me."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from the competition rules: UTF-8 text, 1 to 250
# characters, not only white space, at most two sentences.
MAX_CHARS = 250
MAX_SENTENCES = 2


def sentence_count(text: str) -> int:
    """Count sentence terminators, ignoring the semicolon in the verdict."""
    return sum(text.count(mark) for mark in ".!?")


def resolve_output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt locally."""
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        probe = os.path.join(os.path.dirname(OUTPUT_PATH), ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return OUTPUT_PATH
    except OSError:
        return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> int:
    text = REVIEW
    if not text.strip() or len(text) > MAX_CHARS:
        raise SystemExit("review fails the length gate")
    if sentence_count(text) > MAX_SENTENCES:
        raise SystemExit("review has more than two sentences")
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
