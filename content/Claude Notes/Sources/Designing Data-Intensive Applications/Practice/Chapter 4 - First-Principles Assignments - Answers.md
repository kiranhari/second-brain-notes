---
title: "Chapter 4 - First-Principles Assignments - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 4
tags: [book-notes, first-principles, assignments, answers, ddia]
status: done
---

# Chapter 4 - First-Principles Assignments - Answers

Model answers to [[Chapter 4 - First-Principles Assignments]]. Try each assignment yourself first.

## Assignment 1 - "LSM-trees suit write-heavy workloads, B-trees suit read-heavy workloads"

1. **Restated plainly**: one storage design makes writing fast at some cost to reading, the other makes reading fast at some cost to writing, and which one you want depends on which you do more of.
2. **One assumption**: this assumes the workload is genuinely skewed toward one side (mostly writes, or mostly reads), not an even mix where the trade-off matters less.
3. **Ground truth**: on real disks, writing data sequentially (one large chunk after another) is cheaper than writing data randomly (scattered small overwrites), this is a physical property of both spinning disks (mechanical head movement) and, to a smaller but real degree, SSDs (block-erase garbage collection overhead).
4. **Rebuilt in plain words**: one approach always writes by adding a new page to the end of a growing notebook (fast, sequential, but finding an old note later means flipping through many pages), the other approach always writes by finding the exact right page and crossing out/rewriting just that page in place (slower to write since you have to locate and modify that one page, but finding it again later is just as fast, you know exactly where to look).
5. **Situation where the rule of thumb misleads**: a workload with heavy writes but also so many reads that Bloom filters and compaction can't keep read latency acceptable, in that specific mixed case, the chapter's own caution applies directly: benchmarks are sensitive to workload details, and only testing your actual workload, not trusting the rule of thumb blindly, tells you which engine genuinely performs better.

## Assignment 2 - "Column-oriented storage helps analytics because queries only touch a few columns"

1. **Restated plainly**: if a query only needs a handful of a table's many columns, organizing storage by column instead of by row lets you read only the bytes you actually need.
2. **One assumption**: this assumes the table genuinely is wide (many columns) and that queries genuinely only touch a small, consistent subset of them, both true of typical analytics, by the chapter's own numbers (4-5 of 100+ columns).
3. **Ground truth**: disk I/O cost is driven by the number of bytes actually read off disk, not by the number of logical rows examined, a row-oriented layout physically interleaves all of a row's columns together, so there's no way to read "just some columns" of a row without also reading the bytes of every other column sitting right next to them in the same physical location.
4. **Rebuilt in plain words**: if every column of a table is a separate drawer instead of all columns being crammed into one big drawer per row, opening just the drawers you need (4 of them) means never even touching the other 96 drawers' contents at all, as opposed to having to dig through one giant drawer containing all 100 columns' worth of stuff for every single row.
5. **Workload where this would NOT help despite sounding analytical**: an analytical query that genuinely needs to reconstruct most or all columns for every matching row (for example, exporting full customer records for an audit, even if phrased as an "analytics" task) gains little from column orientation, since you'd still end up reading nearly every column's bytes anyway, and now pay the extra cost of reassembling each full row from many separately-stored columns instead of reading it as one contiguous chunk.

## Assignment 3 - "A Bloom filter's false positives are harmless in an LSM storage engine"

1. **Restated plainly**: when a Bloom filter mistakenly says a key might be present, the only cost is one extra, unnecessary lookup, nothing goes wrong or gets corrupted.
2. **One assumption**: this assumes a false positive is always followed by a real, authoritative check (consulting the actual sparse index and key-value data) before anything is acted upon, the Bloom filter is never treated as the final answer by itself.
3. **Ground truth**: the system design always treats a Bloom filter's "present" result as merely "worth checking further," never as a final decision, since the real sparse index and actual key-value pairs are the source of truth, the Bloom filter is only ever used as a cheap, earlier filter to decide whether to skip an SSTable or bother checking it.
4. **Rebuilt in plain words**: it's like a security guard glancing at a blurry photo and saying "might be this person, go check their ID properly", if they're wrong, you just checked an ID unnecessarily, no harm done, because the ID check (the real lookup) is still what actually decides who gets in, the blurry photo was never the final authority.
5. **Context where a similar false positive would NOT be harmless**: a security system that uses a probabilistic check (e.g., "this fingerprint hash probably matches an authorized user") as the final, standalone decision, with no secondary, authoritative verification step afterward, would be actively dangerous, a false positive there means an unauthorized action is actually taken, not just an extra, wasted lookup. The chapter's "harmless" claim depends entirely on the false positive being caught by a cheap, guaranteed follow-up check, remove that follow-up step and the same probabilistic mechanism becomes a real liability instead.
