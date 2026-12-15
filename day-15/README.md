# Day 15: Graph BFS

Breadth-first search over a graph given as an adjacency dict,
plus shortest-path distance in edges.

## How it works

`bfs` keeps a queue of nodes to visit and a set of visited
nodes. It pops from the front, records the node, and enqueues
each unvisited neighbour — so nodes are visited level by level.
`shortest_distance` runs the same search carrying the distance
so far; because BFS expands in order of distance, the first time
the goal is reached is via the fewest edges.

## Run

```bash
python3 day-15/graph_bfs.py
```

The script searches a small graph from A, and runs `assert`
self-tests covering visit order, unreachable nodes and
shortest distances.
