---
title: "Lecture 5 - Quiz"
tags: [practice, quiz, cmu-adb, lecture5]
---

# Lecture 5 — Quiz

No answers here — see [[Lecture 5 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the more common of the two intra-query parallelism types?
A. Inter-operator (vertical/pipeline) parallelism
B. Intra-operator (horizontal) parallelism
C. Inter-query parallelism
D. Adaptive query parallelism

**M2.** What is an "operator instance," as used in the lecture's exchange-operator discussion?
A. A cached copy of a previous query's result
B. One of several independent copies of an operator, each running the same computation on a different chunk of data
C. A row in the system catalog describing an operator's signature
D. A placeholder node inserted only when a query plan has no WHERE clause

**M3.** Per the lecture's gather/distribute/repartition taxonomy, what does a "gather" exchange operator do?
A. Takes a single input and fans it out to multiple consumers
B. Redistributes many inputs into a different number of output channels based on a hash key
C. Combines results from multiple workers into a single output stream
D. Aborts the query and restarts it with a new plan

**M4.** What does the lecture say Velox explicitly does NOT include?
A. Pre-compiled expression primitives
B. A query optimizer, SQL parser, and metadata catalog
C. Arrow-compatible vector support
D. Connectors for reading external data sources

**M5.** In the lecture's worked example, what is "late materialization"?
A. Assembling the entire tuple immediately at scan time
B. Passing up only the minimal data (e.g., a tuple ID) needed so far, fetching more attributes later only if actually needed
C. Deferring query execution until all input files have finished downloading
D. A technique that only applies to row-store systems, never column stores

**M6.** What open in-memory columnar format does the lecture identify as the likely internal representation choice for the course's conceptual system?
A. Protocol Buffers
B. Apache Parquet
C. Apache Arrow
D. Apache Thrift

**M7.** What does the lecture call the exchange-operator variant that BigQuery, Databricks, and classic Hadoop/MapReduce all refer to by a different, more familiar name?
A. Gather, which they all call "collect"
B. Repartition, which they call "shuffle"
C. Distribute, which they call "broadcast join"
D. Barrier, which they call "checkpoint"

## Hard

**H1.** A student asks whether network latency between machines is still the dominant bottleneck for the parallelism techniques in this lecture. What does Pavlo actually say?
A. Network latency remains the dominant bottleneck in almost all modern deployments
B. In the last few years, the situation has flipped — the CPU is now often the bottleneck, not the network, especially within a rack
C. Network latency is irrelevant because all the techniques discussed only apply within a single core
D. He declines to answer, saying it depends entirely on the cloud provider

**H2.** According to the lecture, what concretely motivated Meta to build Velox as a shared execution-engine library?
A. A single catastrophic outage caused by a race condition in a custom execution engine
B. A survey finding 12 different, inconsistent implementations of the substring function across the company
C. A mandate from Meta's legal team requiring open-source compliance
D. The deprecation of Presto, which left no execution engine available internally

**H3.** What is the key structural difference between Arrow and formats like Parquet/ORC, per the lecture?
A. Arrow only supports integer types, while Parquet/ORC support all SQL types
B. Arrow optimizes primarily for efficient sequential scanning, while Parquet/ORC also optimize for efficient random access to an arbitrary offset
C. Arrow is a row-oriented format, while Parquet/ORC are column-oriented
D. Arrow requires a GPU to decode, while Parquet/ORC are CPU-only

**H4.** In the German/Umbra-style string layout the lecture describes, what information is always stored inline in the fixed-length slot, regardless of whether the string is short or long?
A. Only a dictionary code, never the string's size
B. The string's size and a fixed-length prefix of its content
C. The entire string, padded with zeros if necessary
D. A checksum of the full string, used to detect corruption

**H5.** Per the lecture, why is naively walking an expression tree once per tuple slow on modern hardware?
A. Expression trees cannot represent arithmetic operators, only comparisons
B. Each node typically requires a virtual-function-table lookup/indirection, repeated per tuple across potentially billions of rows
C. Expression trees can only be evaluated correctly in a single-threaded context
D. Tree traversal requires a disk read at every node

**H6.** What does the lecture say about Velox's own default (non-experimental) approach to running expressions fast, without invoking a full C++ compiler?
A. It falls back to the same per-tuple tree-walk that BusTub uses
B. It flattens the expression tree and calls pre-compiled, type-specialized functions per batch rather than interpreting tree nodes per tuple
C. It always generates and compiles fresh C++ source code for every query before execution
D. It requires the user to manually write a C function for every expression

## Very Hard

**VH1.** A classmate claims: "Since push-based execution gives the scheduler full control, and exchange operators are also about control over data flow between workers, exchange operators must be exclusively a push-based-execution concept." Based on the lecture's actual framing, what is the most accurate rebuttal?
A. The claim is correct; pull-based systems cannot use exchange operators at all
B. Exchange operators are introduced in this lecture purely as a parallelism/data-collection mechanism, orthogonal to the push/pull control-flow distinction covered in Lecture 4 — nothing in this lecture ties them exclusively to push-based execution
C. Exchange operators were invented specifically to replace push-based execution
D. The claim is correct only for the "gather" variant, but not for "distribute" or "repartition"

**VH2.** Considering both this lecture's repartition/shuffle discussion and the "skew" scenario it raises, which situation would most directly justify choosing repartition over a simple gather-then-rebroadcast approach?
A. A query with no WHERE clause and no joins at all
B. A hash-based partitioning scheme where the optimizer's cardinality estimate was wrong and data turns out to be heavily skewed toward one partition, requiring rebalancing across a different number of downstream workers
C. A query that only ever touches a single row via a primary-key lookup
D. A system that has disabled all parallelism entirely

**VH3.** The lecture discusses both early/late materialization (Section 9) and the internal-representation/Arrow discussion (Section 10) as separate design questions. Which statement best captures why they are genuinely separate, not the same decision?
A. They are the same decision; "late materialization" and "using Arrow" are synonyms
B. Materialization timing concerns *what* data gets passed between operators (how much of the tuple); internal representation concerns *how* that data is encoded once the decision about what to pass has been made — a system could pick either materialization strategy with either an Arrow-like or a different encoding
C. Early materialization is only possible if the system does not use Arrow at all
D. Internal representation only matters for systems using the iterator model from Lecture 4

**VH4.** A student proposes skipping Velox's null-check fast path and ASCII fast path entirely, arguing "just always run the general, safe, slow path — simplicity is worth the small cost." Based on the lecture's own reported numbers and reasoning, what is the strongest counterargument?
A. The lecture reports the ASCII fast path alone can yield an order-of-magnitude difference on some string functions, and buffer reuse stacks another roughly 25-40% on top — these are not "small," workload-dependent costs
B. The lecture states the fast paths are required for correctness, not just performance
C. The lecture shows the general path produces incorrect results on any non-ASCII input
D. The lecture never quantifies the benefit, so the student's argument cannot be refuted from the lecture alone

**VH5.** Pavlo distinguishes compiling individual *expressions* (Section 14, what Velox and Gandiva do) from holistic *query compilation* (deferred to next week). Which statement correctly captures that distinction as drawn in the lecture?
A. They are identical; "expression compilation" is just a marketing term for query compilation
B. Expression compilation can coexist with an otherwise fully interpreted execution engine (exactly Velox's architecture); holistic query compilation would instead compile the entire query plan's control flow, not just individual predicate/function evaluations
C. Holistic query compilation was abandoned by the database community and replaced entirely by expression compilation
D. Expression compilation only works for SELECT * queries with no WHERE clause

**VH6.** Combining the lecture's framing of adaptive execution (Section 15) with its description of Velox's concrete fast paths (Section 16), which statement best characterizes the relationship between the two?
A. They are unrelated; adaptivity only applies to full query-plan restructuring, and the Velox fast paths are a completely separate, unrelated topic
B. Velox's fast paths (null-check skip, ASCII skip, predicate reordering, buffer reuse) are concrete, narrow-scope instances of the general adaptive-execution idea — making runtime decisions based on observed data characteristics — short of the full plan-level adaptivity (e.g., abort-and-restart) the lecture explicitly defers to later in the semester
C. Velox's fast paths require full query-plan reoptimization to function at all
D. Adaptive execution, as defined in this lecture, is synonymous with vectorization
