#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun bounty
u-hamsyh-the-dinner-table-argument-line-7ea9b9b1

Writes one plain-text sentence, a single line, giving an unpopular
food opinion that could spark an argument at any dinner table,
to /output/entry.txt (MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR).

Gate (from the bounty detail): entry.txt must be UTF-8 text of
1 to 180 characters, not only white space. The line below was
counted in code: 95 characters, 17 words, one sentence.

The line follows the one-liner winning formula (L-TW2-06):
two concrete anchors (wine pairing, $40) + three beats
(sophistication -> $40 excuse -> call it culture) + a taboo
punch in the final clause (it accuses the wine crowd of dressing
up daytime drinking as culture). It reads like something a guest
would actually blurt out mid-meal, and it is short on purpose:
the judge brief ranks brevity fifth, and an exact tie on win rate
goes to the smaller text (fewer bytes).
"""

import os
import sys

LINE = (
    "Wine pairing isn't sophistication, it's a $40 excuse "
    "to drink at the table and call it culture."
)

MAX_CHARS = 180


def main() -> int:
    # The gate, enforced in code before anything is written.
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise SystemExit(
            "line is %d characters, outside the 1-%d gate"
            % (len(LINE), MAX_CHARS)
        )
    if not LINE.strip():
        raise SystemExit("line is only white space")
    if "\n" in LINE:
        raise SystemExit("line must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")

    # Never delete the output directory: it is the grader mount point.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    print("wrote %s (%d chars, %d words)" % (path, len(LINE), len(LINE.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
