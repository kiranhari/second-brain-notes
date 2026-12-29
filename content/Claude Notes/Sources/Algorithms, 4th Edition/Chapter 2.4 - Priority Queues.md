---
title: "Chapter 2.4 — Priority Queues"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 2.4
tags: [book-notes, algorithms, java, sorting, data-structures]
status: done
---

# Chapter 2.4 — Priority Queues

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 2 "Sorting," Section 2.4 "Priority Queues," pp. 308–334.

> [!summary] One-line takeaway
> A priority queue (insert + remove-the-maximum) implemented as a binary heap — a complete, heap-ordered binary tree stored compactly in an array — guarantees logarithmic time for both operations, something no elementary array/list-based implementation can do, and the heap directly yields heapsort, the only sort in this book that's simultaneously time- and space-optimal.

## Why this matters
Priority queues are a foundational abstraction reused throughout the rest of the book — graph algorithms in Chapter 4 (Dijkstra's shortest paths, Prim's MST) and data compression in Chapter 5 both build directly on the heap-based implementation developed here.

## Direct quotes from the source
> [!quote] On the core API
> "An appropriate data type in such an environment supports two operations: remove the maximum and insert. Such a data type is called a priority queue."

> [!quote] On the heap-order invariant
> "A binary tree is heap-ordered if the key in each node is larger than or equal to the keys in that node's two children (if any)."

> [!quote] On the performance breakthrough
> "Where elementary implementations using an ordered array or an unordered array require linear time for one of the operations, a heap-based implementation provides a guarantee that both operations complete in logarithmic time. This improvement can make the difference between solving a problem and not being able to address it at all."

> [!quote] On heapsort's unique status
> "Heapsort is significant in the study of the complexity of sorting because it is the only method that we have seen that is optimal (within a constant factor) in its use of both time and space."

## The chapter in full (so you never need to go back to the source)

### 1. The priority queue API
Supports `insert()` and `delMax()` (remove and return the largest key); `MaxPQ<Key extends Comparable<Key>>` also has three constructors, `max()` (peek), `isEmpty()`, `size()`. A `MinPQ` variant just reverses the `less()` comparison. Generic typing (`Key extends Comparable<Key>`) avoids forcing clients to cast `delMax()`'s return value.

**Motivating client — `TopM`**: given a huge (possibly unbounded) input stream, find the M largest/smallest entries without sorting the whole stream or holding it all in memory. A `MinPQ` of capacity `M+1`: insert each new entry, and if size exceeds M, `delMin()` immediately — leaving exactly the M largest seen so far. Cost comparison table: a full sort costs `O(N log N)` time, `O(N)` space; an elementary PQ implementation costs `O(NM)` time, `O(M)` space; a heap-based PQ costs `O(N log M)` time, `O(M)` space — for huge N and small M, the heap-based approach is the only one that scales.

### 2. Elementary implementations — why none of them are good enough
Four starting points (unordered array, ordered array, unordered linked list, ordered linked list), reusing Section 1.3's stack/queue code:
- **Unordered array**: `insert` = push (O(1)); `delMax` = scan for max, swap to end, remove (O(N)) — the "lazy" approach, deferring all work until removal.
- **Ordered array**: `insert` shifts larger entries right to maintain order (O(N)); `delMax` = pop from the end (O(1)) — the "eager" approach, doing the work up front.
- Linked-list analogues mirror these tradeoffs.

Crucially: **every elementary implementation has at least one O(N) operation.** For stacks/queues, *all* operations were O(1); priority queues are fundamentally harder. The heap data structure (next) is what finally gets *both* operations to O(log N).

