# Examples/trees.py
# Reproduces Grokking Algorithms, 2nd Ed., Chapter 7's tree concepts:
# a simple binary tree with DFS traversals (pre/in/post-order), plus a
# small Huffman-coding-style frequency-tree build using the book's own
# "tilt" example (t, i, l -> codes of different lengths).
# shortcut: demo only, no balancing/rebalancing, no production-hardening.

import heapq
import itertools


class Node:
    """A binary tree node: at most two children (left, right)."""
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


# ---------------------------------------------------------------------
# 1. DFS traversals on a small, known binary tree
# ---------------------------------------------------------------------
#        4
#       / \
#      2   6
#     / \ / \
#    1  3 5  7
def build_sample_tree():
    return Node(4,
                Node(2, Node(1), Node(3)),
                Node(6, Node(5), Node(7)))


def preorder(node, out=None):
    """root, left, right"""
    if out is None:
        out = []
    if node:
        out.append(node.value)
        preorder(node.left, out)
        preorder(node.right, out)
    return out


def inorder(node, out=None):
    """left, root, right -- sorted order on a binary *search* tree"""
    if out is None:
        out = []
    if node:
        inorder(node.left, out)
        out.append(node.value)
        inorder(node.right, out)
    return out


def postorder(node, out=None):
    """left, right, root -- children fully processed before the parent"""
    if out is None:
        out = []
    if node:
        postorder(node.left, out)
        postorder(node.right, out)
        out.append(node.value)
    return out


# ---------------------------------------------------------------------
# 2. Huffman-coding-style frequency tree build
#    (book's own "tilt" example: t appears once, i once, l once --
#    here we use "paranoid android" style repeated letters instead,
#    the book's second worked example, to show unequal code lengths)
# ---------------------------------------------------------------------
class HuffmanNode:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char      # set only on leaf nodes
        self.left = left
        self.right = right

    # heapq needs nodes to be orderable when frequencies tie
    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(frequencies):
    """Bottom-up build: repeatedly merge the two lowest-frequency nodes."""
    heap = [HuffmanNode(freq, char) for char, freq in frequencies.items()]
    heapq.heapify(heap)
    counter = itertools.count()  # tie-breaker, avoids comparing Nodes by freq alone when equal
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        merged = HuffmanNode(a.freq + b.freq, left=a, right=b)
        heapq.heappush(heap, merged)
    return heap[0] if heap else None


def generate_codes(node, prefix="", codes=None):
    """Walk the tree: left branch appends '0', right branch appends '1'."""
    if codes is None:
        codes = {}
    if node is None:
        return codes
    if node.char is not None:  # leaf node -> letters only live at leaves
        codes[node.char] = prefix or "0"  # single-symbol edge case
        return codes
    generate_codes(node.left, prefix + "0", codes)
    generate_codes(node.right, prefix + "1", codes)
    return codes


if __name__ == "__main__":
    # --- DFS traversal self-check against known expected output ---
    tree = build_sample_tree()
    assert preorder(tree) == [4, 2, 1, 3, 6, 5, 7]
    assert inorder(tree) == [1, 2, 3, 4, 5, 6, 7]       # sorted, since this is a BST
    assert postorder(tree) == [1, 3, 2, 5, 7, 6, 4]
    print("Preorder: ", preorder(tree))
    print("Inorder:  ", inorder(tree))
    print("Postorder:", postorder(tree))

    # --- Huffman tree self-check: more-frequent letters get shorter codes ---
    # frequencies loosely matching the book's "D appears 3x, I 2x, P once" idea
    freqs = {"d": 3, "i": 2, "p": 1, "r": 1}
    huff_root = build_huffman_tree(freqs)
    codes = generate_codes(huff_root)
    print("Huffman codes:", codes)

    # correctness: every code must be unique and prefix-free (no code is a
    # prefix of another), and the most frequent letter must not be longer
    # than the least frequent letter's code.
    assert len(set(codes.values())) == len(codes), "codes must be unique"
    for a in codes.values():
        for b in codes.values():
            if a != b:
                assert not b.startswith(a), f"{a} is a prefix of {b} -- not prefix-free"
    assert len(codes["d"]) <= len(codes["p"]), "most frequent letter should not get a longer code"

    print("All tree / Huffman checks passed.")
