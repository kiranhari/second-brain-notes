---
title: "Chapter 2 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 2 — Quiz — Answers

Questions in [[Chapter 2 - Quiz]].

## Medium

1. **B.** A BST node's two pointers split the search space: everything in the left subtree is smaller than the node's key, everything in the right subtree is larger — the defining invariant of a binary search tree.
2. **B.** Low fanout (only 2 children) means frequent rebalancing, and random insertion order means poor locality (a new node isn't guaranteed to land near its parent on disk) — both make BSTs costly to maintain as on-disk structures.
3. **C — A block.** Pages are the smallest unit that can be written/read, but a block (made of many pages) is the smallest unit that can be erased — hence "erase block."
4. **B.** Fanout is specifically the maximum number of children/keys a node can hold — it's the lever that trades off node size against tree height.
5. **C — Only in leaf nodes.** This is the defining difference between a B-Tree (values anywhere) and a B+-Tree (values only at leaves); internal nodes in a B+-Tree hold only routing/separator keys.

## Hard

6. **B.** Block transfers use log base N (N = keys per node, giving the tree's height/seek count); comparisons use log base 2 (binary search within a node). The distinction matters because a seek (disk access) is orders of magnitude more expensive than an in-memory comparison, so minimizing the *number of seeks* — not the number of comparisons — is what actually drives real-world B-Tree performance.
7. **B.** The chapter's own four-step summary: allocate a new node, copy half the elements to it, place the new element in the correct one of the two nodes, then add a separator key and pointer to the parent.
8. **B.** Leaves are where data is added first; growth at the leaf level (through splits) is what causes internal levels — and eventually the root/height — to grow, which is the opposite direction from how a BST is conceptually built down from a root.
9. **B.** Sibling pointers let a range scan move directly from one leaf to the next without climbing back up to the parent to find "what's next," which is the specific operational benefit the chapter names for them.
10. **B.** B-Trees deliberately reserve space in nodes for future insertions, so occupancy well under 100% is expected and normal; it doesn't change the number of seeks required for lookup/traversal (which depends on height, not on how full each node happens to be).

## Very Hard

11. **B.** Lacking leaf-level sibling pointers means every "move to the next leaf" during a range scan requires climbing back up to the parent to find the next sibling (and back down again) — a structural difference independent of fanout, which is exactly why "similar fanout" doesn't guarantee similar scan cost.
12. **B.** The high-fanout, low-height design remains structurally valid and beneficial (fewer total I/O operations is still good) — what changes is the *magnitude* of the advantage specifically relative to alternatives like LSM-Trees that exist mainly to avoid random I/O, since the random-access penalty B-Trees were working around is smaller on SSD than on HDD. This is the exact nuance the "What the source doesn't tell you" section surfaces.
13. **B.** Both promotion (on split) and demotion (on merge) exist to keep the parent's separator keys an accurate, correctly-ordered description of which key ranges its current set of children cover — without this, the tree's search invariant (compare against separator keys to pick the right child) would break.
14. **C.** Since a "true" B-Tree can store values at internal nodes, a range scan can't rely solely on leaf-level sibling pointers to collect every value in range — it must also account for values that might be sitting at internal nodes, losing the uniform, single-location simplicity B+-Trees provide.
15. **B.** Big-O notation is defined to discard constant multiplicative factors, and changing a logarithm's base is exactly such a constant-factor change mathematically — even though, as the chapter itself stresses, that same constant factor is precisely what determines real-world seek counts and wall-clock performance, which is why practitioners still care about fanout despite the shared asymptotic label.
