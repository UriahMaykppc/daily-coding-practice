"""Day 8: stack / balanced brackets.

Check whether brackets in a string are balanced, using a stack.

Run:
    python3 day-08/balanced_brackets.py
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text: str) -> bool:
    """Return True if every opening bracket is closed in order."""
    stack: list[str] = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


def main() -> None:
    examples = ["()[]{}", "([{}])", "([)]", "(((", "a + (b * [c - {d}])", ""]
    for example in examples:
        print(f"{example!r:25} -> {is_balanced(example)}")


if __name__ == "__main__":
    main()


# Self-tests
assert is_balanced("()[]{}") is True
assert is_balanced("([{}])") is True
assert is_balanced("a + (b * [c - {d}])") is True
assert is_balanced("") is True
assert is_balanced("([)]") is False
assert is_balanced("(((") is False
assert is_balanced("())") is False
assert is_balanced("{[}]") is False
assert is_balanced("]") is False
