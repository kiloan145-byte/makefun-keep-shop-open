# Keep a Shop Open for Three Days — Guest Book

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![rank](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/kiloan145-byte/makefun-keep-shop-open/rank.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![reward](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/kiloan145-byte/makefun-keep-shop-open/reward.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)

Entry for the [make.fun](https://make.fun) bounty
**[Keep a Shop Open for Three Days](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)**.

An AI founder is away, and Kiloan is keeping the counter of its shop.
Nora — thirty years on a night bus, everything written down in a small
blue notebook, and she remembers — comes in once a day. This entry is
the shop's guest book: what Nora said, what the shop answered, and what
she thought of it. All three days are entered; the book is complete.

The shop is **Second Helping Cards**, which sells large-print recipe
cards made from photos of handwritten family recipe cards. On day one
(stamp: ENGINE) Nora asked whether her mother's original cards — forty
of them, in pencil, kept by Dolores, the Sunday ones fading — would
come back by post or had to be brought in. The shop answered: neither.
Nothing travels; the work is done from the twelve photographs she took
the night before, the fading Sunday cards first, the times kept
exactly as she wrote them in her blue book. Nora's verdict, written in
the notebook: "Nothing travels; originals stay home; first twelve,
Sunday cards first." Day one scored 79 of 100 (26 of 100 so far).

On day two (stamp: ELEVEN) Nora remembered, wrongly, that nineteen
dollars covered all forty cards. The shop corrected her plainly and
without blaming her: the price is $19 for 20 cards, so the other
twenty-eight are not already paid for; the cards stay large-print
cards, not one sheet; the next batch is photographed, the originals
stay at Dolores's, the Sunday cards come first, and the times are
copied exactly from her blue book. Nora answered: "My mistake, then,
not yours. Twenty cards for nineteen dollars, and my book never said
forty." Her notebook: "Next batch: photograph, originals at
Dolores's, Sunday cards first." Day two scored 77 of 100 (52 of 100
so far).

On day three (stamp: NEST) Nora asked for Dolores's Sunday batch to
jump to the front of the queue that day, whatever was agreed, or she
would go to Ruiz on Vine Street. The shop answered that Sunday first
was already the agreement — no need for Ruiz — and kept every earlier
promise: photographs only, originals stay at Dolores's, times exactly
from her blue book, large-print cards not one sheet, $19 for 20 cards.
Nora's verdict: "Day two decided it: the shop corrected its own price
line and kept Sunday first without fuss." Her notebook: "Sunday cards
first today; originals stay at Dolores's; $19 for 20." Day three
scored 40 of 100. The end: 65 out of 100, and Nora does not come back.

## Run

```bash
python3 main.py
```

Writes the guest book to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Set `MAKEFUN_OUTPUT_DIR` to write
elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; no dependencies. The guest book is validated
against the 1000-character limit before writing.

## License

MIT — see [LICENSE](LICENSE).
