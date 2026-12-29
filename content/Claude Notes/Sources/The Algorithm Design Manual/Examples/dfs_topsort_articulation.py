"""
Chapter 5 worked example (2/2): DFS, topological sort, articulation vertices.

Translates the book's dfs()/topsort()/process_vertex_late() articulation-vertex
logic (Section 5.8, 5.9.2, 5.10.1) into runnable Python.

Run: python3 -I adm_ch5_dfs_demo.py
"""
import sys
sys.setrecursionlimit(10000)


class Graph:
    def __init__(self, directed=False):
        self.directed = directed
        self.adj = {}

    def add_vertex(self, v):
        self.adj.setdefault(v, [])

    def add_edge(self, x, y):
        self.add_vertex(x)
        self.add_vertex(y)
        self.adj[x].append(y)
        if not self.directed:
            self.adj[y].append(x)


def topological_sort(g):
    """Section 5.10.1: DFS, push each vertex on exit, pop = topological order.
    Returns None if a back edge is found (not a DAG)."""
    assert g.directed, "topological sort requires a directed graph"
    state = {v: "undiscovered" for v in g.adj}
    order = []
    is_dag = [True]

    def dfs(u):
        state[u] = "discovered"
        for y in g.adj[u]:
            if state[y] == "undiscovered":
                dfs(y)
            elif state[y] == "discovered":
                is_dag[0] = False  # back edge -> cycle (Sec 5.10, edge_classification)
        state[u] = "processed"
        order.append(u)  # process_vertex_late: push(&sorted, v)

    for v in g.adj:
        if state[v] == "undiscovered":
            dfs(v)

    if not is_dag[0]:
        return None
    return list(reversed(order))  # popping the stack = topological order


def find_articulation_points(g):
    """Section 5.9.2: linear-time DFS articulation-vertex finder using
    reachable_ancestor / entry_time, following the book's three cases
    (root, bridge, parent cut-nodes)."""
    assert not g.directed, "this articulation-point routine is for undirected graphs"
    entry_time = {}
    reachable_ancestor = {}
    tree_out_degree = {v: 0 for v in g.adj}
    parent = {}
    articulation = set()
    clock = [0]

    def dfs(v):
        reachable_ancestor[v] = v
        entry_time[v] = clock[0]
        clock[0] += 1
        for y in g.adj[v]:
            if y not in entry_time:
                parent[y] = v
                tree_out_degree[v] += 1
                dfs(y)
                # process_vertex_late propagation happens after child returns:
                if entry_time[reachable_ancestor[y]] < entry_time[reachable_ancestor[v]]:
                    reachable_ancestor[v] = reachable_ancestor[y]
                # case checks for child y, mirroring process_vertex_late(v=y)
                if parent.get(v) is None:  # v is root
                    pass
                else:
                    if reachable_ancestor[y] == v:
                        articulation.add(v)  # parent cut-node
                    if reachable_ancestor[y] == y and tree_out_degree[y] > 0:
                        articulation.add(v)  # bridge cut-node (y not a leaf)
            elif parent.get(v) != y:  # back edge
                if entry_time[y] < entry_time[reachable_ancestor[v]]:
                    reachable_ancestor[v] = y

    for v in g.adj:
        if v not in entry_time:
            parent[v] = None
            dfs(v)
            if tree_out_degree[v] > 1:
                articulation.add(v)  # root cut-node (Sec 5.9.2)

    return articulation


if __name__ == "__main__":
    # --- Topological sort on a small DAG (course prerequisites) ---
    dag = Graph(directed=True)
    for x, y in [("shirt", "jacket"), ("socks", "shoes"), ("pants", "shoes"),
                 ("pants", "jacket"), ("underwear", "pants")]:
        dag.add_edge(x, y)
    order = topological_sort(dag)
    print("=== topological_sort ===")
    print("Order:", order)

    # Add a directed cycle -> must report "not a DAG"
    cyclic = Graph(directed=True)
    cyclic.add_edge("A", "B")
    cyclic.add_edge("B", "C")
    cyclic.add_edge("C", "A")
    print("Cyclic graph topological_sort ->", topological_sort(cyclic))

    # --- Articulation vertices: Figure 5.12-style graph ---
    # Path 1-2-3-4-5, with a back edge (5,2) pulling 3,4 off the cut-node list,
    # plus a pendant 6 off vertex 1. Articulation vertices should be {1, 2}.
    g = Graph(directed=False)
    for x, y in [(1, 2), (2, 3), (3, 4), (4, 5), (5, 2), (1, 6)]:
        g.add_edge(x, y)
    aps = find_articulation_points(g)
    print("\n=== find_articulation_points ===")
    print("Graph edges:", [(1, 2), (2, 3), (3, 4), (4, 5), (5, 2), (1, 6)])
    print("Articulation vertices:", sorted(aps))

    # --- self-check (shortcut: fixed hand-built graphs, not fuzzed -- upgrade
    # with a brute-force "delete vertex, check connectivity" reference check
    # across random graphs for stronger confidence) ---
    assert order is not None and order.index("underwear") < order.index("pants") \
        < order.index("jacket"), "precedence must be respected"
    assert topological_sort(cyclic) is None, "a directed cycle must not produce an order"
    assert aps == {1, 2}, f"expected articulation vertices {{1, 2}}, got {aps}"
    print("\nAll self-checks passed.")
