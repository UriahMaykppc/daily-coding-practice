"""Day 11: linked list.

Implement a singly linked list with append, prepend, find and
delete, and reverse it in place.

Run:
    python3 day-11/linked_list.py
"""


class Node:
    """One node in a singly linked list."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    """A singly linked list."""

    def __init__(self):
        self.head = None

    def append(self, value) -> None:
        """Add a value to the end of the list."""
        if self.head is None:
            self.head = Node(value)
            return
        node = self.head
        while node.next is not None:
            node = node.next
        node.next = Node(value)

    def prepend(self, value) -> None:
        """Add a value to the front of the list."""
        self.head = Node(value, self.head)

    def find(self, value):
        """Return the first node holding value, or None."""
        node = self.head
        while node is not None:
            if node.value == value:
                return node
            node = node.next
        return None

    def delete(self, value) -> bool:
        """Delete the first node holding value; True if deleted."""
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            return True
        node = self.head
        while node.next is not None:
            if node.next.value == value:
                node.next = node.next.next
                return True
            node = node.next
        return False

    def reverse(self) -> None:
        """Reverse the list in place."""
        prev = None
        node = self.head
        while node is not None:
            nxt = node.next
            node.next = prev
            prev = node
            node = nxt
        self.head = prev

    def to_list(self) -> list:
        """Return the values as a plain Python list."""
        values = []
        node = self.head
        while node is not None:
            values.append(node.value)
            node = node.next
        return values


def main() -> None:
    lst = LinkedList()
    for value in [1, 2, 3]:
        lst.append(value)
    lst.prepend(0)
    print(lst.to_list())
    lst.reverse()
    print(lst.to_list())


if __name__ == "__main__":
    main()


# Self-tests
lst = LinkedList()
assert lst.to_list() == []
assert lst.find(1) is None
assert lst.delete(1) is False
lst.append(1)
lst.append(2)
lst.append(3)
assert lst.to_list() == [1, 2, 3]
lst.prepend(0)
assert lst.to_list() == [0, 1, 2, 3]
assert lst.find(2).value == 2
assert lst.find(9) is None
assert lst.delete(2) is True
assert lst.to_list() == [0, 1, 3]
assert lst.delete(9) is False
lst.reverse()
assert lst.to_list() == [3, 1, 0]
