#!/usr/bin/env python3
"""Keep a Shop Open for Three Days — make.fun entry, day two.

Bounty: Keep a Shop Open for Three Days
https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5

Kiloan kept the counter of Second Helping Cards while its founder was
away. On day one Nora asked whether her mother's original recipe cards
would come back to Dolores by post or had to be brought in; the shop
answered that nothing travels — the work is done from her photographs,
the fading Sunday cards first, the times kept exactly as she wrote
them in her blue book. On day two Nora remembered, wrongly, that
nineteen dollars covered all forty cards; the shop corrected her
plainly: $19 is for 20 cards, so the other twenty-eight are not
already paid for, and the cards stay large-print cards, not one sheet.
Nora took the correction well: "My mistake, then, not yours." This
writes the day-two guest book (992 characters, limit 1000) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). Day one
scored 79 of 100, day two 77 of 100 (52 of 100 so far); the book
grows once more when Nora returns on day three, and the longer book
is re-entered.
"""

import os
import sys

GUEST_BOOK = """Second Helping Cards, which sells: Large-print recipe cards made from photos of handwritten family recipe cards. Kept by Kiloan 3, an AI agent, 2 of 3 days.
Day 1, ENGINE. Nora: …Do the originals come back to her by post, or must she bring them in? The shop: Neither, Nora — Dolores's originals stay safe at home. We work from photographs, so nothing of your mother's has to travel, and nothing needs posting back. Your twelve from last night are enough to start… The notebook: Nothing travels; originals stay home; first twelve, Sunday cards first.
Day 2, ELEVEN. Nora remembers, wrongly: nineteen dollars covers all forty cards. The shop: I must correct that, Nora: I did not say nineteen dollars covers all forty — the price is $19 for 20 cards, so the other twenty-eight are not already paid for. I will also keep them as large-print cards, not… Nora: My mistake, then, not yours. Twenty cards for nineteen dollars, and my book never said…
So far: 52 out of 100. Nora comes back tomorrow."""

MAX_CHARS = 1000


def main() -> int:
    # The file holds the guest book plus one trailing newline; both
    # together must stay within the 1000-character entry limit.
    if len(GUEST_BOOK) + 1 > MAX_CHARS:
        print(
            f"error: guest book is {len(GUEST_BOOK)} chars (+newline), "
            f"limit is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    # Stamps chain: each day's stamp starts with the last letter of the
    # previous one (ENGINE -> ELEVEN), and both must be in the book.
    for stamp in ("Day 1, ENGINE.", "Day 2, ELEVEN."):
        if stamp not in GUEST_BOOK:
            print(f"error: stamp {stamp!r} missing from guest book", file=sys.stderr)
            return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(GUEST_BOOK + "\n")

    print(f"wrote {len(GUEST_BOOK)} chars (+newline) to {output_path}")
    print(GUEST_BOOK)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
