"""Day 12: string processing / anagram check.

Check whether two strings are anagrams of each other.

Run:
    python3 day-12/anagram_check.py
"""

from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    """Return True if first and second are anagrams.

    Case is ignored and spaces are ignored, so "Dormitory" and
    "dirty room" count as anagrams.
    """
    def normalized(text: str) -> Counter:
        return Counter(ch.lower() for ch in text if not ch.isspace())

    return normalized(first) == normalized(second)


def main() -> None:
    pairs = [("listen", "silent"), ("Dormitory", "dirty room"), ("hello", "world")]
    for first, second in pairs:
        print(f"{first!r} / {second!r}: {is_anagram(first, second)}")


if __name__ == "__main__":
    main()


# Self-tests
assert is_anagram("listen", "silent") is True
assert is_anagram("Dormitory", "dirty room") is True
assert is_anagram("hello", "world") is False
assert is_anagram("", "") is True
assert is_anagram("aab", "aba") is True
assert is_anagram("aab", "abb") is False
assert is_anagram("abc", "abcd") is False
