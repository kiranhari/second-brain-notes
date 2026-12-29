"""
Lecture 6 -- Vectorized Query Execution Using SIMD
Worked example: scalar (one-tuple-at-a-time) branch-based filtering vs.
a SIMD-style batched/branchless filter, simulated with numpy as a stand-in
for real AVX-512 vector instructions.

This mirrors the lecture's own worked example (Section 12 of the note):
    SELECT key FROM t WHERE key >= low AND key <= high
implemented two ways:
  1. scalar_filter   -- a Python for-loop with an `if`, one comparison per
                         tuple at a time (the branching, "iterator-style" scan).
  2. simd_filter      -- a single vectorized pass: two elementwise comparisons
                         (>= low, <= high) ANDed into one boolean mask, then a
                         "compress" step (np.compress) that packs the surviving
                         keys together -- the same two SIMD primitives the
                         lecture calls `compare` + `compress` (Section 12/13).

numpy's vectorized operations do not run literal AVX-512 intrinsics from
Python, but they do call into C/Fortran loops that *are* auto-vectorized by
the compiler that built numpy, so the comparison is a fair, if coarse-grained,
stand-in for "branching scalar code" vs. "SIMD-shaped vector code" -- and the
instruction-count/operation-count story (one predicate test per tuple vs.
batched elementwise ops) is the same either way.
"""

import time
import numpy as np


def scalar_filter(keys, low, high):
    """One tuple at a time, with an explicit branch -- the 'iterator' scan."""
    out = []
    compares = 0
    for k in keys:
        compares += 1
        if low <= k <= high:
            out.append(k)
    return np.array(out, dtype=keys.dtype), compares


def simd_filter(keys, low, high):
    """
    Batched, branchless: evaluate both comparisons across the whole vector
    at once (SIMD compare), AND the two bitmasks together (SIMD AND), then
    compress the survivors into a packed output (SIMD compress) -- exactly
    the three-instruction sequence the lecture walks through in Section 12.
    """
    mask_low = keys >= low          # one vector compare instruction
    mask_high = keys <= high        # one vector compare instruction
    mask = mask_low & mask_high     # one vector AND instruction
    survivors = np.compress(mask, keys)  # one vector compress instruction
    return survivors, 4  # 4 vector ops total, regardless of batch size


def main():
    rng = np.random.default_rng(seed=721)
    n = 2_000_000
    keys = rng.integers(0, 1_000_000, size=n, dtype=np.int64)
    low, high = 400_000, 420_000  # ~2% selectivity, similar order to the lecture's examples

    # --- correctness self-check ---
    scalar_out, scalar_ops = scalar_filter(keys[:50_000], low, high)  # small slice: pure-Python loop is slow
    simd_out, simd_ops = simd_filter(keys[:50_000], low, high)
    assert np.array_equal(np.sort(scalar_out), np.sort(simd_out)), \
        "scalar and SIMD-style filters disagree -- logic bug"
    print(f"Correctness check passed on {50_000:,} rows: "
          f"{len(scalar_out):,} matches, scalar did {scalar_ops:,} per-tuple branch "
          f"checks vs. SIMD-style doing {simd_ops} vector-wide operations total.")

    # --- timing comparison on the full dataset ---
    t0 = time.perf_counter()
    scalar_out_full, scalar_ops_full = scalar_filter(keys, low, high)
    t1 = time.perf_counter()
    simd_out_full, simd_ops_full = simd_filter(keys, low, high)
    t2 = time.perf_counter()

    assert np.array_equal(np.sort(scalar_out_full), np.sort(simd_out_full))

    scalar_time = t1 - t0
    simd_time = t2 - t1
    print(f"\nOn {n:,} rows ({len(scalar_out_full):,} matches, "
          f"~{100 * len(scalar_out_full) / n:.1f}% selectivity):")
    print(f"  scalar (per-tuple branch) loop : {scalar_time:.4f}s  -- {scalar_ops_full:,} branch evaluations")
    print(f"  SIMD-style batched/branchless  : {simd_time:.4f}s  -- {simd_ops_full} vector-wide ops")
    print(f"  speedup: {scalar_time / simd_time:.1f}x")
    print(
        "\nNote: this ratio is dominated by Python's own per-iteration interpreter "
        "overhead, not a real CPU's branch-misprediction cost -- so don't read the "
        "exact multiple as a claim about real AVX-512 hardware. The point this demo "
        "makes runnable is the *shape* of the two algorithms: one predicate check "
        "issued per tuple (scalar) vs. a fixed, small number of whole-vector "
        "instructions regardless of how many tuples are in the batch (SIMD) -- "
        "which is exactly Section 1-2 and Section 12's argument for why vectorized "
        "code needs far fewer instructions to process the same data."
    )


if __name__ == "__main__":
    main()
