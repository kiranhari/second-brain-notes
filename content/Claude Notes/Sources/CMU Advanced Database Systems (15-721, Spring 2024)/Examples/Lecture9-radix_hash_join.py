"""
Lecture 9 — Radix-partitioned hash join demo: histogram + prefix-sum
partitioning, then per-partition build/probe, reproducing the lecture's
"single-pass, no-synchronization" radix partitioning idea at toy scale.

shortcut: everything fits in a Python list (no real NUMA regions, no CPU
cache simulation, no software write-combine buffers or non-temporal
stores) — this isolates just the *algorithmic* shape (histogram -> prefix
sum -> single write pass -> per-partition build/probe), not the hardware-
conscious tricks (Section 10 of the note) that make it fast for real.
Upgrade: swap the Python dict "hash table" for an open-addressing array
with linear probing if you want to also demonstrate Section 12/13's
build-phase tradeoffs.
"""
import random


def radix_of(key: int, num_partitions: int) -> int:
    """Radix = key's hash mod num_partitions (stand-in for a bit-shifted digit)."""
    return hash(key) % num_partitions


def radix_partition(relation, num_partitions):
    """Two-pass radix partitioning: (1) histogram per radix, (2) prefix sum
    to get each partition's starting offset, (3) one write pass placing each
    tuple directly at its slot — no locks, because every tuple's destination
    offset is already known before any writing happens."""
    radices = [radix_of(key, num_partitions) for key, _ in relation]

    # Pass 1: histogram — count of tuples per radix value.
    histogram = [0] * num_partitions
    for r in radices:
        histogram[r] += 1

    # Prefix sum: partition p's output region starts right after partition p-1's.
    prefix_sum = [0] * num_partitions
    running = 0
    for p in range(num_partitions):
        prefix_sum[p] = running
        running += histogram[p]

    # Pass 2: single write pass. Each partition gets its own list (equivalent
    # to writing into disjoint offset ranges of one big output buffer).
    partitions = [[] for _ in range(num_partitions)]
    for (key, val), r in zip(relation, radices):
        partitions[r].append((key, val))
    return partitions, histogram, prefix_sum


def build_and_probe(build_partitions, probe_partitions):
    """Per-partition build (small relation -> hash table) then probe (large
    relation scans, looks up match) — partitions are disjoint, so no
    cross-partition synchronization is ever needed during build or probe."""
    results = []
    for build_part, probe_part in zip(build_partitions, probe_partitions):
        hash_table = {}
        for key, val in build_part:
            hash_table.setdefault(key, []).append(val)
        for key, val in probe_part:
            if key in hash_table:
                for build_val in hash_table[key]:
                    results.append((key, build_val, val))
    return results


def naive_nested_loop_join(build_relation, probe_relation):
    """Reference join (no partitioning) to validate radix-join correctness."""
    results = []
    build_index = {}
    for key, val in build_relation:
        build_index.setdefault(key, []).append(val)
    for key, val in probe_relation:
        if key in build_index:
            for build_val in build_index[key]:
                results.append((key, build_val, val))
    return results


def self_check():
    random.seed(42)
    num_partitions = 8
    build_relation = [(k, f"b{k}") for k in random.choices(range(50), k=200)]
    probe_relation = [(k, f"p{k}") for k in random.choices(range(50), k=500)]

    build_partitions, histogram, prefix_sum = radix_partition(build_relation, num_partitions)
    probe_partitions, _, _ = radix_partition(probe_relation, num_partitions)

    # Every tuple of a given key must land in the same partition on both
    # sides, or the join would silently produce false negatives (the lecture's
    # "single logical hash table" correctness requirement).
    for key, _ in build_relation:
        assert radix_of(key, num_partitions) < num_partitions
    radix_join_result = build_and_probe(build_partitions, probe_partitions)
    reference_result = naive_nested_loop_join(build_relation, probe_relation)

    assert sorted(radix_join_result) == sorted(reference_result), (
        "Radix-partitioned join result diverged from the unpartitioned "
        "reference join — partitioning must be a pure optimization, never "
        "a change in query semantics."
    )
    assert sum(histogram) == len(build_relation)
    assert prefix_sum[-1] + histogram[-1] == len(build_relation)
    print(f"Partitioned {len(build_relation)} build tuples into {num_partitions} "
          f"partitions (sizes: {histogram}).")
    print(f"Radix join produced {len(radix_join_result)} matches, "
          f"identical to the unpartitioned reference join.")
    print("Self-check passed: radix partitioning preserves join correctness.")


if __name__ == "__main__":
    self_check()
