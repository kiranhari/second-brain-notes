---
tags: [book-notes, course-notes, cmu-db, practice, quiz]
---

# Lecture 25 - Quiz - Answers

See [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] for the full note. Quiz: [[Lecture 25 - Quiz]]

## Medium

**M1. B** — The branch predictor correctly guesses extreme-selectivity predicates most of the time, but its accuracy degrades as selectivity approaches the middle of the range, causing more pipeline flushes and rollbacks (§2).

**M2. B** — Every tuple is copied unconditionally; the predicate only ever determines a 0/1 increment to the output write position, never a branch (§2).

**M3. B** — SIMD lets one instruction evaluate a comparison across every lane of a wide register (e.g., AVX-512's 512 bits) simultaneously, instead of one comparison per scalar value (§3).

**M4. B** — Marcin Żukowski, co-founder of the Vector Wise project at CWI, later co-founded Snowflake with two Oracle colleagues (§3).

**M5. B** — Horizontal vectorization packs several keys/fingerprints into one hash-table slot so a single SIMD comparison can check multiple candidates against a lookup key in one pass, since the full cache line is already loaded regardless (§3).

## Hard

**H1. B** — With no debug symbols tying generated IR/machine code back to the source that produced it, a crash cannot be traced to its origin without custom tooling (HyPer/Umbra built a custom reverse-engineering debugger specifically for this) (§4).

**H2. B** — Databricks found that building and tuning JIT-based Spark SQL required people who were simultaneously expert in compilers, databases, and JVM internals, and that effort went into fighting the JVM rather than making the engine faster (§5).

**H3. B** — Catalyst still plans the query; Photon's native C++ runtime takes over execution for operations it has a kernel for (communicating via JNI) and falls back to ordinary Spark/JVM execution for anything it doesn't support (§5).

**H4. B** — Yellowbrick writes its own NVMe/NIC kernel drivers, its own UDP-based network protocol, and uses kernel-bypass techniques (SPDK/DPDK) so the system never talks to the OS kernel on the data path after startup (§6).

**H5. B** — ClickHouse ships roughly 24 different hash-table implementations specialized by data type and cache-line/key-size characteristics, a more granular version of the pre-compiled-primitive philosophy applied specifically to joins (§7).

## Very Hard

**V1. B** — Substituting a single NULL into one relation causes the three set-difference formulations to diverge, because SQL's three-valued logic (true/false/unknown) treats comparisons and existence checks involving NULL differently across the three constructs (§8).

**V2. B** — Postgres and SQLite return the duplicated-column result; Oracle, SQL Server, MySQL, and Db2 raise a compile-time error for the identical query — demonstrating that even "simple" `SELECT *` semantics are not uniformly standardized across vendors (§8).

**V3. B** — Because the finite set of (type × operator) combinations can be fully enumerated and pre-compiled ahead of time, any query plan — no matter how it combines them — can be executed by stitching together pointers to already-built, already-tested primitives, without the system ever needing to anticipate specific plan shapes in advance (§4, First-principles breakdown).

**V4. B** — 2PC allows each node to independently object ("not okay") at prepare time, mid-protocol; Paxos/Raft's state-machine ordering protocol has no such veto mechanism once it starts, so the commit-or-not decision (including constraint checking) must already be deterministic and settled before the ordering protocol begins (§1).

**V5. B** — The claim is that a staffing/maintainability constraint (needing compiler + database + runtime experts simultaneously to safely evolve a JIT system) limits how much a JIT-based engine can keep improving, while a pre-compiled-primitive engine's crashes are debuggable and its primitives independently improvable — letting it be outpaced in the short term but overtake JIT over a longer engineering timeline (§5, First-principles breakdown).
