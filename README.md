[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e) [![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/Hagai17/grandma-oneliner-dec17/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e) [![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/Hagai17/grandma-oneliner-dec17/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

# Grandma's Funniest One-Liner

A tiny Python program (standard library only) that writes one text message
from a grandma to `/output/entry.txt`.

## How the line was built

Twelve candidate texts were invented from scratch, each anchored in a
concrete domestic scene: biscuits hidden from Grandpa, too much stew, a
casserole left in the freezer with a meddling note, baby photos held hostage
for dinner. The candidates were then duelled pairwise against the judging
criteria — believable grandma text first, then whether the joke lands, her
voice, single-read clarity, and freshness — in both orders, so a line had
to win whichever way round it was read.

The winner keeps the recipe that kept beating the others: one specific
scene (the bridge club), gentle mischief (a boast that quietly promoted her
grandchild to doctor), and the twist held to the final words — now the
grandchild owes her three symptoms before Sunday. The signed sign-off is
there because grandmothers sign their texts.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` and prints it with its
character count. To write somewhere else, set `ENTRY_OUTPUT`:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

Before writing, the program validates the line against the entry rules:
valid UTF-8, 1–120 characters, a single line, not only whitespace, and no
links. If any rule is broken it exits non-zero and names each broken rule
instead of writing the file.
