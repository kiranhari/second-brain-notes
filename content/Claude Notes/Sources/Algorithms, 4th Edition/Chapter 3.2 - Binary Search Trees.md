---
title: "Chapter 3.2 — Binary Search Trees"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 3.2
tags: [book-notes, algorithms, java, bst]
status: done
---

# Chapter 3.2 — Binary Search Trees

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 3 "Searching," Section 3.2 "Binary Search Trees," pp. 396–423.

> [!summary] One-line takeaway
> A binary search tree (BST) combines a linked list's cheap insertion with an ordered array's fast search by keeping, at every node, the invariant "everything in my left subtree is smaller, everything in my right subtree is larger" — giving ~1.39 lg N average-case search/insert for random keys, but degrading to O(N) in the worst case (e.g. inserting already-sorted data), which is exactly the problem balanced BSTs (next section) solve.

## Why this matters
BSTs are the template for nearly every tree-based structure later in the book (red-black trees extend this exact node/recursion pattern). The recursive get/put scheme here — "do work on the way down, fix links/counts on the way up" — recurs throughout the rest of the chapter.

## Direct quotes from the source
> [!quote] On the core definition
> "A binary search tree (BST) is a binary tree where each node has a Comparable key (and an associated value) and satisfies the restriction that the key in any node is larger than the keys in all nodes in that node's left subtree and smaller than the keys in all nodes in that node's right subtree."

> [!quote] On BSTs being dual to quicksort
> "Analysis of this model stems from the observation that BSTs are dual to quicksort. The node at the root of the tree corresponds to the first partitioning item in quicksort... and the subtrees are built recursively."

> [!quote] On deletion's awkward asymmetry
> "The problem is that the choice of using the successor is arbitrary and not symmetric. Why not use the predecessor? In practice, it is worthwhile to choose at random between the predecessor and the successor."

> [!quote] On the motivation for balanced trees
> "The worst-case behavior is not unlikely in practice — it arises when a client inserts keys in order or in reverse order... This possibility is a primary reason to seek better algorithms and data structures, which we consider next."

## The chapter in full (so you never need to go back to the source)

### 1. Definition and representation
A **binary tree** is either a null link or a node with a left and right link, each pointing to a (disjoint) binary tree. A **BST** adds the ordering invariant above. `Node` stores `key`, `val`, `left`, `right`, and `N` (the count of nodes in the subtree rooted here) — maintained via `size(x) = size(x.left) + size(x.right) + 1`. Many different BSTs can represent the same key set; an in-order traversal of any of them yields sorted order.

### 2. Search (`get`) and insert (`put`)
`get(x, key)`: if `x` is null → miss; compare `key` to `x.key`; recurse left/right/return `x.val` on equality. `put(x, key, val)`: if `x` is null, return a new node (this is where insertion actually happens — a search for a missing key ends at a null link, and that link becomes the new node); otherwise recurse into the correct subtree and **reassign** `x.left`/`x.right` to the (possibly-new) subtree, then recompute `x.N`. This "assign the recursive call's result back to the link" pattern is the standard BST idiom used for virtually every mutating BST operation in this chapter and the next.

Recursion insight: code *before* the recursive call happens "on the way down" (comparisons, choosing direction); code *after* happens "on the way up" (resetting links, updating counts) — new nodes are always attached at the bottom (at a null link), so trees tend to **grow outward**, not just downward.

### 3. Analysis — Propositions C, D, E
- **Proposition C**: search hits in a BST built from N random keys require **~2 ln N (≈1.39 lg N)** compares on average — derived via a recurrence nearly identical to quicksort's (Section 2.3 Prop. K), since a BST's root plays the same role as quicksort's first partitioning item.
- **Proposition D**: insertions and search misses cost about one more compare on average than search hits — same ~1.39 lg N order.
- **Proposition E**: all BST operations take time proportional to **tree height** in the worst case (every operation follows one or two root-to-leaf paths).
- The *average* height of a BST built from random keys is logarithmic (Robson 1979), approaching **2.99 lg N** for large N (Devroye) — so random insertion order gives good real-world performance even though worst case (e.g. sorted-order insertion, producing a tree that degenerates into a linked list, height N) remains O(N).
- Empirically: `FrequencyCounter` on `tale.txt` (length 8+) dropped from 484 compares/accesses per `put()` (BinarySearchST) to **13** (BST) — a dramatic real validation of the ~1.39 lg N prediction.

### 4. Order-based operations
- **min/max**: follow left (or right) links until null.
- **floor/ceiling**: recursive three-way logic — if `key` < root, floor must be in left subtree; if `key` > root, floor is in the right subtree *if a qualifying key exists there*, else the root itself is the floor.
- **select(k)** / **rank(key)**: both use the subtree size field `N`. `select`: compare `k` to the left subtree's size `t` — recurse left if `t > k`, return root if `t == k`, recurse right for rank `k-t-1` if `t < k`. `rank`: mirror logic, accumulating `1 + size(left)` when moving right.
- **Range queries / `keys(lo, hi)`**: a modified in-order traversal — recurse left only if `lo` could be there, enqueue the current key if it's in `[lo,hi]`, recurse right only if `hi` could be there. Cost proportional to **height + number of keys returned**.

