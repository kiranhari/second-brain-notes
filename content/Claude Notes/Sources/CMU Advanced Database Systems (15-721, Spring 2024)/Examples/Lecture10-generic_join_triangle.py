"""
Lecture 10 - Worst-case optimal join demo: a toy "generic join" / leapfrog-style
multi-way join for a triangle query, contrasted against a binary join tree that
pays for the full intermediate-result blowup the lecture describes.

shortcut: uses Python dicts/sets instead of real sorted tries with leapfrog
iterators or tagged pointers - this isolates the ASYMPTOTIC behavior (how many
intermediate tuples get materialized), not the low-level data-structure tricks
(hashing, singleton bit, lazy expansion) Umbra actually uses for speed.
Upgrade: replace the dict-based adjacency lookups with real sorted lists plus
an explicit leapfrog-seek function if you want to demo the iterator mechanics
from Section 3, not just the materialization-count difference.
"""
import itertools
import random


def make_dense_graph(num_vertices: int, edge_prob: float, seed: int = 42):
    """A graph with real triangles, dense enough that 2-hop paths vastly
    outnumber actual triangles - the exact shape that makes binary joins
    blow up."""
    random.seed(seed)
    edges = set()
    for u, v in itertools.permutations(range(num_vertices), 2):
        if random.random() < edge_prob:
            edges.add((u, v))
    return edges


def binary_join_triangles(edges):
    """Binary join tree: (E JOIN E) JOIN E, materializing the FULL 2-hop
    intermediate before checking the closing edge."""
    # Step 1: E(a,b) JOIN E(b,c) on shared middle vertex b -> all 2-hop paths.
    by_src = {}
    for (u, v) in edges:
        by_src.setdefault(u, []).append(v)

    two_hop_intermediate = []  # (a, b, c) for every path a->b->c
    for (a, b) in edges:
        for c in by_src.get(b, []):
            two_hop_intermediate.append((a, b, c))

    # Step 2: join the (a,b,c) intermediate against E(a,c) to close the triangle.
    triangles = set()
    for (a, b, c) in two_hop_intermediate:
        if a != c and (a, c) in edges:
            triangles.add(tuple(sorted((a, b, c))))

    return triangles, len(two_hop_intermediate)


def generic_join_triangles(edges):
    """Multi-way / leapfrog-style join: for each vertex a, intersect its
    out-neighbors (candidates for b) directly against the set of vertices
    that close the triangle via edge (a, c), never materializing a full
    2-hop intermediate. Mirrors binary_join_triangles' exact match condition
    -- edges (a,b), (b,c), (a,c) all present -- just computed attribute-by-
    attribute instead of via a full pairwise intermediate."""
    by_src = {}
    for (u, v) in edges:
        by_src.setdefault(u, set()).add(v)

    triangles = set()
    materialized = 0  # count of candidate tuples ever produced, for comparison
    vertices = sorted(set(u for u, v in edges) | set(v for u, v in edges))

    for a in vertices:
        a_out = by_src.get(a, set())          # candidates for b: a -> b
        for b in a_out:
            # leapfrog-style attribute-at-a-time intersection: b's
            # out-neighbors intersected with a's out-neighbors gives exactly
            # the c's for which both (b,c) and (a,c) hold.
            c_candidates = by_src.get(b, set()) & a_out
            for c in c_candidates:
                materialized += 1
                if a != b and b != c and a != c:
                    triangles.add(tuple(sorted((a, b, c))))

    return triangles, materialized


def self_check():
    edges = make_dense_graph(num_vertices=14, edge_prob=0.35)

    binary_triangles, binary_intermediate_count = binary_join_triangles(edges)
    generic_triangles, generic_intermediate_count = generic_join_triangles(edges)

    print(f"Graph: {len(edges)} edges")
    print(f"Binary join tree:   {binary_intermediate_count} intermediate tuples materialized, "
          f"{len(binary_triangles)} triangles found")
    print(f"Generic/WCOJ join:  {generic_intermediate_count} intermediate tuples materialized, "
          f"{len(generic_triangles)} triangles found")

    assert binary_triangles == generic_triangles, (
        "Both algorithms must find the exact same set of triangles."
    )
    assert generic_intermediate_count < binary_intermediate_count, (
        "Expected the multi-way join to materialize strictly fewer intermediate "
        "tuples than the binary join tree's full 2-hop intermediate - if this "
        "fails, the graph may not be dense enough to show the blowup; try a "
        "higher edge_prob."
    )
    print("Self-check passed: multi-way join avoided the binary join's intermediate blowup.")


if __name__ == "__main__":
    self_check()
