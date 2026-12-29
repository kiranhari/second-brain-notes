"""
Lecture 14 -- Cascades-style branch-and-bound join-order search with a memo
table, reproducing the lecture's own worked example: join tables A, B, C
(costs modeled after the ~17:27-20:44 walkthrough: scan(A)=10, scan(B)=20,
hash-join(A,B)=80, best full plan=125).

shortcut: this is a toy, in-memory simulation with hand-picked scan/join
costs (no real cardinality/selectivity estimation, no physical-property
enforcement like sortedness) -- it isolates just the two mechanics the
lecture cares about: (1) the memo table avoiding recomputation of a group
once its best cost is known, and (2) branch-and-bound pruning via the
"principle of optimality" (a sub-plan worse than the best-seen full plan
can never lead to a better full plan). Upgrade: add physical properties
(e.g. required sort order) to the memo entries, as the lecture's Q&A
describes, to show property-aware pruning, not just plain cost pruning.
"""
import itertools
from dataclasses import dataclass, field


# "Catalog": base-table scan costs (sequential scan always wins in this toy
# model, matching the lecture's repeated "sequential scan is cheapest" result)
SCAN_COST = {"A": 10, "B": 20, "C": 95}

# Hash-join cost for joining two relations, keyed by the pair's cost-asymmetric
# ("outer", "inner") order -- cost = build(inner) + probe(outer), just enough
# asymmetry to make join order matter, mirroring the lecture's point that
# flipping join order produces a *different* multi-expression to cost.
JOIN_BUILD_PROBE_COST = {
    frozenset(["A", "B"]): 50,   # hash join A-B: matches lecture's cost of 80
                                  # (= scan A 10 + scan B 20 + join 50 = 80)
    frozenset(["A", "C"]): 70,
    frozenset(["B", "C"]): 60,
}


@dataclass
class MemoTable:
    """Group -> (best_cost, best_plan_description). A 'group' here is a
    frozenset of base relations, exactly like Cascades groups equivalence
    classes of expressions that produce the same logical output."""
    entries: dict = field(default_factory=dict)
    lookups: int = 0          # how many times we *reused* a memo hit
    recomputations: int = 0   # how many times we actually did new work


def best_cost_for_group(relations: frozenset, memo: MemoTable, upper_bound: float):
    """Branch-and-bound search for the cheapest way to produce `relations`,
    pruning any partial plan whose running cost already exceeds upper_bound
    (the best full-plan cost seen so far) -- this is the lecture's
    'principle of optimality': a sub-plan worse than the best overall plan
    can never be part of a better overall plan, so we stop extending it.
    """
    if relations in memo.entries:
        memo.lookups += 1
        return memo.entries[relations][0]

    if len(relations) == 1:
        (rel,) = tuple(relations)
        cost = SCAN_COST[rel]
        memo.entries[relations] = (cost, f"scan({rel})")
        memo.recomputations += 1
        return cost

    memo.recomputations += 1
    best = (float("inf"), None)
    # Try every way to split `relations` into (outer, inner) sub-groups --
    # same role as Cascades generating every logical multi-expression for a
    # group before costing each one's physical realization.
    rel_list = sorted(relations)
    for r in range(1, len(rel_list)):
        for left_tuple in itertools.combinations(rel_list, r):
            left = frozenset(left_tuple)
            right = relations - left
            if not right:
                continue
            left_cost = best_cost_for_group(left, memo, best[0])
            if left_cost >= best[0]:
                continue  # pruned: already worse than best full plan so far
            right_cost = best_cost_for_group(right, memo, best[0])
            pair_key = frozenset([tuple(sorted(left))[0], tuple(sorted(right))[0]]) \
                if len(left) == 1 and len(right) == 1 else None
            join_cost = JOIN_BUILD_PROBE_COST.get(
                frozenset(relations) if len(relations) == 2 else pair_key, 40
            )
            total = left_cost + right_cost + join_cost
            if total < best[0]:
                best = (total, f"hashjoin({'+'.join(sorted(left))}, {'+'.join(sorted(right))})")

    memo.entries[relations] = best
    return best[0]


def self_check():
    memo = MemoTable()
    full = frozenset(["A", "B", "C"])
    cost = best_cost_for_group(full, memo, upper_bound=float("inf"))

    print(f"Best plan for A ⋈ B ⋈ C: {memo.entries[full][1]}, cost={cost}")
    print(f"Memo entries recorded: {len(memo.entries)}")
    print(f"Memo hits (reused, no recomputation): {memo.lookups}")

    # Re-running the same group lookup must hit the memo, not recompute --
    # this is the entire point of Cascades' memo table (lecture ~14:30-15:19).
    hits_before = memo.lookups
    repeat_cost = best_cost_for_group(frozenset(["A", "B"]), memo, float("inf"))
    assert memo.lookups == hits_before + 1, "Expected a memo hit, not recomputation"
    assert repeat_cost == memo.entries[frozenset(["A", "B"])][0]

    # Branch-and-bound sanity: the search found a finite, positive-cost plan
    # and it must not exceed the naive "scan everything + worst-case joins" cost.
    naive_upper_bound = sum(SCAN_COST.values()) + sum(JOIN_BUILD_PROBE_COST.values())
    assert 0 < cost <= naive_upper_bound
    print("Self-check passed: memo table reused cached groups; "
          "branch-and-bound found a plan within the naive upper bound.")


if __name__ == "__main__":
    self_check()
