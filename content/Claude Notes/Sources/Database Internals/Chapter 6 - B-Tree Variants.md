---
title: "Chapter 6 — B-Tree Variants"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 6
tags: [book-notes, databases, storage-engines, b-trees]
status: done
---

# Chapter 6 — B-Tree Variants

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Chapter 6: "B-Tree Variants," pages 111–128. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Every B-Tree variant in this chapter is the same trade made differently: give up something (extra space, extra read-side reconstruction work, latches, or platform-specific tuning) to buy back less write amplification, less space amplification, or simpler concurrency than the plain in-place-update B-Tree from Chapters 2–5 provides.

## Why this matters
Chapters 2–5 built one specific B-Tree design: in-place updates, slotted pages, latch-based concurrency. This chapter surveys the design space around that baseline — what happens if you make nodes immutable (copy-on-write), buffer updates before applying them (lazy B-Trees, FD-Trees), go fully append-only and lock-free (Bw-Trees), or make the algorithm itself ignore hardware parameters (cache-oblivious trees). It's also the direct conceptual bridge to [[Chapter 7 - Log-Structured Storage|Chapter 7]]'s LSM Trees, which several of these variants explicitly borrow ideas from (or anticipate).

## Direct quotes from the source
> [!quote] On the chapter's organizing idea
> "B-Tree variants have a few things in common: tree structure, balancing through splits and merges, and lookup and delete algorithms. Other details... may vary between implementations."

> [!quote] On copy-on-write's core tradeoff
> "The biggest advantage of this approach is that readers require no synchronization, because written pages are immutable... An obvious downside of this approach is that it requires more space... and processor time, as entire page contents have to be copied."

> [!quote] On Bw-Trees' goal
> "Write amplification is one of the most significant problems with in-place update implementations of B-Trees... The second problem is space amplification... The third problem is complexity in solving concurrency problems and dealing with latches. To solve all three problems at once, we have to take an approach entirely different from the ones we've discussed so far."

## The chapter in full (so you never need to go back to the source)

### Copy-on-write B-Trees
Instead of building complex latching, some engines make nodes **immutable**: modifying a page means copying it, changing the copy, and building a **parallel tree hierarchy** up to the root, then atomically flipping the topmost pointer once the new hierarchy is complete (Figure 6-1). Readers already mid-traversal keep seeing the old, still-fully-intact tree version; only once the root pointer flips do new readers see the new version. This buys genuinely significant simplicity: **readers need no synchronization at all**, since immutable pages can never be observed in a partially-written state, and a crash mid-update can never corrupt anything, since the old root pointer (and everything it reaches) is untouched until the very last, atomic step. The cost is real: extra space (old versions, though usually only briefly, until concurrent readers referencing them finish) and extra CPU time (whole pages get copied, not just the changed bytes) — but since B-Trees are shallow, the actual copying cost (proportional to tree height) is often genuinely small relative to the simplicity gained.

**LMDB**, used by OpenLDAP, is the book's concrete example. It needs no page cache, WAL, checkpointing, or compaction process at all, because reads and writes go directly through a memory map — pages require no separate in-memory materialization. On update, every node on the root-to-leaf path is copied (only the ones that actually need modification are changed; everything else is reused). LMDB only ever keeps **two versions of the root**: the current one, and the one new changes are being committed into — sufficient because every write necessarily passes through the root. Once the new root is published, the old one stops accepting new reads/writes, and its pages are reclaimed once in-flight reads against it finish. Because it's append-only, LMDB has no sibling pointers — sequential scans must ascend to the parent instead. Its structure is inherently multiversioned (naturally supporting MVCC), and readers never need locks, since they can never interfere with writers.

**Abstracting node updates.** Before a page can be updated on disk, its in-memory representation has to be updated first, and there are three ways to represent that in-memory form: (1) direct raw-binary access via native pointers/casts (common in unmanaged languages, typically pointing straight at page-cache or memory-mapped memory), (2) a fully materialized, language-native object graph used for the actual insert/update/delete logic, reconciled back to raw pages on flush (simpler concurrency reasoning, at the cost of keeping two representations — raw and native — in memory simultaneously), or (3) a **wrapper object** that applies changes to the backing buffer as they happen (common in managed-memory languages). Keeping on-disk pages, cached pages, and in-memory representations as separable concerns lets each have its own lifecycle — e.g., buffering several operations in memory and reconciling them with the on-disk version only at read time.