### 5. Deletion — Hibbard deletion
- **`deleteMin()`**: follow left links to the node with no left child; replace it with its *right* child's link (an O(height) operation, no searching needed beyond the leftmost path).
- **`delete(key)`** for a node with two children (T. Hibbard, 1962): find the node `x`'s **successor** (`min(x.right)`), set a new node = that successor, give it `x`'s right subtree minus its own minimum (`deleteMin(x.right)`) and `x`'s whole left subtree, then let that replace `x`. For nodes with 0 or 1 children, deletion is trivial (return the one existing child, or null).
- **Known flaw**: the choice of successor over predecessor is arbitrary and asymmetric — repeated delete/insert cycles using always-the-successor tend to make the tree's left subtrees bushy and right subtrees shallow over time, provably pushing the average path length toward **√N** rather than staying logarithmic (Exercise 3.2.42) — a genuine, book-acknowledged defect in naive Hibbard deletion. The practical fix: randomly choose predecessor or successor each time.

### 6. Updated cost-comparison table

| Data structure | Worst search | Worst insert | Avg search hit | Avg insert | Ordered ops? |
|---|---|---|---|---|---|
| Unordered linked list | N | N | N/2 | N | No |
| Ordered array (binary search) | lg N | N | lg N | N/2 | Yes |
| BST | N | N | 1.39 lg N | 1.39 lg N | Yes |

BSTs are the first structure in the chapter to achieve near-logarithmic performance on **both** search and insert simultaneously (on average, for random-ish key orders) — the catch is the worst case remains linear, which motivates the next section (balanced BSTs, guaranteeing logarithmic height *always*).

### 7. Q&A highlights
- Recursive vs. nonrecursive BST code: recursive is easier to verify; nonrecursive is a bit faster (and avoids call-stack depth issues on unbalanced trees) — the book uses recursion throughout specifically to ease the transition into the more complex balanced-BST algorithms of 3.3.
- The node-count field (`N`) exists specifically to support `rank()`/`select()` in constant time per node — if you don't need those operations, you can drop the field. A naive recursive `size()` that counts nodes on every call would be a dangerous "simple-looking but O(N)" performance trap, echoing 3.1's warning.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| BST invariant | left subtree < node < right subtree, recursively, for every node |
| get/put pattern | recurse down comparing keys; new nodes attach at null links; reassign links on the way back up |
| Node count `N` | enables O(height) `rank()`/`select()` |
| Proposition C/D | ~1.39 lg N average compares for search hit / insert, for random key order |
| Proposition E | all ops cost O(height) worst case |
| Average height (random keys) | ~2.99 lg N (Robson/Devroye) |
| Worst-case height | N (e.g., inserting already-sorted keys) |
| Hibbard deletion | replace deleted 2-child node with its successor (min of right subtree); known asymmetry defect |

## Explain it simply (the Feynman test)
A BST is like a family tree built for guessing games: every person (node) has at most two "children" — everyone descended through the left line is "smaller" than them, everyone through the right line is "bigger." To find someone, you start at the top and ask "are you smaller or bigger than me?" at each stop, following the matching branch — just like the game "guess the number," except the tree remembers all the answers for you.

Inserting is simple because you play the same guessing game until you fall off the tree (hit an empty spot) — then you just attach the new person there. No one else needs to move. That's the entire reason insertion is cheap here but was expensive in a sorted array (where everyone else had to shuffle over to make room).

The catch: if you build this family tree by adding people in already-sorted order (e.g. always the "biggest so far"), everyone just hangs off one side in a single long line — you've accidentally built a plain linked list in disguise, and the guessing game stops being fast. Balanced trees (next section) are the fix: they actively keep the tree bushy no matter what order people join in.

## First-principles breakdown
**Claim: BSTs are good on average but can be bad in the worst case, and this isn't a bug — it's inherent to not actively rebalancing.**
1. *Plain statement*: a BST's speed depends entirely on how "bushy" vs "stringy" it happens to end up, and nothing in the basic algorithm controls that shape — it's purely a side effect of insertion order.
2. *Assumption this rests on*: that insertion order is effectively random (or at least not adversarial/monotonic) — true for many real workloads, false for a client who (perhaps unknowingly) inserts pre-sorted data.
3. *Ground truth*: a binary tree with N nodes has height at least ⌈log₂(N+1)⌉-1 (the minimum possible, achieved only when every level is full) and at most N-1 (a single chain) — the *algorithm* never actively steers toward the minimum, so which end of that range you land near is purely a function of luck (insertion order), not of anything the BST algorithm does to enforce balance.
4. *Rebuild*: since nothing in `put()` reshapes the tree — it only ever attaches new nodes at the bottom, never rotates or rebalances — a BST's height after N insertions is exactly the height that insertion order happened to produce, with no corrective mechanism. Good average-case behavior is therefore a property of *typical inputs*, not of the algorithm being inherently safe.
5. *Boundary*: whenever a client's insertion order is adversarial, already sorted, or otherwise highly structured (a very real possibility the book explicitly flags — "a sequence of operations that some client certainly might attempt"), the O(1.39 lg N) average-case guarantee simply does not apply, and performance silently degrades to O(N) per operation with no warning — exactly the scenario balanced BSTs are built to rule out entirely, regardless of insertion order.

