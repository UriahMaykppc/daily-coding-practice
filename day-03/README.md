# Day 3: Palindrome Check

Check whether a string reads the same forwards and backwards,
ignoring case and non-alphanumeric characters (e.g. spaces and
punctuation), e.g. "A man, a plan, a canal: Panama".

## How it works

`is_palindrome` cleans the input down to lowercase alphanumeric
characters, then compares the cleaned string with its reverse.

## Run

```bash
python3 day-03/palindrome_check.py
```

The script prints a few examples and runs `assert` self-tests
covering mixed case, punctuation, empty strings and numbers.
