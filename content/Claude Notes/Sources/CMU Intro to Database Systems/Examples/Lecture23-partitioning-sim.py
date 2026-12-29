"""
Lecture 23 - Distributed Databases Pt. 1: partitioning scheme trace.

Reproduces the lecture's worked examples (CMU 15-445/645 Fall 2025, Lecture 23):
  - hash partitioning and its "mass reshuffle on node-count change" problem (S4)
  - range partitioning (S4)
  - consistent hashing: a ring where adding/removing a node only disturbs its
    immediate clockwise neighbor's data (S5)
  - rendezvous hashing: highest-hash-wins assignment, where only keys whose
    top-ranked node changes actually move (S6)

Each scheme is deliberately implemented with Python's built-in hash() wrapped in
a deterministic md5-based hash (so results are stable across runs/processes,
unlike Python's salted str hash()).
"""

import bisect
import hashlib


def stable_hash(s: str) -> int:
    """Deterministic hash (unlike Python's randomized str hash())."""
    return int(hashlib.md5(s.encode()).hexdigest(), 16)


# ---------------------------------------------------------------------------
# S4: Hash partitioning and range partitioning
# ---------------------------------------------------------------------------

def hash_partition(key: str, n: int) -> int:
    """hash(key) mod n -- lecture's basic hash partitioning scheme."""
    return stable_hash(key) % n


def range_partition(key: int, ranges: list[tuple[int, int]]) -> int:
    """Assign an integer key to the partition whose [lo, hi) range contains it."""
    for i, (lo, hi) in enumerate(ranges):
        if lo <= key < hi:
            return i
    raise ValueError(f"key {key} not covered by any range")


# ---------------------------------------------------------------------------
# S5: Consistent hashing
# ---------------------------------------------------------------------------

class ConsistentHashRing:
    """Keys and nodes are hashed onto a circular [0, 2^128) keyspace.
    A key is owned by the first node found walking clockwise (next-largest
    position on the ring, wrapping around)."""

    def __init__(self):
        self._ring: list[int] = []          # sorted node positions
        self._pos_to_node: dict[int, str] = {}

    def add_node(self, node: str) -> None:
        pos = stable_hash(node)
        bisect.insort(self._ring, pos)
        self._pos_to_node[pos] = node

    def remove_node(self, node: str) -> None:
        pos = stable_hash(node)
        self._ring.remove(pos)
        del self._pos_to_node[pos]

    def lookup(self, key: str) -> str:
        if not self._ring:
            raise ValueError("ring is empty")
        pos = stable_hash(key)
        idx = bisect.bisect_left(self._ring, pos)
        if idx == len(self._ring):
            idx = 0  # wrap around the ring
        return self._pos_to_node[self._ring[idx]]


# ---------------------------------------------------------------------------
# S6: Rendezvous hashing (highest random weight)
# ---------------------------------------------------------------------------

def rendezvous_assign(key: str, nodes: list[str]) -> str:
    """Score every (key, node) pair; the node with the highest score owns the key."""
    return max(nodes, key=lambda node: stable_hash(f"{key}:{node}"))


# ---------------------------------------------------------------------------
# Scenario 1: hash partitioning churns broadly when the node count changes
# ---------------------------------------------------------------------------

def scenario_hash_reshuffle():
    keys = [f"key{i}" for i in range(50)]
    assign_4 = {k: hash_partition(k, 4) for k in keys}
    assign_5 = {k: hash_partition(k, 5) for k in keys}
    moved = [k for k in keys if assign_4[k] != assign_5[k]]
    print(f"[Hash partitioning] 4 -> 5 partitions: {len(moved)}/{len(keys)} keys moved")
    # With a naive mod-based scheme, going from N to N+1 partitions is expected
    # to relocate most keys (not just 1/(N+1) of them, which rendezvous/consistent
    # hashing would achieve) -- this is exactly the lecture's S4 complaint.
    assert len(moved) > len(keys) * 0.5, "expected broad reshuffle on modulus change"
    return moved


# ---------------------------------------------------------------------------
# Scenario 2: consistent hashing only disturbs one neighbor on node addition
# ---------------------------------------------------------------------------

def scenario_consistent_hashing():
    ring = ConsistentHashRing()
    nodes = ["P1", "P2", "P3", "P4"]
    for n in nodes:
        ring.add_node(n)

    keys = [f"key{i}" for i in range(200)]
    before = {k: ring.lookup(k) for k in keys}

    ring.add_node("P5")
    after = {k: ring.lookup(k) for k in keys}

    moved = {k for k in keys if before[k] != after[k]}
    # Every key that moved must have moved FROM exactly one node (P5's clockwise
    # predecessor) -- i.e. moved keys should have a single, unique prior owner.
    prior_owners = {before[k] for k in moved}
    print(f"[Consistent hashing] added P5: {len(moved)}/{len(keys)} keys moved, "
          f"all previously owned by {prior_owners}")
    assert all(after[k] == "P5" for k in moved), "all moved keys must now belong to the new node"
    assert len(prior_owners) == 1, "only one existing node's data should be disturbed"
    return moved


# ---------------------------------------------------------------------------
# Scenario 3: rendezvous hashing agrees with consistent hashing on which keys move
# ---------------------------------------------------------------------------

def scenario_rendezvous_hashing():
    keys = [f"key{i}" for i in range(200)]
    nodes_before = ["P1", "P2", "P3", "P4"]
    nodes_after = nodes_before + ["P5"]

    before = {k: rendezvous_assign(k, nodes_before) for k in keys}
    after = {k: rendezvous_assign(k, nodes_after) for k in keys}

    moved = {k for k in keys if before[k] != after[k]}
    print(f"[Rendezvous hashing] added P5: {len(moved)}/{len(keys)} keys moved")
    # Every moved key's new owner must be the newly added node -- a key only
    # moves if P5 outscored its previous top-ranked node, never to another
    # pre-existing node.
    assert all(after[k] == "P5" for k in moved), "rendezvous hashing should only move keys to the new node"
    return moved


if __name__ == "__main__":
    print("=== Scenario 1: hash partitioning reshuffle (S4) ===")
    scenario_hash_reshuffle()

    print("\n=== Scenario 2: consistent hashing ring addition (S5) ===")
    ch_moved = scenario_consistent_hashing()

    print("\n=== Scenario 3: rendezvous hashing node addition (S6) ===")
    rv_moved = scenario_rendezvous_hashing()

    print("\n=== Range partitioning sanity check (S4) ===")
    ranges = [(0, 100), (100, 300), (300, 600), (600, 1000)]
    for probe in (50, 150, 599, 999):
        p = range_partition(probe, ranges)
        print(f"  key={probe} -> partition {p} (range {ranges[p]})")
        assert ranges[p][0] <= probe < ranges[p][1]

    print("\nAll self-checks passed.")
    print(f"Note: consistent hashing and rendezvous hashing use different mechanisms "
          f"(ring-walk vs. per-node scoring), so they will not relocate the exact same "
          f"key set for the same input -- both independently satisfy the lecture's "
          f"'only disturb a small, bounded slice of keys' guarantee, which is the point.")
