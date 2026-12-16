# Day 16: File Processing

Count lines, words and characters in a text file.

## How it works

`file_stats` reads the whole file as UTF-8 text, then counts
lines with `splitlines()`, words with `split()` (any run of
whitespace separates words), and characters with `len()`.

## Run

```bash
python3 day-16/file_stats.py
python3 day-16/file_stats.py path/to/file.txt
```

With no argument the script writes a small sample file to a
temporary location and reports its stats. It also runs `assert`
self-tests covering a two-line file and an empty file.
