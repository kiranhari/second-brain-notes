---
title: "Lecture 7 - Exercises"
tags: [practice, exercises, cmu-adb, lecture7]
---

# Lecture 7 — Exercises

Applied, open-ended questions. No answers here — see [[Lecture 7 - Exercises - Answers]].

**E1.** You are handed a toy interpreted database engine that evaluates `WHERE` clauses by walking an expression tree node-by-node for every tuple (Section 4's naive approach). Design, step by step, a HIQUE-style transpilation path that converts a given expression tree into generated C++ source. What has to be hardcoded as literal constants versus what still has to be looked up at runtime, and why?

**E2.** A colleague claims: "Since HyPer generates LLVM IR directly instead of generating C++ first, it must always produce faster-running machine code than a transpilation approach like HIQUE." Using the lecture's own HIQUE-vs-HyPer discussion (Section 9, 17), explain what's actually true about why HyPer's results were better in the cases shown, and under what conditions a transpilation approach's generated code could be just as fast.

**E3.** Trace through HyPer's adaptive execution pipeline (Section 19) for a single incoming query, assuming the LLVM `-O2` compile takes 25ms and the query's total execution (if run entirely under the bytecode interpreter) would take 15ms. Walk through, tier by tier, what actually executes and when, and explain why the `-O2` compiled version never gets used in this specific case.

**E4.** Design a compiled-code caching scheme for a single-node OLAP engine (not a multi-tenant cloud service like Redshift) that wants some of the benefit of Redshift's global cache (Section 24) without another customer's queries to share fragments with. What would you cache (whole query plans, or sub-fragments), what would invalidate the cache, and what guarantees would you need before reusing a cached fragment for a structurally similar but not identical query?

**E5.** The lecture says Spark's Tungsten engine could generate code "too large" for the JVM to compile, forcing a fallback to the interpreted engine (Section 28). Propose a concrete detection-and-fallback strategy a database engineer could add to a JIT-compiling query engine (any language/runtime) to guard against this failure mode before it causes a query to crash or hang, and justify your choice using the actual tradeoffs named in the lecture (not just "add a try/catch").

**E6.** A teammate wants to add Pro*C-style restricted-C code generation (Section 25, Oracle/Hekaton) to a new in-house OLAP engine that, unlike this course's assumed threat model, does need to defend against malicious or accidentally-unsafe generated code. Compare this approach against both HIQUE-style unrestricted C++ transpilation and HyPer-style LLVM-IR generation — what do you gain, what do you lose in flexibility/performance, and would Umbra's direct-to-assembly approach (Section 27) even be compatible with this requirement?
