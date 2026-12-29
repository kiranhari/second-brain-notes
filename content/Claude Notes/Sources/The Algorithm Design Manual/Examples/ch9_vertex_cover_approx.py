"""
Chapter 9 worked example: the 2-approximation VertexCover algorithm
(Section 9.10.1, p.344) compared against brute-force optimal on small
random graphs.

VertexCover(G):
    While E != empty:
        pick an arbitrary edge (u,v)
        add both u and v to the cover
        delete all edges incident to u or v

The book's guarantee: this always returns a cover at most 2x optimal,
because the selected edges form a matching (no two share a vertex),
so any true cover needs >= 1 vertex per matched edge -> optimal >= (#edges picked).

Run: python3 -I ch9_vertex_cover_approx.py
"""
import random
from itertools import combinations


def approx_vertex_cover(vertices, edges):
    remaining = set(edges)
    cover = set()
    while remaining:
        u, v = next(iter(remaining))
        cover.add(u)
        cover.add(v)
        remaining = {(a, b) for (a, b) in remaining if a not in (u, v) and b not in (u, v)}
    return cover


def is_vertex_cover(edges, s):
    s = set(s)
    return all(u in s or v in s for u, v in edges)


def brute_force_min_vertex_cover(vertices, edges):
    vertices = list(vertices)
    for k in range(len(vertices) + 1):
        for s in combinations(vertices, k):
            if is_vertex_cover(edges, s):
                return set(s)
    return set(vertices)


def random_graph(n, p, seed):
    rng = random.Random(seed)
    vertices = list(range(n))
    edges = [(i, j) for i, j in combinations(vertices, 2) if rng.random() < p]
    return vertices, edges


def main():
    trials = [
        (6, 0.3, 1),
        (6, 0.5, 2),
        (7, 0.4, 3),
        (8, 0.3, 4),
        (8, 0.5, 5),
        (9, 0.25, 6),
    ]
    print(f"{'n':>3} {'edges':>6} {'approx':>7} {'optimal':>8} {'ratio':>6}")
    worst_ratio = 0.0
    for n, p, seed in trials:
        vertices, edges = random_graph(n, p, seed)
        if not edges:
            continue
        approx = approx_vertex_cover(vertices, edges)
        optimal = brute_force_min_vertex_cover(vertices, edges)
        ratio = len(approx) / len(optimal)
        worst_ratio = max(worst_ratio, ratio)
        print(f"{n:>3} {len(edges):>6} {len(approx):>7} {len(optimal):>8} {ratio:>6.2f}")

        # Self-checks per Section 9.10.1's guarantee.
        assert is_vertex_cover(edges, approx), "approx result must actually cover every edge"
        assert is_vertex_cover(edges, optimal), "brute-force result must actually cover every edge"
        assert len(optimal) <= len(approx), "optimal can never be larger than the approximation"
        assert len(approx) <= 2 * len(optimal), (
            f"approximation ({len(approx)}) must be <= 2x optimal ({len(optimal)}) "
            "per the book's guarantee"
        )

    print(f"\nWorst observed approx/optimal ratio across trials: {worst_ratio:.2f} "
          "(book guarantees this never exceeds 2.0)")
    print("All self-checks passed.")


if __name__ == "__main__":
    main()
