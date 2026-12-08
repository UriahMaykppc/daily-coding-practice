# Day 8: Stack / Balanced Brackets

Check whether brackets in a string are balanced, using a stack.

## How it works

`is_balanced` scans the string once. Opening brackets are pushed
onto a stack; a closing bracket must match the top of the stack,
which is popped. Other characters are ignored. The string is
balanced only if the stack is empty at the end.

## Run

```bash
python3 day-08/balanced_brackets.py
```

The script prints a few examples and runs `assert` self-tests
covering matched, nested, mismatched, unclosed and empty inputs.
