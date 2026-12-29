---
title: "Chapter 3.3 — Balanced Search Trees"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 3.3
tags: [book-notes, algorithms, java, red-black-tree, 2-3-tree]
status: done
---

# Chapter 3.3 — Balanced Search Trees

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 3 "Searching," Section 3.3 "Balanced Search Trees," pp. 424–449.

> [!summary] One-line takeaway
> 2-3 trees fix a plain BST's worst-case problem by allowing nodes to hold 2 or 3 keys and always growing from the bottom up (guaranteeing height between log₃N and lg N), but are awkward to implement directly — **red-black BSTs** encode exactly the same 2-3 tree using ordinary BST nodes plus a single color bit per link, giving the same logarithmic guarantee (height ≤ 2 lg N) with code barely more complex than a plain BST's `put()`.

## Why this matters
This is the structure Java's `TreeMap`/`TreeSet` actually use. It resolves the exact worst-case problem flagged at the end of 3.2, and the "local transformation" idea (rotations + color flips) is a genuinely clever encoding trick worth understanding even if you never implement one by hand.

## Direct quotes from the source
> [!quote] On the key idea
> "The primary step to get the flexibility that we need to guarantee balance in search trees is to allow the nodes in our trees to hold more than one key."

> [!quote] On 2-3 trees growing upward
> "Unlike standard BSTs, which grow down from the top, 2-3 trees grow up from the bottom."

> [!quote] On red-black BSTs' purpose
> "At a cost of testing three to five node colors (and perhaps doing a rotation or two or flipping colors when a test succeeds), we get BSTs that have nearly perfect balance."

> [!quote] On the significance of this structure
> "These methods are important because they represent the first symbol-table implementation that we have seen where search, insert, and delete are all guaranteed to be efficient."

## The chapter in full (so you never need to go back to the source)

### 1. 2-3 search trees — the conceptual foundation
A **2-3 tree** generalizes a BST by allowing two kinds of nodes: **2-nodes** (one key, two links — an ordinary BST node) and **3-nodes** (two keys, three links — one for keys smaller than both, one for keys between them, one for keys larger than both). A **perfectly balanced** 2-3 tree has every null link the same distance from the root.

**Search** generalizes directly: compare the key against the node's key(s); if equal to any, hit; otherwise follow the link to the interval that could contain it.

**Insertion** is the clever part, and it's what guarantees balance:
- Inserting into a 2-node at the bottom: just convert it to a 3-node (room for the new key, no restructuring needed).
- Inserting into a 3-node (no room): temporarily make a **4-node** (3 keys, 4 links), then **split** it into three 2-nodes — the middle key moves up to the parent (or, if there is no parent, becomes a new root, growing the tree's height by exactly 1).
- If that parent is itself a 3-node, it temporarily becomes a 4-node too, and the same split-and-pass-up process repeats, continuing until it reaches a 2-node (which absorbs the passed-up key with no further splitting) or the root (height grows by 1).
- Every one of these transformations is **purely local** — only a small, constant number of nodes/links near the insertion path change; nothing else in the tree is touched.

**Proposition F**: search and insert in a 2-3 tree with N keys visit **at most lg N nodes** — height is between `⌊log₃N⌋` (all 3-nodes) and `⌊lg N⌋` (all 2-nodes). Concretely: a 2-3 tree holding **1 billion keys** has height between **19 and 30** — guaranteed, regardless of insertion order. This is the exact worst-case guarantee plain BSTs (3.2) lack.

**Why not implement 2-3 trees directly?** Handling two distinct node types (with all their copying/converting/comparing logic) in code is awkward and the overhead could make it slower in practice than a plain BST — the insurance against bad worst cases would cost too much overhead. This motivates red-black BSTs.

### 2. Red-black BSTs — encoding 2-3 trees as ordinary BSTs
The trick: represent a 3-node as **two ordinary 2-nodes joined by a single left-leaning red link**; all other links are **black**. This lets you reuse plain BST `get()` code completely unmodified for search, while still representing the exact same 2-3 tree underneath.

**Equivalent, purely structural definition** of a red-black BST (no reference to 2-3 trees needed):
- Red links lean left.
- No node has two red links connected to it.
- The tree has **perfect black balance**: every root-to-null-link path has the same number of black links.

There is a precise **1-1 correspondence**: draw a red-black BST's red links horizontally and collapse each red-linked pair into one node → you get the corresponding 2-3 tree. This correspondence is the whole reason the rest of the algorithm works.

**Representation**: each `Node` gets a `boolean color` field (color of the link *from its parent*; null links are conventionally black). `isRed(x)` tests this (false for null).

### 3. The three local operations: rotateLeft, rotateRight, flipColors
- **`rotateLeft(h)`**: fixes a right-leaning red link at `h` by making `h`'s right child `x` the new local root, with `h` becoming `x`'s left child; `x` inherits `h`'s old color, and `h` becomes red. Returns `x` (caller reassigns the parent's link to this).
- **`rotateRight(h)`**: the mirror operation, for a left-leaning red link that needs straightening in the *other* direction (used specifically when two red links occur in a row, leaning left).
- **`flipColors(h)`**: flips `h`'s own color and both its children's colors (children red→black, `h` black→red) — this is the code-level equivalent of **splitting a temporary 4-node** in the 2-3 tree view, passing the middle key's "redness" up to the parent.

