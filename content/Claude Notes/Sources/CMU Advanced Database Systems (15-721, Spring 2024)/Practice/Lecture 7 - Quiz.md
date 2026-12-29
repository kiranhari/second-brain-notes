---
title: "Lecture 7 - Quiz"
tags: [practice, quiz, cmu-adb, lecture7]
---

# Lecture 7 — Quiz

No answers here — see [[Lecture 7 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what 2011 Microsoft paper observation motivates the entire code-specialization discussion?
A. To run 10x faster, a database must execute roughly 90% fewer instructions than before
B. To run 10x faster, a database must use 10x more CPU cores
C. To run 10x faster, a database must switch from row store to column store
D. To run 10x faster, a database must disable all disk I/O

**M2.** What is the defining idea behind "code specialization" as the lecture introduces it?
A. Running every query through an extra layer of virtual function dispatch for safety
B. Hardcoding a program that does exactly and only what a specific query plan needs, instead of using generic runtime dispatch
C. Replacing SQL with a lower-level procedural language for all queries
D. Running the same generic interpreter on multiple CPU cores simultaneously

**M3.** What are the two main approaches to code generation the lecture distinguishes?
A. Row-store compilation and column-store compilation
B. Transpilation (source-to-source) and direct-to-IR JIT compilation
C. Static compilation and dynamic compilation, which are mutually exclusive with vectorization
D. Client-side compilation and server-side compilation

**M4.** What does HIQUE actually do when a query arrives, according to the lecture?
A. It directly emits x86 assembly via C++ macros
B. It generates C++ source code, forks/execs GCC to compile it into a shared object, and links that in at runtime
C. It interprets a fixed set of SQLite-style opcodes
D. It sends the query to a pre-compiled function-pointer array with no further compilation

**M5.** Per the lecture, what is the single biggest problem with HIQUE's approach, identified by students in class?
A. It cannot support joins
B. Compilation is slow, due to forking a general-purpose compiler process with its own config-reading, library-resolution, and memory-allocation overhead
C. It only works on IBM mainframes
D. It cannot generate code for `WHERE` clauses

**M6.** What two ideas does the HyPer paper introduce together, which the lecture says are easy to mistakenly treat as inseparable?
A. Vectorization and columnar storage
B. LLVM-IR code compilation and push-based execution with operator/code fusion
C. Compression and encoding
D. B-tree indexing and hash join

**M7.** What is Vectorwise's strategy for avoiding query-time compilation entirely?
A. It never compiles anything and always interprets a generic expression tree
B. It pre-generates and pre-compiles every combination of operation and data type ahead of time, at build time, and selects pre-built function pointers at runtime
C. It only supports a single hardcoded query shape
D. It delegates all compilation to the operating system's JIT

## Hard

**H1.** The lecture explains that HIQUE's generated C++ code actually outperformed a hand-optimized implementation written by a grad student. What is the lecture's explanation for why?
A. Hand-written code is always slower than any compiler output on principle
B. The code-generation component only needs to be built once and can bake in every known optimization trick, whereas hand-optimizing each query individually requires redoing that work per query
C. Grad students are not allowed to use compiler optimization flags
D. HIQUE's benchmark used a faster CPU than the hand-optimized version

**H2.** According to the lecture, what did HyPer's paper observe about how compilation time scales?
A. Compilation time scales primarily with the volume of data being scanned
B. Compilation time scales super-linearly with query complexity (joins, aggregations, predicates), largely independent of data volume
C. Compilation time is constant regardless of query shape
D. Compilation time decreases as more joins are added to a query

**H3.** What was the actual symptom described in the Tableau/HyPer/PG Admin anecdote, and why did it happen?
A. Queries returned wrong results because the restricted C dialect dropped some predicates
B. PG Admin's catalog-enumeration queries caused ~20-second pauses, because HyPer had to fully compile those queries before running them, unlike native Postgres
C. HyPer crashed immediately whenever PG Admin connected to it
D. PG Admin refused to connect to HyPer at all due to a protocol mismatch

**H4.** How does HyPer's 2018 adaptive execution follow-up address the compilation-latency problem?
A. By refusing to run any query until full `-O2` LLVM compilation finishes
B. By interpreting a custom bytecode form of the generated IR immediately, while compiling progressively more optimized machine code in the background and swapping it in at task/pipeline boundaries when ready
C. By caching every possible query plan ahead of time so no compilation is ever needed
D. By always skipping LLVM entirely and only ever using the bytecode interpreter

**H5.** What is distinctive about Redshift's compiled-code cache, as described in the lecture?
A. It is private per customer database and never shared
B. It is a single cache shared globally across every Redshift database in all of AWS, achieving roughly 99.95% global hit rate, because generated C++ fragments contain no customer-specific data
C. It only caches query results, not generated code
D. It requires every customer to explicitly opt in to cache sharing

**H6.** Why does the lecture say System R's code-generation component was *not* carried over into IBM's later commercial systems (SQL/DS, DB2)?
A. IBM's legal department banned code generation for database systems
B. The generated assembly used an instruction set DB2 didn't support
C. Constant internal API churn in the still-evolving System R kept breaking the hand-generated assembly code, and failures were extremely hard to debug/trace back to their cause
D. System R's optimizer was replaced entirely before code generation could be ported

## Very Hard

**VH1.** A student in the lecture asks whether HyPer's LLVM-based approach being faster than HIQUE proves that generating IR directly is inherently superior to transpiling to C++. Based on the lecture's own caveats about this comparison, what is the most careful conclusion?
A. IR generation is always strictly faster regardless of implementation details, full stop
B. Transpilation is strictly faster because debugging is easier
C. The results also reflect other factors (e.g., HyPer's efficient fixed-point decimal handling vs. Vectorwise's Postgres-like approach in one query) and HyPer's register-residency control specifically, not a universal law that IR beats source-to-source transpilation
D. The comparison is invalid because the two systems ran the exact same queries on the exact same hardware

**VH2.** Considering both Section 13 (HIQUE's compilation cost) and Section 18 (HyPer's super-linear compilation time relative to query complexity), which scenario would benefit *least* from query compilation of any kind?
A. A single, extremely complex ad hoc analytical query that will run for five hours
B. A simple, short-running, never-before-seen ad hoc query whose execution time would be only a small multiple of its own compilation cost
C. A parameterized OLTP query executed millions of times via a prepared statement
D. A long-running batch ETL job scanning billions of rows with a simple filter

**VH3.** The lecture argues that push-based execution and vectorized batching are not mutually exclusive, even though the HyPer paper's framing might suggest otherwise. Which statement best captures why this matters for reading other systems' architecture claims?
A. Because no real system has ever combined compiled/push-based execution with vectorized batching
B. Because conflating "compiled" with "push-based" or "vectorized" with "pull-based" risks misreading vendor architecture documents that may combine techniques the HyPer paper presented as alternatives
C. Because vectorization was invented specifically to replace push-based execution
D. Because push-based execution requires disabling vectorization in the query optimizer for correctness reasons

**VH4.** A classmate argues that because Umbra's Flying Start backend generates assembly directly and skips LLVM's optimization passes, it must always produce worse-performing final machine code than HyPer's full LLVM `-O2` path. What does the lecture's own adaptive-execution framing suggest is the more accurate characterization?
A. Flying Start's assembly path is strictly inferior in every case and serves no purpose
B. Flying Start trades some peak optimization for much faster compilation, making it the better choice specifically for short-running queries, while a slower, more-optimizing LLVM pass can still be run in the background and swapped in later for longer-running queries — the same tiered tradeoff HyPer's own adaptive execution exploits
C. Flying Start and LLVM `-O2` always produce identical machine code, so the distinction is irrelevant
D. Umbra never uses LLVM at all, under any circumstances

**VH5.** Combining the lecture's treatment of System R (Section 22), Redshift (Section 24), and Umbra's custom debugger (Section 27), which underlying theme connects all three most precisely?
A. All three systems abandoned code generation entirely once it was attempted
B. Code generation's debuggability/maintainability cost is a recurring, unresolved engineering tax that each system either avoided (System R, by abandoning it), paid for at massive operational scale (Redshift, with a pre-warming service against version churn), or paid for by building entirely new tooling (Umbra, with a custom debugger) — but none of them eliminate the underlying tradeoff
C. All three systems solved the debugging problem using the exact same tool
D. Debuggability was never actually a concern for any of these three systems

**VH6.** The lecture notes that QuestDB added JIT compilation before multithreading, which Pavlo says is backwards from what he'd recommend. Based on the benchmark results described (single-threaded no-JIT, single-threaded JIT, multi-threaded no-JIT, multi-threaded JIT), what is the most precise statement of his reasoning?
A. JIT compilation and multithreading are redundant techniques that never combine for additional benefit
B. Multi-threading without JIT outperformed single-threading with JIT, and the two techniques compounded further when combined — suggesting parallelism should typically be pursued first since it provided a larger standalone gain in their own reported numbers
C. JIT compilation is strictly unnecessary once multithreading is added, per the benchmark
D. The benchmark showed multithreading provided no measurable benefit on its own
