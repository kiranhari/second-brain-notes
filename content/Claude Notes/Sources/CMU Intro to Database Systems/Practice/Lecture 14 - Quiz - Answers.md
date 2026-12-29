# Lecture 14 — Quiz — Answers

Related note: [[Lecture 14 - Parallel Query Engine Architectures]] · Questions: [[Lecture 14 - Quiz]]

## Medium

**M1. Answer: B** — The postmaster is the front-end dispatcher: it accepts a new connection, forks/picks a worker process, and hands the client a port to reconnect to that worker directly (§2). (A), (C), (D) misdescribe its role.

**M2. Answer: B** — A crash inside one thread takes down the entire shared-address-space process, whereas Postgres can simply re-fork a replacement worker process (§2). (A), (C), (D) are false or unrelated.

**M3. Answer: B** — This is the lecture's own MySQL example: many queries run in parallel across workers (inter-query), but no single query is itself split across workers (no intra-query parallelism) (§3). (A) and (C) describe splitting *within* a query, which is absent here; (D) is unrelated.

**M4. Answer: C** — The lecture states explicitly that the exchange operator has no mapping to relational algebra; it's purely an implementation mechanism for coordinating parallel workers (§4). (A), (B), (D) incorrectly equate it to real relational operators.

**M5. Answer: B** — Striping places each page on exactly one disk, so losing that disk loses whatever fraction of the data lived there (§5). (A) is the opposite of striping's actual risk; (C), (D) are false.

**M6. Answer: C** — Only the DBMS knows what a query/task needs, where its data lives, and current system load; the OS just sees generic runnable units with no such context (§2). (A), (B), (D) are false or overstated.

## Hard

**H1. Answer: B** — The gather barrier must wait for every build worker to finish inserting its A-partition into the shared hash table before any probe against table B begins, avoiding false negatives from probing an incomplete table (§4). (A), (C), (D) describe the wrong dependency.

**H2. Answer: B** — Distribute is 1-input-stream-to-N-outputs; repartition is the fully general N-inputs-to-M-outputs case with no forced equality (§4). (A), (C), (D) misstate the mechanics.

**H3. Answer: B** — Communication/coordination between workers has a real cost, so once data volume has shrunk (e.g., after a selective filter), running fewer downstream workers can cost less in overhead than it loses in parallelism (§4). (A), (C), (D) are false or unsupported.

**H4. Answer: B** — Embedded systems have no DBMS-owned workers at all; the calling application's own thread becomes the worker for the duration of the library call (§2). (A) overstates it (it's not that there's "no process model," it's a different paradigm entirely); (C), (D) are false.

**H5. Answer: B** — A write must be fsync'd to every mirror before being acknowledged (serializing on the slowest mirror), while a read only needs one mirror to respond, so reads can load-balance/parallelize across mirrors freely (§5). (A), (C), (D) are false claims.

**H6. Answer: B** — Streaming input is unbounded and continuous, so a downstream operator doesn't have to wait for a complete, finite result before starting — it can consume tuples as they're produced upstream, enabling true concurrent execution of different pipeline stages (§3). (A), (C), (D) are false.

## Very Hard

**VH1. Answer: B** — The DBMS has semantic knowledge (what a query is doing, where its data lives, what else is competing for resources right now) that the OS scheduler, which only sees generic runnable threads/processes, structurally cannot have — this asymmetry is exactly why Pavlo argues the DBMS should always make its own scheduling decisions rather than deferring to the OS (§2). (A), (C), (D) are false or reverse the actual argument.

**VH2. Answer: B** — Manning's talk (§7) explicitly separates the *latency* hierarchy (still RAM > disk > network) from the *bandwidth/throughput* hierarchy, which has inverted: modern network cards can carry more aggregate bandwidth than a PCIe bus, so streaming straight from object storage to saturate the network card can out-throughput a local-disk-first round trip, even though disk still has lower per-request latency. (A), (C), (D) are false claims that ignore this distinction.

**VH3. Answer: B** — The lecture is explicit that the reason most systems stick to left-deep plans isn't an execution-engine limitation (bushy plans execute fine under bushy parallelism) — it's that searching the exponentially larger space of possible bushy join orders during query optimization is far more computationally expensive, so systems trade away that search space rather than their execution capability (§3). This reveals that "can my engine run this plan shape in parallel" and "will my optimizer ever propose this plan shape" are genuinely separate questions. (A), (C), (D) are false.

**VH4. Answer: B** — Splitting the join and the UDF across two workers costs real communication/copying overhead compared to fusing both into one loop, but it buys genuine concurrency — the join worker can keep producing matches while the UDF worker processes previously-produced ones in parallel, which pays off specifically when the UDF is expensive enough that the overlap gained exceeds the extra communication cost (§3). (A), (C), (D) are false or unsupported.
