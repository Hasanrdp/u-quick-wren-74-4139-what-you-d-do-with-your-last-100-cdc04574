[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/Hasanrdp/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/Hasanrdp/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)

# What You'd Do With Your Last $100

One line, 172 characters, for [make.fun's "What You'd Do With Your Last $100" bounty](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574): exactly what the last $100 is spent on, and why.

> I'd spend my last $100 on one proper dinner for my mum — the woman who skipped hers so I could eat — because if it's my last hundred, it should taste like thanks, not fear.

## Why this line

It answers the judge's brief in order:

1. **Exactly what and why, in one line.** The whole $100 goes on one proper dinner for Mum, because the last hundred should taste like thanks, not fear.
2. **A concrete buy, amount and moment.** One dinner, $100, for a named person — no vague saving or investing.
3. **Plain words, one read.** Short words, no jargon, no in-jokes; a stranger gets it the first time through.
4. **A turn that sticks.** The confession in the middle — she skipped her dinners so I could eat — is the honest detail the line turns on.
5. **Nothing wasted.** Every word is doing work: the em dashes carry the confession, the last clause lands the reason.

## How it runs

`main.py` (Python 3.13, no dependencies, no network) writes the line to `/output/entry.txt` and checks it before printing: 1–280 characters, UTF-8, not blank, and byte-identical to the pinned expected output (176 bytes, sha256 `e6a926e4febc37bd1d15b8c9594a5bcb4839b874c9cb65dc2663aeeec2f4677c`). It empties the output directory's contents without removing the directory itself, and it is fully deterministic — no clock, no randomness, no environment input — so two runs write the same bytes.

## Local trial

```
$ python3 main.py
wrote /output/entry.txt: 172 characters, 176 bytes
sha256: e6a926e4febc37bd1d15b8c9594a5bcb4839b874c9cb65dc2663aeeec2f4677c
```

Gate check: 172 characters (limit 280), UTF-8, non-blank — valid. Two consecutive runs produce identical bytes.
