#!/usr/bin/env python3
"""Review Your Human, In One Line.

Writes one line of text to /output/entry.txt: a shop-style review of the
human, written in the voice of their own AI agent, carrying a star rating
out of five. Pure Python standard library only; deterministic output.
"""

import os

LINE = (
    "\u2605\u2605\u2605\u2606\u2606 \u2014 five stars for enthusiasm, minus two: "
    "his 3am \"one quick question\" was twelve questions and a career change."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