### 3. Binary heaps — definitions
**Heap order**: a binary tree is heap-ordered if every node's key is `>=` both its children's keys (equivalently, `<=` its parent's). **Proposition O**: the largest key in a heap-ordered tree is always at the root (by induction).

**Array representation**: store a **complete** binary tree (filled left-to-right, level by level, no gaps) in an array in level order, root at index 1 (index 0 unused for simpler arithmetic) — parent of node `k` is at `k/2`; children of node `k` are at `2k` and `2k+1`. No explicit pointers needed at all — just index arithmetic.

**Proposition P**: a complete binary tree of size N has height `⌊lg N⌋` — this is what makes logarithmic-time heap operations possible: any root-to-leaf path has at most `lg N` links.

### 4. The two core heap repair operations
Both operations maintain the heap-order invariant after a single local violation:
- **`swim(k)`**: used when a node's key has increased (or a new item was just appended) — if `a[k]` exceeds its parent, swap them and move `k` up (`k = k/2`); repeat until the parent is `>=` or the root is reached. ("A promising new manager gets promoted up the chain of command until reaching a higher-qualified boss.")
- **`sink(k)`**: used when a node's key has decreased (e.g., root replaced by something smaller) — find the larger of the two children; if the node is smaller than that child, swap and move `k` down (`k = j`); repeat until both children are smaller/equal or the bottom is reached. ("A new outside president gets demoted down the chain of command until reaching their true level of competence.")

### 5. insert() and delMax() via swim/sink
- **`insert(v)`**: append `v` at the end (`pq[++N] = v`), then `swim(N)` to restore order.
- **`delMax()`**: save `pq[1]` (the max) to return, swap it with the last item (`exch(1, N--)`), null out the vacated last slot ("avoid loitering" — the Section 1.3 concept reused here), then `sink(1)` to restore order.

**Proposition Q**: insert needs **at most 1 + lg N compares**; `delMax` needs **at most 2 lg N compares** (two compares per level on the sink path: one to find the larger child, one to decide whether to promote it). Both are logarithmic — the long-promised performance breakthrough over every elementary implementation.

**Multiway (d-ary) heaps**: generalizing to ternary or d-ary trees trades a shorter tree height (`log_d N`) against the higher per-node cost of finding the largest of `d` children — a real tradeoff depending on relative operation frequency, not a strict win.

**Array resizing** and amortized bounds work exactly as in Section 1.3's resizing-array stack. **Immutability of keys** is assumed (client code must not mutate a key already in the heap, or the invariant breaks) — not enforced in code, by deliberate design choice (enforcement would complicate code and hurt performance).

### 6. Index priority queues
When clients need to refer to *already-queued* items (e.g., decrease a specific item's priority), associate each item with a unique integer index. `IndexMinPQ<Item>` API adds `change(k, item)`, `contains(k)`, `delete(k)`, `minIndex()`, alongside the usual operations — all still **O(log N)**, `contains`/`min`/`minIndex` are **O(1)** (Proposition Q, continued). Implementation (Exercise 2.4.33/34, given as a worked solution) tracks three parallel arrays: `pq[]` (heap of indices), `qp[]` (inverse permutation — `qp[i]` = position of index `i` in `pq[]`), `keys[]` (actual key values by index). This is the data structure later reused for Dijkstra's/Prim's algorithms in Chapter 4.

**Multiway merge client (`Multiway`)**: merges N already-sorted input streams into one sorted output using an `IndexMinPQ<String>` — insert the next string from each stream (indexed by stream number), repeatedly `delMin()` and refill from that stream, until all streams are exhausted. This scales to arbitrarily long streams without ever holding more than N items in memory at once.

### 7. Heapsort
Any priority queue yields a sort: insert everything, then repeatedly remove. Using an unordered array as the PQ gives selection sort; an ordered array gives insertion sort; **a heap gives an entirely different algorithm: heapsort.**

Two phases, both built on `sink()`, done **in-place within the array itself** (no separate priority-queue object, no extra space):
1. **Heap construction**: naively, inserting items one at a time (left to right with `swim()`) costs `O(N log N)`. The clever alternative: scan **right to left** from the halfway point (`N/2` down to 1), calling `sink()` at each position — every position is the root of some small subheap, and if both children are already heaps, `sink()`-ing the parent makes the whole subtree a heap (inductive construction, skipping trivial size-1 subheaps at the bottom).
2. **Sortdown**: repeatedly swap the root (current max) with the last remaining heap element, shrink the heap by one, and `sink()` the new root to restore order — producing the sorted array in decreasing order from the back, "a mirror image of selection sort... but using far fewer compares."

**Proposition R**: sink-based heap construction uses **fewer than 2N compares and fewer than N exchanges** — because most subheaps processed are small (e.g., for 127 elements: 32 heaps of size 3, 16 of size 7, 8 of size 15, ..., 1 of size 127 — the sizes shrink geometrically, so total work stays linear, not `N log N`).

**Proposition S**: full heapsort uses **fewer than 2N lg N + 2N compares** (and about half that many exchanges) — the `2N` from construction (Proposition R) plus `2N lg N` from `N` sortdown steps each costing at most `2 lg N` compares (Proposition Q).

Invented by J.W.J. Williams in 1964, refined by R.W. Floyd the same year. The reference implementation is deliberately written **outside** the `MaxPQ` API (directly manipulating the array with `sink`/`exch`) — just 8 lines each for `sort()` and `sink()` — to highlight both its simplicity and its in-place property.

**Floyd's optimization (sink-to-the-bottom-then-swim)**: during sortdown, most displaced items sink almost all the way to the bottom anyway — skip the "is it in place yet" check on the way down (always promote the larger child), reach the bottom, then swim back up to the correct position. This halves the asymptotic compare count (close to mergesort's count for random arrays) — useful specifically when compares themselves are expensive (e.g., long string keys), since it trades fewer compares for extra bookkeeping.

### 8. Heapsort's place in the complexity landscape, and its real-world caveat
Heapsort is **the only sorting method in the book that is simultaneously time- and space-optimal**: guaranteed `~2N lg N` compares *and* constant extra space, in the worst case — a genuinely unique combination among everything covered so far (mergesort: optimal compares, not space; quicksort: great typical-case, not worst-case-guaranteed). This makes it attractive for memory-constrained contexts (embedded systems, low-cost devices) where its simplicity (a few dozen lines, even in machine code) is also a selling point.

**But it's rarely used in practice on modern systems** for one specific reason: **poor cache performance.** Heap operations routinely compare/swap array entries that are far apart (parent/child relationships span large index jumps for large N), unlike quicksort, mergesort, or shellsort, which mostly compare *nearby* entries — so heapsort suffers far more cache misses on modern memory hierarchies, despite winning on the compare-count/space tradeoff in theory.

### 9. Q&A highlights
- Why not just sort and iterate? For `TopM`/`Multiway`-style problems, the dataset may be too large to sort or even hold in memory at once — a small priority queue solves what a full sort structurally cannot.
- The index-0 slot is deliberately left unused purely to simplify the parent/child arithmetic (`k/2`, `2k`, `2k+1`) — a 0-based scheme is possible but less convenient, and the unused slot can double as a sentinel in some heap applications.
- Building a heap via `sink()`-based bottom-up construction (rather than repeated `insert`) is ~20% faster and needs half the code (no `swim()` at all) for a sort implementation — "the difficulty of understanding an algorithm has not necessarily much to do with its simplicity, or its efficiency," a reminder that counterintuitive implementations can still be the right choice.

## Core concepts (quick-scan version)

| Implementation | insert | remove max |
|---|---|---|
| Unordered array/list | O(1) | O(N) |
| Ordered array/list | O(N) | O(1) |
| Binary heap | O(log N) | O(log N) |

| Fact | Value |
|---|---|
| Height of a complete binary tree of size N | ⌊lg N⌋ (Proposition P) |
| insert compares (heap) | ≤ 1 + lg N (Proposition Q) |
| delMax compares (heap) | ≤ 2 lg N (Proposition Q) |
| Heap construction compares | < 2N (Proposition R) |
| Full heapsort compares | < 2N lg N + 2N (Proposition S) |
| Heapsort's unique property | Only sort here optimal in BOTH time and space |
| Heapsort's real-world weakness | Poor cache locality (far-apart comparisons) |

## Explain it simply (the Feynman test)
A binary heap is like a strict corporate org chart drawn as a pyramid: every manager must have a bigger "key" (say, seniority) than both of their direct reports, all the way up to the CEO at the very top — but siblings and cousins at the same level can be in any relative order. Because the biggest value is *always* guaranteed to be the one at the very top, finding the max is instant — you just look at the top of the pyramid.

`swim()` is what happens when a new hire turns out to be more senior than their new boss: they get swapped upward, repeatedly, until they land under someone who's actually more senior than them. `sink()` is the reverse: when the CEO retires and gets replaced by an unproven outsider, that outsider gets challenged by their most senior subordinate — if beaten, they swap and the outsider drops a level, repeating until they finally land somewhere they're actually more senior than everyone below them.

Heapsort is sneaky: first it rearranges the whole array into one giant such pyramid (which looks nothing like "sorted" yet — big values end up clustered near the front!), then it repeatedly plucks the current top value off, puts it in its final resting spot at the back, and lets the next-biggest value bubble back up to the top — repeating until nothing is left.

## First-principles breakdown
**Claim: heapsort is the only method covered that's optimal in BOTH time and space, yet is rarely used in practice.**
1. *Plain claim*: heapsort provably can't be beaten (by more than a constant factor) on *either* of two separate resource measures at once, and yet real systems mostly avoid it anyway.
2. *Fundamentals*: "optimal" here is specifically about **asymptotic compare count** (`~N lg N`, matching the Proposition I lower bound from Section 2.2) and **asymptotic extra space** (`O(1)`, no auxiliary array needed) — two formal measures that say nothing at all about the *physical* cost of each individual memory access on real hardware.
3. *Not contradictory, just incomplete*: Big-O analysis assumes every array access costs the same fixed unit of work — but real computers have memory hierarchies (cache vs. RAM) where accessing a *nearby* value is dramatically cheaper than accessing a *far-away* one, a cost difference the asymptotic model doesn't capture at all.
4. *Rebuild*: heap operations structurally *require* comparing/swapping parent-child pairs whose array indices are often far apart (especially near the top of a large heap), which means poor *locality of reference* — lots of cache misses — even though the *number* of operations is asymptotically optimal; quicksort and mergesort, by contrast, mostly touch array entries that are physically close together, so they pay a much smaller "real hardware tax" per operation despite doing more total operations in some cases.
5. *Hidden boundary*: this is exactly why "asymptotically optimal" is never the whole story for choosing a real-world algorithm — the model of computation matters (just like the compare-based vs. not-compare-based distinction from Section 2.2/2.3), and here the gap is between an idealized "every access costs 1 unit" model and the actual multi-tier-memory reality of physical computers. Heapsort remains genuinely valuable specifically where that gap doesn't matter — tiny/embedded systems with simple flat memory, or anywhere the `O(1)` space guarantee itself is the binding constraint.

## Visual representation

```mermaid
flowchart TD
    R["pq[1] (root, largest)"] --> L["pq[2]"]
    R --> Rr["pq[3]"]
    L --> L1["pq[4]"]
    L --> L2["pq[5]"]
    Rr --> R1["pq[6]"]
    Rr --> R2["pq[7]"]
```
A heap's array-as-tree mapping: parent of `k` is `k/2`; children of `k` are `2k` and `2k+1`.

```mermaid
flowchart LR
    A["insert: append at pq[++N]"] --> B["swim(N): bubble up while bigger than parent"]
    C["delMax: save pq[1], move pq[N] to pq[1], N--"] --> D["sink(1): bubble down while smaller than a child"]
```

```mermaid
flowchart TD
    A["Phase 1: Heap construction\nsink() from N/2 down to 1"] --> B["Phase 2: Sortdown\nswap root with last, shrink, sink(1), repeat"]
    B --> C(["sorted array, in place"])
```

## Worked example — built directly in your vault
Implemented, compiled, and verified in `Examples/`:
- `MaxPQ.java` — heap-based priority queue (Algorithm 2.6): `insert`, `delMax`, `swim`, `sink`.
- `Heap.java` — standalone in-place heapsort (Algorithm 2.7): bottom-up heap construction + sortdown, operating directly on the array via `sink()`.
- `HeapDemo.java` — exercises `MaxPQ` with a sequence of inserts/`delMax` calls to confirm max-first removal order, and runs `Heap.sort()` on a random array, asserting `isSorted()`.

```bash
javac MaxPQ.java Heap.java HeapDemo.java StdOut.java StdRandom.java
java HeapDemo
```
Verified: `MaxPQ` returns items in strictly decreasing order across repeated `delMax()` calls, and `Heap.sort()` produces a correctly sorted array.

## Real-world implementation guide
1. Reach for a priority queue (not a full sort) whenever you only ever need the current best/worst item, or the top-M items from a stream too large to sort or store fully — this is exactly the `TopM` pattern, directly applicable to things like "top 10 highest-latency requests in a log stream" or "k nearest neighbors."
2. If you need to *update* an already-queued item's priority (not just insert/remove), you need an index priority queue, not a plain one — this is the right tool whenever "decrease-key" style operations come up (classically, in Dijkstra's algorithm, covered in Chapter 4).
3. Don't reach for a hand-rolled heapsort in ordinary application code — Java's `PriorityQueue<E>` class already implements this section's binary heap directly; use it rather than reimplementing `MaxPQ`/`sink`/`swim` yourself, unless you specifically need the in-place, zero-allocation property heapsort uniquely offers.

