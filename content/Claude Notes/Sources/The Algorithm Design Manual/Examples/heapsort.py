"""heapsort.py
Reproduces the book's array-based min-heap priority queue (Section 4.3, pp. 108-115)
and uses it to implement Heapsort as "selection sort with the right data structure" --
exactly the framing the chapter gives (selection sort repeatedly extracts the minimum;
heapsort just does the extraction in O(log n) via a heap instead of O(n) linear scan).

1-indexed array heap, matching the book's pq_parent/pq_young_child/bubble_up/bubble_down
pseudocode on pp. 110-114. A global comparison counter demonstrates the O(n log n) bound.
"""

comparisons = 0


class PriorityQueue:
    """Min-heap, 1-indexed (index 0 unused), per the book's convention."""

    def __init__(self):
        self.q = [None]  # q[0] is a placeholder so q[1] is the root
        self.n = 0

    def parent(self, i):
        return -1 if i == 1 else i // 2

    def young_child(self, i):
        return 2 * i

    def insert(self, x):
        self.q.append(x)
        self.n += 1
        self._bubble_up(self.n)

    def _bubble_up(self, p):
        global comparisons
        while self.parent(p) != -1:
            par = self.parent(p)
            comparisons += 1
            if self.q[par] > self.q[p]:
                self.q[par], self.q[p] = self.q[p], self.q[par]
                p = par
            else:
                break

    def extract_min(self):
        if self.n <= 0:
            raise IndexError("priority queue underflow")
        minimum = self.q[1]
        self.q[1] = self.q[self.n]
        self.q.pop()
        self.n -= 1
        self._bubble_down(1)
        return minimum

    def _bubble_down(self, p):
        global comparisons
        while True:
            c = self.young_child(p)
            min_index = p
            for i in (0, 1):
                if c + i <= self.n:
                    comparisons += 1
                    if self.q[min_index] > self.q[c + i]:
                        min_index = c + i
            if min_index == p:
                return
            self.q[p], self.q[min_index] = self.q[min_index], self.q[p]
            p = min_index


def make_heap(items):
    """O(n log n) incremental construction (Section 4.3.2), not the O(n) bubble-down
    construction from 4.3.4 -- kept as the chapter's primary (simpler) version."""
    pq = PriorityQueue()
    for x in items:
        pq.insert(x)
    return pq


def heapsort(items):
    pq = make_heap(items)
    return [pq.extract_min() for _ in range(pq.n if False else len(items))]


if __name__ == "__main__":
    import math
    import random

    data = [5, 3, 1, 4, 2, 9, 0, 6, 8, 7]
    print("Before:", data)
    comparisons = 0
    sorted_data = heapsort(data)
    print("After: ", sorted_data)
    print(f"Comparisons for n={len(data)}: {comparisons} "
          f"(n log2 n \u2248 {len(data) * math.log2(len(data)):.1f})")

    # self-check: correctness + a comparison-count scaling sanity check
    assert sorted_data == sorted(data), "heapsort produced an incorrectly ordered result"

    random.seed(42)
    big = [random.randint(0, 100_000) for _ in range(2000)]
    comparisons = 0
    big_sorted = heapsort(big)
    assert big_sorted == sorted(big), "heapsort failed on a larger randomized instance"
    n = len(big)
    bound = 3 * n * math.log2(n)  # generous O(n log n) sanity ceiling
    assert comparisons < bound, (
        f"comparisons ({comparisons}) exceeded the O(n log n) sanity bound ({bound:.0f}) "
        "-- shortcut: loose constant-factor check, not a tight proof"
    )
    print(f"n={n}: {comparisons} comparisons, sanity bound {bound:.0f} -- OK")
    print("All self-checks passed.")
