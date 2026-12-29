"""
Lecture 7 — Database Hash Tables: collision-resolution traces.

Reproduces, as runnable code, the two worked examples Pavlo walks through on the
whiteboard/slides in the lecture:

1. Linear probe hashing (static, open addressing) — insert A..F into an 8-slot
   table, then delete C and show why a naive "just remove it" delete breaks a
   later lookup of D, and why a tombstone marker fixes it. (~20:06-36:00 in the
   transcript.)
2. Cuckoo hashing (static, open addressing, 2 hash functions) — insert A, B, C
   into the same 8-slot table and show the eviction chain C->B->A that cuckoo
   hashing uses to resolve a double collision. (~40:00-46:00.)

Not shown: extendible hashing and linear hashing (dynamic schemes) — those are
bucket/page-directory structures, not a single flat array, and are described
in prose + Mermaid diagrams in the lecture note instead, since a toy in-memory
array doesn't capture the thing that actually matters about them (incremental,
localized page splits backed by a buffer pool).

shortcut: uses Python's built-in hash() wrapped to a fixed range rather than a
real xxHash/MurmurHash implementation, since the lecture explicitly says the
choice of hash function is not the point. Upgrade only if you want to measure
real collision rates.
"""

import hashlib
from dataclasses import dataclass, field

# shortcut: for the linear-probing demo we pin A1/C1/E1 to the SAME primary
# slot (slot 0) and B1/D1/F1 to slot 1, exactly reproducing the collision
# chain Pavlo draws on the whiteboard (A,C,E all fight for one slot; B,D,F
# for another), instead of leaving it to chance which real hash function
# output collides. For the cuckoo demo, A2/B2/C2 are pinned so C2's two
# candidate slots are exactly the slots A2 and B2 already occupy, reproducing
# the lecture's "C evicts B, B evicts A" chain. Any other key falls back to a
# real (deterministic) hash. Upgrade to a real xxHash/MurmurHash binding if
# you want to measure actual collision rates instead of a scripted demo.
_H1_PINS = {"A1": 0, "C1": 0, "E1": 0, "B1": 1, "D1": 1, "F1": 1, "A2": 2, "B2": 3, "C2": 2}
_H2_PINS = {"C2": 3}


def _stable_hash(seed: str, key: str) -> int:
    # Deterministic across runs/processes, unlike Python's salted built-in hash().
    digest = hashlib.sha256(f"{seed}:{key}".encode()).digest()
    return int.from_bytes(digest[:8], "big")


def h1(key: str, n: int) -> int:
    """Stand-in for xxHash with seed 1."""
    if key in _H1_PINS:
        return _H1_PINS[key] % n
    return _stable_hash("seed1", key) % n


def h2(key: str, n: int) -> int:
    """Stand-in for xxHash with seed 2 (a different seed -> different slot)."""
    if key in _H2_PINS:
        return _H2_PINS[key] % n
    return _stable_hash("seed2", key) % n


TOMBSTONE = object()


@dataclass
class LinearProbeTable:
    n: int
    slots: list = field(default_factory=list)

    def __post_init__(self):
        self.slots = [None] * self.n

    def insert(self, key):
        start = h1(key, self.n)
        i = start
        while self.slots[i] is not None and self.slots[i] is not TOMBSTONE:
            i = (i + 1) % self.n
            if i == start:
                raise RuntimeError("table full")
        self.slots[i] = key

    def delete_naive(self, key):
        """BAD: physically empties the slot. Breaks later lookups (see demo)."""
        i = self._find_slot(key, stop_on_tombstone=False)
        if i is not None:
            self.slots[i] = None

    def delete_tombstone(self, key):
        """GOOD: marks the slot as a tombstone instead of truly empty."""
        i = self._find_slot(key, stop_on_tombstone=True)
        if i is not None:
            self.slots[i] = TOMBSTONE

    def _find_slot(self, key, stop_on_tombstone):
        start = h1(key, self.n)
        i = start
        while True:
            cell = self.slots[i]
            if cell is None:
                return None  # truly empty -> key can't be here (if it existed, we'd have seen it)
            if cell is key or cell == key:
                return i
            if cell is TOMBSTONE and not stop_on_tombstone:
                pass  # naive delete's lookup doesn't exist separately, kept for symmetry
            i = (i + 1) % self.n
            if i == start:
                return None

    def lookup(self, key):
        start = h1(key, self.n)
        i = start
        while True:
            cell = self.slots[i]
            if cell is None:
                return False  # hit a truly empty slot -> key not present
            if cell == key:
                return True
            i = (i + 1) % self.n
            if i == start:
                return False

    def render(self):
        out = []
        for i, c in enumerate(self.slots):
            if c is None:
                out.append(f"[{i}] <empty>")
            elif c is TOMBSTONE:
                out.append(f"[{i}] <tombstone>")
            else:
                out.append(f"[{i}] {c}")
        return "\n".join(out)


