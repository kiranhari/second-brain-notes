# Examples/balanced_trees.py
# Reproduces Grokking Algorithms, 2nd Ed., Chapter 8's core ideas:
# a plain BST insert (no rebalancing) that degrades to O(n) height when
# fed already-sorted input, versus a minimal AVL-style self-balancing
# BST that rotates to stay at O(log n) height on the exact same input.
# shortcut: demo only -- the AVL implementation here only handles the
# single/double rotation cases the book itself covers (left, right,
# left-right, right-left) after insert; it does not implement delete
# rebalancing. Upgrade: add delete + rebalance if this code is ever
# reused for more than teaching the concept.

import math


class BSTNode:
    """Plain binary search tree node -- no balancing at all."""
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def bst_insert(root, value):
    """Book's own BST insert: smaller left, bigger right. No rebalancing."""
    if root is None:
        return BSTNode(value)
    if value < root.value:
        root.left = bst_insert(root.left, value)
    else:
        root.right = bst_insert(root.right, value)
    return root


def height(node):
    """Height of a (sub)tree: -1 for empty, 0 for a single leaf."""
    if node is None:
        return -1
    return 1 + max(height(node.left), height(node.right))


# ---------------------------------------------------------------------
# AVL tree: tracks a per-node balance factor (height(right) - height(left))
# and rotates whenever that factor drops below -1 or rises above 1 --
# exactly the -1/0/1 rule the chapter describes.
# ---------------------------------------------------------------------
class AVLNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
        self.height = 0  # leaf starts at height 0, matching the book's figures


def node_height(node):
    return node.height if node else -1


def balance_factor(node):
    """Book's definition: which child is taller, and by how much."""
    return node_height(node.right) - node_height(node.left)


def _update_height(node):
    node.height = 1 + max(node_height(node.left), node_height(node.right))


def _rotate_left(a):
    """a is the old root (too heavy on the right); b becomes the new root."""
    b = a.right
    a.right = b.left
    b.left = a
    _update_height(a)
    _update_height(b)
    return b


def _rotate_right(a):
    """Mirror image of _rotate_left -- a is too heavy on the left."""
    b = a.left
    a.left = b.right
    b.right = a
    _update_height(a)
    _update_height(b)
    return b


def avl_insert(root, value):
    """Insert like a plain BST, then rebalance ancestors on the way back up."""
    if root is None:
        return AVLNode(value)
    if value < root.value:
        root.left = avl_insert(root.left, value)
    else:
        root.right = avl_insert(root.right, value)
    _update_height(root)

    bf = balance_factor(root)
    if bf < -1:  # left-heavy
        if balance_factor(root.left) > 0:
            root.left = _rotate_left(root.left)   # left-right case
        return _rotate_right(root)
    if bf > 1:  # right-heavy
        if balance_factor(root.right) < 0:
            root.right = _rotate_right(root.right)  # right-left case
        return _rotate_left(root)
    return root


if __name__ == "__main__":
    # --- Plain BST fed already-sorted input degrades to a linked list ---
    sorted_values = list(range(1, 16))  # 15 already-sorted values
    plain_root = None
    for v in sorted_values:
        plain_root = bst_insert(plain_root, v)
    plain_height = height(plain_root)
    # n=15 sorted inserts with no rebalancing: every node has only a right
    # child, so height == n - 1 exactly -- the book's "it's really a linked
    # list" worst case.
    assert plain_height == len(sorted_values) - 1, (
        f"expected degenerate height {len(sorted_values) - 1}, got {plain_height}"
    )
    print(f"Plain BST (sorted input, no rebalancing): height = {plain_height} "
          f"for {len(sorted_values)} nodes (degenerate, O(n))")

    # --- AVL tree fed the exact same sorted input stays short ---
    avl_root = None
    for v in sorted_values:
        avl_root = avl_insert(avl_root, v)
    avl_height = height(avl_root)
    # A balanced tree of n nodes can never exceed roughly 1.44 * log2(n+2);
    # for n=15 that bound is well under 6, versus the plain BST's height 14.
    max_balanced_height = math.floor(1.44 * math.log2(len(sorted_values) + 2))
    assert avl_height <= max_balanced_height, (
        f"AVL height {avl_height} exceeds theoretical balanced bound {max_balanced_height}"
    )
    assert avl_height < plain_height, "AVL tree must stay shorter than the degenerate plain BST"
    print(f"AVL tree (same sorted input, self-balancing): height = {avl_height} "
          f"for {len(sorted_values)} nodes (O(log n))")

    print("All balanced-tree checks passed.")
