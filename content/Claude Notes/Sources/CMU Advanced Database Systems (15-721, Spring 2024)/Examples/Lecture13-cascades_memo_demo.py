"""
Lecture 13 -- A minimal demo of why Cascades-style query optimizers need a
memo table: without one, a transformation-rule search over join orderings
re-derives the cost of the same sub-joins over and over (because join
commutativity/associativity means many different rewrite paths reach the
same sub-plan); with one, each distinct sub-plan's cost is computed exactly
once and then looked up.

shortcut: real cost models account for cardinality, selectivity, and
physical properties (sort order) per the lecture's Sections 2, 3, 11; this
demo uses a synthetic, fixed per-table/per-pair cost just to isolate the
memoization effect itself, not realistic query costing.
Upgrade: swap in the actual System-R-style independent access-path
selection per table (Section 10) before joining, and add a physical-
property requirement (Section 11) to also demonstrate the "best plan with
property X" bookkeeping.
"""
import itertools
import random

random.seed(13)

TABLES = ["A", "B", "C", "D"]

PAIR_COST = {}
for combo in itertools.combinations(TABLES, 2):
    PAIR_COST[frozenset(combo)] = round(random.uniform(5, 50), 1)

BASE_COST = {t: round(random.uniform(1, 10), 1) for t in TABLES}


def cost_of_join(left, right, call_counter):
    key = frozenset([min(left), min(right)])
    call_counter["join_cost_calls"] += 1
    extra = PAIR_COST.get(key, 10.0)
    return extra


def naive_best_cost(tables, call_counter):
    call_counter["naive_subgroup_calls"] += 1
    if len(tables) == 1:
        (t,) = tables
        return BASE_COST[t]
    best = float("inf")
    for size in range(1, len(tables)):
        for left_tables in itertools.combinations(sorted(tables), size):
            left = frozenset(left_tables)
            right = tables - left
            if not right:
                continue
            total = (
                naive_best_cost(left, call_counter)
                + naive_best_cost(right, call_counter)
                + cost_of_join(left, right, call_counter)
            )
            best = min(best, total)
    return best


def memoized_best_cost(tables, call_counter, memo):
    if tables in memo:
        call_counter["memo_hits"] += 1
        return memo[tables]
    call_counter["memoized_subgroup_calls"] += 1
    if len(tables) == 1:
        (t,) = tables
        memo[tables] = BASE_COST[t]
        return memo[tables]
    best = float("inf")
    for size in range(1, len(tables)):
        for left_tables in itertools.combinations(sorted(tables), size):
            left = frozenset(left_tables)
            right = tables - left
            if not right:
                continue
            total = (
                memoized_best_cost(left, call_counter, memo)
                + memoized_best_cost(right, call_counter, memo)
                + cost_of_join(left, right, call_counter)
            )
            best = min(best, total)
    memo[tables] = best
    return memo[tables]


def self_check():
    full = frozenset(TABLES)

    naive_counter = {"naive_subgroup_calls": 0, "join_cost_calls": 0}
    naive_cost = naive_best_cost(full, naive_counter)

    memo_counter = {"memoized_subgroup_calls": 0, "memo_hits": 0, "join_cost_calls": 0}
    memo_cost = memoized_best_cost(full, memo_counter, {})

    print(f"Naive search:    best cost = {naive_cost:.1f}, "
          f"sub-group cost computations = {naive_counter['naive_subgroup_calls']}")
    print(f"Memoized search: best cost = {memo_cost:.1f}, "
          f"sub-group cost computations = {memo_counter['memoized_subgroup_calls']}, "
          f"memo hits = {memo_counter['memo_hits']}")

    assert abs(naive_cost - memo_cost) < 1e-9, (
        "Memoized and naive search disagreed on the optimal cost -- "
        "memoization should only eliminate redundant work, never change "
        "the result, per the lecture's framing of the memo table."
    )
    assert memo_counter["memoized_subgroup_calls"] < naive_counter["naive_subgroup_calls"], (
        "Expected the memoized search to perform fewer sub-group cost "
        "computations than the naive search -- if this fails, the demo's "
        "join-ordering search isn't generating enough redundant sub-paths "
        "for memoization to matter (try more tables)."
    )
    print("Self-check passed: memoization preserved the optimal answer "
          "while cutting redundant sub-group cost computations.")


if __name__ == "__main__":
    self_check()
