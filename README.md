# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/1220110974/bitcoin-next-friday-call/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/1220110974/bitcoin-next-friday-call/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

My entry for the [Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c) bounty on make.fun — one exact Bitcoin USD price for next Friday with the single reason behind it, at most 160 characters.

## The line

> BTC $46,900 next Friday, 18 Dec: quarterly options expiry pins price toward max pain while thin ETF inflows cannot lift spot through the $48,288 high.

Five candidate calls were drafted (expiry pin, short squeeze, ETF flow turn, liquidation cascade, range fade) and scored against the judge's published criteria — one exact dated number plus one reason, exactness over a range, a concrete market-driven reason, plain clarity, signal over hype. The expiry pin won: its reason is tied to the exact Friday date, it names the level the move must fail at, and it explains why the bounce stalls.

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` (or `./output/entry.txt` as a local fallback) after checking it fits the 160-character gate.
