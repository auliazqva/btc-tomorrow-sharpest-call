# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun bounty](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/auliazqva/btc-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/auliazqva/btc-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
"BTC Tomorrow: The Sharpest One-Line Call": one sentence, at most 160
characters, with an exact BTC/USD close for tomorrow and the single catalyst
behind it.

## The call

> BTC closes down tomorrow at $45,420: Thursday's $41.05M spot-ETF outflow, flipping an $809M inflow streak, breaks $46,000 support into Sunday's weekly close.

Built 12 Dec 2026 with BTC near $46,539-$46,905 after Friday's $45,649 low,
rejected from $51,000, below every key daily EMA. The Fed hiked on 9 Dec to
4.00-4.25% with November CPI at 3.7%, and Thursday's spot BTC ETFs flipped to
a $41.05M net outflow, ending a three-session $809M inflow streak. With no
ETF bid returning on Sunday, $46,000 support gives way into the weekly close.

## How it works

`main.py` workshops twelve candidate one-liners, scores each the way a market
strategist would (exact level, dated direction, specific flows figure,
technical level, no hedging, within the 160-character cap), and writes the
winner as a single line to `/output/entry.txt`. No dependencies, no network.

Run it with:

```sh
python3 -P -s main.py
cat /output/entry.txt
```
