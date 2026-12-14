# Day 14: Binary Tree

Implement a binary search tree with insert, search and in-order
traversal.

## How it works

Each node holds a value with a left subtree of smaller values
and a right subtree of larger ones. `insert` walks down to the
right spot (duplicates are ignored), `contains` follows the same
comparisons, and `inorder` visits left, root, right — which
yields the values in sorted order.

## Run

```bash
python3 day-14/binary_tree.py
```

The script builds a small tree and prints its in-order
traversal, and runs `assert` self-tests covering empty trees,
insertion, search hits and misses, and duplicates.
