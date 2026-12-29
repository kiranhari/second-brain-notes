---
title: "Lecture 5 - First-Principles Assignments"
tags: [practice, first-principles, cmu-adb, lecture5]
---

# Lecture 5 — First-Principles Assignments

These mirror the note's own "First-principles breakdown" section — now it's your turn to do the derivation. No answers here — see [[Lecture 5 - First-Principles Assignments - Answers]].

## Assignment 1 — "Parallelism is parallelism, the substrate doesn't matter"
Claim to interrogate: **"Since the lecture says the exchange-operator mechanism works the same whether you're multi-threaded, multi-process, or multi-node, the actual hardware/network substrate never matters for how you design a parallel query engine."**
1. Restate this claim in one sentence, using no jargon from the lecture.
2. Name one assumption this claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths — the more basic facts about communication-channel cost (latency, bandwidth, serialization) that would have to hold for "the substrate never matters" to be the *whole* story.
4. Rebuild the argument from those ground truths, in your own words, without using the lecture's own terminology.
5. Find the boundary — describe a realistic scenario where the substrate genuinely does change the right design choice, even though the exchange-operator abstraction itself stays the same.

## Assignment 2 — "Late materialization is always better"
Claim to interrogate: **"Since late materialization avoids wasting work on columns that get discarded, every operator in every system should always use late materialization."**
1. Restate the claim plainly, with no jargon.
2. Name one assumption this claim depends on, and argue what happens if it's false.
3. Identify the ground truths about row-store physical layout, query cardinality, and bookkeeping cost that this claim quietly relies on.
4. Rebuild the argument in plain language, independent of the lecture's own terms.
5. Find the boundary — name a realistic workload where early materialization is actually the more sensible engineering choice, and explain mechanically why, using the same reasoning Pavlo applies to OLTP in the lecture.

## Assignment 3 — "Arrow's zero-copy design makes serialization obsolete"
Claim to interrogate: **"Because Arrow's in-memory format can be shared zero-copy across process and network boundaries, serialization/deserialization is no longer a real cost for any Arrow-based system."**
1. Restate the claim plainly.
2. Name one assumption it depends on (hint: think about what has to be true on *both* ends of a transfer for "zero-copy" to actually apply).
3. Identify the ground truth about what happens when one side of a data exchange is NOT using Arrow (e.g., a Parquet file on disk, or a non-Arrow client) — does the zero-copy property still hold?
4. Rebuild the argument from those ground truths in your own words.
5. Find the boundary — name a concrete point in this lecture's own examples (scan from disk, network transfer, FPGA/NIC processing) where "zero-copy" either clearly does or clearly does not apply, and explain why.

## Assignment 4 — "German-style string storage is a strictly dominant improvement over the original Arrow scheme"
Claim to interrogate: **"Since the German/Umbra-style 16-byte string layout lets you skip pointer dereferences for prefix operations, it strictly dominates the original 12-byte size+pointer Arrow scheme, with no real tradeoff."**
1. Restate the claim plainly, with no jargon.
2. Name one assumption this claim depends on (hint: think about what's different about the two layouts' fixed-length footprint per string, independent of whether the string is short or long).
3. Identify the ground truth about memory footprint per column entry that the "no tradeoff" framing glosses over.
4. Rebuild the argument in plain language, accounting for that tradeoff honestly.
5. Find the boundary — describe a workload characteristic (e.g., string length distribution, the mix of prefix-only vs. full-string operations) where the German-style layout's benefit would be smallest relative to its fixed-length-footprint cost.

## Assignment 5 — "Compiling expressions always beats interpreting them"
Claim to interrogate: **"Since pre-compiled machine code runs faster than an interpreted tree-walk, any database that cares about performance should always compile every expression before running any query."**
1. Restate the claim plainly.
2. Name one assumption this claim depends on (hint: think about what the lecture says about compilation time itself, not just the compiled code's runtime speed).
3. Identify the ground truth about the actual tradeoff Velox, Postgres, and SingleStore/MemSQL each weigh before deciding to JIT-compile a given query, per the lecture's own discussion.
4. Rebuild the argument from those ground truths, independent of the lecture's own terms.
5. Find the boundary — using the lecture's own numbers/reasoning (fork-exec-GCC cost, "if your query runs for 10ms and compiles for 500ms"), state the specific condition under which compiling is a net loss, not a win.
