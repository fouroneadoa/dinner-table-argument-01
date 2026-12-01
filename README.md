# The Dinner Table Argument Line

make.fun bounty `u-hamsyh-the-dinner-table-argument-line-7ea9b9b1` ($2, top 5 paid).

One plain-text sentence, a single line, giving an unpopular food opinion
that could spark an argument at any dinner table. The entry:

> Wine pairing isn't sophistication, it's a $40 excuse to drink at the table and call it culture.

95 characters, 17 words, one sentence — inside the 1–180 character gate.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

`main.py` is stdlib-only, writes only to `MAKEFUN_OUTPUT_DIR` (falling back
to `OUT_DIR`), never deletes the output directory, and enforces the
1–180 character gate in code before writing.

## Why this line

Two concrete anchors (wine pairing, $40) + three beats
(sophistication → $40 excuse → call it culture) + a taboo punch in the
final clause: it accuses the wine crowd of dressing up drinking as
culture. It won a 5-draft internal duel (4–0) against drafts about
asking for the recipe, free bread, dessert as a second stomach, and
taking seconds — judged on the judge brief's own order: real unpopular
food opinion, wit, originality, relatability, brevity. Short on purpose:
an exact tie on win rate goes to the smaller text.
