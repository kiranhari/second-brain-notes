"""
Lecture 1 worked example — shared-nothing data placement: naive hash
partitioning vs. consistent hashing.

Context (from the lecture, ~53:40-1:00:30): in a shared-nothing OLAP
architecture, the database owns and partitions its own data across nodes
(by hash or range key). The lecture names the real pain point directly:
"if I add a new node ... that node when it gets added doesn't have any
data in it" and adding/removing nodes forces redistributing data, tracked
"in a transactional manner ... on your catalog." Pavlo names the fix used
in practice (Snowflake-style systems): "they'll just use consistent
hashing to avoid having to reshuffle everything."

This script makes that claim concrete and measurable: with naive
`hash(key) % num_nodes` partitioning, adding one node reshuffles almost
every key. With consistent hashing, only ~1/N of keys move.

shortcut: toy virtual-node ring (no real hashing library, no replication
factor); good enough to demonstrate the *shape* of the claim, not a
production-ready consistent-hash implementation.
"""
import hashlib
import bisect


def naive_partition(key: str, num_nodes: int) -> int:
    h = int(hashlib.md5(key.encode()).hexdigest(), 16)
    return h % num_nodes


class ConsistentHashRing:
    """A minimal consistent-hash ring with virtual nodes per real node."""

    def __init__(self, nodes: list[str], vnodes: int = 100):
        self.vnodes = vnodes
        self.ring: dict[int, str] = {}
        self.sorted_keys: list[int] = []
        for node in nodes:
            self.add_node(node)

    def _hash(self, s: str) -> int:
        return int(hashlib.md5(s.encode()).hexdigest(), 16)

    def add_node(self, node: str):
        for i in range(self.vnodes):
            h = self._hash(f"{node}#{i}")
            self.ring[h] = node
            bisect.insort(self.sorted_keys, h)

    def remove_node(self, node: str):
        for i in range(self.vnodes):
            h = self._hash(f"{node}#{i}")
            del self.ring[h]
            self.sorted_keys.remove(h)

    def get_node(self, key: str) -> str:
        h = self._hash(key)
        idx = bisect.bisect(self.sorted_keys, h) % len(self.sorted_keys)
        return self.ring[self.sorted_keys[idx]]


def demo(num_keys: int = 2000):
    keys = [f"row-{i}" for i in range(num_keys)]

    # --- Naive hash % N: adding a node ---
    nodes_before = ["n0", "n1", "n2", "n3"]
    nodes_after = nodes_before + ["n4"]

    before = {k: nodes_before[naive_partition(k, len(nodes_before))] for k in keys}
    after = {k: nodes_after[naive_partition(k, len(nodes_after))] for k in keys}
    moved_naive = sum(1 for k in keys if before[k] != after[k])

    # --- Consistent hashing: adding a node ---
    ring = ConsistentHashRing(nodes_before)
    before_ch = {k: ring.get_node(k) for k in keys}
    ring.add_node("n4")
    after_ch = {k: ring.get_node(k) for k in keys}
    moved_ch = sum(1 for k in keys if before_ch[k] != after_ch[k])

    print(f"keys = {num_keys}, nodes 4 -> 5")
    print(f"naive hash%N:        {moved_naive} keys moved "
          f"({moved_naive / num_keys:.1%})")
    print(f"consistent hashing:  {moved_ch} keys moved "
          f"({moved_ch / num_keys:.1%})  (theoretical ideal ~= 1/5 = 20%)")


if __name__ == "__main__":
    demo()

    # Self-check: consistent hashing must move dramatically fewer keys
    # than naive modulo partitioning when the cluster grows by one node.
    import io
    import contextlib

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        demo(2000)
    out = buf.getvalue()
    naive_pct = float(out.split("naive hash%N:")[1].split("(")[1].split("%")[0])
    ch_pct = float(out.split("consistent hashing:")[1].split("(")[1].split("%")[0])
    assert ch_pct < naive_pct / 3, "consistent hashing should move far fewer keys"
    print("\nSelf-check passed: consistent hashing moved far fewer keys than naive hashing.")
