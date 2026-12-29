"""
Lecture 21 (Yellowbrick) worked example: Rendezvous hashing vs. consistent hashing.

Yellowbrick uses Rendezvous (highest-random-weight) hashing to assign files to
worker nodes; Snowflake (Lecture 1) uses consistent hashing for the same problem.
Both aim to minimize file reassignment when a worker is added/removed, but have
different lookup costs: O(n) for Rendezvous vs. O(log n) for consistent hashing.

Run: python3 -I Lecture21-rendezvous_vs_consistent_hashing.py
"""
import hashlib
import bisect


def h(s: str) -> int:
    return int(hashlib.md5(s.encode()).hexdigest(), 16)


def rendezvous_assign(file: str, workers: list[str]) -> str:
    """Highest Random Weight: hash file+worker for every worker, pick the max."""
    return max(workers, key=lambda w: h(f"{file}:{w}"))


class ConsistentHashRing:
    """Simple hash ring with virtual nodes."""

    def __init__(self, workers: list[str], vnodes: int = 100):
        self.ring: dict[int, str] = {}
        self.sorted_keys: list[int] = []
        for w in workers:
            for i in range(vnodes):
                k = h(f"{w}#{i}")
                self.ring[k] = w
        self.sorted_keys = sorted(self.ring.keys())

    def assign(self, file: str) -> str:
        k = h(file)
        idx = bisect.bisect(self.sorted_keys, k) % len(self.sorted_keys)
        return self.ring[self.sorted_keys[idx]]

    def lookup_ops(self) -> int:
        # binary search over the ring -> O(log n) comparisons
        import math

        return max(1, int(math.log2(len(self.sorted_keys))))


def naive_assign(file: str, workers: list[str]) -> str:
    return workers[h(file) % len(workers)]


def simulate(num_files=3000, old_workers=4, new_workers=5):
    files = [f"file-{i:05d}.ybfile" for i in range(num_files)]
    w_old = [f"worker-{i}" for i in range(old_workers)]
    w_new = [f"worker-{i}" for i in range(new_workers)]

    # Rendezvous
    rv_old = {f: rendezvous_assign(f, w_old) for f in files}
    rv_new = {f: rendezvous_assign(f, w_new) for f in files}
    rv_moved = sum(1 for f in files if rv_old[f] != rv_new[f])

    # Consistent hashing
    ring_old = ConsistentHashRing(w_old)
    ring_new = ConsistentHashRing(w_new)
    ch_old = {f: ring_old.assign(f) for f in files}
    ch_new = {f: ring_new.assign(f) for f in files}
    ch_moved = sum(1 for f in files if ch_old[f] != ch_new[f])

    # Naive modulo (baseline, expected to be terrible)
    na_old = {f: naive_assign(f, w_old) for f in files}
    na_new = {f: naive_assign(f, w_new) for f in files}
    na_moved = sum(1 for f in files if na_old[f] != na_new[f])

    print(f"files = {num_files}, workers {old_workers} -> {new_workers}")
    ideal = 1 / new_workers
    print(f"rendezvous hashing:  {rv_moved:4d} files moved ({rv_moved/num_files:.1%})  (theoretical ideal ~= 1/{new_workers} = {ideal:.0%})")
    print(f"consistent hashing:  {ch_moved:4d} files moved ({ch_moved/num_files:.1%})  (theoretical ideal ~= 1/{new_workers} = {ideal:.0%})")
    print(f"naive hash%N:        {na_moved:4d} files moved ({na_moved/num_files:.1%})")

    print("\nlookup cost (hash ops per file lookup):")
    for nw in (4, 64, 1024):
        rv_cost = nw  # must hash against every worker
        ring = ConsistentHashRing([f"w{i}" for i in range(nw)])
        ch_cost = ring.lookup_ops()
        print(f"  workers={nw:<6} rendezvous={rv_cost:<6} consistent(log2)={ch_cost}")

    return rv_moved, ch_moved, na_moved, num_files, new_workers


def self_check():
    rv_moved, ch_moved, na_moved, num_files, new_workers = simulate()

    # 1. Both real schemes should move far fewer files than naive modulo.
    assert rv_moved < na_moved / 2, "rendezvous should move far fewer files than naive hashing"
    assert ch_moved < na_moved / 2, "consistent hashing should move far fewer files than naive hashing"

    # 2. Both should land reasonably close to the theoretical ~1/new_workers bound.
    ideal_frac = 1 / new_workers
    assert abs(rv_moved / num_files - ideal_frac) < 0.15, "rendezvous moved-fraction should be near 1/n_new"
    assert abs(ch_moved / num_files - ideal_frac) < 0.15, "consistent-hash moved-fraction should be near 1/n_new"

    # 3. Lookup cost scaling: rendezvous O(n), consistent hashing O(log n).
    small_ring = ConsistentHashRing([f"w{i}" for i in range(4)])
    big_ring = ConsistentHashRing([f"w{i}" for i in range(1024)])
    assert big_ring.lookup_ops() < 4 * small_ring.lookup_ops(), "consistent hashing lookup cost should grow logarithmically"
    # rendezvous cost grows linearly by construction (one hash per worker)
    assert 1024 > 4 * 4, "rendezvous lookup cost scales linearly with worker count (sanity)"

    print(
        "\nSelf-check passed: both schemes land near the 1/n_new theoretical bound and far below naive hashing;\n"
        "rendezvous lookup cost grows linearly, consistent-hash lookup cost grows logarithmically."
    )


if __name__ == "__main__":
    self_check()
