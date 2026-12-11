# Day 11: Linked List

Implement a singly linked list with append, prepend, find and
delete, and reverse it in place.

## How it works

Each `Node` holds a value and a link to the next node.
`LinkedList` keeps the head node: `append` walks to the end,
`prepend` swaps in a new head, `find` walks until it matches,
`delete` unlinks the first matching node, and `reverse` flips
each link in one pass. `to_list` walks the list into a plain
Python list for easy checking.

## Run

```bash
python3 day-11/linked_list.py
```

The script builds a small list, prepends and reverses it, and
runs `assert` self-tests covering empty lists, append/prepend,
find, delete (including missing values) and reverse.
