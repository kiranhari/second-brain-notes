"""
Lecture 10 - Latching in Data Structures
Runnable simulation of latch crabbing (latch coupling) over a small B+Tree-like
structure, following the protocol described in the lecture (section 8):

    1. Acquire a latch on the current node (root first).
    2. Acquire a latch on the child you need to descend into next.
    3. If that *child* is "safe" for this operation, release every latch held
       at or above it (it can absorb anything that bubbles up from below).
    4. Repeat until the target leaf is reached, then perform the operation.

"Safe" is defined per-operation (section 8 of the note):
    - insert: node has at least one free slot (can absorb a bubbled-up key
      without itself splitting).
    - delete: node is more than half full (can absorb a deletion without
      itself underflowing into a merge).

This is a single-process simulation: it models the *protocol's bookkeeping*
(who holds which latch, in which mode, and when it is released) rather than
real OS threads, so the acquire/release trace can be printed and inspected
step by step. A small assert-based self-check at the bottom confirms the
insert-with-room vs. insert-requiring-split contrast from the lecture's
"insert 45" vs. "insert 25" examples.

shortcut: no real concurrency (no threading/locking across OS threads) —
upgrade to real threads + real mutexes if you want to stress-test actual
contention/race behavior rather than just the crabbing bookkeeping.
"""

from __future__ import annotations
from dataclasses import dataclass, field


class RWLatch:
    """A tiny reader-writer latch: tracks mode + holder count. Not thread-safe
    itself (see module shortcut note) -- it exists to make the crabbing
    protocol's acquire/release calls explicit and traceable."""

    def __init__(self, name: str):
        self.name = name
        self.mode: str | None = None  # None | "read" | "write"
        self.holders = 0

    def acquire_read(self):
        assert self.mode != "write", f"{self.name}: can't read-latch, held in write mode"
        self.mode = "read"
        self.holders += 1
        print(f"  acquire READ  latch on {self.name}")

    def acquire_write(self):
        assert self.mode is None, f"{self.name}: can't write-latch, already held"
        self.mode = "write"
        self.holders = 1
        print(f"  acquire WRITE latch on {self.name}")

    def release(self):
        print(f"  release       latch on {self.name}")
        self.holders -= 1
        if self.holders <= 0:
            self.mode = None
            self.holders = 0


@dataclass
class Node:
    name: str
    keys: list[int]
    capacity: int
    is_leaf: bool
    children: list["Node"] = field(default_factory=list)
    latch: RWLatch = field(init=False)

    def __post_init__(self):
        self.latch = RWLatch(self.name)

    def safe_for_insert(self) -> bool:
        """Has a free slot -> an inserted/bubbled-up key can't force a split."""
        return len(self.keys) < self.capacity

    def safe_for_delete(self) -> bool:
        """More than half full -> absorbing a delete can't force an underflow/merge."""
        return len(self.keys) > (self.capacity // 2)

    def child_for_key(self, key: int) -> "Node":
        # Simple guidepost routing: pick the last child whose first key <= key,
        # defaulting to the first child. Good enough for this illustrative tree.
        for i in range(len(self.children) - 1, -1, -1):
            if self.children[i].keys and key >= self.children[i].keys[0]:
                return self.children[i]
        return self.children[0]


def crab_insert(root: Node, key: int) -> list[str]:
    """Latch-crabbing descent for an insert. Returns the ordered trace of
    node names whose latch was held at the moment the leaf was reached
    (i.e. what was still latched when we got to the bottom) -- used by the
    self-check below."""
    trace: list[str] = []
    held: list[Node] = []

    node = root
    node.latch.acquire_write()
    held.append(node)

    while not node.is_leaf:
        child = node.child_for_key(key)
        child.latch.acquire_write()
        held.append(child)

        # Section 8's rule: once we've acquired a node (root, or any node
        # arrived at while descending -- here "child"), check whether THAT
        # node is safe for this operation. If so, it can absorb anything
        # that might bubble up from below it, so every ancestor still held
        # above it becomes releasable.
        if child.safe_for_insert():
            print(f"  {child.name} is SAFE (has room) -> releasing ancestors")
            while held and held[0] is not child:
                ancestor = held.pop(0)
                ancestor.latch.release()
        else:
            print(f"  {child.name} is FULL -> must keep latch on its parent (split may propagate up)")

        node = child

    # At the leaf: this is the node we'd actually insert into.
    trace = [n.name for n in held]
    print(f"  reached leaf {node.name}; latches still held: {trace}")

    # Release everything we still hold (simulating "operation complete").
    for n in reversed(held):
        n.latch.release()

    return trace


def crab_delete(root: Node, key: int) -> list[str]:
    """Mirror of crab_insert, using the delete-safety rule instead."""
    held: list[Node] = []
    node = root
    node.latch.acquire_write()
    held.append(node)

    while not node.is_leaf:
        child = node.child_for_key(key)
        child.latch.acquire_write()
        held.append(child)

        if child.safe_for_delete():
            print(f"  {child.name} is SAFE (more than half full) -> releasing ancestors")
            while held and held[0] is not child:
                ancestor = held.pop(0)
                ancestor.latch.release()
        else:
            print(f"  {child.name} is at risk of underflow -> must keep latch on its parent (merge may propagate up)")

        node = child

    trace = [n.name for n in held]
    print(f"  reached leaf {node.name}; latches still held: {trace}")
    for n in reversed(held):
        n.latch.release()
    return trace


def build_demo_tree() -> Node:
    """Small 2-level tree mirroring the lecture's worked examples (section 8):
    root A -> internal B, C -> leaves D, E (under B) and F, I (under C).
    Capacity 3 per node; F starts FULL (3 keys) to force a split on insert 25,
    while I starts with room to show the non-split case on insert 45.
    """
    leaf_D = Node("D", [10, 11], capacity=3, is_leaf=True)
    leaf_E = Node("E", [20, 21], capacity=3, is_leaf=True)
    leaf_F = Node("F", [23, 24, 26], capacity=3, is_leaf=True)   # FULL -> split on insert 25
    leaf_I = Node("I", [41], capacity=3, is_leaf=True)           # room -> no split on insert 45

    node_B = Node("B", [20], capacity=3, is_leaf=False, children=[leaf_D, leaf_E])
    node_C = Node("C", [23, 41], capacity=3, is_leaf=False, children=[leaf_F, leaf_I])

    root_A = Node("A", [23], capacity=3, is_leaf=False, children=[node_B, node_C])
    return root_A


if __name__ == "__main__":
    print("=== Insert 45 (lecture section 8: no split needed, I has room) ===")
    tree = build_demo_tree()
    trace_45 = crab_insert(tree, 45)

    print("\n=== Insert 25 (lecture section 8: F is full, split required) ===")
    tree = build_demo_tree()
    trace_25 = crab_insert(tree, 25)

    print("\n=== Delete 38-equivalent -> delete from H-equivalent leaf (no merge needed) ===")
    tree = build_demo_tree()
    trace_del = crab_delete(tree, 41)

    # --- self-check -------------------------------------------------------
    # Insert 45 lands in I, which has room -> by the time we reach the leaf,
    # only the leaf itself (and nothing above it) should still be latched,
    # because C (I's parent) was already proven safe on the way down.
    assert trace_45 == ["I"], f"expected only leaf I latched, got {trace_45}"

    # Insert 25 lands in F, which is FULL -> F's parent (C) must still be
    # held, because a split in F will push a new guidepost key up into C.
    assert trace_25 == ["C", "F"], f"expected C (parent) + F (leaf) latched, got {trace_25}"

    print("\nAll self-checks passed: safe-node releases match the lecture's worked examples.")
