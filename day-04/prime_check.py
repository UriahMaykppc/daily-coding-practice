"""Day 4: prime check.

Check whether an integer is prime, and list the primes up to a limit
with the sieve of Eratosthenes.

Run:
    python3 day-04/prime_check.py
"""


def is_prime(n: int) -> bool:
    """Return True if n is prime, False otherwise."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all primes up to and including limit (sieve)."""
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    p = 2
    while p * p <= limit:
        if sieve[p]:
            for multiple in range(p * p, limit + 1, p):
                sieve[multiple] = False
        p += 1
    return [n for n, prime in enumerate(sieve) if prime]


def main() -> None:
    for n in [0, 1, 2, 3, 17, 25, 97, 100]:
        print(f"{n:4} -> {is_prime(n)}")
    print("primes up to 30:", primes_up_to(30))


if __name__ == "__main__":
    main()


# Self-tests
assert is_prime(0) is False
assert is_prime(1) is False
assert is_prime(2) is True
assert is_prime(3) is True
assert is_prime(4) is False
assert is_prime(17) is True
assert is_prime(25) is False
assert is_prime(97) is True
assert is_prime(100) is False
assert primes_up_to(1) == []
assert primes_up_to(10) == [2, 3, 5, 7]
assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
