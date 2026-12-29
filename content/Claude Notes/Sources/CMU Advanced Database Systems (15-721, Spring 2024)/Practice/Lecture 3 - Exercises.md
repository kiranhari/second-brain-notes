---
title: "Lecture 3 - Exercises"
tags: [practice, database-systems]
---

# Lecture 3 — Exercises

Applied, open-ended questions on [[Lecture 3 - Data Formats and Encoding, Part 2]]. No answers here — see [[Lecture 3 - Exercises - Answers]].

1. **Shredding a new schema.** Extend the lecture's `Document`/`Name`/`Language` schema with one more optional field, `Name.Language.Script` (optional string, e.g. "Latin"). Walk through, by hand, what the repetition and definition levels would be for a document with one `Name` containing two `Language` entries, where the first has a `Script` and the second does not. Explain your reasoning for each row, especially the NULL placeholder for the missing `Script`.

2. **Choosing BtrBlocks vs. FastLanes vs. bit-slicing.** You're designing the storage layer for a brand-new analytical column of 64-bit integers representing timestamps (mostly monotonically increasing, occasional out-of-order arrivals). Which of the three schemes covered in this lecture (BtrBlocks's adaptive lightweight encoding, FastLanes, or bit-slicing/bit-weaving) would you reach for first, and why? What property of this specific data (and of your expected queries) drives your answer? Would your answer change if most queries filtered with `WHERE timestamp > X` versus `SELECT SUM(timestamp)`?

3. **Why delta encoding is SIMD-hostile, and how FastLanes gets around it.** Explain, in your own words and without re-reading the note, exactly why a delta-encoded column cannot be loaded directly into a SIMD register and summed/reconstructed in one instruction. Then explain the specific trick FastLanes uses (reordering tuples via the "uniform transpose layout") that lets it still use delta encoding without hitting this problem. What has to be true about query semantics for this trick to be acceptable at all?

4. **Evaluating BtrBlocks's sampling tradeoff.** BtrBlocks samples roughly 1% of a column chunk (10 locations × 64 values) to decide which encoding scheme to use, at a measured ~2% overhead. Design a thought experiment (a specific column distribution) where this sampling strategy would plausibly choose the *wrong* encoding scheme compared to what an exhaustive scan would choose. How bad would the consequence actually be, and is it worth additional complexity to fix?

5. **FSST vs. dictionary encoding on a concrete column.** You have a column of email addresses (`alice@example.com`, `bob@example.com`, `alice@other-company.com`, ...), with maybe 500,000 distinct values out of 10 million rows. Compare how dictionary encoding and FSST would each perform on this specific column, in terms of compression ratio and in terms of what kinds of queries each would make cheap or expensive (e.g., `WHERE email LIKE '%@example.com'`).

6. **Bit-slicing's early-exit property on a real distribution.** The lecture's bit-slicing example uses a ZIP-code-like column to demonstrate early predicate short-circuiting. Describe a realistic column (name a real-world attribute) where bit-slicing's early-exit trick would provide almost *no* benefit over scanning whole values, and explain precisely why the data distribution defeats the trick.
