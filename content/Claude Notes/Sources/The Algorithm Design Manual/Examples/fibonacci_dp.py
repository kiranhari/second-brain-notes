"""
Chapter 8 - Dynamic Programming: Fibonacci three ways.

Reproduces Skiena's fib_r (naive recursion), fib_c (caching/memoization),
and fib_dp (bottom-up dynamic programming), with timing to show the
exponential-vs-linear gap the chapter describes.

Run: python3 -I fibonacci_dp.py
"""
import sys
import time

sys.setrecursionlimit(10000)


def fib_r(n):
    """Naive recursion -- O(1.6^n), recomputes F(k) many times."""
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib_r(n - 1) + fib_r(n - 2)


def fib_c(n, cache=None):
    """Caching / top-down memoization -- O(n) time, O(n) space."""
    if cache is None:
        cache = {0: 0, 1: 1}
    if n not in cache:
        cache[n] = fib_c(n - 1, cache) + fib_c(n - 2, cache)
    return cache[n]


def fib_dp(n):
    """Bottom-up dynamic programming -- O(n) time, O(n) space, no recursion."""
    f = [0, 1]
    for i in range(2, n + 1):
        f.append(f[i - 1] + f[i - 2])
    return f[n] if n >= 1 else f[0]


def fib_ultimate(n):
    """Space-optimized DP -- O(n) time, O(1) space (only last two values kept)."""
    if n == 0:
        return 0
    back2, back1 = 0, 1
    for _ in range(2, n):
        back2, back1 = back1, back2 + back1
    return back1 + back2 if n >= 2 else (back1 if n == 1 else back2)


def self_check():
    """Embedded self-check: all four methods must agree on known Fibonacci values."""
    known = {0: 0, 1: 1, 2: 1, 3: 2, 4: 3, 5: 5, 10: 55, 20: 6765, 30: 832040}
    for n, expected in known.items():
        assert fib_r(n) == expected, f"fib_r({n}) wrong"
        assert fib_c(n) == expected, f"fib_c({n}) wrong"
        assert fib_dp(n) == expected, f"fib_dp({n}) wrong"
        assert fib_ultimate(n) == expected, f"fib_ultimate({n}) wrong"
    print("Self-check passed: fib_r, fib_c, fib_dp, fib_ultimate agree on all known values.")


if __name__ == "__main__":
    self_check()

    # Timing comparison -- the point of the chapter: naive recursion is exponential.
    n_small = 28  # kept modest so fib_r finishes in reasonable time
    t0 = time.perf_counter()
    r = fib_r(n_small)
    t_r = time.perf_counter() - t0

    t0 = time.perf_counter()
    c = fib_c(n_small)
    t_c = time.perf_counter() - t0

    t0 = time.perf_counter()
    d = fib_dp(n_small)
    t_d = time.perf_counter() - t0

    print(f"\nF({n_small}) = {r} (all three agree: {r == c == d})")
    print(f"fib_r   (naive recursion):  {t_r:.6f}s")
    print(f"fib_c   (caching):          {t_c:.6f}s")
    print(f"fib_dp  (bottom-up DP):     {t_d:.6f}s")
    print(f"\nSpeedup of fib_dp over fib_r: {t_r / t_d:.0f}x" if t_d > 0 else "")

    # A larger n that fib_r would take far too long to reach, to show DP's reach.
    n_large = 500
    print(f"\nF({n_large}) via fib_dp (fib_r would be utterly infeasible here):")
    print(fib_dp(n_large))
