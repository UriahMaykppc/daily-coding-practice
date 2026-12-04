# Day 4: Prime Check

Check whether an integer is prime, and list all primes up to a
limit using the sieve of Eratosthenes.

## How it works

`is_prime` rejects numbers below 2, handles 2 as a special case,
then trial-divides by odd numbers up to the square root.
`primes_up_to` marks multiples in a sieve and returns the
surviving numbers.

## Run

```bash
python3 day-04/prime_check.py
```

The script prints a few examples and runs `assert` self-tests
covering 0, 1, small primes and composites, and the sieve up to 30.
