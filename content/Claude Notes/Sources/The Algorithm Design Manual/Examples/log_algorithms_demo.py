"""
Reproduces Skiena ADM 2nd ed., Section 2.6.1 (binary search) and Section 2.6.5
(fast exponentiation / power(a,n)), translated from the book's pseudocode into Python,
instrumented to count operations and demonstrate the O(log n) step counts the book
derives by hand.
"""


def binary_search(a, target):
    """Classic O(log n) binary search over a sorted list. Returns (index_or_-1, comparisons)."""
    lo, hi = 0, len(a) - 1
    comparisons = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        comparisons += 1
        if a[mid] == target:
            return mid, comparisons
        elif target < a[mid]:
            hi = mid - 1
        else:
            lo = mid + 1
    return -1, comparisons


def power(a, n):
    """Book's power(a,n) from Section 2.6.5, p.48: O(lg n) multiplications via halving.

    function power(a,n)
        if (n = 0) return(1)
        x = power(a, floor(n/2))
        if (n is even) then return(x^2)
        else return(a * x^2)
    """
    global mult_count
    if n == 0:
        return 1
    x = power(a, n // 2)
    mult_count += 1  # x*x
    if n % 2 == 0:
        return x * x
    else:
        mult_count += 1  # extra a*(...)
        return a * (x * x)


mult_count = 0


def naive_power(a, n):
    """The book's O(n) baseline: a*a*...*a, n-1 multiplications."""
    result = a
    for _ in range(n - 1):
        result *= a
    return result


if __name__ == "__main__":
    import math
    import random

    print("-- Binary search: comparisons vs log2(n) (Section 2.6.1) --")
    print(f"{'n':>10} {'comparisons (worst)':>20} {'ceil(log2 n)':>14}")
    for n in (10, 100, 1_000, 1_000_000, 1_000_000_000):
        arr = list(range(n))
        # worst case: search for a value that forces the search down to the last split,
        # e.g. an element just past the end (not found) or the first element.
        _, cmp_count = binary_search(arr, -1)
        print(f"{n:>10} {cmp_count:>20} {math.ceil(math.log2(n)) if n > 1 else 0:>14}")

    print("\n-- Fast exponentiation: multiplications vs lg(n) (Section 2.6.5) --")
    print(f"{'n':>10} {'power() mults':>14} {'naive mults (n-1)':>18} {'~lg(n)':>8}")
    for n in (10, 100, 1000, 100000):
        mult_count = 0
        result_fast = power(2, n)
        fast_mults = mult_count
        naive_mults = n - 1
        print(f"{n:>10} {fast_mults:>14} {naive_mults:>18} {math.log2(n) if n > 1 else 0:>8.1f}")
        assert result_fast == naive_power(2, n), f"power(2,{n}) mismatch"

    # Self-checks
    random.seed(1)
    sorted_arr = sorted(random.sample(range(-1000, 1000), 200))
    for _ in range(50):
        target = random.choice(sorted_arr + [-9999])  # mix of hits and misses
        idx, _ = binary_search(sorted_arr, target)
        if target in sorted_arr:
            assert sorted_arr[idx] == target
        else:
            assert idx == -1

    for base, exp in [(2, 0), (3, 1), (5, 7), (2, 20), (7, 13)]:
        mult_count = 0
        assert power(base, exp) == base ** exp, (base, exp)

    print("\nAll self-checks passed: binary_search and power() match ground truth "
          "(sorted-array lookups and Python's ** operator) on every trial.")
