# Day 13: Hash Table

Implement a small hash table with separate chaining.

## How it works

The table holds a fixed number of buckets. A key is hashed to
one bucket, and each bucket is a short list of `(key, value)`
pairs — collisions just share a bucket and are resolved by
comparing keys. `put` inserts or updates, `get` looks up with a
default, `delete` removes, and `in` checks membership.

## Run

```bash
python3 day-13/hash_table.py
```

The script stores a couple of entries and looks them up, and
runs `assert` self-tests on a tiny 4-bucket table so collisions
are exercised, covering insert, update, delete and misses.
