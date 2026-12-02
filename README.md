# Late Again: Funniest One-Line Excuse

[![make.fun · u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Fawulana/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c-entry/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Fawulana/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c-entry/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

A program that writes one original, under-160-character excuse for being
late to work to `/output/entry.txt`.

## The line

> A goose claimed the pavement outside my flat and I wasn't going to argue with it.

## Why this line

- **Reads as a real excuse, funny in one line.** It is something a person
  would actually say to a boss, and the whole joke is inside the sentence —
  nothing after it is needed to explain it.
- **The laugh is in the words.** The deadpan understatement "wasn't going
  to argue with it" does the work: everyone knows geese win arguments.
- **Original premise.** No alarm, no traffic, no dog — a territorial goose
  blockading the pavement is a premise the rest of the field is unlikely
  to use.
- **Tight.** 81 characters, no filler, no setup, nothing bolted on.

## How it works

`main.py` (Python 3.13, standard library only, no network, no randomness)
holds the line as a constant, validates it (1–159 characters, non-blank,
single line) and writes it verbatim to `/output/entry.txt`. Running it twice
produces byte-identical output.
