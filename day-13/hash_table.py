"""Day 13: hash table.

Implement a small hash table with separate chaining.

Run:
    python3 day-13/hash_table.py
"""


class HashTable:
    """A hash table mapping string keys to values."""

    def __init__(self, size: int = 16) -> None:
        self._size = size
        self._buckets: list[list[tuple[str, object]]] = [
            [] for _ in range(size)
        ]

    def _bucket(self, key: str) -> list:
        return self._buckets[hash(key) % self._size]

    def put(self, key: str, value) -> None:
        """Insert or update key -> value."""
        bucket = self._bucket(key)
        for index, (existing, _) in enumerate(bucket):
            if existing == key:
                bucket[index] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key: str, default=None):
        """Return the value for key, or default if missing."""
        for existing, value in self._bucket(key):
            if existing == key:
                return value
        return default

    def delete(self, key: str) -> bool:
        """Remove key; True if it was present."""
        bucket = self._bucket(key)
        for index, (existing, _) in enumerate(bucket):
            if existing == key:
                del bucket[index]
                return True
        return False

    def __contains__(self, key: str) -> bool:
        return any(existing == key for existing, _ in self._bucket(key))


def main() -> None:
    table = HashTable()
    table.put("apple", 3)
    table.put("banana", 5)
    print(f"apple: {table.get('apple')}")
    print(f"banana: {table.get('banana')}")
    print(f"cherry: {table.get('cherry', 'missing')}")


if __name__ == "__main__":
    main()


# Self-tests
table = HashTable(size=4)  # small, to force collisions
assert table.get("missing") is None
assert table.get("missing", "fallback") == "fallback"
assert "a" not in table
for key, value in [("a", 1), ("b", 2), ("c", 3), ("d", 4), ("e", 5)]:
    table.put(key, value)
assert table.get("a") == 1
assert table.get("e") == 5
assert "c" in table
table.put("c", 30)  # update in place
assert table.get("c") == 30
assert table.delete("c") is True
assert "c" not in table
assert table.delete("c") is False
