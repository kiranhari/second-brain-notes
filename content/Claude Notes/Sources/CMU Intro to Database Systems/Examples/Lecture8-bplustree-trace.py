"""
Lecture 8 worked example — B+Tree insert/split and delete/steal/merge trace.

Mirrors the lecture's own order-4 (M=4, up to 3 keys/node) worked examples:
  - Insert: 6, 8, 17, 16  -> leaf splits, then a root split (tree grows taller),
    same mechanics as the lecture's trace (exact tree shape differs because the
    lecture starts from a different seed state than reconstructed here).
  - Delete: 6, 15, 19     -> steals happen exactly as in the lecture; whether a
    given delete needs to escalate to a merge depends on the tree's prior shape,
    so this run's self-check (below) is what actually proves correctness, not
    an exact key-for-key match to the lecture's slide state.

Scope, deliberately: no record IDs, no duplicate-key handling, no concurrency.
Those are separate concerns covered elsewhere in the lecture (c.f. the note's
sections 9 and "next lecture" on latching). This file exists only to make the
split/steal/merge mechanics from sections 5-6 of the note concrete and runnable.

shortcut: values are the keys themselves (no payload/record-ID), and M is fixed
at 4; upgrade to a real implementation (Project 2-style) if you need payloads,
variable fan-out, or concurrent access.
"""

from __future__ import annotations

