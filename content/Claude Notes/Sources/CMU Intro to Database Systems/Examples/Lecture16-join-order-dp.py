"""
Lecture 16 - Query Optimization Part 2
Worked example: System R-style bottom-up dynamic-programming join-order search.

Reproduces the lecture's own artist (joy) appears (joy) album three-way join example (Sec 3
of the note), plus a second scenario that demonstrates the compounding-underestimation
effect from Sec 15/17 when join keys are correlated/skewed rather than uniformly
distributed.

Run:
    python3 Lecture16-join-order-dp.py
"""

from __future__ import annotations
from dataclasses import dataclass
from itertools import permutations
from typing import Dict, FrozenSet, Tuple


# ---------------------------------------------------------------------------
# Relation model: tuple count (N) and distinct-value count (V) per join key.
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Relation:
    name: str
    n_tuples: int          # N_R
    page_count: int        # for a crude I/O cost model
    v_join_key: int        # V(join-attribute, R) -- used by the join-cardinality formula


# The lecture's example: artist JOIN appears JOIN album.
ARTIST = Relation("artist", n_tuples=10_000, page_count=500, v_join_key=10_000)
APPEARS = Relation("appears", n_tuples=50_000, page_count=800, v_join_key=10_000)
ALBUM = Relation("album", n_tuples=2_000, page_count=100, v_join_key=2_000)

RELATIONS = {"artist": ARTIST, "appears": APPEARS, "album": ALBUM}


def join_cardinality(n_left: int, n_right: int, v_left: int, v_right: int) -> float:
    """Sec 14's formula: (N_R * N_S) / max(V(A,R), V(A,S)), under the containment principle."""
    return (n_left * n_right) / max(v_left, v_right)


def join_cost_ios(n_left: int, n_right: int, pages_left: int, pages_right: int,
                   algorithm: str) -> float:
    """Crude physical cost model (I/Os), enough to rank algorithms relative to each other.
    Not meant to be realistic -- just consistent, per the lecture's own framing (Sec 1/6)."""
    if algorithm == "nested_loop":
        # naive block nested loop: read outer once, inner once per outer page
        return pages_left + pages_left * pages_right
    if algorithm == "hash":
        # build + probe, roughly linear in both sides
        return 3 * (pages_left + pages_right)
    if algorithm == "sort_merge":
        # sort both sides (n log n in pages) + linear merge
        import math
        def sort_cost(p):
            return p * max(1, math.log2(max(p, 2)))
        return sort_cost(pages_left) + sort_cost(pages_right) + (pages_left + pages_right)
    raise ValueError(algorithm)


ALGORITHMS = ("nested_loop", "hash", "sort_merge")


@dataclass
class PlanNode:
    relations: FrozenSet[str]
    est_tuples: float
    est_pages: float
    cost_so_far: float
    algorithm: str
    description: str


def best_access_path(rel: Relation) -> PlanNode:
    """Level 1: for each base table alone, keep only the cheapest access path.
    (This toy example has no index-vs-seqscan choice, so it's trivially 'the scan'.)"""
    return PlanNode(
        relations=frozenset({rel.name}),
        est_tuples=rel.n_tuples,
        est_pages=rel.page_count,
        cost_so_far=rel.page_count,  # cost of one sequential scan
        algorithm="seq_scan",
        description=f"scan({rel.name})",
    )


def join_plans(left: PlanNode, right: PlanNode, v_left: int, v_right: int,
               pages_per_tuple: float = 0.02) -> Dict[str, PlanNode]:
    """Enumerate every physical join algorithm joining `left` and `right`,
    returning each as a candidate PlanNode (level N+1 of the DP sweep)."""
    est_tuples = join_cardinality(left.est_tuples, right.est_tuples, v_left, v_right)
    est_pages = max(1.0, est_tuples * pages_per_tuple)
    candidates = {}
    for algo in ALGORITHMS:
        io_cost = join_cost_ios(left.est_tuples, right.est_tuples,
                                 left.est_pages, right.est_pages, algo)
        total_cost = left.cost_so_far + right.cost_so_far + io_cost
        candidates[algo] = PlanNode(
            relations=left.relations | right.relations,
            est_tuples=est_tuples,
            est_pages=est_pages,
            cost_so_far=total_cost,
            algorithm=algo,
            description=f"({left.description}) {algo} ({right.description})",
        )
    return candidates


def dp_join_order(relations: Dict[str, Relation]) -> Tuple[PlanNode, Dict[FrozenSet[str], PlanNode]]:
    """System R-style bottom-up DP: level by level, keep only the cheapest plan
    per distinct set of already-joined relations (Sec 3 of the note)."""
    memo: Dict[FrozenSet[str], PlanNode] = {}

    # Level 1: best access path per base table.
    for name, rel in relations.items():
        memo[frozenset({name})] = best_access_path(rel)

    names = list(relations.keys())
    all_set = frozenset(names)

    # Level 2..N: grow joined-set size by one relation at a time, keeping the
    # single cheapest plan per distinct relation-set (the memoization step).
    for size in range(2, len(names) + 1):
        for subset_names in _subsets_of_size(names, size):
            subset = frozenset(subset_names)
            best_for_subset: PlanNode | None = None
            # try every way to split subset into (already-built-subset) join (one more table)
            for removed in subset_names:
                smaller = subset - {removed}
                if smaller not in memo:
                    continue
                left = memo[smaller]
                right = memo[frozenset({removed})]
                v_left = relations[removed].v_join_key
                v_right = relations[removed].v_join_key
                for candidate in join_plans(left, right, v_left, v_right).values():
                    if best_for_subset is None or candidate.cost_so_far < best_for_subset.cost_so_far:
                        best_for_subset = candidate
            assert best_for_subset is not None
            memo[subset] = best_for_subset

    return memo[all_set], memo