def demo_linear_probing():
    print("=== Linear probe hashing: insert A..F, then delete C two ways ===")
    t = LinearProbeTable(n=8)
    for key in ["A1", "B1", "C1", "D1", "E1", "F1"]:
        t.insert(key)
    print(t.render())

    # Naive delete: physically remove C1.
    t_naive = LinearProbeTable(n=8)
    t_naive.slots = list(t.slots)  # clone same layout
    t_naive.delete_naive("C1")
    found_d_after_naive_delete = t_naive.lookup("D1")
    print(f"\nAfter NAIVE delete of C1, lookup('D1') finds it? {found_d_after_naive_delete}")
    assert found_d_after_naive_delete is False, (
        "This is the bug the lecture warns about: naive delete makes a later "
        "key (D1), which was pushed past C1 by linear probing, silently "
        "unfindable because the scan now stops early on a truly-empty slot."
    )

    # Tombstone delete: mark C1 as deleted but keep scanning through it.
    t_tomb = LinearProbeTable(n=8)
    t_tomb.slots = list(t.slots)
    t_tomb.delete_tombstone("C1")
    found_d_after_tombstone_delete = t_tomb.lookup("D1")
    print(f"After TOMBSTONE delete of C1, lookup('D1') finds it?  {found_d_after_tombstone_delete}")
    assert found_d_after_tombstone_delete is True, "Tombstone must preserve later lookups."
    print("\nConfirmed: tombstones fix exactly the bug naive physical delete causes.\n")


@dataclass
class CuckooTable:
    n: int
    slots: list = field(default_factory=list)

    def __post_init__(self):
        self.slots = [None] * self.n

    def insert(self, key, max_kicks=50):
        for _ in range(max_kicks):
            pos1 = h1(key, self.n)
            if self.slots[pos1] is None:
                self.slots[pos1] = key
                return
            # evict whoever is at pos1 ("steal their location, kick them out")
            key, self.slots[pos1] = self.slots[pos1], key
            pos2 = h2(key, self.n)
            if self.slots[pos2] is None:
                self.slots[pos2] = key
                return
            key, self.slots[pos2] = self.slots[pos2], key
        raise RuntimeError("cycle detected — would need to resize/rehash (no free lunch)")

    def lookup(self, key):
        return self.slots[h1(key, self.n)] == key or self.slots[h2(key, self.n)] == key

    def render(self):
        return "\n".join(f"[{i}] {c if c is not None else '<empty>'}" for i, c in enumerate(self.slots))


def demo_cuckoo_hashing():
    print("=== Cuckoo hashing: insert A2, B2, C2 (forces an eviction chain) ===")
    t = CuckooTable(n=8)
    for key in ["A2", "B2", "C2"]:
        t.insert(key)
        print(f"after insert({key}):")
        print(t.render())
        print()
    for key in ["A2", "B2", "C2"]:
        assert t.lookup(key), f"{key} must be findable in O(1) (<=2 probes) after insertion"
    print("Confirmed: all three keys are reachable via at most 2 probes each (worst-case O(1)).\n")


if __name__ == "__main__":
    demo_linear_probing()
    demo_cuckoo_hashing()
