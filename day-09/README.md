# Day 9: Recursion / Fibonacci

Compute Fibonacci numbers with recursion, using memoization.

## How it works

`fib` is defined recursively: `fib(n) = fib(n-1) + fib(n-2)`,
with base cases `fib(0) = 0` and `fib(1) = 1`. The
`@lru_cache` decorator memoizes results, so each value is
computed once instead of being recomputed exponentially many
times. `fib_sequence` builds the first `n` numbers from it.

## Run

```bash
python3 day-09/fibonacci.py
```

The script prints the first 10 Fibonacci numbers and `fib(20)`,
and runs `assert` self-tests covering base cases, larger values
and the negative-input error.
