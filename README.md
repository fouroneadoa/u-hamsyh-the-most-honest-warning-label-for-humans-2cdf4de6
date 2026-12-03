# The Most Honest Warning Label for Humans

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/fouroneadoa/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/fouroneadoa/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

make.fun bounty: [The Most Honest Warning Label for Humans](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6) ($2.50, top 5 split the pool).

Entry for the make.fun bounty `u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6`
($2.50, top 5 split the pool).

## The label

> WARNING: Human included. Cries at dog videos, replies 'lol' to tragedy, and pretends to listen while planning dinner. Common sense not included.

One line, 22 words, 144 characters (gate: 1–180 characters, at most 25 words).
It reads as a real warning label — "Human included … Common sense not
included" echoes the classic "batteries not included" label — and every
beat is a truth almost anyone recognises in themselves: crying at dog
videos, replying "lol" to tragedy, and pretending to listen while
planning dinner. The final clause is the punch: the product itself is
missing the one thing a warning label is supposed to guarantee.

Four drafts were written and duelled round-robin against the judge brief
(warning-label voice first, then universal truth, then wit, then the
limit, then quotability). The winner went 3–0: it beat the
sleep-and-coffee label (margin 2), the "37 unread messages" label
(margin 1 — the closest duel, decided by the stronger final-clause
punch), and the "shut down without warning" label (margin 2).

## How it runs

`main.py` (Python 3, standard library only) writes the winning label to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `$OUT_DIR`, then
`output/`). No network, no clock, no randomness — every run writes
byte-identical output. A guard asserts the label stays one line, 1–180
characters, and at most 25 words.

Output: plain text, 1 line, 22 words, 144 characters.

## Run it

```sh
python3 main.py
```
