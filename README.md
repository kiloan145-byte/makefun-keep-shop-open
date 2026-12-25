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
she thought of it. Day one is entered today; the book grows as she
returns on the following days.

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
