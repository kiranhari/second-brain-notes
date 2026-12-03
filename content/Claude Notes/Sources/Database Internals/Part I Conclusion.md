---
title: "Part I Conclusion — Storage Engines"
book: "[[Database Internals - MOC|Database Internals]]"
tags: [book-notes, databases, storage-engines]
status: done
---

# Part I Conclusion — Storage Engines

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). "Part I Conclusion," pages 165–166. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Every storage structure in Part I is a specific combination of just three independent switches — buffered or not, mutable or not, ordered or not — and Figure I-1's table is the book's own proof that the whole part's apparent variety reduces to picking settings on those three switches.

## Why this matters
This is the payoff of the buffering/immutability/ordering framework introduced all the way back in [[Chapter 1 - Introduction and Overview|Chapter 1]]. Having walked through B-Trees, their variants, and LSM Trees across seven chapters, the book steps back and shows that every structure discussed is fully characterized by just three yes/no properties — a genuinely useful compression of seven chapters' worth of material into one mental model.

## The conclusion in full

Part I started from DBMS architecture and classification, moved through on-disk storage structure implementation, and showed how storage structures fit into the rest of a database engine. The book explicitly notes the structures covered (B-Trees and their variants, LSM Trees and their variants) don't represent the entire field — but they're a representative enough sample to illustrate the three organizing properties identified in Chapter 1: **buffering**, **immutability**, and **ordering**.

**Figure I-1** (reproduced below) scores every structure discussed in Part I against these three properties:

| Structure | Buffered | Mutable | Ordered |
|---|---|---|---|
| B+-Trees | No | Yes | Yes |
| WiredTiger | Yes | Yes | Yes |
| LA-Trees | Yes | Yes | Yes |
| Copy-on-write B-Trees | No | No | Yes |
| Two-component LSM Trees | Yes | No | Yes |
| Multicomponent LSM Trees | Yes | No | Yes |
| FD-Trees | Yes | No | Yes |
| Bitcask | No | No | No |
| WiscKey | Yes¹ | No | Yes¹ |
| Bw-Trees | No | No | No² |

¹ WiscKey's buffering/ordering only applies to its key tree, not its (unordered) vLog value files. ² Only *consolidated* Bw-Tree nodes hold records in key order; unconsolidated delta chains may be scattered.

**The pattern the table reveals:**
- **Buffering always helps write amplification**, but the mechanism differs by mutability: in *mutable* structures (WiredTiger, LA-Trees), buffering amortizes repeated writes to the *same* page. In *immutable* structures (LSM Trees, FD-Trees), buffering has a similar effect but **defers** the write-amplification cost rather than eliminating it — the cost reappears later, as compaction/merge work moving data between immutable levels.
- **Immutability helps concurrency and space amplification** — the fully-occupied-page property shared by most immutable structures in the table directly improves space efficiency versus mutable structures' reserved headroom.
- **Immutability *without* buffering produces unordered storage** (Bitcask) — the exception being copy-on-write B-Trees, which stay ordered specifically because they copy, re-sort, and relocate pages rather than simply appending. WiscKey and Bw-Trees are flagged as partial/mixed cases precisely because different *parts* of each structure (keys vs. values; consolidated vs. unconsolidated nodes) sit at different points on the ordering axis.

