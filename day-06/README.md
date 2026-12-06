# Day 6: Merge Sort

Sort a list of numbers in ascending order using merge sort.

## How it works

`merge_sort` splits the list in half, recursively sorts each half,
then merges the two sorted halves with `_merge`, always taking the
smaller front element first. This runs in O(n log n) time and
returns a new list, leaving the input unchanged.

## Run

```bash
python3 day-06/merge_sort.py
```

The script prints a few examples and runs `assert` self-tests
covering unsorted, empty, single-element, duplicate and
already-sorted lists.
