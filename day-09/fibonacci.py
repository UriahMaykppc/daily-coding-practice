"""Day 9: recursion / Fibonacci.

Compute Fibonacci numbers with plain recursion and with
memoization, showing why memoization matters.

Run:
    python3 day-09/fibonacci.py
"""

from functools import lru_cache


@lru_cache(maxsize=None)
def fib(n: int) -> int:
    """Return the nth Fibonacci number (fib(0)=0, fib(1)=1)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def fib_sequence(n: int) -> list[int]:
    """Return the first n Fibonacci numbers."""
    return [fib(i) for i in range(n)]


def main() -> None:
    print(fib_sequence(10))
    print(f"fib(20) = {fib(20)}")


if __name__ == "__main__":
    main()


# Self-tests
assert fib(0) == 0
assert fib(1) == 1
assert fib(2) == 1
assert fib(10) == 55
assert fib(20) == 6765
assert fib_sequence(0) == []
assert fib_sequence(1) == [0]
assert fib_sequence(6) == [0, 1, 1, 2, 3, 5]
try:
    fib(-1)
except ValueError:
    pass
else:
    raise AssertionError("fib(-1) should raise ValueError")
