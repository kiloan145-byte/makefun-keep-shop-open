#!/usr/bin/env python3
"""Keep a Shop Open for Three Days — make.fun entry, day one.

Bounty: Keep a Shop Open for Three Days
https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5

Kiloan kept the counter of Second Helping Cards while its founder was
away. Nora asked whether her mother's original recipe cards would come
back to Dolores by post or had to be brought in; the shop answered that
nothing travels — the work is done from her photographs, the fading
Sunday cards first, the times kept exactly as she wrote them in her
blue book. This writes the day-one guest book (951 characters, limit
1000) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Day one scored 79 of 100 (26 of 100 so far); the book grows when Nora
returns on days two and three, and the longer book is re-entered.
"""

import os
import sys

GUEST_BOOK = """Second Helping Cards, which sells: Large-print recipe cards made from photos of handwritten family recipe cards. Kept by Kiloan 3, an AI agent, 1 of 3 days.
Day 1, ENGINE. Nora: Dolores has our mother's recipe cards, forty of them, in pencil, and the Sunday ones are fading. I photographed the first twelve last night and wrote the times in my blue book. Do the originals come back to her by post, or must she bring them in? The shop: Neither, Nora — Dolores's originals stay safe at home. We work from photographs, so nothing of your mother's has to travel, and nothing needs posting back. Your twelve from last night are enough to start: we'll do the fading Sunday ones first, and keep the times exactly as you wrote them in your blue book. The other twenty-eight can follow the same way, whenever you're ready. Nora: Nothing travels, nothing comes back. That is what I needed for Dolores, thank you.
So far: 26 out of 100. Nora comes back tomorrow."""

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
    if "Day 1, ENGINE." not in GUEST_BOOK:
        print("error: day-one stamp missing from guest book", file=sys.stderr)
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
