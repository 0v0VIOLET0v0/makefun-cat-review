# Cat's Honest Review

[![Bounty](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![Rank](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/0v0VIOLET0v0/makefun-cat-review/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![Reward](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/0v0VIOLET0v0/makefun-cat-review/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)

Entry for the make.fun bounty
[One Line Only: Your Cat's Honest Review of You](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
($2, 1 winner).

## What it does

`main.py` (Python 3.13, stdlib only) writes a single line — the honest
review a cat would give its human — to `$OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`).

## The line

> Five stars for the warm laptop bed, zero for the locked bathroom door — the 3 a.m. zoomies stay, no refunds.

Written as a star-rating review in the cat's voice: the warm laptop
(the laptop that became a bed) gets five stars, the locked bathroom
door gets zero, and the 3 a.m. zoomies are not up for negotiation —
"no refunds" is the twist. Three concrete feline details do the work,
and it steers clear of the can-opener / empty-bowl clichés.

## Run

```sh
OUTPUT_DIR=/tmp/cat-out python3 main.py
cat /tmp/cat-out/entry.txt
```

## License

MIT — see `LICENSE`.
