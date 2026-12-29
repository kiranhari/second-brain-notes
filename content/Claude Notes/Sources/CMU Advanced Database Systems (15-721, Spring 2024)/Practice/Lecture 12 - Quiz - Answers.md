---
title: "Lecture 12 - Quiz - Answers"
tags: [quiz, answers, database-systems, networking, protocols, course-notes]
---

# Lecture 12 — Quiz — Answers

Answer key and explanations for [[Lecture 12 - Quiz]].

## Medium

**M1. B.** The lecture is explicit (Section 6) that regardless of which connectivity API (ODBC, JDBC, a raw C library) sends a query, the actual subject of the lecture is the request/response bytes exchanged between driver and server — the wire protocol. A is wrong because parsing/optimization happens server-side and is unaffected by which API sent the SQL string. C and D are not discussed as the lecture's focus.

**M2. B.** Section 9: ODBC (early 1990s) and JDBC (mid-1990s) predate real column-store systems (the lecture credits Sybase IQ, ~1997-98, as roughly the first true implementation), so both were designed around the row-oriented, single-record access pattern dominant at the time. A, C, and D are not claims the lecture makes.

**M3. B.** Section 7: the lecture states it's "about 50/50" whether a new system reuses an existing protocol or builds its own, and names MySQL's and Postgres's protocols as the two most commonly reused (Postgres has grown due to forks like Neon and Redshift). A and C name protocols not described as the most commonly reused; D conflates serialization libraries with wire protocols.

**M4. B.** Section 3/6: the lecture explicitly calls out Postgres as a system that sends plain text data over the wire "no matter whether it's talking to an application or a terminal," unlike most other systems which do binary serialization for application clients. A overstates this (Postgres text transmission is a real, specific behavior, not "no binary support at all" in general terms the lecture makes). C and D are not lecture claims.

**M5. B.** Section 10: ADBC is described as returning data in native Arrow vector form so it can be integrated "any way you want" without copying or deserialization. A, C, and D are not features the lecture attributes to ADBC.

**M6. C.** Sections 11 and 17: the lecture's own benchmark shows that on a fast network, the uncompressed version of a protocol wins because the CPU cost of compression isn't worth paying when transfer itself is cheap — compression only becomes worthwhile once the network is slow enough that transfer time dominates. A, B, and D are not reasons given in the lecture.

**M7. B.** Section 25: the lecture's cited Pandas/MySQL experiment shows query execution time is small relative to the cost of copying and converting result bytes into DataFrame form — this conversion step, not query execution or parsing, is the dominant cost. A, C, and D are not claims made.

## Hard

**H1. D.** Section 5 lists exactly four real historical JDBC strategies: (1) a Java-to-ODBC bridge wrapper, (2) JNI calls directly into C-level wire-protocol code, (3) a separate middleware server using ODBC underneath, and (4) a pure Java native wire-protocol implementation (the best, most common approach today). A client-side cache that auto-rewrites JDBC calls into cached ODBC calls (D) is not one of the four and is not described anywhere in the lecture.

**H2. B.** Section 15: the paper attributes Hive's slowness specifically to its use of Thrift, which requires extra memory copies into/out of Thrift buffers on both server and client, plus transmission of additional message-structure metadata on every request — overhead independent of the actual (small) payload size. A is explicitly corrected in the lecture itself (a student's MapReduce-job theory is walked back — the slowness is Thrift overhead, not job dispatch). C and D are not supported by the transcript.

**H3. B.** Section 17: Oracle is one of the faster systems at low simulated latency but becomes the second-slowest as latency increases, with the paper speculating (since Oracle's protocol is proprietary and unobservable) that this is due to Oracle re-implementing its own acknowledgement logic on top of TCP/IP's — a pattern paralleling DB2's similarly-explained slowness. A, C, and D are not supported.

**H4. B.** Section 20: DPDK/SPDK let the application interact directly with the raw hardware device, explicitly breaking the Unix convention that every device (file or hardware) is accessed through the same file-abstraction interface (reads/writes via file descriptors). A is the opposite of what DPDK/SPDK do; C and D are not claims the lecture makes.

**H5. B.** Section 22: Pavlo's own diagnosis (confirmed via class discussion) is that since these systems' execution engines remain synchronous/blocking internally, io_uring's only real available benefit in that architecture is batched request submission (several I/O requests issued at once, processed as they complete) rather than true overlap with ongoing computation, which would require a deeper engine rewrite. A overstates the benefit; C and D are not accurate descriptions of io_uring.

**H6. B.** Section 23: the eBPF verifier performs branch-expansion analysis across every possible code path, counts instructions, and rejects programs exceeding a limit, while the eBPF programming model itself disallows unsafe operations like dynamic memory allocation and unbounded loops — a deliberate, conservative static bound to prevent hanging/crashing the kernel. A, C, and D describe mechanisms not mentioned in the lecture.

## Very Hard

**V1. B.** Section 21: the lecture's own answer to the security question raised in class discussion is that these RDMA deployments (e.g. Oracle Exadata) run strictly inside a private network — "you're not letting... you're not exposing this over the public internet" — on-premises, in a locked cage, with traffic confined between the two specific pieces of hardware, rather than relying on any CPU-side access control. A, C, and D describe mechanisms not discussed in (and partly contradicted by) the lecture.

**V2. C.** Section 22: the lecture lays out this exact sequence (2021 "big win" blog post → 2022 PR comment calling it an engineering nightmare with rare hangs → Feb 2023 livestream calling it a "magic pill" → a later PR comment reporting no cases where it was actually faster) specifically to support its own stated conclusion that "the jury is still out" — the point is that even the original advocate's assessment kept shifting, which is presented as evidence of genuine instability/uncertainty in the claimed benefit, not of kernel changes (A, not discussed), deliberate deception (B, not suggested), or the code never having been merged (D, directly contradicted — the lecture says it was merged).

**V3. B.** Note Section 14's reasoning: fixed-length padding's compression advantage comes from long, repeated runs of the padding byte compressing well under gzip. That advantage is strongest precisely when most values are much shorter than the declared maximum width (high length skew toward short), since those rows contribute the longest padding runs; it is weakest (option A) when most values are already close to the maximum width, since there's little padding to compress in the first place — directly matching the lecture's own worked caveat about a `VARCHAR(1024)` column mostly holding 1-character strings ("wasting a ton of space," which gzip does help with specifically because of that skew).

**V4. B.** Section 16: Pavlo frames the relational-database research community's reaction to early Hadoop/MapReduce as pointing out that it was "reinventing stuff that was in the 90s for parallel databases, distributed databases" and declarative languages like SQL — directly naming 1990s parallel/distributed relational databases as the lineage being rediscovered. A, C, and D are not supported by the transcript.

**V5. B.** This is the note's own First-principles breakdown and Section 18's benchmark progression: the lecture's cumulative argument across the row/column wire-format discussion and the Peloton/NoisePage/Arrow/RDMA benchmark is that removing a translation/copying step that exists only because of historical protocol design (not because it's intrinsically necessary) measurably reduces cost, with native Arrow transfer presented as the current best instance of applying that principle for columnar workloads — not a blanket "always use Arrow" (A, C, D all overstate or misstate the lecture's actual, narrower claims).
