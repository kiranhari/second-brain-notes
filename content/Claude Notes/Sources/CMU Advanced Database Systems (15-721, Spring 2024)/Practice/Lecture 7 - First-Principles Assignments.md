---
title: "Lecture 7 - First-Principles Assignments"
tags: [practice, first-principles, cmu-adb, lecture7]
---

# Lecture 7 — First-Principles Assignments

These mirror the note's own "First-principles breakdown" section — now it's your turn to do the derivation. No answers here — see [[Lecture 7 - First-Principles Assignments - Answers]].

## Assignment 1 — "Code generation is always a win over interpretation"
Claim to interrogate: **"Since generated/compiled query code eliminates runtime dispatch overhead, it is always faster in wall-clock terms to compile a query than to interpret it."**
1. Restate this claim in one sentence, using no jargon from the lecture.
2. Name one assumption this claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths — the more basic facts about compilation cost scaling and query execution time — that would have to hold for "compile, always" to be the whole story.
4. Rebuild the argument from those ground truths, in your own words, without using the lecture's own terminology.
5. Find the boundary — describe a realistic query (think about HIQUE's own benchmarked compilation cost vs. execution time at scale factor 1) where this claim breaks down.

## Assignment 2 — "IR-based JIT compilation is inherently better than transpilation"
Claim to interrogate: **"Because HyPer generates LLVM IR directly instead of generating C++ and running GCC, direct-to-IR JIT compilation is an inherently superior technique to source-to-source transpilation."**
1. Restate this claim plainly, with no jargon.
2. Name one assumption this claim depends on, and argue what happens if it's false.
3. Identify the ground truths about what specifically gave HyPer's generated code its performance edge in the lecture's own benchmark (hint: register allocation and pipelining control, not "IR" as an abstract category).
4. Rebuild the argument in plain language, independent of the lecture's own terms.
5. Find the boundary — using the lecture's own caveat about non-controlled comparisons (different hardware, HyPer's decimal representation advantage), name a scenario where transpiled code could match IR-generated code's performance.

## Assignment 3 — "Debuggability is a minor concern compared to raw performance"
Claim to interrogate: **"Since the whole point of this lecture's techniques is raw query performance, debuggability is a secondary, minor engineering concern that shouldn't meaningfully influence which approach a team picks."**
1. Restate the claim plainly.
2. Name one assumption it depends on (hint: think about who has to maintain the system long after the initial performance benchmark is published).
3. Identify the ground truth about what actually happened to System R's code-generation component, and to HyPer's commercial trajectory via Tableau, that this claim has to explain away.
4. Rebuild the argument in your own words.
5. Find the boundary — name one specific real system from the lecture (hint: Umbra/Flying Start, or Spark Tungsten's move away from codegen) where debuggability/maintainability was explicitly weighed against, and changed, an architecture decision.

## Assignment 4 — "Caching compiled code solves the compilation-latency problem completely"
Claim to interrogate: **"Since Redshift's global compiled-code cache achieves a 99.95% hit rate, caching compiled fragments essentially solves the query-compilation-latency problem for OLAP systems."**
1. Restate the claim plainly, with no jargon.
2. Name one assumption it depends on.
3. Identify the ground truth about what happens on the remaining ~0.05% (or, for a single customer's local cache, the remaining ~15%) of queries, and what a brand-new customer's very first query experiences before any cache is warm for them.
4. Rebuild the argument from that ground truth, independent of the lecture's own terms.
5. Find the boundary — describe a realistic deployment scenario (hint: a single-tenant, on-premises system with no cross-customer traffic to share a cache with) where Redshift's specific caching strategy would not transfer, and explain mechanically why.

## Assignment 5 — "Pushing execution and compiling queries are the same technique"
Claim to interrogate: **"Since the HyPer paper introduces LLVM-based compilation and push-based operator fusion together, and shows they work well together, push-based execution and query compilation are really the same underlying technique viewed two ways."**
1. Restate the claim plainly, with no jargon.
2. Name one assumption it depends on.
3. Identify the ground truths about what push-based execution controls (control flow — who invokes whom) versus what compilation controls (how instructions are generated/specialized) that this claim conflates.
4. Rebuild the argument in your own words from those ground truths.
5. Find the boundary — describe a real or plausible system design (hint: a pull-based engine that still JIT-compiles its expression evaluation, or Vectorwise's pre-compiled, non-JIT, pull-based vectorized engine) where one technique is present without the other, disproving the claim that they're inseparable.
