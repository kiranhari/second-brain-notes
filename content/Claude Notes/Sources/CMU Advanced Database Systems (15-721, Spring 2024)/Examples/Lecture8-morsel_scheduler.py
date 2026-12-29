"""
Lecture 8 — Morsel-driven scheduling demo: static assignment vs. pool-based
work stealing, reproducing the "straggler" problem the lecture describes.

shortcut: processing cost is simulated with time.sleep() rather than real
CPU work, and there's no NUMA/locality modeling at all — this isolates just
the scheduling-strategy effect (static vs. pull-based), not the full
morsel-driven design (no locality-aware stealing, no priority decay).
Upgrade: model per-morsel locality cost if you want to show why HyPer's
work-stealing crosses NUMA boundaries matters, not just that it helps.
"""
import queue
import threading
import time

# A "dataset" of 12 chunks. One chunk (#7) is a straggler: its predicate
# is cheap to apply almost everywhere except this one unlucky chunk, where
# nearly everything matches and the expensive remaining predicate must run.
CHUNK_COSTS = [0.02] * 12
CHUNK_COSTS[7] = 0.25  # the straggler, ~12x a normal chunk
NUM_WORKERS = 4


def static_schedule(costs, num_workers):
    """One fixed chunk-group per worker, assigned up front. No rebalancing."""
    assignments = [costs[i::num_workers] for i in range(num_workers)]

    def run_worker(worker_costs):
        for c in worker_costs:
            time.sleep(c)

    start = time.perf_counter()
    threads = [threading.Thread(target=run_worker, args=(a,)) for a in assignments]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return time.perf_counter() - start


def pool_schedule(costs, num_workers):
    """Pull-based: a shared queue of individual morsels; idle workers steal
    whatever the next unclaimed morsel is."""
    q: "queue.Queue[float]" = queue.Queue()
    for c in costs:
        q.put(c)

    def run_worker():
        while True:
            try:
                cost = q.get_nowait()
            except queue.Empty:
                return
            time.sleep(cost)
            q.task_done()

    start = time.perf_counter()
    threads = [threading.Thread(target=run_worker) for _ in range(num_workers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return time.perf_counter() - start


def self_check():
    static_time = static_schedule(CHUNK_COSTS, NUM_WORKERS)
    pool_time = pool_schedule(CHUNK_COSTS, NUM_WORKERS)
    print(f"Static scheduling total time:   {static_time:.3f}s")
    print(f"Pool/work-stealing total time:  {pool_time:.3f}s")
    # The static scheduler's worst-case worker (whichever got chunk #7) must
    # finish its *entire remaining fixed list* after the straggler; the pool
    # scheduler only ever blocks on the single straggler morsel itself, so
    # it should finish measurably faster.
    assert pool_time < static_time, (
        "Expected pool-based work stealing to beat static scheduling when a "
        "straggler chunk is present — if this fails, check CHUNK_COSTS/timing."
    )
    print("Self-check passed: pool-based scheduling beat static scheduling.")


if __name__ == "__main__":
    self_check()
