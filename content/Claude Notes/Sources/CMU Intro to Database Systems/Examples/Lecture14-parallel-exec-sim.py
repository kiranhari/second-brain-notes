"""
Lecture 14 - Parallel Query Engine Architectures
Worked example: a small, runnable simulation of intra-operator (horizontal)
parallelism + the exchange operator (gather/barrier, then repartition),
tracing the lecture's own grace-hash-join / exchange-operator walkthrough
(S3 "parallel grace hash join" + S4 "the exchange operator").

Query being simulated:  SELECT * FROM A JOIN B ON A.key = B.key

- Table A and table B are each partitioned into 3 disjoint "worker" chunks
  (intra-operator / horizontal parallelism - same pipeline, different data).
- 3 worker threads build a *shared* hash table from their A-partition in
  parallel (no cross-talk needed - partitioning already guarantees disjoint
  keys per worker in a real grace hash join; here we share one dict for
  simplicity, matching the lecture's "could be one giant hash table or
  individual ones, doesn't matter" aside).
- A GATHER exchange operator blocks (a barrier) until all 3 build-workers
  report done - this is the "don't probe until every build-worker has
  finished" correctness requirement the lecture calls out explicitly.
- 3 probe workers then read table B's partitions in parallel and emit
  matches.
- A REPARTITION exchange operator coalesces the 3 probe output streams
  down to 2 streams for a smaller final aggregation stage - matching the
  lecture's "I may want fewer workers downstream than upstream" discussion.

shortcut: hashing/join logic is a plain dict keyed by an int column, not a
real partitioned grace hash join with spill-to-disk; upgrade only needed if
you want to trace actual bucket-level hash collisions (see Lecture7's demo).
"""

import threading
import time
from collections import defaultdict

NUM_WORKERS = 3

# --- toy data -----------------------------------------------------------
# Table A: (key, a_val).  Table B: (key, b_val).  Join on key.
table_a = [(i, f"a{i}") for i in range(9)]       # keys 0..8
table_b = [(i, f"b{i}") for i in range(0, 12, 2)]  # keys 0,2,4,...,10 (some won't match)


def partition(rows, n):
    """Disjoint page-range-style partitioning into n chunks (lecture S3/S6)."""
    size = (len(rows) + n - 1) // n
    return [rows[i:i + size] for i in range(0, len(rows), size)]


a_partitions = partition(table_a, NUM_WORKERS)
b_partitions = partition(table_b, NUM_WORKERS)

# --- shared state ---------------------------------------------------------
hash_table = defaultdict(list)          # shared "build" side hash table
build_lock = threading.Lock()
build_done_count = 0
build_done_lock = threading.Condition()


def build_worker(worker_id, a_chunk):
    """Each worker filters+builds its partition of A into the shared hash table."""
    global build_done_count
    for key, a_val in a_chunk:            # "Filter" step (no-op filter here)
        with build_lock:
            hash_table[key].append(a_val)  # "BuildHashTable" step
    with build_done_lock:
        build_done_count += 1
        build_done_lock.notify_all()


def gather_barrier(expected):
    """GATHER exchange operator: block until every build worker reports done.

    This is exactly S4's "don't proceed until I get all the results from
    everybody below me" - probing before every build worker finishes risks
    a false negative (probing a hash table whose builder hasn't landed yet).
    """
    with build_done_lock:
        while build_done_count < expected:
            build_done_lock.wait()


def probe_worker(worker_id, b_chunk, results, results_lock):
    """Probe side: look up each B row's key in the completed shared hash table."""
    local_matches = []
    for key, b_val in b_chunk:
        if key in hash_table:
            for a_val in hash_table[key]:
                local_matches.append((key, a_val, b_val))
    with results_lock:
        results.extend(local_matches)


def repartition(streams, out_count):
    """REPARTITION exchange operator: N input streams -> M output streams.

    Matches S4's point that parallelism upstream and downstream don't have
    to match 1:1 - you trade parallelism for communication cost.
    """
    flat = [row for stream in streams for row in stream]
    out = [[] for _ in range(out_count)]
    for i, row in enumerate(flat):
        out[i % out_count].append(row)
    return out


def run():
    # --- Phase 1: intra-operator parallel BUILD on table A -----------------
    build_threads = [
        threading.Thread(target=build_worker, args=(i, chunk))
        for i, chunk in enumerate(a_partitions)
    ]
    for t in build_threads:
        t.start()

    # --- Phase 2: GATHER exchange operator (barrier) -----------------------
    gather_barrier(expected=NUM_WORKERS)
    for t in build_threads:
        t.join()
    assert build_done_count == NUM_WORKERS, "gather barrier released too early"
    print(f"[gather] all {NUM_WORKERS} build workers finished; "
          f"hash table has {len(hash_table)} distinct keys")

    # --- Phase 3: intra-operator parallel PROBE on table B ------------------
    probe_results = []
    results_lock = threading.Lock()
    probe_threads = [
        threading.Thread(target=probe_worker, args=(i, chunk, probe_results, results_lock))
        for i, chunk in enumerate(b_partitions)
    ]
    for t in probe_threads:
        t.start()
    for t in probe_threads:
        t.join()
    print(f"[probe] {NUM_WORKERS} probe workers emitted {len(probe_results)} matching rows")

    # --- Phase 4: REPARTITION exchange operator (3 streams -> 2) ------------
    # probe_results is one flat list here (shared), but conceptually it's
    # NUM_WORKERS separate output streams; simulate that by re-splitting it
    # the way the 3 probe workers would have emitted it.
    per_worker_streams = partition(probe_results, NUM_WORKERS)
    final_streams = repartition(per_worker_streams, out_count=2)
    total_after = sum(len(s) for s in final_streams)
    assert total_after == len(probe_results), "repartition dropped or duplicated rows"
    print(f"[repartition] coalesced {NUM_WORKERS} streams into "
          f"{len(final_streams)} streams for final aggregation "
          f"({[len(s) for s in final_streams]} rows each)")

    for row in sorted(probe_results):
        print("  match:", row)


if __name__ == "__main__":
    run()