### Lazy B-Trees
Rather than applying every update directly to a node, **lazy B-Trees** buffer updates in a lighter-weight, more concurrency-friendly in-memory structure and propagate them to the real node with a deliberate delay — directly reducing how many actual I/O operations subsequent same-node writes cost.

**WiredTiger** (MongoDB's now-default storage engine) materializes B-Tree nodes in memory as soon as they're paged in, using **different formats for in-memory and on-disk pages**; before an in-memory page is persisted, it goes through a **reconciliation** process. A clean page is just an index built from the on-disk page image; updates are first written into an **update buffer** (implemented as a skiplist — similar search complexity to a tree, but a better concurrency profile) (Figure 6-2). Reads merge the update buffer with the original on-disk contents to return the current value. On flush, the update buffer is reconciled with (merged into) the page contents and the result overwrites the original page — splitting into multiple pages if the reconciled result exceeds the maximum size. Figure 6-3 shows that both clean and dirty pages have in-memory versions referencing a disk base image, with dirty pages additionally carrying an update buffer. The key advantage: structural changes (splits/merges) happen on a **background thread**, so foreground reads/writes never have to wait for them.

**Lazy-Adaptive Tree (LA-Tree)** buffers at the *subtree* level instead of the individual-node level: an update buffer attached to a subtree's top node tracks operations for the whole subtree beneath it. Inserts first land in the **root's** update buffer; once full, its contents are copied and propagated down into the next level's buffers, recursively, as deep as necessary, until finally reaching the leaves, where the batched changes are applied all at once (Figure 6-4). This means multiple logically-separate updates get applied to leaves in a single batched pass, reducing both disk accesses *and* the number of structural changes (splits/merges also propagate upward in batches, rather than one at a time). Both WiredTiger-style and LA-Tree-style buffering require extra in-memory-buffer lookups and reconciliation against potentially-stale on-disk data as the cost of this write-side win.

### FD-Trees
Buffering (as above) helps avoid many small random writes by batching them into fewer, larger ones — valuable both on HDDs (random writes cost head-positioning time) and SSDs (extra write I/O triggers extra garbage collection). **FD-Trees (Flash Disk Trees)** take this further by eliminating random writes almost entirely, borrowing an idea that also inspired LSM Trees (Chapter 7): a small, mutable **head tree** (a small B-Tree) buffers all updates; once full, its contents are written out as a new **immutable sorted run**; if a run grows past a size threshold, it's merged into the next level down — propagating data from upper (smaller, newer) levels to lower (larger, older) ones, much like LSM Tree compaction.

**Fractional cascading** is the technique FD-Trees use to keep cross-level lookups cheap despite having multiple separate sorted runs. A naive binary search in each level independently would cost O(log n) per level; fractional cascading instead builds **bridges** between adjacent levels by "pulling" every Nth element from a lower level up into the higher one (shown concretely in the chapter: pulling every other element from each lower array up a level), so that after the first (more expensive) binary search on the top level, each subsequent level's search can start from the *bridge's* approximate location rather than searching that level from scratch — dramatically cheapening every search after the first.

**Logarithmic runs.** Runs are sized logarithmically, growing by a factor of k; the highest-level run is created once the head tree fills, with its leaf contents written out; the head tree fills again and merges into that first run, replacing it; lower-level runs are created/merged the same way once a higher-level run crosses its own size threshold (directly analogous to LSM compaction — Figure 6-6 shows the overall shape: head tree on top, logarithmic runs L1, L2 below it, bridged together). Since updates never happen in place, the same key's data can legitimately exist across multiple levels simultaneously — deletes are handled via **tombstones** (the FD-Tree paper's term: "filter entries") marking a key as deleted so that older copies on lower levels are known to be shadowed; a tombstone itself is only discarded once it has propagated all the way to the lowest level, guaranteeing nothing beneath it could still need shadowing.

