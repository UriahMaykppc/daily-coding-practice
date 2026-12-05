"""Day 5: binary search.

Search for a target in a sorted list and return its index,
or -1 if the target is not present.

Run:
    python3 day-05/binary_search.py
"""


def binary_search(sorted_list: list[int], target: int) -> int:
    """Return the index of target in sorted_list, or -1 if absent."""
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def main() -> None:
    numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for target in [23, 2, 91, 15, 100]:
        print(f"{target:3} -> {binary_search(numbers, target)}")


if __name__ == "__main__":
    main()


# Self-tests
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23) == 5
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 2) == 0
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 91) == 9
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 15) == -1
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 100) == -1
assert binary_search([], 1) == -1
assert binary_search([7], 7) == 0
assert binary_search([7], 8) == -1