## Visual representation

```mermaid
flowchart TD
    S["S"] --> E["E"]
    S --> X["X"]
    E --> A["A"]
    E --> R["R"]
    R --> H["H"]
    H --> M["M"]
```

```mermaid
flowchart LR
    Root["put(x, key, val)"] -->|key < x.key| Left["recurse left,\nx.left = result"]
    Root -->|key > x.key| Right["recurse right,\nx.right = result"]
    Root -->|key == x.key| Update["x.val = val"]
    Left --> Fix["x.N = size(left)+size(right)+1"]
    Right --> Fix
    Update --> Fix
```

## Worked example — built directly in your vault
Implemented and verified `Examples/BST.java` with `get`, `put`, `min`, `max`, `floor`, `select`, `rank`, `keys(lo,hi)`, `deleteMin`, and `delete` (Hibbard), plus `Examples/BSTDemo.java`, which builds the tree from `"S E A R C H E X A M P L E"`, prints the in-order traversal (confirming sorted output), checks `rank(select(i)) == i` for every `i`, and deletes a key to confirm the tree remains valid afterward.

## Real-world implementation guide
1. Use a plain BST only when you're confident key insertion order is close to random (or you control it) — e.g., keys derived from hashes or shuffled before insertion.
2. If insertion order could be adversarial or naturally sorted (timestamps, auto-incrementing IDs, user-supplied sorted data), use a *balanced* structure (`TreeMap`, covered via red-black trees in 3.3) instead — a plain BST is a known footgun here.
3. Drop the node-count field entirely if you never call `rank()`/`select()` — simpler code, same asymptotic search/insert performance.

Checklist:
- [ ] Audit any hand-rolled BST-like structure in your own code for whether insertion order could realistically be sorted or adversarial.
- [ ] Prefer a standard library's self-balancing implementation (`TreeMap`/`TreeSet` in Java) over a hand-rolled plain BST for anything production-facing.

## What the source doesn't tell you — community perspective (2024–2025)
- Java's `TreeMap`/`TreeSet` are red-black trees (3.3's topic), specifically *because* plain BSTs have this exact worst-case vulnerability — community Q&A on "why doesn't Java have a plain BST in the standard library" consistently points to this.
- The Hibbard deletion asymmetry problem described here is a well-documented, still-cited issue in textbooks and course notes; the "randomly choose predecessor or successor" fix is widely taught as the standard mitigation when a plain (non-self-balancing) BST's delete is unavoidable.

## Deeper commentary — how this applies to your setup specifically
If any code you maintain uses a hand-rolled tree structure (rare, but possible in performance-sensitive or embedded contexts), check its insertion-order assumptions against this section's worst-case warning before trusting its performance characteristics in production.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory.

## Practical / actionable takeaways
- [ ] Recognize the "reassign the recursive call's result back to the link" idiom — it's the backbone of nearly every mutating tree operation in this book.
- [ ] Remember that a BST's good performance is a property of *typical* insertion order, not a guarantee the algorithm itself enforces.
- [ ] If you ever implement Hibbard deletion yourself, randomize predecessor/successor choice to avoid the known asymmetry degradation.

## Questions / things to decide for your own vault
- Worth a cross-link from here to 3.3 specifically on "what balance guarantee actually fixes" once that note exists.

## Practice
- Exercises: [[Chapter 3.2 - Exercises]] · Answers: [[Chapter 3.2 - Exercises - Answers]]
- Quiz: [[Chapter 3.2 - Quiz]] · Answers: [[Chapter 3.2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 3.2 - First-Principles Assignments]] · Answers: [[Chapter 3.2 - First-Principles Assignments - Answers]]
- Flashcards: tagged `#flashcards/algorithms-4e/ch3-2` — see [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
None required beyond the book's own content for this section.

## Footnotes
No book endnotes correspond specifically to this section (J. Robson 1979 and L. Devroye's height results are cited inline in the text itself, not in back-matter endnotes).

## Claude's pick — what I'd flag as most important
- The "attach at the bottom, fix links on the way up" recursive idiom is the single most reusable pattern in this whole chapter.
- The worst-case-vs-average-case gap (N vs 1.39 lg N) is the entire reason the next section exists — understanding *why* a plain BST can degrade is more valuable than memorizing the balanced-tree algorithm that fixes it.
- Hibbard deletion's asymmetry is a great concrete example of "the obvious correct-looking algorithm has a subtle, provable long-run defect."

## Related
- Previous: [[Chapter 3.1 - Symbol Tables]]
- Next: [[Chapter 3.3 - Balanced Search Trees]]
- MOC: [[Algorithms, 4th Edition - MOC]]