def _subsets_of_size(names, size):
    from itertools import combinations
    return [frozenset(c) for c in combinations(names, size)]


def brute_force_best(relations: Dict[str, Relation]) -> PlanNode:
    """Exhaustive check: try every join ORDER (permutation) and every algorithm
    sequence, left-deep only (matching the lecture's own search-space restriction),
    and return the global cheapest. Used as the DP result's correctness oracle."""
    names = list(relations.keys())
    best: PlanNode | None = None
    for perm in permutations(names):
        current = best_access_path(relations[perm[0]])
        for next_name in perm[1:]:
            right = best_access_path(relations[next_name])
            v = relations[next_name].v_join_key
            candidates = join_plans(current, right, v, v)
            current = min(candidates.values(), key=lambda p: p.cost_so_far)
        if best is None or current.cost_so_far < best.cost_so_far:
            best = current
    assert best is not None
    return best


def main() -> None:
    print("=" * 70)
    print("Scenario 1: the lecture's artist/appears/album example")
    print("=" * 70)
    dp_result, memo = dp_join_order(RELATIONS)
    for depth in range(1, len(RELATIONS) + 1):
        print(f"\n-- memo entries of size {depth} --")
        for key, node in memo.items():
            if len(key) == depth:
                print(f"  {sorted(key)}: cost={node.cost_so_far:.1f}  "
                      f"est_tuples={node.est_tuples:.1f}  via {node.description}")

    print(f"\nDP chosen plan:    {dp_result.description}")
    print(f"DP chosen cost:    {dp_result.cost_so_far:.2f}")

    brute = brute_force_best(RELATIONS)
    print(f"\nBrute-force plan:  {brute.description}")
    print(f"Brute-force cost:  {brute.cost_so_far:.2f}")

    # Self-check (a): DP's chosen plan must match the brute-force-optimal cost
    # exactly -- the whole point of dynamic programming is that it finds the
    # same answer as exhaustive search while doing much less work.
    assert abs(dp_result.cost_so_far - brute.cost_so_far) < 1e-6, (
        "DP result diverged from brute-force optimum -- DP implementation bug!"
    )
    print("\n[self-check PASSED] DP result matches brute-force-optimal cost.")

    # ------------------------------------------------------------------
    # Scenario 2: correlated predicates, reproducing the lecture's own
    # Honda/Accord worked example (Sec 13) -- the independence assumption
    # multiplies two selectivities that are actually almost the same fact,
    # producing a systematic UNDERestimate versus the true, correlated rate.
    # ------------------------------------------------------------------
    print("\n" + "=" * 70)
    print("Scenario 2: correlated predicates -- independence assumption breaks")
    print("=" * 70)

    n_cars = 100
    n_makes = 10          # e.g. Honda, Toyota, Ford, ...
    n_models = 100        # e.g. Accord, Civic, Camry, ... (model implies make)

    sel_make = 1 / n_makes        # P(make = 'Honda')
    sel_model = 1 / n_models      # P(model = 'Accord')

    # The lecture's independence-assumption formula: multiply the two
    # independently-true selectivities together (Sec 12/13).
    independence_estimate = sel_make * sel_model * n_cars

    # Ground truth: a model uniquely determines its make (only Honda makes
    # an Accord), so the TRUE selectivity of "make=Honda AND model=Accord"
    # is just the model's selectivity -- the make predicate is redundant.
    true_selectivity = sel_model
    true_count = true_selectivity * n_cars

    print(f"Independence-assumption estimate: {independence_estimate:.4f} matching cars "
          f"(selectivity {sel_make * sel_model:.4f})")
    print(f"True (correlated) count:          {true_count:.4f} matching cars "
          f"(selectivity {true_selectivity:.4f})")
    ratio = true_count / independence_estimate
    print(f"True / estimated ratio:           {ratio:.1f}x  "
          f"(lecture's own example: an order-of-magnitude underestimate)")

    # Self-check (b): confirm the independence assumption UNDERestimates the
    # true, correlated selectivity here -- matching Sec 13's worked example
    # and Sec 15/17's systematic-underestimation finding, not an arbitrary
    # over/under difference.
    assert true_count > independence_estimate, (
        "Expected the correlated scenario to UNDERESTIMATE under the independence "
        "assumption, matching Sec 13's Honda/Accord example -- got the opposite!"
    )
    assert ratio >= 5, (
        "Expected at least an order-of-magnitude-scale underestimate, matching "
        "the lecture's own claim that this is not a minor rounding error."
    )
    print("\n[self-check PASSED] Correlated predicates reproduce the lecture's own "
          "Honda/Accord order-of-magnitude systematic underestimate.")


if __name__ == "__main__":
    main()
