# Day 5: Binary Search

Search for a target value in a sorted list and return its index,
or -1 if the target is not present.

## How it works

`binary_search` keeps a `left` / `right` window, checks the middle
element, and halves the window each step: go right if the middle is
smaller than the target, go left if it is larger. This runs in
O(log n) time on a sorted list.

## Run

```bash
python3 day-05/binary_search.py
```

The script prints a few examples and runs `assert` self-tests
covering first / last / middle elements, missing values, an empty
list and a single-element list.
