---
title: "Chapter 7 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 7 — First-Principles Assignments — Answers

Model answers for [[Chapter 7 - First-Principles Assignments]].

### Assignment 1 — Bloom filters and read performance
1. **Restate:** a cheap, in-memory, probabilistic pre-check can make a multi-table lookup perform about as well as a single-table lookup.
2. **Assumption:** that the false-positive rate is tuned low enough, and/or that most queried keys are genuinely absent from most tables, so that in the common case nearly all irrelevant tables get correctly skipped rather than falsely flagged as possible matches.
3. **Ground truths:** a Bloom filter eliminates tables that definitely don't contain the key (true negatives), but does nothing for tables that genuinely do contain the key — those still require an actual table access, and every false positive also still costs a wasted table access. The filter only ever reduces the number of *unnecessary* accesses; it cannot reduce the number of tables that actually, truly hold a version of the key below one.
4. **Rebuild:** Bloom filters make LSM reads approach single-table performance specifically for keys that exist in only one (or few) tables and are absent from most others — which is a very common real-world pattern (most keys are written once and not repeatedly overwritten across many levels) — but they do not help, and cannot help, when a key genuinely has copies spread across many tables, since every one of those is a true positive requiring a real access regardless of filter quality.
5. **Boundary:** a workload with extremely frequent updates to the same small set of hot keys, spread across many unmerged levels/tiers (i.e., compaction lagging behind update rate), would see little Bloom-filter benefit for those specific hot keys — each relevant table's filter would correctly report "yes, might be here" for a genuine reason, since the key really does have copies scattered across many of them, and no amount of filter tuning changes that underlying fact; the real fix there is more aggressive/faster compaction, not a better filter.

### Assignment 2 — RUM Conjecture and "no universally best engine"
1. **Restate:** since no storage engine can minimize read, write, and space overhead simultaneously, the right engine choice always depends on which of those three a given workload actually cares about most.
2. **Assumption:** that real workloads genuinely differ in which of the three overheads matters most to them (some are read-heavy and read-latency-sensitive, some are write-heavy and throughput-sensitive, some are storage-cost-constrained) — if every workload cared about all three equally and identically, the conjecture would matter less in practice even if still mathematically true.
3. **Ground truths:** the RUM Conjecture is presented as a provable tradeoff, not an engineering limitation that better algorithms might someday overcome — improving two of the three dimensions is shown to necessarily cost the third, as a structural property of how data must be organized to serve each kind of access efficiently, not a gap in current technology.
4. **Rebuild:** if minimizing all three is mathematically impossible (not just currently unsolved), then asking "which engine is best" has no single answer — the only coherent question is "best for which position on the read/write/space triangle," which is itself determined by what a specific workload actually needs. A B-Tree is "best" for a read-heavy, write-light workload; an LSM Tree is "best" for a write-heavy workload tolerant of read amplification; neither is "best" in a vacuum.
5. **Boundary:** implementation quality/maturity is a real axis where one engine genuinely can be unconditionally better than another independent of workload — e.g., a buggy, poorly-tested implementation of an otherwise well-suited data structure can be strictly worse (less correct, less reliable, less performant in practice) than a mature, battle-tested implementation of the same design, regardless of what the workload's read/write/space priorities are. Operational maturity, documentation quality, and community support are real, workload-independent differentiators that the RUM Conjecture's three-way tradeoff simply doesn't speak to at all.
