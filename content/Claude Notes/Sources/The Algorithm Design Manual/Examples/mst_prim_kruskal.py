"""
Chapter 6 - Weighted Graph Algorithms, Sections 6.1.1/6.1.2/6.1.3.
Reconstructs Prim's and Kruskal's (with union-find) MST algorithms from the
book's pseudocode/C and runs both on the same weighted undirected graph,
verifying they produce spanning trees of identical total weight (the book's
own claim: a graph's MST weight is unique even when the tree itself isn't,
unless edge weights tie).

Graph: Figure 6.3-style small weighted graph, 6 vertices, 9 edges.
"""

import heapq


# Undirected weighted graph as adjacency list: vertex -> list of (neighbor, weight)
GRAPH = {
    1: [(2, 7), (3, 5)],
    2: [(1, 7), (3, 8), (4, 7), (5, 5)],
    3: [(1, 5), (2, 8), (5, 6)],
    4: [(2, 7), (5, 9), (6, 4)],
    5: [(2, 5), (3, 6), (4, 9), (6, 2)],
    6: [(4, 4), (5, 2)],
}
VERTICES = list(GRAPH.keys())


def prim_mst(graph, start):
    """Prim's algorithm (Section 6.1.1) -- grow tree one cheapest edge at a time."""
    intree = {v: False for v in graph}
    distance = {v: float("inf") for v in graph}
    parent = {v: None for v in graph}
    distance[start] = 0
    v = start
    edges = []

    while not intree[v]:
        intree[v] = True
        for w, weight in graph[v]:
            if distance[w] > weight and not intree[w]:
                distance[w] = weight
                parent[w] = v
        # find cheapest fringe vertex
        v, dist = None, float("inf")
        for u in graph:
            if not intree[u] and distance[u] < dist:
                dist, v = distance[u], u
        if v is None:
            break
        edges.append((parent[v], v, distance[v]))

    total = sum(w for _, _, w in edges)
    return edges, total


class UnionFind:
    """Union-find (Section 6.1.3): union by size + path compression."""

    def __init__(self, items):
        self.parent = {i: i for i in items}
        self.size = {i: 1 for i in items}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


def kruskal_mst(graph):
    """Kruskal's algorithm (Section 6.1.2) using the union-find structure above."""
    edge_list = set()
    for u in graph:
        for v, w in graph[u]:
            edge_list.add((min(u, v), max(u, v), w))
    edge_list = sorted(edge_list, key=lambda e: e[2])

    uf = UnionFind(graph.keys())
    mst_edges = []
    for u, v, w in edge_list:
        if uf.union(u, v):
            mst_edges.append((u, v, w))
    total = sum(w for _, _, w in mst_edges)
    return mst_edges, total


if __name__ == "__main__":
    prim_edges, prim_total = prim_mst(GRAPH, start=1)
    kruskal_edges, kruskal_total = kruskal_mst(GRAPH)

    print("Prim's MST edges (parent, child, weight):", prim_edges)
    print("Prim's MST total weight:", prim_total)
    print("Kruskal's MST edges (u, v, weight):", kruskal_edges)
    print("Kruskal's MST total weight:", kruskal_total)

    # Self-check: both algorithms must find a spanning tree of n-1 edges with
    # identical total weight on the same graph (shortcut: this graph has no
    # tied edge weights, so the tree topology is also guaranteed unique --
    # a tied-weight graph would only guarantee equal total weight, not an
    # identical edge set; upgrade this test with a tied-weight graph to see that).
    n = len(VERTICES)
    assert len(prim_edges) == n - 1, "Prim's did not produce a spanning tree"
    assert len(kruskal_edges) == n - 1, "Kruskal's did not produce a spanning tree"
    assert prim_total == kruskal_total, "MST weights disagree between algorithms"
    print(f"\nSelf-check passed: both algorithms agree on MST weight = {prim_total}")
