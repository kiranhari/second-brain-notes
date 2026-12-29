---
tags: [book-notes, course-notes, cmu-db, practice, quiz]
---

# Lecture 25 - Quiz

See [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] for the full note. Answers: [[Lecture 25 - Quiz - Answers]]

## Medium

**M1.** According to the lecture, why does a "branchy" scan (a plain `if` per tuple) get slower on modern superscalar CPUs as predicate selectivity moves away from the extremes (very low or very high)?
A. The CPU runs out of cache space for the output buffer
B. The branch predictor's misprediction rate rises, forcing pipeline flushes and rollbacks
C. The compiler refuses to optimize loops with conditional branches
D. Disk I/O becomes the bottleneck once selectivity exceeds 50%

**M2.** In the branchless scan technique described in the lecture, what replaces the conditional `if` that decides whether to keep a tuple?
A. A second thread that filters the output afterward
B. Unconditionally copying every tuple, then advancing the output write position by a computed 0/1 delta
C. Sorting all tuples first so matches are always contiguous
D. A lookup table indexed by tuple ID

**M3.** What does SIMD let a scan operator do that a plain branchless scalar loop cannot?
A. Avoid writing to memory entirely
B. Evaluate a single comparison instruction across many packed values (lanes) at once
C. Skip reading the predicate's constant value
D. Guarantee the query is serializable

**M4.** Who does the lecture credit with popularizing SIMD-based vectorized execution, and what company did he later co-found?
A. Alexey Milovidov; ClickHouse
B. Marcin Żukowski; Snowflake
C. Leonid Libkin; RelationalAI
D. Andy Pavlo; Yellowbrick

**M5.** What is "horizontal vectorization" as applied to hash-table probing in the lecture?
A. Storing the entire hash table on a single disk page
B. Packing multiple keys/fingerprints per hash-table slot so one SIMD instruction can compare several candidates against a lookup key at once
C. Splitting the hash table across multiple machines
D. Using a different hash function for every row

## Hard

**H1.** Why does the lecture say pure JIT query compilation (as in HyPer/Umbra) is a "nightmare to debug," independent of its raw execution speed?
A. JIT-compiled queries cannot be parallelized
B. A crash in dynamically generated IR/machine code has no debug symbols tracing back to the C++ source that generated it
C. JIT compilation is illegal under the SQL standard
D. JIT-compiled queries always produce incorrect results

**H2.** What specific problem did Databricks encounter with Spark SQL's original JIT approach (emitting Scala bytecode for the JVM) that led them to build Photon instead?
A. The JVM could not execute any compiled bytecode at all
B. Engineers had to be simultaneously expert in compilers, databases, and JVM internals, and spent more time fighting JVM instrumentation than speeding up the engine
C. Scala bytecode could not express SQL predicates
D. Spark SQL's JIT approach was faster but violated open-source licensing

**H3.** How does Photon integrate its native C++ runtime with Spark's JVM-based planning layer?
A. It replaces Catalyst entirely and re-implements query planning in C++
B. Catalyst still plans the query; Photon takes over execution via JNI for operations it supports and falls back to ordinary Spark/JVM execution otherwise
C. It converts all Java bytecode to C++ at compile time, with no runtime fallback
D. It runs as a completely separate database that Spark queries over a network call

**H4.** What makes Yellowbrick's engineering approach to performance notably more extreme than Databricks Photon's or Snowflake's, per the lecture?
A. It uses the same pre-compiled primitives approach as everyone else, just with more of them
B. It writes its own kernel drivers for NVMe/NICs and its own UDP-based network protocol, using kernel bypass to avoid the OS entirely on the data path
C. It relies exclusively on GPU acceleration for all query execution
D. It stores all data in a single in-memory hash table with no persistence

**H5.** What does the lecture say distinguishes ClickHouse's approach to hash joins from most other systems, including Yellowbrick?
A. ClickHouse refuses to support hash joins at all, using only sort-merge joins
B. ClickHouse ships roughly 24 different hash-table implementations specialized by data type and expected key/cache-line characteristics
C. ClickHouse's hash tables are implemented entirely in SQL, with no native code
D. ClickHouse requires a separate GPU for every hash join

## Very Hard

**V1.** Leonid Libkin's talk shows that `R EXCEPT S`, a `NOT IN` subquery, and a correlated `NOT EXISTS` subquery are all equivalent ways to compute set difference. What specifically causes these three formulations to diverge into three different answers?
A. Using a different join algorithm for each one
B. Introducing a single NULL value into one of the relations, due to SQL's three-valued logic
C. Running them on different database vendors with different optimizers
D. One of the three formulations is not valid SQL syntax at all

**V2.** According to Libkin, what happens when `SELECT a, a FROM R` (a one-row, one-column relation) is wrapped as `SELECT * FROM (SELECT a, a FROM R)` and run across different database vendors?
A. All vendors return an identical duplicated-column result with no exceptions
B. Postgres and SQLite return the duplicated-column result, while Oracle, SQL Server, MySQL, and Db2 raise a compile-time error instead
C. All vendors raise a runtime error because duplicate column names are illegal everywhere
D. The query is rejected by the SQL standard itself and no vendor can legally implement it

**V3.** Connecting this lecture's §4 (JIT vs. pre-compiled primitives) to the first-principles claim in the note that "the space of query plans is unbounded but the space of primitives is finite" — why is this specific property the thing that makes pre-compiled primitives *tractable* at all, rather than just a nice-to-have?
A. Because query plans and primitives are actually the same size in practice, so there's no real distinction
B. Because a system can pre-generate every (type × operator) primitive ahead of time and still cover any plan built by composing them, without needing to anticipate every possible plan shape in advance
C. Because the SQL standard legally requires a fixed number of primitives
D. Because primitives are always faster than plans regardless of how they're composed

**V4.** Relating distributed integrity-constraint checking (reviewed early in this lecture) to the 2PC-vs-Paxos distinction from Lecture 23-24: why must the "has this transaction violated any integrity constraint" decision be resolved *before* a Paxos/Raft-style commit protocol begins, rather than during it, unlike under 2PC?
A. Paxos and Raft do not support transactions at all
B. Under 2PC each node can independently veto a commit at prepare time, but Paxos/Raft's ordering protocol requires the commit decision to already be deterministic and agreed-upon before the protocol runs, with no mechanism for a participant to object mid-protocol
C. Integrity constraints are never checked in distributed systems regardless of protocol
D. Paxos and Raft always check constraints after the transaction has already committed

**V5.** The note's first-principles breakdown argues that Databricks Photon's trajectory (a slower pre-compiled version eventually overtaking an earlier, faster JIT prototype) is empirical evidence for a broader claim about OLAP engine design. What is that broader claim, and what is the specific mechanism (not just "pre-compiled is better") that explains why the slower-at-launch approach won over time?
A. Pre-compiled primitives are always faster than JIT from the very first release
B. Maintainability under a staffing constraint (needing people expert in compilers, databases, and the runtime simultaneously) lets a pre-compiled system keep being optimized over time in a way an undebuggable JIT system cannot, so it overtakes JIT even if JIT was faster on day one
C. JIT compilation was abandoned purely for licensing reasons unrelated to performance or debugging
D. The JVM itself was upgraded, which automatically made the pre-compiled version faster without any further engineering
