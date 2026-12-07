"""Day 7: dictionary stats / word count.

Count how often each word appears in a piece of text, using a
dictionary. Words are lowercased and split on non-letters.

Run:
    python3 day-07/word_count.py
"""

import re
from collections import Counter


def word_counts(text: str) -> dict[str, int]:
    """Return a dict mapping each word in text to its count."""
    words = re.findall(r"[a-z]+", text.lower())
    return dict(Counter(words))


def most_common(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the n most common words, sorted by count then word."""
    counts = word_counts(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


def main() -> None:
    text = "the cat sat on the mat and the dog sat on the rug"
    print(word_counts(text))
    print(most_common(text, 3))


if __name__ == "__main__":
    main()


# Self-tests
assert word_counts("") == {}
assert word_counts("Hello hello HELLO") == {"hello": 3}
assert word_counts("one two one") == {"one": 2, "two": 1}
assert word_counts("cat, dog. cat!") == {"cat": 2, "dog": 1}
assert most_common("a b a c a b", 2) == [("a", 3), ("b", 2)]
assert most_common("x y z", 5) == [("x", 1), ("y", 1), ("z", 1)]
