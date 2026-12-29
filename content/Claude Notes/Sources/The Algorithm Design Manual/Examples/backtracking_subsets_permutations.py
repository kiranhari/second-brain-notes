"""
Chapter 7 worked example: the book's generic backtrack() engine (Section 7.1),
instantiated for all-subsets and all-permutations, plus a pruned variant that
shows search pruning (Section 7.2) cutting the tree down.

Reproduces, in Python, the C backtrack/is_a_solution/construct_candidates/
process_solution structure from pp. 231-236, and the book's own claim (p. 234)
that generating subsets of {1,2,3} with TRUE-before-FALSE candidate order
yields: {123} {12} {13} {1} {23} {2} {3} {}  (all-trues first, empty set last).
"""

from typing import Callable, List


def backtrack(n: int,
              construct_candidates: Callable[[List[int], int, int], List[int]],
              is_a_solution: Callable[[List[int], int, int], bool],
              process_solution: Callable[[List[int], int], None],
              a: List[int] = None, k: int = 0) -> None:
    """Direct translation of the book's backtrack(a, k, input) (p. 232)."""
    if a is None:
        a = []
    if is_a_solution(a, k, n):
        process_solution(a, k)
        return
    k += 1
    candidates = construct_candidates(a, k, n)
    for c in candidates:
        a.append(c)                 # make_move (trivial here)
        backtrack(n, construct_candidates, is_a_solution, process_solution, a, k)
        a.pop()                     # unmake_move


# ---- 7.1.1 Constructing All Subsets (p. 233-234) ----
def generate_subsets(n: int) -> List[List[int]]:
    results = []

    def is_a_solution(a, k, n):
        return k == n

    def construct_candidates(a, k, n):
        return [True, False]        # TRUE before FALSE, per the book

    def process_solution(a, k):
        results.append([i + 1 for i in range(k) if a[i]])

    backtrack(n, construct_candidates, is_a_solution, process_solution)
    return results


# ---- 7.1.2 Constructing All Permutations (p. 234-236) ----
def generate_permutations(n: int) -> List[List[int]]:
    results = []

    def is_a_solution(a, k, n):
        return k == n

    def construct_candidates(a, k, n):
        used = set(a)
        return [i for i in range(1, n + 1) if i not in used]

    def process_solution(a, k):
        results.append(list(a))

    backtrack(n, construct_candidates, is_a_solution, process_solution)
    return results


# ---- 7.2 Search Pruning: count-only subset-sum with pruning ----
def subsets_with_sum_pruned(nums: List[int], target: int):
    """
    Enumerate subsets of `nums` whose sum == target, but prune (per Section 7.2)
    any partial solution whose running sum already exceeds target -- cutting
    off the search "the instant we have established that a partial solution
    cannot be extended into a full solution."
    """
    n = len(nums)
    results = []
    calls = {"count": 0}

    def backtrack_sum(a, k, running_sum):
        calls["count"] += 1
        if running_sum > target:            # PRUNE: no extension can help
            return
        if k == n:
            if running_sum == target:
                results.append([nums[i] for i in range(n) if a[i]])
            return
        for include in (True, False):
            a.append(include)
            backtrack_sum(a, k + 1, running_sum + (nums[k] if include else 0))
            a.pop()

    backtrack_sum([], 0, 0)
    return results, calls["count"]


def _self_check():
    # 1) Subsets of {1,2,3}: exact order and set claimed by the book (p. 234).
    subs = generate_subsets(3)
    expected_order = [[1, 2, 3], [1, 2], [1, 3], [1], [2, 3], [2], [3], []]
    assert subs == expected_order, f"subset order mismatch: {subs}"
    assert len(subs) == 2 ** 3

    # 2) Permutations of {1,2,3}: lexicographic order, per the book (p. 236).
    perms = generate_permutations(3)
    expected_perms = [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    assert perms == expected_perms, f"permutation order mismatch: {perms}"
    assert len(perms) == 6

    # 3) Pruned subset-sum: correctness + pruning actually reduces node visits.
    nums = [3, 34, 4, 12, 5, 2]
    target = 9
    found, pruned_calls = subsets_with_sum_pruned(nums, target)
    found_sorted = sorted(sorted(s) for s in found)
    assert [4, 5] in found_sorted and [2, 3, 4] in found_sorted
    # Full, unpruned backtrack would visit exactly 2^(n+1) - 1 nodes (every
    # partial-solution vertex at every depth 0..n). Pruning must visit fewer.
    full_tree_nodes = 2 ** (len(nums) + 1) - 1
    assert pruned_calls < full_tree_nodes, "pruning did not reduce node visits"
    print(f"Pruned search visited {pruned_calls} nodes vs {full_tree_nodes} unpruned "
          f"(saved {100 * (1 - pruned_calls / full_tree_nodes):.1f}%)")

    print("All self-checks passed.")


if __name__ == "__main__":
    print("All subsets of {1,2,3}, in backtrack-generation order:")
    for s in generate_subsets(3):
        print(" ", s if s else "{}")

    print("\nAll permutations of {1,2,3}, in lexicographic order:")
    for p in generate_permutations(3):
        print(" ", p)

    print("\nSubsets of [3,34,4,12,5,2] summing to 9 (with pruning):")
    found, calls = subsets_with_sum_pruned([3, 34, 4, 12, 5, 2], 9)
    for s in found:
        print(" ", s)
    print(f"  ({calls} backtrack calls)")

    print()
    _self_check()
