# Day 7: Dictionary Stats / Word Count

Count how often each word appears in a piece of text, using a
dictionary.

## How it works

`word_counts` lowercases the text, extracts words with a regular
expression (`[a-z]+`), and counts them with `collections.Counter`.
`most_common` sorts the counts by frequency (then alphabetically
for ties) and returns the top `n` words.

## Run

```bash
python3 day-07/word_count.py
```

The script prints an example count and the top 3 words, and runs
`assert` self-tests covering empty text, case-insensitivity,
punctuation, ties and a limit larger than the word count.