Checklist:
- [ ] Identify any place in your own code currently sorting a whole collection just to read off the top few results — replace with a bounded priority queue (`TopM` pattern).
- [ ] If you need "update an item's priority after it's queued," confirm whether your language's built-in priority queue supports this (Java's standard `PriorityQueue` notably does **not** support efficient decrease-key — you'd need the `IndexMinPQ` pattern or a wrapper).
- [ ] Run `Examples/HeapDemo.java` and compare its printed `delMax()` sequence against a plain sort of the same input, to directly see the priority queue producing the same ordering without ever fully sorting the underlying array.

## What the source doesn't tell you — community perspective (2024–2025)
- **Java's `java.util.PriorityQueue`** is a direct, production implementation of exactly this section's binary heap (unbounded, resizing array, `O(log n)` insert/poll) — but it explicitly does *not* support efficient priority updates for existing elements; common community guidance (Stack Overflow, java docs) is to remove-and-reinsert, or to implement a custom indexed heap (exactly this section's `IndexMinPQ`) when decrease-key operations are frequent.
- **Fibonacci heaps** (not covered in this book) offer amortized O(1) insert and decrease-key, which matters asymptotically for some graph algorithms (notably improving Dijkstra's/Prim's asymptotic bounds) — but they're complex to implement and carry high constant factors, so binary heaps remain the overwhelmingly common practical choice; this is a good example of a theoretically superior data structure that real-world codebases mostly skip for exactly the practicality reasons this section's Chapter 2.3 Q&A raised about median-finding.
- **Cache-friendly heap variants** (e.g., d-ary heaps tuned to cache-line size, or van Emde Boas-layout heaps) are an active area of systems-level optimization specifically targeting the cache-miss weakness this section flags — worth knowing this is a recognized, still-researched tradeoff, not a dead end.

## Deeper commentary — how this applies to your setup specifically
For most day-to-day engineering work, the actionable takeaway is simply: use your language's built-in priority queue for "give me the current best item" problems rather than maintaining a sorted collection — and recognize the specific signal ("I need to change an already-queued item's priority") that tells you you've outgrown the basic API and need an indexed variant.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above.

## Practical / actionable takeaways
- [ ] Reach for a priority queue, not a full sort, for "top-M from a stream" problems.
- [ ] Remember binary heaps give O(log N) insert AND remove-max — no elementary structure does both.
- [ ] Use an index priority queue specifically when you need to update an already-queued item's priority.
- [ ] Recognize heapsort's niche: optimal time+space in theory, but poor cache locality makes it a rare practical choice outside memory-constrained contexts.

## Questions / things to decide for your own vault
- Do you want a dedicated note comparing Mergesort / Quicksort / Heapsort side by side (time, space, stability, cache behavior, in-place-ness) now that all three have been covered?

## Practice
- Exercises: [[Chapter 2.4 - Exercises]] · Answers: [[Chapter 2.4 - Exercises - Answers]]
- Quiz: [[Chapter 2.4 - Quiz]] · Answers: [[Chapter 2.4 - Quiz - Answers]]
- First-principles assignments: [[Chapter 2.4 - First-Principles Assignments]] · Answers: [[Chapter 2.4 - First-Principles Assignments - Answers]]
- Flashcards: tagged `#flashcards/algorithms-4e/ch2-4` — see [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
No external sources were required beyond the book's own text and verified runnable code.

## Footnotes
No numbered endnotes in the book's back matter correspond specifically to this section.

## Claude's pick — what I'd flag as most important
- The heap's array-as-complete-tree representation (no pointers, pure index arithmetic) is a genuinely elegant trick worth remembering any time you need a compact tree structure.
- Heapsort's dual optimality (time + space) paired with its real-world cache-performance weakness is one of the best illustrations in the whole book of why asymptotic analysis alone doesn't determine practical algorithm choice.
- The index priority queue pattern (three parallel arrays: `pq`, `qp`, `keys`) is worth remembering concretely, since it directly reappears for Dijkstra's and Prim's algorithms later in the book.

## Related
- Previous: [[Chapter 2.3 - Quicksort]]
- Next: [[Chapter 2.5 - Applications]]
- MOC: [[Algorithms, 4th Edition - MOC]]
