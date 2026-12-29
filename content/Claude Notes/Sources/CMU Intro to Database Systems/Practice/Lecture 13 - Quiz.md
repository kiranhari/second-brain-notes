# Lecture 13 — Quiz

Related note: [[Lecture 13 - Query Execution Part 1]] · Answers: [[Lecture 13 - Quiz - Answers]]

## Medium

**M1.** In the iterator (Volcano) model, what does an operator's `next()` call return once there is no more data available?
A) An empty string
B) A null / end-of-file sentinel
C) The last tuple again
D) A negative record ID

**M2.** What distinguishes a pipeline breaker from an ordinary operator in a query plan?
A) It cannot be parallelized under any circumstances
B) It must consume all of its input before it can emit any output
C) It is always the root of the query plan
D) It only exists in push-based execution

**M3.** In the materialization model, what problem does "operator fusion" exist to solve?
A) The inability to execute joins at all
B) Passing along far more data than needed when only a small subset (e.g., a LIMIT) is actually required
C) The lack of a next() function
D) Duplicate key handling in indexes

**M4.** What does the vectorized (batch) processing model pass between operators on each call?
A) A single tuple
B) The entire table's contents
C) A fixed-size batch of tuples
D) Only a record ID, never any columns

**M5.** What is the defining difference between pull-based and push-based query execution?
A) Pull-based always uses vectorization; push-based never does
B) Pull-based starts execution at the root and recursively calls down; push-based starts at the leaves and a scheduler pushes results upward
C) Push-based cannot support LIMIT clauses
D) Pull-based is only used for OLAP workloads

**M6.** What is a zone map (a.k.a. small materialized aggregate)?
A) A full secondary index on every column
B) Precomputed per-block statistics (e.g., min/max) used to skip reading blocks that can't match a predicate
C) A map of which disk sector each tuple is stored in
D) A hash of the entire table used for approximate queries

## Hard

**H1.** A query plan is `Projection(HashJoin(Scan(R), Scan(S)))`. Under the pure iterator model, in what order are the leaf scans actually exhausted?
A) Both scans are interleaved one tuple at a time from the start
B) Scan(S) is fully drained first, then Scan(R)
C) Scan(R) (the build side) is fully drained first to populate the hash table, then Scan(S) is pulled one tuple at a time to probe it
D) The order is nondeterministic and depends on the buffer pool

**H2.** Why does the lecture say "nobody" builds symmetric hash joins that build hash tables on both sides concurrently?
A) It is mathematically impossible to build two hash tables at once
B) It is a real technique but adds complexity the course's single-threaded model deliberately avoids, since it doesn't map cleanly onto a strict build-then-probe pipeline order
C) Hash joins cannot have a build side at all
D) It is required by the SQL standard to probe before building

**H3.** A predicate is `WHERE age < 30`, and the only available index on `age` is a hash index. What happens?
A) The hash index is used directly since age is indexed
B) The hash index cannot serve this predicate at all, since hashing destroys key ordering and only supports equality lookups
C) The engine converts the hash index into a B+Tree at query time
D) The query fails with an error

**H4.** Two indexes exist, one on `age` and one on `department`, and a query filters `age < 30 AND department = 'CS'`. What do Postgres and MySQL call the technique of probing both indexes and intersecting the results?
A) Postgres calls it a "bitmap scan"; MySQL calls it an "index merge"
B) Both call it a "composite scan"
C) Postgres calls it a "zone map join"; MySQL calls it a "hash merge"
D) Neither system supports using two indexes in one query

**H5.** Why is choosing which index to use among several candidates explicitly deferred in this lecture?
A) Because it's impossible to determine automatically
B) Because that decision is the job of the query optimizer, covered in a later lecture — this lecture assumes the best index has already been chosen
C) Because only one index can ever exist per table
D) Because the choice never affects performance

**H6.** What specifically moves during the Halloween problem that causes a scan to revisit the same logical row?
A) The row's primary key value
B) The row's physical location within the structure (e.g., index) the scan is traversing, because an update changed the value the structure orders by
C) The table's schema
D) The query plan itself, mid-execution

## Very Hard

**VH1.** A system's live demo shows: Postgres with JIT off ≈ 4s, Postgres with JIT on ≈ 2.7s, DuckDB (no JIT) < 1s, all on the same ~50M-row, in-memory, single-threaded query. What is the most precise explanation for why DuckDB still wins despite Postgres's JIT optimization?
A) DuckDB's JIT compiler is simply faster than Postgres's
B) JIT only optimizes per-tuple expression evaluation within an otherwise row-at-a-time, pull-based engine; DuckDB eliminates that per-tuple overhead structurally via vectorized batches and columnar storage, which is a larger lever than compiling the same interpreted-tree cost away
C) DuckDB was running on faster hardware in the demo
D) Postgres's JIT only works on indexed columns, and this query had no index

**VH2.** A composite index is `(created_at, tenant_id)`. The application's dominant query filters `tenant_id = X` alone, with no condition on `created_at`. What access pattern results, and is there a fix within the index-design space this lecture covers?
A) A full lookup, since tenant_id is part of the key — no fix needed
B) A skip scan across every leaf, since tenant_id is not a leading prefix; reordering the index to `(tenant_id, created_at)` would convert this into a prefix lookup
C) The query becomes unanswerable by any index
D) A zone map automatically fixes this regardless of column order

**VH3.** A hand-rolled application-level migration script scans a table via a cursor ordered by a `score` column and, in the same loop, increments every row's `score` by a fixed amount. Using the Halloween problem's logic, what is the specific risk, and why does a single atomic SQL `UPDATE ... WHERE ...` statement avoid it that a cursor-based loop in application code does not?
A) There is no risk; cursors are always snapshot-isolated automatically
B) The cursor may re-encounter and re-increment the same row twice if the increment moves it forward past the cursor's current position; a single atomic UPDATE relies on the DBMS's own internal (unspecified-here) protection against exactly this, which an external, naive application-level loop does not get for free
C) The risk only applies to DELETE statements, never UPDATE
D) Atomic UPDATE statements are always slower, so this is a performance-only concern

**VH4.** Push-based execution decouples control flow (a scheduler deciding what runs when) from data flow (each pipeline reading/writing to a known location). Why does the lecture say this gives operators more flexibility than the pull-based model, even though push-based is harder to implement?
A) It isn't more flexible — it's purely a performance illusion
B) Because operators can place output somewhere more specific than a generic buffer (e.g., registers within a fused pipeline), and the scheduler has a more global view of dependencies to make better scheduling decisions than an implicit next()-call chain allows
C) Push-based execution removes the need for pipeline breakers entirely
D) Push-based execution only works with the iterator model, never vectorization

**VH5.** A query uses both a prepared statement and a parameter value that is highly atypical relative to the data distribution seen when the statement was first prepared. What trade-off does the lecture describe as the risk here, and why is there "no free lunch"?
A) Prepared statements always re-optimize for every call, so there is no risk at all
B) A query plan cached from one parameter value's optimization may not be optimal for a different, atypical parameter value, since the engine doesn't re-run the optimizer on subsequent calls — the speed gained by skipping re-optimization can cost a worse plan for some inputs
C) Prepared statements are only usable with a single fixed parameter value forever
D) The risk only exists in Postgres, since it auto-generates prepared statements
