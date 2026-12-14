"""Day 14: binary tree.

Implement a binary search tree with insert, search and
in-order traversal.

Run:
    python3 day-14/binary_tree.py
"""


class Node:
    """One node in a binary search tree."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    """A binary search tree (no duplicate values)."""

    def __init__(self):
        self.root = None

    def insert(self, value) -> None:
        """Insert value; duplicates are ignored."""
        if self.root is None:
            self.root = Node(value)
            return
        node = self.root
        while True:
            if value < node.value:
                if node.left is None:
                    node.left = Node(value)
                    return
                node = node.left
            elif value > node.value:
                if node.right is None:
                    node.right = Node(value)
                    return
                node = node.right
            else:
                return

    def contains(self, value) -> bool:
        """Return True if value is in the tree."""
        node = self.root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def inorder(self) -> list:
        """Return values in sorted order (left, root, right)."""
        values = []

        def visit(node):
            if node is None:
                return
            visit(node.left)
            values.append(node.value)
            visit(node.right)

        visit(self.root)
        return values


def main() -> None:
    tree = BinarySearchTree()
    for value in [5, 3, 8, 1, 4, 7, 9]:
        tree.insert(value)
    print(f"inorder: {tree.inorder()}")
    print(f"contains 4: {tree.contains(4)}")
    print(f"contains 6: {tree.contains(6)}")


if __name__ == "__main__":
    main()


# Self-tests
tree = BinarySearchTree()
assert tree.inorder() == []
assert tree.contains(1) is False
for value in [5, 3, 8, 1, 4, 7, 9]:
    tree.insert(value)
assert tree.inorder() == [1, 3, 4, 5, 7, 8, 9]
assert tree.contains(5) is True
assert tree.contains(1) is True
assert tree.contains(9) is True
assert tree.contains(6) is False
tree.insert(5)  # duplicate, ignored
assert tree.inorder() == [1, 3, 4, 5, 7, 8, 9]
