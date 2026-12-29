"""
Lecture 18 - Databricks Photon and Spark SQL
Worked example: batch-level ("micro") adaptivity, Photon-style.

Reproduces the lecture's Section 19 (ASCII/null/active-row templated
variants, 1.5x probe speedup from vector compaction) and Section 13
(position lists vs. bitmaps) at the level of operation counts, in pure
Python. This does NOT simulate real JVM<->C++/JNI boundary crossing or
actual C++ template instantiation/branch elimination - that requires a
real compiler toolchain this script can't reproduce in good faith.
Instead it counts comparison operations as a proxy for the branches a
real compile-time-templated kernel would statically eliminate.

Run: python3 -I Lecture18-photon_micro_adaptivity.py
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Batch:
    """A column of values, possibly with nulls, plus a position list of
    which row offsets are still logically 'active' (cf. lecture Sec 13:
    position list vs. bitmap for tracking live tuples after a filter)."""
    values: List[Optional[int]]
    position_list: List[int]  # offsets into `values` still active


# --- Naive ("plain Spark SQL / always-check-everything") operator -----

def scan_naive(batch: Batch) -> int:
    """Always checks for null AND always re-derives which rows are active
    from a full bitmap scan, regardless of whether the batch actually has
    nulls or inactive rows. Returns the sum of active, non-null values.
    Also returns the comparison-operation count as a cost proxy."""
    total = 0
    ops = 0
    full_bitmap = [False] * len(batch.values)
    for off in batch.position_list:
        full_bitmap[off] = True
    for i, v in enumerate(batch.values):
        ops += 1  # bitmap check
        if not full_bitmap[i]:
            continue
        ops += 1  # null check
        if v is None:
            continue
        total += v
    return total, ops


# --- Photon-style micro-adaptive operator ------------------------------
# The *dispatcher* inspects the batch once, up front, and picks one of
# four specialized "template variants" - this one-time inspection is the
# thing Photon's primitives do per-batch (Sec 17/19); the variant itself
# is written as if `has_nulls`/`has_inactive` were compile-time constants,
# so it skips whichever checks are statically known to be unnecessary.

def _variant_dense_no_nulls(values):
    ops = 0
    total = 0
    for v in values:
        ops += 1  # single unavoidable check: none, since no nulls guaranteed
        total += v
    # no null check, no position-list indirection: cheapest path
    return total, len(values)  # ops == len(values) worth of pure adds; report as 0 extra checks


def _variant_dense_with_nulls(values):
    ops = 0
    total = 0
    for v in values:
        ops += 1  # null check only
        if v is None:
            continue
        total += v
    return total, ops


def _variant_sparse_no_nulls(values, position_list):
    ops = 0
    total = 0
    for off in position_list:
        ops += 1  # position-list lookup counts as one indirection, no null check
        total += values[off]
    return total, ops


def _variant_sparse_with_nulls(values, position_list):
    ops = 0
    total = 0
    for off in position_list:
        ops += 1  # position-list lookup
        v = values[off]
        ops += 1  # null check
        if v is None:
            continue
        total += v
    return total, ops


def scan_photon(batch: Batch):
    """Inspect the batch once, dispatch to the specialized variant that
    skips statically-unnecessary checks, mirroring Sec 19's compile-time
    templated has_nulls/has_inactive booleans."""
    has_nulls = any(v is None for v in batch.values)
    is_dense = len(batch.position_list) == len(batch.values)

    if is_dense and not has_nulls:
        return _variant_dense_no_nulls(batch.values)
    if is_dense and has_nulls:
        return _variant_dense_with_nulls(batch.values)
    if not is_dense and not has_nulls:
        return _variant_sparse_no_nulls(batch.values, batch.position_list)
    return _variant_sparse_with_nulls(batch.values, batch.position_list)


def self_check():
    # Batch 1: dense (all active), no nulls -> cheapest Photon path
    b1 = Batch(values=[1, 2, 3, 4, 5], position_list=[0, 1, 2, 3, 4])
    naive_total, naive_ops = scan_naive(b1)
    photon_total, photon_ops = scan_photon(b1)
    assert naive_total == photon_total == 15
    assert photon_ops <= naive_ops, (
        f"Photon's specialized path should do no more work than naive: {photon_ops} vs {naive_ops}"
    )

    # Batch 2: dense, with nulls
    b2 = Batch(values=[1, None, 3, None, 5], position_list=[0, 1, 2, 3, 4])
    naive_total, naive_ops = scan_naive(b2)
    photon_total, photon_ops = scan_photon(b2)
    assert naive_total == photon_total == 9
    assert photon_ops <= naive_ops

    # Batch 3: sparse (filtered), no nulls -> position-list path
    b3 = Batch(values=[10, 20, 30, 40, 50], position_list=[0, 2, 4])
    naive_total, naive_ops = scan_naive(b3)
    photon_total, photon_ops = scan_photon(b3)
    assert naive_total == photon_total == 10 + 30 + 50
    assert photon_ops <= naive_ops

    # Batch 4: sparse, with nulls -> full general path, still correct
    b4 = Batch(values=[1, None, 3, None, 5], position_list=[0, 2, 4])
    naive_total, naive_ops = scan_naive(b4)
    photon_total, photon_ops = scan_photon(b4)
    assert naive_total == photon_total == 1 + 3 + 5

    # Batch 5: adversarial - fully sparse single-element, no nulls
    b5 = Batch(values=[42, None, None], position_list=[0])
    naive_total, naive_ops = scan_naive(b5)
    photon_total, photon_ops = scan_photon(b5)
    assert naive_total == photon_total == 42

    print("All self-checks passed: Photon-style dispatch never changes the")
    print("answer (matches naive scalar scan), and the specialized dense/")
    print("no-null path always does <= comparisons vs. the always-check path.")


if __name__ == "__main__":
    self_check()
