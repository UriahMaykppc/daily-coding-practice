"""Day 10: queue.

Implement a FIFO queue on top of collections.deque.

Run:
    python3 day-10/queue_demo.py
"""

from collections import deque


class Queue:
    """A first-in, first-out queue."""

    def __init__(self) -> None:
        self._items: deque = deque()

    def enqueue(self, item) -> None:
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item, or raise IndexError."""
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        return self._items.popleft()

    def peek(self):
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("peek at an empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


def main() -> None:
    queue = Queue()
    for item in ["a", "b", "c"]:
        queue.enqueue(item)
    print(f"peek: {queue.peek()}, size: {len(queue)}")
    while not queue.is_empty():
        print(f"dequeue: {queue.dequeue()}")


if __name__ == "__main__":
    main()


# Self-tests
q = Queue()
assert q.is_empty() is True
assert len(q) == 0
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
assert q.peek() == 1
assert len(q) == 3
assert q.dequeue() == 1
assert q.dequeue() == 2
assert q.peek() == 3
assert q.dequeue() == 3
assert q.is_empty() is True
try:
    q.dequeue()
except IndexError:
    pass
else:
    raise AssertionError("dequeue on an empty queue should raise IndexError")
try:
    q.peek()
except IndexError:
    pass
else:
    raise AssertionError("peek on an empty queue should raise IndexError")
