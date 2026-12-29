"""
Lecture 25 worked example: branchy vs. branchless scan predicates.

Reproduces the two scan strategies from Lecture 25, Section 2 of the note
("Making scans fast without special hardware: branchless code"):

  - scan_branchy:    a plain `if` per tuple (what a naive interpreter writes)
  - scan_branchless: always copy the tuple, compute the predicate as a 0/1
                      delta, and conditionally advance the output write
                      position by that delta instead of branching on it

shortcut: this is a *correctness* demonstration, not a performance benchmark.
CPython's own interpreter overhead (bytecode dispatch, refcounting) swamps
the CPU-level branch-misprediction effect the lecture describes, so timing
numbers from this script will NOT show the crossover in Pavlo's cited graph
(branchy code winning at low/high selectivity, branchless winning in the
middle, ~20-80% selectivity). To see the real effect, this transformation
would need to be run in a compiled language (C/C++/Rust) with the branch
predictor actually in play. Upgrade this script if you need real timing
data: port the two functions to a thin Cython/C extension.
"""
import random
import time


def scan_branchy(data: list[int], lo: int, hi: int) -> list[int]:
    """Naive scan: a data-dependent `if` per tuple."""
    out = []
    for key in data:
        if lo <= key <= hi:
            out.append(key)
    return out


def scan_branchless(data: list[int], lo: int, hi: int) -> list[int]:
    """Branchless scan: always write, advance the write position by a
    computed 0/1 delta instead of branching on the predicate's outcome."""
    out = [0] * len(data)
    write_pos = 0
    for key in data:
        out[write_pos] = key                      # unconditional copy
        delta = 1 if (lo <= key <= hi) else 0      # predicate -> 0/1, no branch on *use*
        write_pos += delta                         # conditionally "keep" the write
    return out[:write_pos]


def run_trial(n: int, selectivity: float, seed: int) -> tuple[float, float]:
    rng = random.Random(seed)
    data = [rng.randint(0, 999_999) for _ in range(n)]
    # Pick [lo, hi] so that approximately `selectivity` fraction of keys match.
    lo, hi = 0, int(999_999 * selectivity)

    t0 = time.perf_counter()
    r1 = scan_branchy(data, lo, hi)
    t1 = time.perf_counter()
    r2 = scan_branchless(data, lo, hi)
    t2 = time.perf_counter()

    # Self-check: both strategies must return the identical matching set.
    assert sorted(r1) == sorted(r2), (
        f"MISMATCH at selectivity={selectivity}: branchy and branchless "
        f"scans disagree ({len(r1)} vs {len(r2)} matches) — this would be a bug."
    )
    return (t1 - t0), (t2 - t1)


def main():
    n = 300_000
    print(f"n={n} rows per trial. Timings are illustrative only (see module docstring).\n")
    print(f"{'selectivity':>12} | {'branchy (s)':>12} | {'branchless (s)':>15}")
    print("-" * 46)
    for selectivity in (0.01, 0.10, 0.50, 0.90, 0.99):
        branchy_t, branchless_t = run_trial(n, selectivity, seed=42)
        print(f"{selectivity:>12.0%} | {branchy_t:>12.4f} | {branchless_t:>15.4f}")

    print("\nAll correctness assertions passed: branchy and branchless scans "
          "agree on every selectivity level tested.")


if __name__ == "__main__":
    main()
