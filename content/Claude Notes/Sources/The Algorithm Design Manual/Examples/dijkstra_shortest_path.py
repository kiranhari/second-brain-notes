"""
Chapter 6 - Weighted Graph Algorithms, Section 6.3.1.
Reconstructs Dijkstra's algorithm from the book's pseudocode/C -- note how
close it is to Prim's (Section 6.1.1): the only real change is relaxing by
distance[v] + weight instead of just weight. Implemented here with a binary
heap (the O(m + n lg n) variant the book mentions as an improvement over its
own O(n^2) array-scan implementation).
"""

import heapq


GRAPH = {
    1: [(2, 7), (3, 5)],
    2: [(1, 7), (3, 8), (4, 7), (5, 5)],
    3: [(1, 5), (2, 8), (5, 6)],
    4: [(2, 7), (5, 9), (6, 4)],
    5: [(2, 5), (3, 6), (4, 9), (6, 2)],
    6: [(4, 4), (5, 2)],
}


def dijkstra(graph, start):
    """Dijkstra's algorithm (Section 6.3.1): shortest path from start to every vertex."""
    distance = {v: float("inf") for v in graph}
    parent = {v: None for v in graph}
    distance[start] = 0
    visited = set()
    heap = [(0, start)]

    while heap:
        dist_v, v = heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        for w, weight in graph[v]:
            if w not in visited and distance[w] > dist_v + weight:
                distance[w] = dist_v + weight
                parent[w] = v
                heapq.heappush(heap, (distance[w], w))

    return distance, parent


def find_path(parent, start, end):
    """Reconstruct path by following parent pointers backward (Section 5.6.2 technique)."""
    if end is None:
        return None
    path = [end]
    while path[-1] != start:
        p = parent[path[-1]]
        if p is None:
            return None  # unreachable
        path.append(p)
    return list(reversed(path))


def brute_force_shortest(graph, start, end):
    """Reference check: exhaustive DFS over all simple paths (small graph only)."""
    best = [float("inf")]

    def dfs(v, visited, cost):
        if v == end:
            best[0] = min(best[0], cost)
            return
        for w, weight in graph[v]:
            if w not in visited:
                dfs(w, visited | {w}, cost + weight)

    dfs(start, {start}, 0)
    return best[0]


if __name__ == "__main__":
    distance, parent = dijkstra(GRAPH, start=1)
    print("Shortest distances from vertex 1:", distance)
    for v in GRAPH:
        print(f"  path to {v}: {find_path(parent, 1, v)} (cost {distance[v]})")

    # Self-check: cross-verify every vertex's Dijkstra distance against a brute-force
    # exhaustive-path search (shortcut: brute force over all simple paths is only
    # feasible on this small 6-vertex graph; upgrade to a randomized large-graph
    # fuzz test against a reference implementation for broader confidence).
    for v in GRAPH:
        bf = brute_force_shortest(GRAPH, 1, v)
        assert distance[v] == bf, f"Mismatch at vertex {v}: dijkstra={distance[v]} brute={bf}"
    print("\nSelf-check passed: Dijkstra's distances match brute-force exhaustive search for all vertices.")
