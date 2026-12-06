"""Day 6: merge sort.

Sort a list of numbers in ascending order using merge sort.

Run:
    python3 day-06/merge_sort.py
"""


def merge_sort(items: list[int]) -> list[int]:
    """Return a new list with the items sorted in ascending order."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left: list[int], right: list[int]) -> list[int]:
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def main() -> None:
    examples = [
        [38, 27, 43, 3, 9, 82, 10],
        [5, 2, 9, 1, 7],
        [],
        [1],
    ]
    for example in examples:
        print(f"{example} -> {merge_sort(example)}")


if __name__ == "__main__":
    main()


# Self-tests
assert merge_sort([38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]
assert merge_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
assert merge_sort([]) == []
assert merge_sort([1]) == [1]
assert merge_sort([3, 3, 1, 2, 2]) == [1, 2, 2, 3, 3]
assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert merge_sort([1, 2, 3]) == [1, 2, 3]
