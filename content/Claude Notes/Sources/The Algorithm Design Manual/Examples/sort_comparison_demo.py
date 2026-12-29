"""
Reproduces Skiena ADM 2nd ed., Section 2.5.1-2.5.2: selection_sort and insertion_sort,
translated from the book's C into Python, instrumented to COUNT comparisons so we can
see the Theta(n^2) behavior the book derives algebraically (S(n) ~= n(n-1)/2 for
selection sort; worst-case n^2 for insertion sort) show up as real numbers.

shortcut: comparison counting only, not wall-clock timing (wall-clock is noisy on a
shared machine for n this small) -- upgrade to timeit if you need real timing curves.
"""


def selection_sort(s):
    """Book's selection_sort(), p.41-42, translated to Python. Returns comparison count."""
    s = s[:]
    n = len(s)
    comparisons = 0
    for i in range(n):
        m = i
        for j in range(i + 1, n):
            comparisons += 1
            if s[j] < s[m]:
                m = j
        s[i], s[m] = s[m], s[i]
    return s, comparisons


def insertion_sort(s):
    """Book's insertion_sort(), p.4 / repeated p.43, translated to Python. Returns comparison count."""
    s = s[:]
    n = len(s)
    comparisons = 0
    for i in range(1, n):
        j = i
        while j > 0:
            comparisons += 1
            if s[j] < s[j - 1]:
                s[j], s[j - 1] = s[j - 1], s[j]
                j -= 1
            else:
                break
    return s, comparisons


def theoretical_selection_sort(n):
    """S(n) = (n-1)+(n-2)+...+1 = n(n-1)/2, derived in Section 2.5.1."""
    return n * (n - 1) // 2


if __name__ == "__main__":
    import random

    print(f"{'n':>6} {'selection_sort cmp':>20} {'n(n-1)/2':>10} {'insertion_sort cmp (worst)':>28}")
    for n in (10, 50, 100, 500, 1000):
        arr = list(range(n, 0, -1))  # worst case for both: reverse-sorted
        _, sel_cmp = selection_sort(arr)
        _, ins_cmp = insertion_sort(arr)
        theo = theoretical_selection_sort(n)
        print(f"{n:>6} {sel_cmp:>20} {theo:>10} {ins_cmp:>28}")

    # Self-check (shortcut: fixed small cases, not a randomized fuzz test):
    random.seed(0)
    for _ in range(20):
        trial = [random.randint(-100, 100) for _ in range(random.randint(0, 30))]
        got_sel, _ = selection_sort(trial)
        got_ins, _ = insertion_sort(trial)
        assert got_sel == sorted(trial), f"selection_sort wrong on {trial}"
        assert got_ins == sorted(trial), f"insertion_sort wrong on {trial}"

    # Exact-formula check for selection sort's comparison count (always exactly n(n-1)/2,
    # regardless of input values, since its inner loop structure never short-circuits):
    for n in (0, 1, 2, 5, 37):
        arr = [random.randint(-50, 50) for _ in range(n)]
        _, cmp_count = selection_sort(arr)
        assert cmp_count == theoretical_selection_sort(n), (n, cmp_count)

    print("\nAll self-checks passed: both sorts are correct, and selection_sort's "
          "comparison count exactly matches the book's n(n-1)/2 formula on every trial.")
