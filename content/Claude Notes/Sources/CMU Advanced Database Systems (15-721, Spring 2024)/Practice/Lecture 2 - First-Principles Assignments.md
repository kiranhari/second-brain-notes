---
title: "Lecture 2 - First-Principles Assignments"
tags: [practice, first-principles, cmu-adb, lecture2]
---

# Lecture 2 — First-Principles Assignments

These mirror the note's own "First-principles breakdown" section — now it's your turn to do the derivation. No answers here — see [[Lecture 2 - First-Principles Assignments - Answers]].

## Assignment 1 — "Dictionary encoding is good for strings, not numbers"
Claim to interrogate: **"Dictionary encoding is a technique for compressing repeated strings; numeric columns (ints, floats) don't benefit from it the way strings do."**
1. Restate this claim in one sentence, using no jargon from the lecture.
2. Name one assumption this claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths — the more basic facts about what dictionary encoding actually operates on (distinct-value count, not data type) that would have to hold for this claim to be true or false.
4. Rebuild the argument from those ground truths, in your own words, without using the lecture's own terminology.
5. Find the boundary — describe a realistic numeric column where dictionary encoding would NOT help, and a realistic string column where it also would NOT help, to show the claim's real dividing line isn't actually about data type at all.

## Assignment 2 — "Bigger row groups are always better for OLAP scans"
Claim to interrogate: **"Since OLAP workloads are sequential scans and storage is basically free, row groups should be as large as possible to minimize metadata overhead per byte of data."**
1. Restate this claim plainly, with no jargon.
2. Name one assumption this claim depends on, and argue what happens if it's false.
3. Identify the ground truths about zone-map selectivity, memory availability, and parallelism granularity that this claim quietly relies on.
4. Rebuild the argument in plain language, independent of the lecture's own terms.
5. Find the boundary — name a realistic scenario (think about query selectivity, available memory, or degree of parallelism) where "bigger is better" breaks down hardest.

## Assignment 3 — "A self-describing file format needs no external information to be useful"
Claim to interrogate: **"Because Parquet/ORC files are self-contained — everything needed to interpret the bytes lives in the file — you never need anything outside the file to use the data efficiently."**
1. Restate the claim plainly.
2. Name one assumption it depends on (hint: think about what "efficiently" requires beyond "correctly").
3. Identify the ground truths about what the schema-deserialization process and zone-map granularity actually guarantee versus what they don't.
4. Rebuild the argument in your own words.
5. Find the boundary — describe a specific real scenario (e.g., a very wide table, or a query needing cardinality estimates) where self-containment is necessary but not sufficient for efficient use, per the lecture's own named limitations in §16.

## Assignment 4 — "Simpler encoding always loses to more flexible encoding"
Claim to interrogate: **"ORC supports more encoding schemes (RLE, delta, bit-packing, frame-of-reference) than Parquet, so ORC's encoded data should always be smaller and at least as fast to query."**
1. Restate the claim plainly.
2. Name one assumption it depends on.
3. Identify the ground truth about what a decoder actually has to do at runtime when multiple encoding schemes are possible per chunk, versus when only one or two are possible.
4. Rebuild the argument from that ground truth.
5. Find the boundary — using the lecture's own real-data findings (§15), describe the specific circumstance where "more flexible" measurably loses to "simpler," and explain the mechanism, not just the outcome.

## Assignment 5 — "Block compression (Snappy/Zstandard) is strictly a free win, since it only shrinks data"
Claim to interrogate: **"Running Snappy or Zstandard on top of already lightweight-encoded data can only help — worst case, it doesn't compress much further, but it never costs you anything meaningful."**
1. Restate the claim plainly.
2. Name one assumption it depends on.
3. Identify the ground truth about what "opaque" compression means for a reader that wants to access only part of a compressed block, and how that interacts with modern CPU-vs-I/O cost ratios.
4. Rebuild the argument in your own words, tying it to the lecture's 2013-vs-now hardware argument.
5. Find the boundary — describe a workload or environment where block compression's cost genuinely would be "free" or close to it, versus one where the lecture's argument applies most strongly.
