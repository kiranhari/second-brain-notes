"""quicksort_pivot_demo.py
Reproduces the book's quicksort/partition pseudocode (Section 4.6, pp. 123-124) twice:
once with the book's literal fixed pivot rule (always the last element, p.124's
`partition`), and once with Section 4.6.2's fix -- randomize the pivot (swap a random
element into the last slot before partitioning) -- to demonstrate the exact lesson of
4.6.2: "For any deterministic method of pivot selection, there exists a worst-case
input instance which will doom us to quadratic time," versus "Randomized quicksort
runs in Theta(n log n) time on any input, with high probability."

The adversarial instance is simply an already-sorted array, which is the classic
worst case for last-element-pivot quicksort (Section 4.6, Figure 4.6(r)).
"""

import math
import random

comparisons = 0


def partition(s, l, h, fixed=True):
    """Book's partition() from p.124, generalized to optionally randomize the pivot
    first (Section 4.6.2's fix), by swapping a random element into position h."""
    global comparisons
    if not fixed:
        r = random.randint(l, h)
        s[r], s[h] = s[h], s[r]
    p = h
    firsthigh = l
    for i in range(l, h):
        comparisons += 1
        if s[i] < s[p]:
            s[i], s[firsthigh] = s[firsthigh], s[i]
            firsthigh += 1
    s[p], s[firsthigh] = s[firsthigh], s[p]
    return firsthigh


def quicksort(s, l, h, fixed=True):
    if h - l > 0:
        p = partition(s, l, h, fixed=fixed)
        quicksort(s, l, p - 1, fixed=fixed)
        quicksort(s, p + 1, h, fixed=fixed)


def run(label, data, fixed):
    global comparisons
    comparisons = 0
    arr = data[:]
    quicksort(arr, 0, len(arr) - 1, fixed=fixed)
    assert arr == sorted(data), f"{label}: quicksort produced an incorrect order"
    return comparisons


if __name__ == "__main__":
    import sys

    # Fixed-pivot quicksort on sorted input recurses to depth n (Figure 4.6(r)'s
    # worst-case tree is a straight line) -- raise the limit to let the demo run.
    sys.setrecursionlimit(5000)
    random.seed(7)

    for n in (200, 800, 1500):
        sorted_input = list(range(n))  # adversarial: already sorted
        c_fixed = run(f"fixed n={n}", sorted_input, fixed=True)
        c_random = run(f"randomized n={n}", sorted_input, fixed=False)
        nlogn = n * math.log2(n)
        quadratic = n * n / 2
        print(
            f"n={n:5d}  fixed-pivot comparisons={c_fixed:8d} "
            f"(~n^2/2={quadratic:10.0f})   "
            f"randomized-pivot comparisons={c_random:8d} (~n log2 n={nlogn:8.0f})"
        )

    # self-check: on a sorted adversarial array, fixed-pivot quicksort must be
    # asymptotically quadratic (close to n^2/2), while randomized-pivot stays near
    # n log n. shortcut: single seed, single adversarial shape (sorted array) --
    # upgrade with multiple seeds/shapes (reverse-sorted, many-duplicates) for
    # stronger confidence.
    n = 1500
    sorted_input = list(range(n))
    c_fixed = run("check-fixed", sorted_input, fixed=True)
    c_random = run("check-random", sorted_input, fixed=False)
    assert c_fixed > 0.25 * n * n, (
        f"expected fixed-pivot quicksort to blow up quadratically on sorted input, "
        f"got only {c_fixed} comparisons for n={n}"
    )
    assert c_random < 4 * n * math.log2(n), (
        f"expected randomized-pivot quicksort to stay near O(n log n), "
        f"got {c_random} comparisons for n={n}"
    )
    print("All self-checks passed: fixed pivot ~ Theta(n^2) on sorted input; "
          "randomized pivot ~ Theta(n log n) on the same input.")