### Bw-Trees
The book names three specific problems with in-place B-Trees it wants to solve **simultaneously**: **write amplification** (every page update potentially rewrites the whole disk-resident page), **space amplification** (reserved headroom for future writes means wasted bytes transferred per useful byte), and **concurrency complexity** (latching). Buffering (the previous two sections) addresses amplification but does nothing for concurrency complexity — Bw-Trees ("Buzzword-Trees") instead combine append-only batched writes with a lock-free, compare-and-swap-based in-memory structure.

**Update chains.** A Bw-Tree writes a node's **base** separately from its modifications: **delta nodes** (each representing an insert, update — indistinguishable from an insert — or delete) form a linked list, newest first, terminating at the base node. Nothing is ever rewritten in place; every update just prepends a new delta. Because nodes are a **logical**, not physical, entity, there's no pre-allocation, no fixed size requirement, and no contiguous-memory requirement — at the cost that a **read** must walk and apply the entire delta chain to reconstruct current node state (conceptually similar to LA-Trees' "replay updates on read").

**Taming concurrency with compare-and-swap.** Rather than physically updating a parent's pointer every time a child's delta chain grows (which would itself need synchronization), Bw-Tree nodes get a **logical identifier**, resolved through an in-memory **mapping table** to their actual current disk/memory location (Figure 6-7: dotted lines are virtual, mapping-table-resolved links; solid lines are real pointers). Updating a node means: (1) traverse root→leaf using the mapping table to find the target logical node (its base, or its newest delta), (2) create a new delta node pointing at whatever was found in step 1, (3) **compare-and-swap** the mapping table entry to point at the new delta. Because CAS is atomic, concurrent readers are strictly ordered either before (follow the old pointer, don't see the new delta) or after (follow the new pointer, see it) — nobody blocks, and nobody observes a half-applied update. If two threads race to install a delta on the same logical node, exactly one wins; the loser must retry.

**Structural modification operations (SMOs).** Splits/merges have the same logical semantics as plain B-Trees but a different mechanism, done in explicit steps so a lock-free reader can never see corruption, only (at worst) a transiently sub-optimal path:
- **Split:** (1) consolidate the splitting node's logical contents, carve out a new node holding everything right of the split point; (2) append a special **split delta** to the original node (holding the midpoint key and a link to the new sibling) to signal the ongoing split to any concurrent reader; (3) **parent update** — directly analogous to a Blink-Tree's half-split (Chapter 5): the new sibling is reachable via the split delta's link before the parent is updated, so a reader not yet aware of the split simply follows that link; once the parent is updated to point directly at the new sibling, future readers skip that extra hop.
- **Merge:** (1) a **remove delta** appended to the right sibling marks it for deletion and signals the merge is starting; (2) a **merge delta** on the left sibling logically absorbs the right sibling's contents; (3) **parent update** removes the now-merged right sibling's link entirely.
- Concurrent SMOs on the same node are prevented via an **abort delta** on the parent, functioning like a write lock (any other thread attempting to append there aborts instead), removed once the SMO completes. The Bw-Tree's height grows the same way a B-Tree's does: when the root overflows, it splits, and a brand-new root is created above the old root and its new sibling.

**Consolidation and garbage collection.** Left unchecked, delta chains grow arbitrarily long, making every read progressively more expensive. Once a chain crosses a configurable threshold, the node is **consolidated**: base + all deltas are merged into one fresh base node, written to a new location, with the mapping table updated to point there. The old base and its deltas become unreachable from the mapping table — but can't be freed immediately, since some in-flight reader might still be mid-traversal through them, and (crucially) Bw-Trees have no latches a reader would need to register with, so there's no direct way to know who might still be looking at an old node. The solution is **epoch-based reclamation**: track which "epoch" each reader started in; nodes replaced during a given epoch are kept alive until every reader that started during that epoch (or earlier) has finished, since any later reader is provably guaranteed to never have been able to see the now-unreachable nodes in the first place.

The book notes a modified Bw-Tree was implemented in **Sled** (an experimental Rust storage engine), and that CMU's Database Group built an in-memory **OpenBw-Tree** with an accompanying practical implementation guide.

### Cache-oblivious B-Trees
Most B-Tree designs so far are **cache-aware**: tuned around specific parameters (block size, node size, cache-line alignment) for a two-level memory hierarchy (fast-but-small page cache, slow-but-large disk). **Cache-oblivious** structures instead give asymptotically optimal performance **without knowing** those parameters at all — the same code performs well across machines with entirely different cache-line/block/page sizes, with no platform-specific tuning, by guaranteeing the number of transfers between *any* two adjacent levels of a memory hierarchy stays within a constant factor of optimal.

**The van Emde Boas layout.** A cache-oblivious B-Tree combines a static B-Tree (built using this layout) with a dynamic **packed array**. The van Emde Boas layout recursively splits a tree at its middle *level of edges*, producing subtrees of size √N, each stored as one **contiguous block of memory** — so any node's entire relevant subtree tends to already be colocated in memory/cache/disk, regardless of what the actual cache-line or page size happens to be, since the recursive structure works at every scale simultaneously (Figure 6-8 shows the logical tree shape above its corresponding contiguous memory layout).

To support actual inserts/updates/deletes (not just a static, read-only structure), cache-oblivious trees pair this static layout with a **packed array**: contiguous storage with deliberately reserved **gaps** sized by a density threshold (Figure 6-9), so a new element can usually be inserted by sliding nearby elements slightly to make room for it, rather than needing a full rebuild — the array is only fully rebuilt (resized) once it becomes too densely or too sparsely populated overall. The static tree layer then acts as an index into this packed array, itself needing updates whenever array elements relocate.

The book is candid about this approach's limits: as of its writing, the author knew of no non-academic cache-oblivious B-Tree implementation, speculating this is because abstracting away cache-loading doesn't eliminate the real cost of paging/eviction, and because, measured strictly in terms of block transfers, cache-oblivious and cache-aware B-Trees have the *same* asymptotic complexity — suggesting the appeal may grow as nonvolatile, byte-addressable storage becomes more widespread (narrowing exactly the kind of hierarchy these structures are designed to be oblivious to).

### Summary (the book's own)
The original (in-place-update) B-Tree design, well-suited to spinning disks, carries high write amplification (page rewrites) and high space overhead (reserved headroom) that matter more on SSDs. **Buffering** (lazy B-Trees: WiredTiger, LA-Trees) reduces write amplification by batching updates in memory before touching disk. **Immutability** reduces space amplification: FD-Trees bound the mutable B-Tree's size and push everything else into immutable sorted runs; Bw-Trees achieve the same by storing nodes and their updates as separate, append-only, log-structured entries — and as a direct bonus, eliminate latches entirely, since the mapping table's virtual pointers are managed purely in memory via compare-and-swap.

## Core concepts (quick-scan version)

| Variant | Core idea | Main win | Main cost |
|---|---|---|---|
| Copy-on-write (LMDB) | Immutable pages; modify a copy, swap the root pointer atomically | Readers need zero synchronization; crash-safe by construction | Extra space + CPU for page copying |
| Lazy B-Tree (WiredTiger) | Per-node in-memory update buffer (skiplist), reconciled on flush | Fewer I/O ops; structural changes happen off the foreground path | Extra lookups + reconciliation against stale disk data |
| Lazy-Adaptive Tree (LA-Tree) | Per-subtree cascaded update buffers | Batches many updates' structural changes together | Same as above, at subtree granularity |
| FD-Tree | Small mutable head tree + immutable logarithmic runs, fractional cascading | Confines random writes to a small head tree | Multi-level merges; tombstones needed for deletes |
| Bw-Tree | Append-only delta chains + CAS-based logical mapping table | No latches; low write amplification; lock-free | Read-side chain reconstruction; needs epoch-based GC |
| Cache-oblivious B-Tree | van Emde Boas layout + packed array, no tuned parameters | Works well across any memory hierarchy, unmodified | Same asymptotic block-transfer cost as cache-aware; rare in practice |

| Term | One-line definition |
|---|---|
| Parallel tree hierarchy | The new, copied root-to-leaf path built during a copy-on-write update |
| Reconciliation (WiredTiger) | Merging an update buffer into on-disk page contents before persisting |
| Update buffer | A lightweight, concurrency-friendly structure (e.g., skiplist) buffering node changes |
| Fractional cascading | Technique bridging sorted levels via pulled elements, so search gets cheaper per level |
| Logarithmic runs | FD-Tree's geometrically-sized immutable sorted levels |
| Tombstone (filter entry) | A deletion marker that shadows older copies of a key across levels |
| Delta node | A Bw-Tree update record prepended to a node's chain, never modifying the base |
| Mapping table | Bw-Tree's in-memory logical-ID → physical-location table, updated via CAS |
| SMO (structural modification operation) | A Bw-Tree split/merge, done via split/merge/abort delta nodes |
| Epoch-based reclamation | Defer freeing replaced nodes until every reader active at replacement time finishes |
| van Emde Boas layout | Recursive tree layout keeping each subtree in one contiguous memory block |
| Packed array | Contiguous storage with reserved gaps, enabling low-relocation inserts |

## Explain it simply (the Feynman test)
A **copy-on-write B-Tree** is like a photocopier-obsessed editor: instead of marking up the original document, they photocopy the page, mark up the copy, and only once a *whole new, complete* set of pages exists do they swap the "official" folder's cover to point at the new stack. Anyone already reading the old stack keeps reading it undisturbed to the end; anyone who grabs the folder *after* the swap gets the new stack. Nobody ever sees a half-edited page, because nobody's handed a page until it's completely done.

A **Bw-Tree** is like a sticky-note system on a corkboard: instead of erasing and rewriting an index card every time something changes, you just stick a new note on top of it saying "ignore the card below, here's what changed." Reading the card means peeling through the sticky notes in order, newest first, until you hit the original card underneath. Occasionally, when the stack of sticky notes gets too tall to peel through quickly, someone writes a brand-new clean card combining everything and throws away the old stack — but only once they're sure nobody's still mid-read through it.

A **cache-oblivious B-Tree** is like packing a suitcase in a way that works well whether you're using a backpack, a carry-on, or a moving truck — you don't custom-pack for one specific container size; you pack according to a self-similar, "fits well at any scale" pattern, and it happens to work out efficiently no matter what size container you end up using.

## First-principles breakdown

**Claim: "Bw-Trees eliminate latches entirely, and this is possible because of the compare-and-swap-based mapping table, not despite the tree still needing splits and merges."**

1. **State it plainly.** Concurrency safety doesn't require locking a *physical* region (a page) if you can instead make every externally-visible state transition a single atomic, indivisible operation on a small, fixed piece of memory (one mapping-table slot).
2. **Ground truths.** A compare-and-swap is a hardware-level atomic primitive: a reader can only ever observe the state strictly before or strictly after a CAS, never a torn, in-between state. A B-Tree node's *logical* identity (what readers actually care about: "what does this node currently contain") can be fully decoupled from its *physical* representation (literal bytes at a literal address) as long as something resolves "logical → current physical" atomically on every lookup.
3. **What's empirical vs. assumed.** The CAS-based atomicity guarantee is a hardware/architecture fact, not an assumption — this genuinely holds regardless of workload. What *is* workload-dependent is whether the resulting design is actually a net win: long delta chains make every read slower (a real, measurable cost that scales with update frequency per node), so the "no latches" benefit is traded against a "every read may need to replay a growing chain" cost, which only consolidation (itself needing careful memory-reclamation machinery) keeps bounded.
4. **Rebuild.** If you can make "what is the current state of X" resolve through one atomic read/compare-and-swap rather than through holding an exclusive lock on X's physical representation for the duration of a multi-step change, you eliminate the entire class of latch-related contention and deadlock risk the previous chapter spent so much effort engineering around (crabbing, upgrading, Blink-Trees) — at the structural cost of needing a reconstruction step (chain traversal) on every read, and a separate, non-trivial memory-safety mechanism (epoch-based reclamation) to know when it's safe to actually free old physical state.
5. **Boundary condition.** This trade only pays off when reads can tolerate the chain-reconstruction cost and when update rates per node are not so high that consolidation can't keep chains short enough — in other words, Bw-Trees aren't a strict, unconditional improvement over latch-based B-Trees; they relocate the cost from "lock contention under concurrent access" to "chain-length-proportional read cost plus reclamation bookkeeping," which is a genuinely different cost profile, not a strictly smaller one.

## Visual representation

![Copy-on-write B-Tree](../Database%20Internals/Images/Ch6-Figure-6-1-Copy-on-Write-BTree.png)
*Figure 6-1 (book's original). A new tree built in parallel with the old one, reusing untouched pages.*

```mermaid
flowchart TD
    A[Update request arrives] --> B[Copy the target leaf page]
    B --> C[Modify the copy]
    C --> D[Copy and update each ancestor\nup to the root]
    D --> E[Atomically swap the\ntopmost root pointer]
    E --> F[Old tree remains valid\nfor in-flight readers]
    F --> G[Reclaim old pages once\nall referencing reads finish]
```

![WiredTiger high-level overview](../Database%20Internals/Images/Ch6-Figure-6-2-WiredTiger-Overview.png)
*Figure 6-2 (book's original). A clean page (index only) vs. a dirty page with an update buffer, merged on read.*

![WiredTiger pages](../Database%20Internals/Images/Ch6-Figure-6-3-WiredTiger-Pages.png)
*Figure 6-3 (book's original). Clean and dirty pages both reference an on-disk base image; dirty pages add an update buffer.*

![LA-Tree](../Database%20Internals/Images/Ch6-Figure-6-4-LA-Tree.png)
*Figure 6-4 (book's original). Cascaded update buffers per subtree; gray boxes show changes propagated from the root buffer.*

![Fractional cascading](../Database%20Internals/Images/Ch6-Figure-6-5-Fractional-Cascading.png)
*Figure 6-5 (book's original). Bridges built by pulling every Nth element from a lower level up to the one above it.*

![FD-Tree overview](../Database%20Internals/Images/Ch6-Figure-6-6-FD-Tree-Overview.png)
*Figure 6-6 (book's original). Head B-Tree on top, logarithmic runs L1/L2 below, bridged via fractional cascading.*

![Bw-Tree](../Database%20Internals/Images/Ch6-Figure-6-7-Bw-Tree.png)
*Figure 6-7 (book's original). Dotted lines: virtual links resolved via the mapping table. Solid lines: real data pointers.*

```mermaid
sequenceDiagram
    participant Writer
    participant MappingTable as Mapping table
    participant Base as Base node
    Writer->>MappingTable: Look up logical node's current pointer
    MappingTable-->>Writer: Points to base (or latest delta)
    Writer->>Writer: Create new delta pointing to that target
    Writer->>MappingTable: Compare-and-swap entry to new delta
    alt CAS succeeds
        MappingTable-->>Writer: Update installed
    else CAS fails (concurrent writer won)
        Writer->>Writer: Retry from lookup step
    end
```

![van Emde Boas layout](../Database%20Internals/Images/Ch6-Figure-6-8-vanEmdeBoas-Layout.png)
*Figure 6-8 (book's original). Logical tree shape (top) vs. its contiguous-memory layout (bottom).*

![Packed array](../Database%20Internals/Images/Ch6-Figure-6-9-Packed-Array.png)
*Figure 6-9 (book's original). Contiguous storage with reserved gaps, spaced by a density threshold.*

## Worked example — built directly in your vault
This chapter is comparative/survey-oriented rather than a single algorithm to implement, so no new runnable artifact was built here. If the cumulative toy B-Tree (open question since Chapter 1) proceeds, this chapter is a good candidate for a short "copy-on-write variant" addition, since it requires the least new machinery of the variants covered.

## Real-world implementation guide
1. If you're choosing an embedded key-value store and care about read-concurrency simplicity over raw write throughput, LMDB's copy-on-write design is worth evaluating directly — "readers need zero synchronization" is a genuinely strong, checkable property.
2. If you operate MongoDB, you're already running WiredTiger's lazy-B-Tree design — understanding its update-buffer/reconciliation cycle explains why MongoDB's write performance characteristics differ from a naive in-place B-Tree engine.
3. If you're evaluating an embedded storage library in Rust specifically, check current project activity before committing — see "What the source doesn't tell you" below for a concrete example of why this matters.
4. If you're designing a system meant to run unmodified across very different hardware tiers (edge devices through servers), the cache-oblivious design philosophy (avoid hardcoding block/cache-line assumptions) is worth knowing about even if you don't implement a literal cache-oblivious B-Tree.

Checklist for this week:
- [ ] If you use MongoDB, look up whether your collections are using WiredTiger (default) and check its cache/eviction configuration against this chapter's reconciliation model.
- [ ] If you're evaluating embedded database libraries, check each candidate's last commit/release date and open-issue trend, not just its design document.
- [ ] Note whether your own custom caches/indexes assume specific block or cache-line sizes, and whether that assumption has ever actually been validated on your real deployment hardware.

## What the source doesn't tell you — community perspective (2025–2026)
- **Sled, the Bw-Tree-variant Rust engine the book names directly, has effectively stalled.** Its last stable release remains 0.34.7 from 2021; a long-promised 1.0 rewrite reached only an alpha pre-release (October 2024) with no further updates since. The project's own documentation now points users toward **redb** — a pure-Rust, LMDB-inspired, actively maintained embedded key-value store — as its de facto spiritual successor for production use, alongside SQLite for reliability-focused needs and RocksDB as a heavier alternative. This is a concrete, checkable illustration of a broader lesson: a book's "here's an implementation using X" reference needs re-verifying years later, since the specific project named can go dormant even while the underlying technique (Bw-Trees) remains academically and practically relevant. [Sled (GitHub)](https://github.com/spacejam/sled), [Hivebook: sled embedded key-value store](https://hivebook.wiki/wiki/sled-embedded-key-value-store-for-rust-beta-in-rewrite)
- **WiredTiger remains MongoDB's default storage engine as of the most recent MongoDB releases, with the lazy-B-Tree/reconciliation design this chapter describes essentially unchanged in its core approach**, though MongoDB 7.0+ documentation shows refinements like dynamic concurrency-ticket algorithms layered on top. This is a case where the book's chosen real-world example has remained stable and current, in contrast to Sled — worth noting as the exception rather than assuming every named project ages the same way. [WiredTiger Storage Engine (MongoDB Docs)](https://www.mongodb.com/docs/manual/core/wiredtiger/)

## Deeper commentary — how this applies to your setup specifically
Same open item as prior chapters. One concrete, decidable question this chapter raises directly if you use MongoDB: do you know whether your deployment relies on WiredTiger's default eviction/checkpoint tuning, or has it been customized? That's a five-minute configuration check that connects directly to this chapter's lazy-B-Tree discussion (and to Chapter 5's page-cache/checkpoint material).

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to explain, from memory, why copy-on-write B-Trees need no reader synchronization, tracing the argument back to atomicity of the root-pointer swap.
- [ ] Be able to distinguish write amplification from space amplification, and name which variant(s) in this chapter target each.
- [ ] Check the current maintenance status of any embedded storage library you're considering, rather than trusting a reference's age.

## Questions / things to decide for your own vault
- Still open from Chapters 1–5: if a cumulative toy B-Tree implementation proceeds, should it include a copy-on-write variant from this chapter, given it needs the least additional machinery?
- Would a short, dedicated comparison note (LMDB vs. WiredTiger vs. a plain latch-based B-Tree, on the specific axes of read-concurrency simplicity vs. write throughput vs. space overhead) be a useful standalone reference alongside this chapter's note?

## Practice
- Exercises: [[Claude Notes/Sources/Database Internals/Practice/Chapter 6 - Exercises]] · Answers: [[Claude Notes/Sources/Database Internals/Practice/Chapter 6 - Exercises - Answers]]
- Quiz: [[Claude Notes/Sources/Database Internals/Practice/Chapter 6 - Quiz]] · Answers: [[Claude Notes/Sources/Database Internals/Practice/Chapter 6 - Quiz - Answers]]
- First-principles assignments: [[Claude Notes/Sources/Database Internals/Practice/Chapter 6 - First-Principles Assignments]] · Answers: [[Claude Notes/Sources/Database Internals/Practice/Chapter 6 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch6` — see [[Database Internals - Flashcards]]

## Sources (external, beyond the original material)
- [Sled (GitHub)](https://github.com/spacejam/sled)
- [Hivebook: sled embedded key-value store](https://hivebook.wiki/wiki/sled-embedded-key-value-store-for-rust-beta-in-rewrite)
- [WiredTiger Storage Engine (MongoDB Docs)](https://www.mongodb.com/docs/manual/core/wiredtiger/)

## Footnotes
[^1]: Driscoll, J. R., N. Sarnak, D. D. Sleator, and R. E. Tarjan. 1986. "Making data structures persistent." *STOC '86*, 109-121. Foundational persistent-data-structures paper underlying copy-on-write B-Trees.
[^2]: Papadakis, Thomas. 1993. "Skip lists and probabilistic analysis of algorithms." Doctoral Dissertation, University of Waterloo. Cited for skiplist complexity, used in WiredTiger's update buffers.
[^3]: Pugh, William. 1990. "Concurrent Maintenance of Skip Lists." Technical Report, University of Maryland. Cited for skiplists' concurrency profile.
[^4]: Agrawal, Devesh, Deepak Ganesan, Ramesh Sitaraman, Yanlei Diao, and Shashi Singh. 2009. "Lazy-Adaptive Tree: an optimized index structure for flash devices." *Proceedings of the VLDB Endowment* 2, no. 1 (January): 361-372. Source of the LA-Tree algorithm.
[^5]: Li, Yinan, Bingsheng He, Robin Jun Yang, Qiong Luo, and Ke Yi. 2010. "Tree Indexing on Solid State Drives." *Proceedings of the VLDB Endowment* 3, no. 1-2 (September): 1195-1206. Source of FD-Trees.
[^6]: Chazelle, Bernard, and Leonidas J. Guibas. 1986. "Fractional Cascading, A Data Structuring Technique." *Algorithmica* 1: 133-162. The original fractional cascading paper (from computational geometry).
[^7]: Levandoski, Justin J., David B. Lomet, and Sudipta Sengupta. 2013. "The Bw-Tree: A B-tree for new hardware platforms." *ICDE '13*, 302-313. The original Bw-Tree paper.
[^8]: Wang, Ziqi, Andrew Pavlo, Hyeontaek Lim, Viktor Leis, Huanchen Zhang, Michael Kaminsky, and David G. Andersen. 2018. "Building a Bw-Tree Takes More Than Just Buzz Words." *SIGMOD '18*, 473-488. Source of the detailed SMO (split/merge/abort delta) mechanics and OpenBw-Tree implementation guide.
[^9]: Demaine, Erik D. 2002. "Cache-Oblivious Algorithms and Data Structures." EEF Summer School lecture notes. Introductory source for cache-oblivious algorithms generally.
[^10]: Aggarwal, Alok, and Jeffrey S. Vitter. 1988. "The input/output complexity of sorting and related problems." *Communications of the ACM* 31, no. 9 (September): 1116-1127. Source of the two-level (cache-aware) memory hierarchy model.
[^11]: Bender, Michael A., Erik D. Demaine, and Martin Farach-Colton. 2005. "Cache-Oblivious B-Trees." *SIAM Journal on Computing* 35, no. 2 (August): 341-358. The original cache-oblivious B-Tree paper (van Emde Boas layout, packed array).

## Claude's pick — what I'd flag as most important
- The Bw-Tree's logical-vs-physical node identity (resolved through a CAS-updated mapping table) is the single most transferable idea in this chapter — the same "decouple logical identity from physical location, update the mapping atomically" pattern shows up throughout concurrent systems design well beyond B-Trees.
- Copy-on-write's "readers need zero synchronization, by construction" property is worth holding onto as a benchmark: whenever you're evaluating a concurrency design elsewhere, ask whether it could achieve this same property, and if not, understand exactly what it's trading away instead.
- The chapter's three-problems framing (write amplification / space amplification / concurrency complexity) is a genuinely useful diagnostic checklist to apply to *any* storage engine design you encounter later in this book or elsewhere — ask which of the three it's optimizing for, and what it gives up for the other two.

## Related
- Previous: [[Chapter 5 - Transaction Processing and Recovery]]
- Next: [[Chapter 7 - Log-Structured Storage]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
