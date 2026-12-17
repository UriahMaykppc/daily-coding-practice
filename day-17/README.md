# Day 17: Dynamic Programming / Coin Change

Find the fewest coins needed to make an amount.

## How it works

`min_coins` fills a table `best[value]` for every amount from 0
up to the target. The best way to make a value is one coin plus
the best way to make what that coin leaves, so each entry reuses
smaller answers already computed. Amounts that cannot be formed
stay marked unreachable and return `None`.

## Run

```bash
python3 day-17/coin_change.py
```

The script solves a few amounts with 1/5/10/25 coins, and runs
`assert` self-tests covering zero, exact change, impossible
amounts and negative input.
