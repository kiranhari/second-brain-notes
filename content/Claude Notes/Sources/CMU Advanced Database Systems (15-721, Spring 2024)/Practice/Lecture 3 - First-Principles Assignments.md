---
title: "Lecture 3 - First-Principles Assignments"
tags: [practice, database-systems, first-principles]
---

# Lecture 3 — First-Principles Assignments

Derivation/assumption-challenging assignments on [[Lecture 3 - Data Formats and Encoding, Part 2]]'s core claims. No answers here — see [[Lecture 3 - First-Principles Assignments - Answers]].

Each assignment follows the same five-step shape: restate the claim plainly, name an assumption it depends on, identify the ground truths, rebuild the argument in your own words, find a realistic boundary condition where it breaks.

## 1. "Parquet/ORC's design choices are now dated, not wrong"
Restate Pavlo's claim that Parquet/ORC's heavy use of block compression wasn't a mistake, just a tradeoff suited to older hardware economics. Name one assumption this claim depends on (about *relative* resource costs, not absolute ones). Identify the ground truths about networking, disk, and CPU cost that would have to hold for the claim to be true both in 2011-2012 and to have since changed. Rebuild the argument in your own words, independent of Pavlo's framing. Then find a realistic deployment scenario today where the *old* tradeoff (heavy compression) would still be the objectively correct choice, defeating a blanket "always prefer lightweight encoding now" reading of the lecture.

## 2. "BtrBlocks's ~2% sampling overhead is a good tradeoff"
Restate the claim that sampling 1% of a column chunk, with a measured ~2% overhead, to choose an encoding scheme is worth it compared to exhaustive search. Name the assumption this depends on about how representative a small sample typically is of a full chunk's structure. Identify the ground truth about what it actually costs (in dollars/compute/time) to exhaust the search space at real bulk-load scale (Pavlo's own petabyte example). Rebuild the argument: why does a one-time load-time cost get amortized against repeated query-time savings, and what has to be true about the ratio of "times this data gets queried" to "times it gets loaded" for that amortization logic to hold? Find a realistic boundary case where that ratio inverts and the tradeoff stops being worth it.

## 3. "The relational model's unordered-set semantics justify FastLanes's tuple reordering"
Restate the claim that because SQL/relational tables are logically unordered sets, FastLanes is free to physically reorder tuples for SIMD efficiency without breaking any contract. Name the assumption this depends on about what applications actually rely on versus what the standard formally guarantees. Identify the ground truth from relational theory (Codd's model) that underlies the claim. Rebuild the argument in your own words. Then find a realistic boundary condition — a real class of application behavior — where an application *appears* to depend on physical tuple order even without an explicit `ORDER BY`, and explain whether that's the application's bug or a legitimate edge case the "relational model justifies reordering" argument doesn't fully address.

## 4. "Bit-slicing's early-exit property makes predicate evaluation strictly faster"
Restate the claim, implicit throughout the lecture's bit-slicing section, that storing bit positions contiguously and checking high-order bits first lets you evaluate predicates faster than scanning whole values. Name the assumption this depends on about the data's value distribution relative to the predicate's threshold. Identify the ground truth about what "early exit" actually saves (instructions/memory accesses not executed) versus what it costs (extra bookkeeping, more memory locations touched for the slice structure itself). Rebuild the argument plainly. Then find a realistic boundary condition (a specific data distribution or predicate shape) where bit-slicing's bookkeeping overhead would make it *slower* than simply scanning whole, unsliced values — i.e., where the "early exit" almost never actually exits early.

## 5. "FSST's symbol table being exposed to the database system is a genuine advantage over opaque compressors"
Restate the claim that FSST's key benefit over Z-standard/Snappy/LZ4 is that its symbol table is visible to, and operable by, the database engine. Name the assumption this depends on about what kinds of queries actually benefit from partial/substring-level access without full decompression. Identify the ground truth about what an "opaque" compressed representation fundamentally cannot support (per the lecture's own framing of why Parquet/ORC's block compression is a problem). Rebuild the argument in your own words, specifically tying it back to the vectorized-execution motivation from earlier in the lecture. Then find a realistic boundary condition — a query pattern or column type — where exposing the symbol table provides no practical benefit over just treating the column as opaque-compressed, making FSST's added complexity not worth it for that case.
