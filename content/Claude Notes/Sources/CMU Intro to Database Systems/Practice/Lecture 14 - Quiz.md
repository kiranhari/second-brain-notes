# Lecture 14 — Quiz

Related note: [[Lecture 14 - Parallel Query Engine Architectures]] · Answers: [[Lecture 14 - Quiz - Answers]]

## Medium

**M1.** In the process-per-worker model, what role does Postgres's "postmaster" play?
A) It executes every query itself, sequentially
B) It accepts new connections and hands clients off to a worker process it forks
C) It is the name for the shared memory segment workers use to communicate
D) It replaces the need for any worker processes at all

**M2.** What is the main practical downside of the thread-per-worker model compared to process-per-worker?
A) It cannot run on modern operating systems
B) A single crashing thread can take down the entire process, whereas a crashed worker process can just be replaced
C) It requires every query to run on exactly one core
D) It is incompatible with latches

**M3.** A system runs many different queries concurrently on different workers, but any single query always executes on just one worker regardless of core count. What is this an example of?
A) Intra-operator parallelism
B) Inter-query parallelism without intra-query parallelism
C) Bushy parallelism
D) I/O parallelism

**M4.** What does the "exchange operator" correspond to in relational algebra?
A) It is equivalent to a join
B) It is equivalent to a projection
C) Nothing — it has no relational-algebra counterpart; it is a pure implementation construct
D) It is equivalent to a selection (filter)

**M5.** In RAID 0 (striping), what happens if exactly one disk in the array is lost?
A) Nothing — all data is still recoverable from the other disks
B) The portion of the database whose pages lived on that disk is lost
C) Only metadata is lost, never actual table data
D) The whole array automatically fails over to RAID 1

**M6.** Why does Pavlo say the DBMS, not the OS, should schedule query workers?
A) OS scheduling is always slower in absolute terms
B) The OS cannot run multiple threads at all
C) The DBMS has knowledge the OS lacks — what each query/task needs, where data lives, and current system load — letting it make better scheduling decisions
D) Operating systems do not support process or thread scheduling

## Hard

**H1.** A query plan has a hash join where the build side partitions table A across 3 workers into a shared hash table, followed by a gather exchange operator, followed by a probe phase against table B. What specifically is the gather operator waiting for?
A) All 3 probe workers to finish before the build phase can start
B) All 3 build workers to finish inserting their partition of A before any probing against the shared hash table begins
C) The query optimizer to choose a join order
D) Table B to finish being partitioned

**H2.** What is the key difference between "distribute" and "repartition" exchange operators?
A) Distribute always doubles the number of streams; repartition always halves it
B) Distribute takes one input stream and fans it to multiple outputs; repartition takes N inputs and produces M outputs, with no requirement that N equals M
C) They are different names for the exact same operation
D) Repartition can only be used with hash joins

**H3.** Why might a system deliberately coalesce many parallel streams down to fewer workers partway through a query plan (via repartition), rather than keeping maximum parallelism throughout?
A) Fewer workers always execute every operator faster
B) Coordination/communication cost between workers is not free, and once data volume has shrunk (e.g., after a selective filter), the benefit of more parallelism may no longer outweigh that cost
C) SQL requires a fixed number of workers per query
D) It is required to satisfy ACID guarantees

**H4.** Why does an embedded database system like SQLite not fit cleanly into the process-per-worker vs. thread-per-worker categorization?
A) SQLite has no process model at all, by design
B) SQLite has no workers of its own; whatever thread in the host application calls into the SQLite library becomes the worker for that call
C) SQLite only supports a single connection ever
D) SQLite always spawns its own dedicated OS process per query

**H5.** In RAID 1 (mirroring), why do writes get slower as more mirrors are added, while reads do not suffer the same penalty?
A) Reads are cached automatically, but writes are never cached
B) A write isn't acknowledged until it has been fsync'd to every mirror, while a read can be satisfied by any single mirror, so reads parallelize across mirrors instead of serializing on them
C) Mirroring only affects read performance, not writes
D) RAID 1 does not support concurrent reads

**H6.** What does it mean for inter-operator ("vertical") parallelism to be more common in streaming systems than in traditional batch query execution?
A) Streaming systems cannot use intra-operator parallelism at all
B) Because a streaming system's input is an unbounded continuous flow, downstream operators can begin consuming tuples as soon as upstream operators produce them, rather than waiting for a complete, fixed-size result first
C) Streaming systems do not use exchange operators
D) Vertical parallelism is banned in batch systems by the SQL standard

## Very Hard

**VH1.** A junior engineer proposes letting the OS scheduler fully control which query gets which CPU core and when, arguing this simplifies the database's own code. Using the lecture's own reasoning, what specific information does the DBMS have that the OS scheduler structurally cannot, and why does that make the DBMS's own scheduling decisions better in principle?
A) The OS has the same information; there is no real difference
B) The DBMS alone knows what each query/task is actually trying to accomplish, what data it needs and where that data physically lives, and how many other queries are currently competing for resources — the OS sees only generic runnable threads/processes with no notion of what they represent
C) The OS always has more complete information because it manages all system resources globally
D) This is only true for single-core systems

**VH2.** SpiralDB's Will Manning claims a dynamic query can deliver *more* bytes/tokens per second into a GPU than if the same query's results were pre-materialized to Parquet on local disk first. Reconcile this with the lecture's own "speed hierarchy" discussion (RAM faster than disk faster than network) — what specific claim about the *modern* hardware hierarchy makes this result plausible rather than contradictory?
A) It isn't plausible; the claim must be an error, since local disk is always faster than network storage
B) Manning's talk argues the throughput/bandwidth hierarchy has inverted even though the latency hierarchy hasn't: network cards can now have more aggregate bandwidth than a PCIe bus, so streaming directly from object storage to saturate the network card can out-throughput a local-disk round trip
C) GPUs cannot read from local disk at all, so this comparison is meaningless
D) Parquet files are always slower than any other format regardless of storage medium

**VH3.** A system supports bushy parallelism and could execute `(A ⋈ B) ⋈ (C ⋈ D)` with each of the two inner joins running on separate workers simultaneously. The lecture notes that most systems nevertheless default to generating only left-deep join plans. What is the actual reason given, and what does it reveal about the relationship between "what a process model can execute in parallel" and "what a query optimizer chooses to generate"?
A) Left-deep plans are always faster to execute regardless of data distribution
B) The computational cost of *searching* the full bushy-plan space is far higher than searching left-deep plans, so even though the execution engine could run a bushy plan in parallel just fine, the optimizer rarely considers generating one — execution capability and plan-search tractability are separate concerns
C) Bushy plans are mathematically impossible to execute correctly
D) The SQL standard forbids bushy join plans

**VH4.** A streaming inter-operator pipeline has a join operator continuously emitting matched tuples to a second worker running an expensive UDF on each tuple as it arrives. The lecture notes this doesn't "come for free" compared to fusing both steps into one loop. Identify the specific cost being traded away, and why a system might still choose to pay it.
A) There is no real cost; splitting operators across workers is always strictly faster
B) Communicating/copying tuples between the two workers costs extra overhead versus a single fused loop, but the trade buys the ability to run the join and the expensive UDF concurrently on separate workers instead of serially, which wins when the UDF is expensive enough that overlapping it with ongoing join work outweighs the communication overhead
C) The cost is that correctness can no longer be guaranteed
D) This pattern is only used for queries with no joins at all
