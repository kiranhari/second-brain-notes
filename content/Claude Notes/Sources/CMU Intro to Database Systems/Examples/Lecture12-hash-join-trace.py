"""
Lecture 12 - Hash Joins, Sort-Merge Joins, Nested Loop Join Algorithms
Worked example: basic hash join vs. partitioned (Grace) hash join.

Traces the lecture's section 5 (basic hash join: build phase + probe phase,
with a simulated hash collision requiring a real key comparison) and
section 6 (Grace/partitioned hash join: partition phase + per-partition
probe phase, demonstrating that matching keys always land in the same
partition number on both sides).

Run directly: python3 Lecture12-hash-join-trace.py
"""

from collections import defaultdict


# --- Tiny "tables" to join, each tuple is (join_key, payload) ---------------
R = [(5, "r_a"), (12, "r_b"), (7, "r_c"), (19, "r_d"), (12, "r_e")]  # build/outer
S = [(12, "s_x"), (7, "s_y"), (100, "s_z"), (19, "s_w"), (12, "s_v")]  # probe/inner


def basic_hash_join(build_table, probe_table, verbose=True):
    """Section 5: build a hash table on `build_table`, probe with `probe_table`.
    A real hash table can have collisions, so every probe still does a key
    comparison (the hash alone never proves equality)."""
    hash_table = defaultdict(list)

    if verbose:
        print("--- BUILD PHASE (scan build/outer table R) ---")
    for key, payload in build_table:
        hash_table[key].append((key, payload))
        if verbose:
            print(f"  insert key={key} -> bucket {key}: {hash_table[key]}")

    results = []
    if verbose:
        print("\n--- PROBE PHASE (scan probe/inner table S) ---")
    for key, payload in probe_table:
        bucket = hash_table.get(key, [])
        if verbose:
            print(f"  probe key={key}: bucket has {len(bucket)} candidate(s)")
        for cand_key, cand_payload in bucket:
            # Explicit key comparison -- hash equality never implies key equality
            if cand_key == key:
                results.append((cand_payload, payload))
                if verbose:
                    print(f"    MATCH -> ({cand_payload}, {payload})")
    return results


def partitioned_hash_join(build_table, probe_table, num_partitions, verbose=True):
    """Section 6: partition both tables by hash(key) % num_partitions, then run
    a basic_hash_join independently within each partition. Demonstrates that a
    matching pair can never split across two different partition numbers,
    because both sides use the same deterministic hash function and modulus."""

    def partition_of(key):
        return key % num_partitions

    r_partitions = defaultdict(list)
    s_partitions = defaultdict(list)

    if verbose:
        print(f"--- PARTITION PHASE (k={num_partitions} partitions) ---")
    for key, payload in build_table:
        p = partition_of(key)
        r_partitions[p].append((key, payload))
        if verbose:
            print(f"  R: key={key} -> partition {p}")
    for key, payload in probe_table:
        p = partition_of(key)
        s_partitions[p].append((key, payload))
        if verbose:
            print(f"  S: key={key} -> partition {p}")

    all_results = []
    if verbose:
        print("\n--- PER-PARTITION PROBE PHASE ---")
    for p in sorted(set(r_partitions) | set(s_partitions)):
        r_bucket = r_partitions.get(p, [])
        s_bucket = s_partitions.get(p, [])
        if verbose:
            print(f"\n  Partition {p}: R has {len(r_bucket)} tuple(s), "
                  f"S has {len(s_bucket)} tuple(s)")
        if not r_bucket or not s_bucket:
            continue
        results = basic_hash_join(r_bucket, s_bucket, verbose=verbose)
        all_results.extend(results)
    return all_results


if __name__ == "__main__":
    print("=" * 70)
    print("BASIC HASH JOIN (Lecture 12, section 5)")
    print("=" * 70)
    basic_results = basic_hash_join(R, S)
    print(f"\nBasic hash join output ({len(basic_results)} pairs): "
          f"{sorted(basic_results)}")

    print()
    print("=" * 70)
    print("PARTITIONED (GRACE) HASH JOIN (Lecture 12, section 6)")
    print("=" * 70)
    partitioned_results = partitioned_hash_join(R, S, num_partitions=3)
    print(f"\nPartitioned hash join output ({len(partitioned_results)} pairs): "
          f"{sorted(partitioned_results)}")

    # --- Self-check -----------------------------------------------------
    # Correctness argument from section 6: partitioning by a deterministic
    # hash function can never split a true match across two different
    # partitions, so the basic and partitioned algorithms must produce the
    # exact same set of joined pairs, regardless of partition count.
    assert sorted(basic_results) == sorted(partitioned_results), (
        "Partitioned hash join produced a different result set than basic "
        "hash join -- this would mean a matching pair was split across "
        "partitions, which the lecture's own correctness argument rules out."
    )

    # Also check with a different partition count to confirm it's not a fluke.
    partitioned_results_5 = partitioned_hash_join(R, S, num_partitions=5, verbose=False)
    assert sorted(basic_results) == sorted(partitioned_results_5)

    print("\nSelf-check passed: basic hash join and partitioned hash join "
          "(k=3 and k=5) all produce the identical set of joined pairs.")
