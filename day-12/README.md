# Day 12: String Processing / Anagram Check

Check whether two strings are anagrams of each other.

## How it works

`is_anagram` lowercases both strings, drops spaces, and counts
the remaining characters with `collections.Counter`. The two
strings are anagrams exactly when the counts are equal, so
"Dormitory" and "dirty room" match.

## Run

```bash
python3 day-12/anagram_check.py
```

The script checks a few example pairs and runs `assert`
self-tests covering case, spaces, empty strings and near-misses.
