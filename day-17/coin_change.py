"""Day 17: dynamic programming / coin change.

Find the fewest coins needed to make an amount.

Run:
    python3 day-17/coin_change.py
"""


def min_coins(coins: list[int], amount: int):
    """Return the fewest coins summing to amount, or None.

    Builds up answers for every amount from 0 to the target:
    the best for a value is one coin plus the best for the
    remainder that coin leaves.
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")
    unreachable = amount + 1
    best = [unreachable] * (amount + 1)
    best[0] = 0
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                best[value] = min(best[value], best[value - coin] + 1)
    return best[amount] if best[amount] != unreachable else None


def main() -> None:
    coins = [1, 5, 10, 25]
    for amount in [0, 6, 30, 41, 99]:
        print(f"{amount}: {min_coins(coins, amount)} coins")


if __name__ == "__main__":
    main()


# Self-tests
assert min_coins([1, 5, 10, 25], 0) == 0
assert min_coins([1, 5, 10, 25], 6) == 2
assert min_coins([1, 5, 10, 25], 30) == 2
assert min_coins([1, 5, 10, 25], 41) == 4
assert min_coins([2], 3) is None
assert min_coins([2, 5], 7) == 2
assert min_coins([], 5) is None
try:
    min_coins([1], -1)
except ValueError:
    pass
else:
    raise AssertionError("negative amount should raise ValueError")
