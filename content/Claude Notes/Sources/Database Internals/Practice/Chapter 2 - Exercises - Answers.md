---
title: "Chapter 2 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 2 — Exercises — Answers

See questions in [[Chapter 2 - Exercises]].

### 1. Inserting 5, 3, 8, 1, 4, 7, 9 with no rebalancing
Root = 5. 3 goes left of 5. 8 goes right of 5. 1 goes left of 3. 4 goes right of 3. 7 goes left of 8. 9 goes right of 8. Resulting shape:
```
        5
      /   \
     3     8
    / \   / \
   1   4 7   9
```
This happens to come out balanced (height 3 for 7 nodes, close to log₂7 ≈ 2.8) only because the insertion order was already well-distributed around the median. If instead you inserted 1,2,3,4,5,6,7 in that increasing order, every node would only ever get a right child, producing a linked-list shape with height 7 and O(N) search — this is exactly the pathological case the chapter warns about, and it is purely a function of insertion order, not of the keys themselves.

### 2. Leaf split, N=4, inserting 25 into [10, 20, 30, 40]
Combined elements in order: [10, 20, 25, 30, 40] — 5 elements, over the capacity of 4, so the leaf overflows and splits. The split point (midpoint) divides them roughly in half: the left node keeps [10, 20] and the right (new) node gets [25, 30, 40] (or an even 2/3 split depending on the exact midpoint convention; the book's own figures split evenly where possible). The first key of the new right node, 25, is promoted to the parent as a separator key, with a new pointer added alongside it pointing to the new right node.

### 3. Block transfers vs. comparisons, fanout 200 vs. binary
For 1 billion keys: a BST (fanout 2) needs log₂(10⁹) ≈ 30 levels, i.e., 30 disk seeks if each node is a separate page. A B-Tree with fanout 200 needs log₂₀₀(10⁹) ≈ 4 levels, i.e., only about 4 disk seeks. Both are "O(log N)" asymptotically, but the base matters enormously for actual wall-clock cost, because each level transition costs a full disk seek (milliseconds on HDD) while the binary search *within* an already-fetched node (dozens to hundreds of in-memory comparisons) is essentially free by comparison. 4 seeks vs. 30 seeks is a dramatic real-world difference that the shared "O(log N)" label hides.

### 4. Lookup for key 55 with separator keys [20, 40, 60, 80], 5 children
Children, by the separator-key invariant: child 0 holds keys < 20; child 1 holds 20 ≤ keys < 40; child 2 holds 40 ≤ keys < 60; child 3 holds 60 ≤ keys < 80; child 4 holds keys ≥ 80. 55 falls into 40 ≤ 55 < 60, so the lookup follows child pointer 2 (the third child, zero-indexed).

### 5. Cascading underflow during deletion
After the leaf-level merge, if the parent's pointer count (reduced by one, since the merge eliminated one leaf and its pointer) now falls below the parent's own merge threshold, the parent itself underflows and must be merged with one of *its* siblings — pulling (demoting) the relevant separator key from the grandparent, exactly as described for nonleaf merges. This can keep propagating upward, one level at a time, by the same rule at each level. If the propagation reaches the root and the root itself would underflow (e.g., it now holds only one child pointer and no keys), the root is removed entirely and its single remaining child becomes the new root — this is the mirror image of the root-split case, and it's the only way tree height *decreases*.

### 6. Why B+-Trees simplify range scans
In a pure B-Tree (values allowed at any level), a range scan might need to collect values from internal nodes *and* leaf nodes, interleaved with navigating the tree structure — there's no single, uniform place to find "all values in key order." In a B+-Tree, every value lives at the leaf level, and leaves are typically linked via sibling pointers, so a range scan reduces to one tree descent to find the start key, followed by a simple, uniform walk forward along sibling pointers until the range's end is reached — no need to revisit internal nodes or handle a special case for "a value happened to be stored higher up." This uniformity is a direct, practical consequence of storing values in exactly one structural location instead of three.
