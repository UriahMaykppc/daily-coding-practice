# Day 10: Queue

Implement a first-in, first-out (FIFO) queue on top of
`collections.deque`.

## How it works

`Queue` wraps a deque: `enqueue` appends to the back, `dequeue`
pops from the front, and `peek` looks at the front without
removing it. Both ends are O(1). Dequeuing or peeking an empty
queue raises `IndexError`.

## Run

```bash
python3 day-10/queue_demo.py
```

The script enqueues a, b, c and dequeues them in order, and runs
`assert` self-tests covering FIFO order, size, peek and the empty
queue errors.
