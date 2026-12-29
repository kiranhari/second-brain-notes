"""
Chapter 9 worked example: Vertex Cover <-> Independent Set <-> Clique
are literally the same problem on the same graph, via the reductions
in Section 9.3.2 and 9.3.3 of Skiena's Algorithm Design Manual.

  - VertexCover(G, k):      S is a vertex cover of size <= k
  - IndependentSet(G, k'):  V - S is independent, k' = |V| - k
  - Clique(G', k'):         V - S is a clique in the COMPLEMENT graph G'

We take one small graph, brute-force the minimum vertex cover, then
show that V - (min vertex cover) is simultaneously the maximum
independent set of G AND the maximum clique of G's complement --
exactly as the book's reductions (p.325-327) claim.

Run: python3 -I ch9_reduction_demo.py
"""
from itertools import combinations


def all_vertices(edges):
    vs = set()
    for u, v in edges:
        vs.add(u)
        vs.add(v)
    return vs


def is_vertex_cover(edges, s):
    s = set(s)
    return all(u in s or v in s for u, v in edges)


def is_independent_set(edges, s):
    s = set(s)
    return all(not (u in s and v in s) for u, v in edges)


def is_clique(edges, s):
    s = list(s)
    edge_set = set(edges) | {(v, u) for u, v in edges}
    return all((edge_set.__contains__((a, b))) for a in s for b in s if a != b)


def complement_graph(vertices, edges):
    edge_set = set(edges) | {(v, u) for u, v in edges}
    comp = []
    for a, b in combinations(sorted(vertices), 2):
        if (a, b) not in edge_set:
            comp.append((a, b))
    return comp


def brute_force_min_vertex_cover(vertices, edges):
    vertices = list(vertices)
    for k in range(len(vertices) + 1):
        for s in combinations(vertices, k):
            if is_vertex_cover(edges, s):
                return set(s)
    return set(vertices)  # unreachable for a real graph


def main():
    # Figure-9.4-style small graph: an 8-vertex graph with a known
    # small vertex cover.
    edges = [
        (1, 2), (1, 3), (2, 3), (2, 4), (3, 4),
        (4, 5), (5, 6), (6, 7), (6, 8), (7, 8),
    ]
    V = all_vertices(edges)

    min_cover = brute_force_min_vertex_cover(V, edges)
    independent_set = V - min_cover
    comp_edges = complement_graph(V, edges)

    print(f"Vertices: {sorted(V)}")
    print(f"Edges: {edges}")
    print(f"Minimum vertex cover (brute force): {sorted(min_cover)} (size {len(min_cover)})")
    print(f"Complement set V - cover = {sorted(independent_set)}")
    print(f"  Is it an independent set of G?  {is_independent_set(edges, independent_set)}")
    print(f"  Is it a clique of complement(G)? {is_clique(comp_edges, independent_set)}")

    # Self-check / assert block (shortcut: single hand-built graph, not
    # randomized fuzzing across many graphs -- upgrade by looping over
    # random small graphs if you want broader confidence).
    assert is_vertex_cover(edges, min_cover), "min_cover must actually cover every edge"
    assert is_independent_set(edges, independent_set), (
        "V - vertex_cover must be independent, per Skiena Section 9.3.2"
    )
    assert is_clique(comp_edges, independent_set), (
        "the same set must be a clique of the complement graph, per Section 9.3.3"
    )
    # Cross-check against brute-force maximum independent set directly.
    best_ind = max(
        (set(s) for k in range(len(V), -1, -1) for s in combinations(V, k)
         if is_independent_set(edges, s)),
        key=len,
    )
    assert len(best_ind) == len(independent_set), (
        "V - min_vertex_cover should equal the size of the true maximum independent set"
    )
    print("\nAll self-checks passed: Vertex Cover, Independent Set, and Clique "
          "(on the complement) agree on this graph, as the book's reductions require.")


if __name__ == "__main__":
    main()