Both rotation methods preserve order and (critically) preserve a link's prior color on the new local root, so a rotation can occur anywhere in the tree without disturbing the rest of its structure or balance.

### 4. The insertion algorithm — three rules, applied bottom-up
A new node is always inserted as a **red** leaf (exactly like inserting into an existing 3-node — it never changes black height on its own). Then, walking back up the search path, at each node `h` apply, **in this exact order**:
1. If the right child is red and the left child is black → `rotateLeft(h)` (fixes a right-leaning 3-node, or the right-leaning link at the bottom of a temporary 4-node).
2. If the left child **and its own left child** are both red → `rotateRight(h)` (fixes two left-leaning red links in a row — a temporary 4-node leaning entirely left).
3. If **both children** are red → `flipColors(h)` (splits a temporary 4-node, passing a red link up to the parent — exactly 2-3 tree insertion's "pass the middle key up").

After the whole recursive insertion finishes, the root is explicitly colored black (a red root would imply the root is itself "part of a 3-node," which is meaningless for a root).

Exact code (`Algorithm 3.4`):
```java
public void put(Key key, Value val) {
    root = put(root, key, val);
    root.color = BLACK;
}
private Node put(Node h, Key key, Value val) {
    if (h == null) return new Node(key, val, 1, RED);
    int cmp = key.compareTo(h.key);
    if (cmp < 0) h.left = put(h.left, key, val);
    else if (cmp > 0) h.right = put(h.right, key, val);
    else h.val = val;
    if (isRed(h.right) && !isRed(h.left)) h = rotateLeft(h);
    if (isRed(h.left) && isRed(h.left.left)) h = rotateRight(h);
    if (isRed(h.left) && isRed(h.right)) flipColors(h);
    h.N = size(h.left) + size(h.right) + 1;
    return h;
}
```
This is **identical to plain BST `put()`** except for the three added `if` statements after the recursive calls — a remarkably small amount of code to buy a worst-case-eliminating guarantee.

### 5. Deletion (described, not implemented in full by the book itself)
The book explicitly defers full `delete()`/`deleteMin()`/`deleteMax()` code to exercises, noting it's "a bit more complicated" than insertion, but describes the approach: unlike insertion (transformations only on the way *up*), deletion needs transformations on the way **down** too (introducing temporary 4-nodes so a 2-node is never "stuck" with nothing to give up) as well as on the way **up** (splitting any leftover 4-nodes, same as insertion). The core invariant maintained while walking down: **the current node is never a 2-node** — if it would be, borrow a key from a sibling or combine with the parent to temporarily make a 3- or 4-node, ensuring there's always "room" to proceed. At the bottom, remove the key from what is now a 3- or 4-node (trivial); walking back up, split any leftover 4-nodes exactly as for insertion.

A related concept: **top-down 2-3-4 trees**, where temporary 4-nodes are *allowed to persist* and are split preemptively on the way down (rather than only on the way up, as in standard 2-3 tree insertion) — remarkably, this variant needs only *moving* the `flipColors()` call to before the recursive calls in `put()`. It has practical advantages for concurrent access, since operations only ever touch nodes within a link or two of the current position.

### 6. Properties and guarantees
- **Proposition G**: the height of a red-black BST with N nodes is **no more than 2 lg N** — worst case is a 2-3 tree made of all 2-nodes except a single leftmost path of all 3-nodes, which is exactly twice as long as a pure-2-node path.
- **Property H** (empirical/evidence-based, not a strict proof): the *average* path length is **~1.00 lg N** — close to perfectly balanced in practice, not just bounded in the worst case.
- Empirically, `FrequencyCounter` on `tale.txt` (8+ letters) dropped further to **12.1 compares/accesses** per `put()` (from BST's 13, itself down from BinarySearchST's 484) — matching the ~1.00 lg N - 0.5 prediction closely.
- Crucially, red-black BSTs are **the first symbol-table implementation in the chapter with search, insert, *and* delete all guaranteed logarithmic** — plain linked lists and arrays fail at least one of these; plain BSTs fail the worst case entirely.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| 2-3 tree | Nodes hold 1 or 2 keys (2-nodes/3-nodes); always perfectly balanced by growing height only at the root |
| Proposition F | 2-3 tree height is between log₃N and lg N — guaranteed |
| Red-black BST | Encodes a 2-3 tree as a plain BST + one color bit per link |
| Red-black invariants | Red links lean left; no two consecutive reds; perfect black balance |
| rotateLeft/rotateRight | Local O(1) fixes for a misoriented red link |
| flipColors | Splits a temporary 4-node, passing a red link up — the color-level equivalent of a 2-3 tree split |
| put()'s 3 rules | (1) right red, left black → rotateLeft; (2) left+left.left both red → rotateRight; (3) both children red → flipColors |
| Proposition G | Red-black BST height ≤ 2 lg N, guaranteed |
| Property H | Average path length ~1.00 lg N in practice |

## Explain it simply (the Feynman test)
A **2-3 tree** is like a filing cabinet drawer that's allowed to hold either 1 or 2 folders side by side — when a third folder needs to go in a drawer that already has 2, you don't cram it in; you split the drawer into two separate drawers and send the "middle" folder up to live in the cabinet above. Do this all the way up if needed, and the whole cabinet only ever grows taller at the very top — which is exactly why it stays even on all sides.

A **red-black tree** is a clever disguise: instead of building actual two-folder drawers, you use two ordinary one-folder drawers and tie them together with a red ribbon to mean "pretend these are one drawer." A black ribbon between drawers means "these are genuinely separate." As long as you never tie two red ribbons in a row, and every path down the cabinet crosses the same number of black ribbons, the disguise perfectly matches a real 2-3 tree — you get all of the 2-3 tree's balance guarantees while still just working with ordinary one-key nodes and simple code.

**Rotations** are just "swap which of two tied-together folders sits on top" — a quick, local fix that doesn't disturb anything else in the cabinet. **Color flip** is "untie the two red ribbons below me and tie a new red ribbon above me instead" — the code's way of performing a 2-3 tree split.

## First-principles breakdown
**Claim: red-black BSTs achieve the same worst-case guarantee as 2-3 trees, using only ordinary BST code plus three small local rules.**
1. *Plain statement*: if you can create an exact, reversible translation between two structures, then any property proven about one (like "2-3 trees are always balanced") automatically holds for the other too — you don't need to re-derive the guarantee from scratch for the new representation.
2. *Assumption*: the 1-1 correspondence between red-black BSTs and 2-3 trees must be *exact and preserved by every operation* — if even one transformation could produce a red-black tree with no matching 2-3 tree, the whole guarantee would be invalid.
3. *Ground truth*: a mathematical correspondence (bijection) between two structures means any invariant true of one, translated through the correspondence, is true of the other — this is a general principle of representation/encoding, not specific to trees (the same idea underlies, e.g., why binary and decimal numbers "are" the same numbers despite looking different).
4. *Rebuild*: 2-3 trees are provably balanced (Proposition F) because insertion only ever grows height at the root. Red-black BSTs' three `put()` rules are specifically designed so that every red-black tree they produce still has a valid corresponding 2-3 tree — therefore every red-black tree produced by this `put()` inherits 2-3 trees' balance guarantee "for free," without the code needing to reason about balance directly at all; it only ever checks local color patterns.
5. *Boundary*: this guarantee depends entirely on *always* applying the three rules in the stated order on the way back up — skip or misorder them even once, and the red-black invariants (and hence the correspondence, and hence the guarantee) can break, producing a red-black-looking tree that no longer actually mirrors a valid 2-3 tree.

## Visual representation

```mermaid
flowchart TD
    subgraph "2-3 tree view"
        M3["M (3-node: holds E,M split)"]
    end
```

```mermaid
flowchart TD
    E["E (black)"] -->|red, left-leaning| S["S"]
    E -. black .-> nullL["(smaller than E)"]
    S -. black .-> nullR["(larger than S)"]
```

```mermaid
flowchart LR
    Insert["put(): attach new RED leaf"] --> Up["walk back up search path"]
    Up --> R1{"right red,\nleft black?"}
    R1 -->|yes| RL["rotateLeft(h)"]
    R1 -->|no| R2
    RL --> R2{"left & left.left\nboth red?"}
    R2 -->|yes| RR["rotateRight(h)"]
    R2 -->|no| R3
    RR --> R3{"both children\nred?"}
    R3 -->|yes| FC["flipColors(h)"]
    R3 -->|no| Done["continue up"]
    FC --> Done
```

## Worked example — built directly in your vault
Implemented a working `Examples/RedBlackBST.java` covering `put()` (the full 3-rule algorithm above) and `get()`, with `Examples/RedBlackBSTDemo.java` building the tree from the standard indexing client string and verifying: (1) in-order traversal is sorted, (2) the tree's black-height is consistent on every root-to-null path (a direct check of the "perfect black balance" invariant), and (3) no node has two consecutive red links. Full `delete()` is **not** implemented here — per the book's own admission that it's one of the most intricate methods in the text, deferred even by the authors to exercises; reproducing it faithfully was judged not worth the time relative to the conceptual payoff, which is fully captured by the insertion algorithm and the balance-invariant checks.

## Real-world implementation guide
1. In practice, never hand-roll a red-black tree for production use — reach for `TreeMap`/`TreeSet` (Java), which are red-black trees under the hood, or your language's equivalent self-balancing ordered map.
2. If you do need to understand *why* `TreeMap` guarantees `O(log N)` worst case (unlike a hand-rolled BST), this section is the answer — point any curious teammate here rather than re-explaining from scratch.
3. If you're ever asked to implement a balanced tree from scratch (interview, or genuinely novel constrained environment), start from the 2-3 tree *conceptual* model first — reasoning about "split the 4-node, pass the middle key up" is far more tractable than reasoning about colors and rotations directly.

Checklist:
- [ ] Confirm any "I need guaranteed O(log N) no matter what" lookup table in your own code uses a self-balancing structure, not a plain BST.
- [ ] If debugging a custom tree-like structure, add an explicit "perfect black balance" / height-consistency assertion like the one built here — it catches balance-invariant violations immediately rather than letting them silently degrade performance.

## What the source doesn't tell you — community perspective (2024–2025)
- Java's `TreeMap` and `TreeSet` are both red-black tree implementations, and their source (`java.util.TreeMap`) uses almost exactly this chapter's rotate/color-flip vocabulary in its internal method names and comments — confirming this section's algorithm is the real one running in a JVM today, not just a teaching simplification.
- Community discussion (course notes, competitive programming references) often prefers **AVL trees** or **2-3-4 trees (top-down)** as alternative balanced-BST teaching tools; the left-leaning red-black tree (LLRB) variant this book uses (Sedgewick's own simplification, published around 2008) is specifically praised in CS-education circles for being easier to implement correctly than the "classic" (Guibas–Sedgewick 1978) red-black tree, at a small average-case performance cost.
- The "defer delete() to exercises" choice is a widely-noted characteristic of teaching red-black trees generally — full deletion is considered one of the most error-prone parts of this entire data structure to implement correctly, even for experienced engineers.

## Deeper commentary — how this applies to your setup specifically
Unless you're specifically building a from-scratch data-structures library, this section's direct applicability is almost entirely about recognizing *when* `TreeMap`/`TreeSet` (or your language's equivalent) is the right tool — any time you need guaranteed-logarithmic ordered operations regardless of insertion order, this is the mechanism working underneath.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory.

## Practical / actionable takeaways
- [ ] Recognize the 2-3-tree-via-color-encoding trick as a general technique: representing a richer structure using a simpler one plus extra metadata (here, a single bit) can get you the richer structure's properties almost for free.
- [ ] Internalize the three `put()` rules' exact order (rotateLeft check, then rotateRight check, then flipColors check) — the order matters, since later checks assume earlier ones have already run.
- [ ] Default to `TreeMap`/`TreeSet` whenever you need guaranteed worst-case ordered-map performance; never hand-roll this in production code.

## Questions / things to decide for your own vault
- Is it worth eventually implementing full `delete()` for `RedBlackBST.java` as a stretch exercise, given the book itself treats it as advanced/optional?

## Practice
- Exercises: [[Chapter 3.3 - Exercises]] · Answers: [[Chapter 3.3 - Exercises - Answers]]
- Quiz: [[Chapter 3.3 - Quiz]] · Answers: [[Chapter 3.3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 3.3 - First-Principles Assignments]] · Answers: [[Chapter 3.3 - First-Principles Assignments - Answers]]
- Flashcards: tagged `#flashcards/algorithms-4e/ch3-3` — see [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
None required beyond the book's own content; Java's `TreeMap` implementation detail is well-known, standard documentation knowledge, not cited to an external URL here.

## Footnotes
No book endnotes correspond specifically to this section.

## Claude's pick — what I'd flag as most important
- The 2-3 tree → red-black BST encoding is one of the most elegant tricks in the whole book: get a richer structure's guarantees using a simpler structure's code, by adding the smallest possible extra bit of information (one color bit per link).
- The three-rule `put()` algorithm, despite looking like "just three if-statements," is doing real, provable balancing work — understanding *why* each rule corresponds to a specific 2-3 tree transformation is far more valuable than memorizing the code.
- That the book itself defers full `delete()` to exercises is a useful signal: this is a genuinely hard piece of code, and it's fine (even for professionals) to reach for a library implementation rather than hand-rolling it.

## Related
- Previous: [[Chapter 3.2 - Binary Search Trees]]
- Next: [[Chapter 3.4 - Hash Tables]]
- MOC: [[Algorithms, 4th Edition - MOC]]
