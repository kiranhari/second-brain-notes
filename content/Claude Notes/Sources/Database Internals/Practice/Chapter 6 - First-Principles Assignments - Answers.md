---
title: "Chapter 6 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 6 — First-Principles Assignments — Answers

Model answers for [[Claude Notes/Sources/Database Internals/Practice/Chapter 6 - First-Principles Assignments]].

### Assignment 1 — Copy-on-write's space/CPU-for-simplicity trade
1. **Restate:** paying a bounded, height-proportional overhead on every write buys completely synchronization-free reads.
2. **Assumption:** that tree height stays small (B-Trees are shallow by design) and that reads vastly outnumber writes in the target workload, or at least that read-path simplicity is worth more than write-path overhead for this system.
3. **Ground truths:** B-Tree height is logarithmic in the number of keys (established back in Chapter 2) — so the number of pages that must be copied on any single update (root-to-leaf path) stays small even for very large trees; copying a handful of fixed-size pages is a bounded, predictable cost, unlike, say, copying an entire dataset.
4. **Rebuild:** since the copy cost scales with tree *height* (small, bounded, logarithmic) rather than tree *size* (large, unbounded), and the benefit (zero-synchronization reads) applies to every single read regardless of how many there are, the trade gets more favorable the more read-heavy and the larger the dataset — exactly the profile many real workloads have.
5. **Boundary:** a write-heavy workload with very large pages (making each page copy expensive) and very few concurrent readers (making the "readers need no synchronization" benefit much less valuable, since there's little reader contention to avoid in the first place) would make this trade poor — you'd be paying a real, repeated copying cost for a concurrency benefit that barely matters when there's hardly any concurrent reading happening anyway.

### Assignment 2 — Bw-Trees relocate rather than eliminate concurrency cost
1. **Restate:** removing latches doesn't remove the underlying cost of coordinating concurrent access to a changing structure; it moves that cost somewhere else (into read-time chain reconstruction and reclamation bookkeeping).
2. **Assumption:** that update frequency per node is high enough (or consolidation infrequent enough) that delta chains actually grow long enough to matter, and that reads happen often enough that the reconstruction cost is paid repeatedly rather than rarely.
3. **Ground truths:** every read against a node with N pending deltas must traverse and apply all N of them before it has the actual current state — this cost is linear in chain length and paid on every read until consolidation resets it; epoch-based reclamation requires tracking active "epochs" and deferring frees, which is itself bookkeeping overhead that a simple latch-based design doesn't need at all.
4. **Rebuild:** "latch-free" describes the *mechanism* (no exclusive hold on a physical region), not the *total systemic cost* — the coordination problem (safely handling concurrent reads during concurrent structural change) still has to be solved somehow, and Bw-Trees solve it by shifting the cost from "writers/readers sometimes block each other" to "every read does some extra reconstruction work, and memory reclamation needs extra care," which is a different cost shape, not a strictly cheaper one.
5. **Boundary:** a read-heavy workload with very high write concurrency and frequent updates to the *same* hot nodes is where a Bw-Tree's chain-reconstruction cost could become a real liability (every hot-node read pays a growing reconstruction tax between consolidations) compared to a well-tuned latch-crabbing B-Tree, which keeps per-read cost constant regardless of recent write activity. Conversely, a workload with high *write* concurrency across *many different* nodes (so latch contention on any single node/page would be severe under a traditional design, but each individual node's delta chain stays short because updates are spread out) is exactly where the Bw-Tree's lock-free design wins clearly — contention is avoided where it would have hurt most, and the reconstruction cost per node stays small because updates aren't concentrated.
