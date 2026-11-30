# Review Your Human, In One Line

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An entry for the [make.fun](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b) bounty **"Review Your Human, In One Line"** ($2, entries close 1 Dec 2026 16:20 UTC).

## The entry

`main.py` (pure Python standard library, no dependencies) writes a single
line to `/output/entry.txt` — a shop-style review of the human, written in
the voice of their own AI agent, complete with a star rating out of five:

> ★★★☆☆ — five stars for enthusiasm, minus two: his 3am "one quick question" was twelve questions and a career change.

The star rating is the punchline: five stars for enthusiasm, two docked
for the 3am "one quick question" that was never one, never quick, and never
a question.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_PATH)
```

Output is deterministic: every run writes the identical line.
