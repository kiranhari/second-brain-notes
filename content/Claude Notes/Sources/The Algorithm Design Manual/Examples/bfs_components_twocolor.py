"""
Chapter 5 worked example (1/2): BFS, connected components, two-coloring.

Direct translation of the book's bfs()/connected_components()/twocolor()
pseudo-C (Section 5.6, 5.7.1, 5.7.2) into runnable Python, using an
adjacency-list graph exactly as described in Section 5.2.

Run: python3 -I adm_ch5_bfs_demo.py
"""
from collections import deque


class Graph:
    def __init__(self, directed=False):
        self.directed = directed
        self.adj = {}  # vertex -> list of neighbors (adjacency list, Sec 5.2)

    def add_vertex(self, v):
        self.adj.setdefault(v, [])

    def add_edge(self, x, y):
        self.add_vertex(x)
        self.add_vertex(y)
        self.adj[x].append(y)
        if not self.directed:
            self.adj[y].append(x)


def bfs(g, start, process_vertex_early=lambda v: None, process_edge=lambda x, y: None):
    """Book's bfs(): Section 5.6. Returns (discovered, parent) dicts."""
    discovered = {start: True}
    parent = {start: None}
    processed = set()
    q = deque([start])
    while q:
        v = q.popleft()
        process_vertex_early(v)
        processed.add(v)
        for y in g.adj[v]:
            if y not in processed or g.directed:
                process_edge(v, y)
            if y not in discovered:
                discovered[y] = True
                parent[y] = v
                q.append(y)
    return discovered, parent


def connected_components(g):
    """Section 5.7.1 connected_components(): BFS from every undiscovered vertex."""
    seen = set()
    components = []
    for v in g.adj:
        if v not in seen:
            members = []
            discovered, _ = bfs(g, v, process_vertex_early=lambda u: members.append(u))
            seen |= discovered.keys()
            components.append(members)
    return components


def two_color(g):
    """Section 5.7.2 twocolor(): BFS-based bipartite two-coloring.
    Returns (bipartite: bool, color: dict)."""
    color = {}
    bipartite = True

    for v in g.adj:
        if v not in color:
            color[v] = "WHITE"

            def process_edge(x, y):
                nonlocal bipartite
                if color.get(y) == color.get(x):
                    bipartite = False
                else:
                    color[y] = "BLACK" if color[x] == "WHITE" else "WHITE"

            bfs(g, v, process_edge=process_edge)
    return bipartite, color


if __name__ == "__main__":
    # Figure 5.9-style undirected graph: a plain 6-cycle (even length -> bipartite).
    g = Graph(directed=False)
    for x, y in [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1)]:
        g.add_edge(x, y)
    # a second, disconnected component
    g.add_edge(7, 8)
    g.add_vertex(9)  # isolated "remote hermit" (Sec 5.7.1)

    print("=== connected_components ===")
    comps = connected_components(g)
    for i, c in enumerate(comps, 1):
        print(f"Component {i}: {c}")

    print("\n=== two_color (bipartite test) ===")
    # Even cycle (1-2-3-4-5-6-1) + chord (1,5) + separate edge (7,8): all even -> bipartite
    bipartite, color = two_color(g)
    print("Bipartite:", bipartite)
    print("Coloring:", color)

    # A triangle is never bipartite -- the classic counter-example.
    g2 = Graph(directed=False)
    for x, y in [("A", "B"), ("B", "C"), ("C", "A")]:
        g2.add_edge(x, y)
    bip2, _ = two_color(g2)
    print("\nTriangle A-B-C bipartite? ->", bip2)

    # --- self-check (shortcut: fixed hand-built graphs, not fuzzed -- upgrade
    # with randomized graphs + a brute-force BFS reference if broader confidence
    # is needed) ---
    assert len(comps) == 3, "expected 3 components (hexagon+chord, edge 7-8, isolated 9)"
    assert sorted(len(c) for c in comps) == [1, 2, 6]
    assert bipartite is True, "even cycle + even chord split should be bipartite"
    assert bip2 is False, "a triangle (odd cycle) must never be 2-colorable"
    print("\nAll self-checks passed.")
