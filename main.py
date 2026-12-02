#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single original excuse for being late to work to
/output/entry.txt. Deterministic, offline, standard library only.

The line was chosen after brainstorming several premises (a magpie
stealing the car key, a squirrel turf war on the driveway, a smart
lock declaring its owner an intruder) and picking the one that best
fits the judge brief: a premise the field is unlikely to use, a
straight face, and a laugh that lands in the words themselves with
no setup and nothing bolted on.
"""

import os

EXCUSE = "A goose claimed the pavement outside my flat and I wasn't going to argue with it."


def main() -> None:
    text = EXCUSE
    if not (1 <= len(text) <= 159):
        raise ValueError(f"excuse must be 1-159 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("excuse must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