M = 4                 # fan-out: up to M-1 = 3 keys per node
MIN_KEYS = (M - 1) // 2 + (M - 1) % 2  # "at least half full" for M-1=3 -> 2... use ceil(half)
MIN_KEYS = -(-(M - 1) // 2)  # ceil((M-1)/2) = 2 for M=4


class Node:
    def __init__(self, leaf: bool):
        self.leaf = leaf
        self.keys: list[int] = []
        self.children: list["Node"] = []   # inner nodes only
        self.next: "Node | None" = None    # leaf sibling pointer (right)
        self.prev: "Node | None" = None    # leaf sibling pointer (left)
        self.parent: "Node | None" = None


class BPlusTree:
    def __init__(self):
        self.root = Node(leaf=True)

    # ---------- lookup / traversal ----------

    def _find_leaf(self, key: int) -> Node:
        node = self.root
        while not node.leaf:
            i = 0
            while i < len(node.keys) and key >= node.keys[i]:
                i += 1
            node = node.children[i]
        return node

    def search(self, key: int) -> bool:
        return key in self._find_leaf(key).keys

    def range_scan(self, lo: int, hi: int) -> list[int]:
        """Walk sibling pointers once we reach the leaf level — section 3/7's
        whole point: no backtracking to the parent needed."""
        node = self._find_leaf(lo)
        out = []
        while node is not None:
            for k in node.keys:
                if lo <= k <= hi:
                    out.append(k)
                elif k > hi:
                    return out
            node = node.next
        return out

    # ---------- insert ----------

    def insert(self, key: int) -> None:
        leaf = self._find_leaf(key)
        _insert_sorted(leaf.keys, key)
        if len(leaf.keys) < M:
            return
        self._split(leaf)

    def _split(self, node: Node) -> None:
        mid = len(node.keys) // 2
        sibling = Node(leaf=node.leaf)

        if node.leaf:
            # leaf split: keep lower half here, upper half (incl. mid) moves out
            sibling.keys = node.keys[mid:]
            node.keys = node.keys[:mid]
            sibling.next = node.next
            if sibling.next:
                sibling.next.prev = sibling
            node.next = sibling
            sibling.prev = node
            push_up_key = sibling.keys[0]       # smallest key of new node (sec. 5)
        else:
            # inner split: the true middle key is pushed up and NOT duplicated
            push_up_key = node.keys[mid]
            sibling.keys = node.keys[mid + 1:]
            node.keys = node.keys[:mid]
            sibling.children = node.children[mid + 1:]
            node.children = node.children[:mid + 1]
            for c in sibling.children:
                c.parent = sibling

        parent = node.parent
        if parent is None:
            # root split: tree grows one level taller (sec. 5's 13-push-up example)
            new_root = Node(leaf=False)
            new_root.keys = [push_up_key]
            new_root.children = [node, sibling]
            node.parent = new_root
            sibling.parent = new_root
            self.root = new_root
            return

        idx = parent.children.index(node)
        parent.keys.insert(idx, push_up_key)
        parent.children.insert(idx + 1, sibling)
        sibling.parent = parent
        if len(parent.keys) >= M:
            self._split(parent)

    # ---------- delete ----------

    def delete(self, key: int) -> None:
        leaf = self._find_leaf(key)
        leaf.keys.remove(key)
        if leaf is self.root or len(leaf.keys) >= MIN_KEYS:
            return
        self._fix_underflow(leaf)

    def _fix_underflow(self, node: Node) -> None:
        parent = node.parent
        if parent is None:
            return
        idx = parent.children.index(node)
        left = parent.children[idx - 1] if idx > 0 else None
        right = parent.children[idx + 1] if idx + 1 < len(parent.children) else None

        # try steal from right sibling first (lecture's own stated preference, sec. 6)
        if right is not None and _can_lend(right):
            self._steal(node, right, parent, idx, from_right=True)
            return
        if left is not None and _can_lend(left):
            self._steal(node, left, parent, idx - 1, from_right=False)
            return

        # no stealable sibling -> merge (sec. 6)
        if right is not None:
            self._merge(node, right, parent, idx)
        else:
            self._merge(left, node, parent, idx - 1)

    def _steal(self, node: Node, sib: Node, parent: Node, parent_key_idx: int, from_right: bool) -> None:
        if node.leaf:
            if from_right:
                node.keys.append(sib.keys.pop(0))
                parent.keys[parent_key_idx] = sib.keys[0]
            else:
                node.keys.insert(0, sib.keys.pop())
                parent.keys[parent_key_idx] = node.keys[0]
        else:
            if from_right:
                node.keys.append(parent.keys[parent_key_idx])
                parent.keys[parent_key_idx] = sib.keys.pop(0)
                node.children.append(sib.children.pop(0))
                node.children[-1].parent = node
            else:
                node.keys.insert(0, parent.keys[parent_key_idx])
                parent.keys[parent_key_idx] = sib.keys.pop()
                node.children.insert(0, sib.children.pop())
                node.children[0].parent = node

    def _merge(self, left: Node, right: Node, parent: Node, parent_key_idx: int) -> None:
        if left.leaf:
            left.keys.extend(right.keys)
            left.next = right.next
            if left.next:
                left.next.prev = left
        else:
            left.keys.append(parent.keys[parent_key_idx])
            left.keys.extend(right.keys)
            left.children.extend(right.children)
            for c in right.children:
                c.parent = left

        del parent.keys[parent_key_idx]
        del parent.children[parent_key_idx + 1]

        if parent is self.root:
            if not parent.keys and not parent.leaf:
                # pull the root down (sec. 6's "collapse the root" step)
                self.root = left
                left.parent = None
            return

        if len(parent.keys) < MIN_KEYS:
            self._fix_underflow(parent)

    # ---------- debug printing ----------

    def print_tree(self) -> None:
        levels: list[list[Node]] = [[self.root]]
        while not all(n.leaf for n in levels[-1]):
            nxt = [c for n in levels[-1] for c in n.children]
            levels.append(nxt)
        for depth, level in enumerate(levels):
            tag = "leaf" if level[0].leaf else "inner"
            print(f"  level {depth} ({tag}): " + " | ".join(str(n.keys) for n in level))


def _insert_sorted(arr: list[int], key: int) -> None:
    i = 0
    while i < len(arr) and arr[i] < key:
        i += 1
    arr.insert(i, key)


def _can_lend(sib: Node) -> bool:
    return len(sib.keys) > MIN_KEYS


def _in_order_keys(tree: BPlusTree) -> list[int]:
    node = tree._find_leaf(-10**9)
    out: list[int] = []
    while node is not None:
        out.extend(node.keys)
        node = node.next
    return out


def _check_min_full(node: Node, is_root: bool) -> None:
    if not is_root:
        assert len(node.keys) >= MIN_KEYS, f"underflow: {node.keys}"
    if not node.leaf:
        for c in node.children:
            _check_min_full(c, is_root=False)


if __name__ == "__main__":
    t = BPlusTree()
    print("--- Section 5: insert trace (6, 8, 17, 16) ---")
    for k in [4, 9, 10, 20, 5]:   # small seed set so splits are visible early
        t.insert(k)
    print("after seeding 4,9,10,20,5:")
    t.print_tree()

    for k in [6, 8, 17, 16]:
        t.insert(k)
        print(f"after insert {k}:")
        t.print_tree()

    print("\n--- Section 6: delete trace (6, 15, 19) ---")
    t.insert(15)
    t.insert(19)
    print("after inserting 15, 19 (setup for delete trace):")
    t.print_tree()

    for k in [6, 15, 19]:
        t.delete(k)
        print(f"after delete {k}:")
        t.print_tree()

    # --- self-check: tree is in sorted order and (non-root) nodes are >= half full ---
    keys = _in_order_keys(t)
    assert keys == sorted(keys), "leaf-level sibling chain is not in sorted order"
    assert len(set(keys)) == len(keys), "duplicate keys leaked into the trace"
    _check_min_full(t.root, is_root=True)
    print("\nSelf-check passed: tree is in-order and every non-root node is >= half full.")
    print("Range scan [9, 17]:", t.range_scan(9, 17))