**The overarching lesson:** these three properties mix and match freely, and every mix is a real, deliberate tradeoff — there is no setting of all three that dominates every other setting; "storage engine design usually involves trade-offs: you increase the cost of one operation in favor of the other." Knowing this vocabulary (not just the seven chapters' worth of individual algorithms) is what the book argues actually transfers to reading unfamiliar real-world database source code.

**Where the book points next (as of its 2019 writing):** probabilistic data structures (Bloom filters and beyond) already power many production systems; machine-learning-informed index structures were a nascent research direction at the time; and nonvolatile, byte-addressable storage was expected to keep reshaping the field. The book's framing: nothing in the field is entirely new — progress is incremental, building on the same recurring concepts this Part just walked through.

## Core concepts (quick-scan version)

| Property | What "yes" means | What "no" means |
|---|---|---|
| Buffered | Updates are collected in memory before touching disk | Every update goes straight to its on-disk target |
| Mutable | Existing on-disk bytes are overwritten in place | On-disk bytes, once written, are never changed |
| Ordered | Records are stored on disk in key order | Records are stored in some other order (e.g., insertion order) |

## Visual representation

![Buffering, immutability, ordering properties table](../Database%20Internals/Images/PartI-Figure-I-1-Properties-Table.png)
*Figure I-1 (book's original). Every Part I structure scored against buffered/mutable/ordered.*

```mermaid
flowchart TD
    A{Buffered?} -->|No, Mutable, Ordered| B[B+-Trees]
    A -->|Yes, Mutable, Ordered| C[WiredTiger, LA-Trees]
    A -->|No, Immutable, Ordered| D[Copy-on-write B-Trees]
    A -->|Yes, Immutable, Ordered| E[LSM Trees, FD-Trees]
    A -->|No, Immutable, Unordered| F[Bitcask, Bw-Trees]
    A -->|Mixed| G[WiscKey: ordered keys,\nunordered values]
```

## First-principles breakdown

**Claim: "Buffering, immutability, and ordering are independent axes, and every real storage structure is just a point in this 3D space."**

1. **State it plainly.** You can choose each of the three properties mostly independently of the other two, and the resulting combination predicts the structure's basic performance character without needing to know its specific algorithm.
2. **Ground truths.** Buffering is a decision about *when* writes touch disk (a timing question); mutability is a decision about *whether* a written byte can later change (a persistence-model question); ordering is a decision about *physical layout* relative to key order (a layout question). These three questions don't logically constrain each other in general — you can imagine valid answers to each independent of the other two.
3. **What's empirical vs. assumed.** The table itself is empirical (every specific structure reported is real, drawn from the preceding seven chapters) — but the *framework's completeness* (that these three axes fully characterize "storage structure design space") is the book's own simplifying claim, not a mathematical proof. Real structures might vary along other axes the table doesn't capture (e.g., compression strategy, concurrency control mechanism), which the book implicitly acknowledges by saying the discussed structures "do not represent an entire field."
4. **Rebuild.** The table's real value isn't "these are the only three things that matter" — it's "these three things are a highly compressive, highly transferable *lens* for quickly characterizing any new storage structure you encounter," even if a complete characterization would need more axes.
5. **Boundary condition.** The WiscKey and Bw-Tree "mixed" entries are themselves evidence the three-axis model has limits — a single yes/no per structure assumes the whole structure is homogeneous, which isn't true for structures that deliberately split different data (keys vs. values; consolidated vs. delta nodes) across different points on these axes. A finer-grained version of this table (per-component rather than per-structure) would be more accurate but less simple — exactly the kind of completeness-vs-simplicity tradeoff the chapter itself is all about.

## Real-world implementation guide
1. Next time you evaluate an unfamiliar storage engine's documentation, try scoring it against this exact 3-column table before reading further — it's a fast, transferable first-pass mental model.
2. If you're debugging unexpected write or space behavior in a system, check which of the three properties it actually has (not just what its marketing material implies) — e.g., "immutable" alone doesn't tell you whether write amplification is eliminated or merely deferred.

Checklist for this week:
- [ ] Score one real production database you use against this table's three columns.
- [ ] Identify whether any part of that system is a "mixed" case (like WiscKey/Bw-Trees), where different components sit at different points on these axes.

## What the source doesn't tell you — community perspective (2025–2026)
- **Learned index structures (flagged here as nascent research) remain, as of 2025, mostly unadopted in mainstream production database systems — the gap the book anticipated is still open.** A 2025/2026 systematic review spanning 2017–2025 found the field has continued optimizing performance while under-addressing the basic integration barriers that block production adoption; a RocksDB-focused 2025/2026 paper states plainly that, nearly a decade after the original "Case for Learned Index Structures" paper the book cites, learned indexes still aren't used in production systems, largely because none yet match a B+-Tree's concurrency and persistence support without substantial added complexity. The notable exception is Google's own Bigtable, which has integrated learned indexes at production scale with reported latency and index-size wins; newer 2025 research prototypes (e.g., MountDB, integrating learned indexes into an LSM-based store) and PostgreSQL community exploration (presented at PGConf.dev 2025) show the idea maturing, but "exploratory" and "production-deployed" remain different things. [Indexing meets machine learning: a systematic literature review of learned indexes](https://link.springer.com/article/10.1186/s40537-026-01542-1), [A Pragmatic Approach to Learned Indexing in RocksDB](https://arxiv.org/abs/2605.23815), [Exploring learned indexes in PostgreSQL (PGConf.dev 2025)](https://www.postgresql.fastware.com/blog/exploring-learned-indexes-in-postgresql)

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing Part I from memory, without looking back at the chapter notes. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to reproduce Figure I-1's table from memory for at least 5 of the 10 listed structures.
- [ ] Be able to explain why "immutable" doesn't automatically mean "no write amplification" — only deferred write amplification.
- [ ] Score your own production storage engine(s) against the buffered/mutable/ordered framework as a quick architectural sanity check.

## Questions / things to decide for your own vault
- Now that Part I (storage engines) is complete, do you want the "B-Trees vs. LSM Trees" comparison note flagged in Chapter 7 built now, or folded into the eventual MOC instead?
- Part II (Distributed Systems, Chapters 8-14) begins next — continuing in the same continuous delivery mode as Part I, per your earlier preference?

## Sources (external, beyond the original material)
- [Indexing meets machine learning: a systematic literature review of learned indexes](https://link.springer.com/article/10.1186/s40537-026-01542-1)
- [A Pragmatic Approach to Learned Indexing in RocksDB](https://arxiv.org/abs/2605.23815)
- [Exploring learned indexes in PostgreSQL (PGConf.dev 2025)](https://www.postgresql.fastware.com/blog/exploring-learned-indexes-in-postgresql)

## Footnotes
[^1]: Flajolet, Philippe, et al. 2012. "HyperLogLog: The analysis of a near-optimal cardinality estimation algorithm." Cited alongside Count-Min Sketch as examples of probabilistic structures powering modern databases.
[^2]: Cormode, G., and S. Muthukrishnan. 2004. "An improved data stream summary: The count-min sketch and its applications." *Journal of Algorithms* 55, no. 1 (April): 58-75.
[^3]: Kraska, Tim, Alex Beutel, Ed H. Chi, Jeffrey Dean, and Neoklis Polyzotis. 2018. "The Case for Learned Index Structures." *SIGMOD '18*, 489-504. The paper that opened the learned-index-structures research direction the book flags as emerging.
[^4]: Venkataraman, Shivaram, Niraj Tolia, Parthasarathy Ranganathan, and Roy H. Campbell. 2011. "Consistent and Durable Data Structures for Non-Volatile Byte-Addressable Memory." Cited for the NVM-driven future direction flagged here, revisited with the Optane update in Chapter 1's note.

## Claude's pick — what I'd flag as most important
- Figure I-1's three-column table is worth memorizing outright — it's the single highest-density summary artifact in the entire Part, and a genuinely fast way to characterize any new storage engine you encounter afterward.
- "Immutability may lead to deferred write amplification" (not eliminated) is the single most important nuance this conclusion adds beyond what any individual chapter stated in isolation.
- The explicit acknowledgment that real structures (WiscKey, Bw-Trees) don't fit cleanly into a single yes/no per property is a useful reminder that any compressive framework — this one included — has edges where it stops being fully accurate.

## Related
- Previous: [[Chapter 7 - Log-Structured Storage]]
- Next: [[Chapter 8 - Introduction and Overview (Distributed Systems)]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
