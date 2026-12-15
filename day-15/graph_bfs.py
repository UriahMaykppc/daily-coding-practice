"""Day 15: graph BFS.

Breadth-first search over a graph given as an adjacency dict,
plus shortest-path distance in edges.

Run:
    python3 day-15/graph_bfs.py
"""

from collections import deque


def bfs(graph: dict, start) -> list:
    """Return nodes reachable from start, in BFS visit order."""
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


def shortest_distance(graph: dict, start, goal):
    """Return the fewest edges from start to goal, or None."""
    if start == goal:
        return 0
    visited = {start}
    queue = deque([(start, 0)])
    while queue:
        node, distance = queue.popleft()
        for neighbour in graph.get(node, []):
            if neighbour == goal:
                return distance + 1
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, distance + 1))
    return None


def main() -> None:
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["D", "E"],
        "D": ["F"],
        "E": ["F"],
        "F": [],
    }
    print(f"BFS from A: {bfs(graph, 'A')}")
    print(f"A to F: {shortest_distance(graph, 'A', 'F')} edges")


if __name__ == "__main__":
    main()


# Self-tests
graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D", "E"],
    "D": ["F"],
    "E": ["F"],
    "F": [],
    "G": [],
}
assert bfs(graph, "A") == ["A", "B", "C", "D", "E", "F"]
assert bfs(graph, "F") == ["F"]
assert bfs(graph, "G") == ["G"]
assert shortest_distance(graph, "A", "A") == 0
assert shortest_distance(graph, "A", "B") == 1
assert shortest_distance(graph, "A", "F") == 3
assert shortest_distance(graph, "A", "G") is None
assert shortest_distance(graph, "F", "A") is None
