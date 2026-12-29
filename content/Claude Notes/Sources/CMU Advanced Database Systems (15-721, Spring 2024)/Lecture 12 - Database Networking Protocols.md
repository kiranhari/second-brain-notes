---
title: "Lecture 12 — Database Networking Protocols"
book: "[[CMU Advanced Database Systems (15-721, Spring 2024) - MOC|CMU Advanced Database Systems (15-721, Spring 2024)]]"
chapter: 12
tags: [book-notes, database-systems, networking, protocols, course-notes]
status: done
---

# Lecture 12 — Database Networking Protocols

> [!cite] Source reference
> *CMU Advanced Database Systems (15-721, Spring 2024)*, Lecture S2024 #12: "Database Networking Protocols." Instructor: Andy Pavlo, Carnegie Mellon University ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)). Video: [S2024 #12 - Database Networking Protocols](https://www.youtube.com/watch?v=0tfDldfzlR8), CMU Database Group channel, published 2 years ago, 4.7k+ views, 1:22:55 runtime. Slides/Notes: linked from [15721.courses.cs.cmu.edu/spring2024](https://15721.courses.cs.cmu.edu/spring2024/). Fetched (full transcript extracted) 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> Getting query results out of a database and into an application is routinely more expensive than running the query itself, and the fix is the same one this course keeps rediscovering in every layer — stop forcing columnar data through a 1990s row-oriented, text-ish wire format (ODBC/JDBC heritage), and instead send batches of Apache Arrow directly, skipping both the row-materialization step on the server and the deserialization step on the client; everything else covered (compression, custom serialization, kernel bypass, eBPF) is a smaller optimization layered on top of that one big idea.

## Why this matters
Lecture 0 named the **I/O service** as one of the five semester-project components, and noted that query nodes talk to each other and to clients over the network — this lecture is the direct technical foundation for that component. It closes out the course's arc on single-node execution performance (vectorization, JIT compilation, scheduling — Lectures 4-8) by pointing out that all of that speed is wasted if the *last mile* — serializing results and pushing them over a socket — is the slow part, which the lecture's own cited benchmarks repeatedly show it is. It also sets up [[Lecture 13 - Query Optimizer Implementation 1]]: Pavlo explicitly frames this lecture as the end of "the second third" of the semester's core-techniques material, with query optimization (three lectures) coming next before the course pivots to reading real systems papers. Structurally, this lecture is this course's only dedicated look at the client-facing side of the system — everything before it was about what happens after a query arrives; this is about how the query and its results physically get there and back.

## Direct quotes from the source
> [!quote] On why this topic matters at all, contra the rest of the semester
> "we spent the whole semester so far how to talk about how to build a fast database system how to run queries really fast... but the in the paper you guys read and... this other work that came out from... connector X... this thing is actually the most expensive part just just sending that over the network and back to to the to the client."

> [!quote] On why client drivers stay conservative
> "client drivers are be very conservative and they're not going to want to have a lot of... extended capabilities in them because now you have to support that for every single possible language you ever want to support."

> [!quote] On why you should just speak an existing wire protocol
> "the more common thing to do now though is just use an existing wire protocol from an existing database system because then you can just inherit their driver ecosystem for free... it's about 50/50 now... the two most common wire protocols that are going to be reused is... MySQL and Postgres."

> [!quote] On the OS being the enemy of fast networking (and disk)
> "the OS is going to be a problem for us it's always going to try to ruin our lives make things harder for us break up our marriages and whatever... TCP/IP is just going to be super slow... we want to figure out a way that we can avoid the OS as much as possible."

> [!quote] On kernel bypass's real-world track record
> "all this kernel bypass stuff is fantastic, you think you're going to get a good big win but it's like peeing your pants 'cause you're cold — and then you regret it pretty quickly."

## The chapter in full (so you never need to go back to the source)

### 1. Recap and today's reversal: getting data OUT (0:00–1:35)
Pavlo opens by placing this lecture in the semester's arc: last class (UDF optimization, [[Lecture 11 - User-Defined Function Optimizations]]) was about pushing application logic *into* the database (inlining UDFs into relational algebra so the optimizer can reason about them). Today is the mirror image: getting data *out* of the database and into the application efficiently. This is also the end of "the second third" of the semester's core material — query optimization (three lectures) is next, after which the course shifts to reading real systems papers.

### 2. Database access APIs: landscape overview (1:35–3:52)
Three things are promised for today: (1) what database access APIs look like today, building to (2) what the actual network wire protocols look like — the subject of the assigned paper (the MonetDBLite/DuckDB-precursor paper, introduced in Section 8) — and why today's protocols are poorly suited to a data-scientist workload that just wants to `SELECT *` into Pandas, with Apache Arrow framed up front as "the answer" ("spoiler"); then (3) server-side optimizations (kernel bypass, user-space bypass) and (4) client-side optimizations. Pavlo notes most of the lecture's optimizations also apply to backend, node-to-node communication (a worker talking to another worker, or to an optimizer/scheduler service) — directly relevant to the I/O-service project component — though the lecture's main focus is client-facing.

### 3. Human vs. application access, and the driver landscape (3:52–7:28)
Contrasts the `psql` terminal demo from the previous lecture (plain text, meant for a human to read) with how most real queries run: via application code wanting data in binary form for further processing. Postgres is called out as one system that sends plain text over the wire even to applications (not just terminals). A catalog of access methods: a database's own low-level proprietary C API/library (e.g., libpq for Postgres) — the layer drivers are built on, rarely hand-written directly by application developers, though it can be hand-coded with an LLM's help; ORMs (Django, ActiveRecord, Rails, Sequelize for Node.js) that call down into ODBC/JDBC underneath; and the two de facto standard connectivity APIs the lecture focuses on, ODBC and JDBC, whose core value proposition is *database-system agnosticism* — in theory, swap database vendors without rewriting application code (though this isn't fully true if you write raw, dialect-specific SQL).

### 4. History of ODBC (7:28–12:02)
Before any standard, every vendor had its own proprietary C library — no portability across database systems. **Sybase**'s DB-Library (transcript renders this "cbase" — an ASR mis-transcription corrected here based on well-documented ODBC history) was an early (late-1980s) attempt at an open standard that didn't gain traction. Microsoft then partnered with **Simba Technologies** in the early 1990s to create **ODBC** (Open Database Connectivity), which became the standard essentially every database system — relational or not (MongoDB has an ODBC implementation) — now supports, because ODBC itself is agnostic to whether the query string is SQL. ODBC follows a **device-driver model**, directly analogous to a graphics card vendor shipping an OS driver: the database vendor ships an ODBC driver that the application's ODBC calls route through; the driver sends the request to the server, gets results back, and marshals them into the form the ODBC spec requires. This marshaling absorbs real work: converting the server's native 64-bit integers into 32-bit integers the client expects, or emulating features the database itself lacks (e.g., Postgres doesn't support true server-side cursors, so the driver can emulate cursor semantics by caching results client-side and letting the application iterate). The one piece of this whole stack the lecture cares about is the **request/response leg between driver and server** — the **wire protocol** — not whether/how a SQL string gets parsed, planned, and optimized server-side (that part is unaffected by which connectivity API sent the string).

### 5. JDBC, and the four ways to bridge old infrastructure to a new language (12:02–15:16)
Java arrives in the mid-1990s; Sun needed enterprise Java applications to talk to databases, producing **JDBC**, conceptually ODBC's Java-world counterpart (ODBC itself was originally Windows/C++-specific; JDBC was built for the "write once, run anywhere" JVM world). Because JDBC had to bootstrap onto an existing ecosystem where many databases already had ODBC drivers but no JDBC ones, four implementation strategies emerged, in increasing order of desirability:
1. **No native implementation** — a Java wrapper that calls into the existing native ODBC shared library underneath (the original "JDBC-ODBC bridge").
2. **JNI calls directly into a C-level wire-protocol implementation** — skips the full ODBC layer but still crosses into C, copying bytes up into Java.
3. **A separate middleware server** that the JDBC client talks to, which itself uses ODBC to reach the real database — an extra network hop.
4. **A pure Java implementation** that speaks the database's native wire protocol directly, with no C/JNI crossing at all — this is what essentially every major database system provides today, and is "the best one."
Regardless of which approach, the thing Pavlo says the course actually cares about is unchanged: whatever is sent over the wire between client and server.

### 6. Wire protocols: the layer this lecture is actually about (15:16–19:59)
Every database system implements its **own proprietary wire protocol**, typically over **TCP/IP** — sending query bytes out and acknowledgements/results back. On the same box and on Linux, **Unix domain sockets** can be used instead of the full TCP/IP stack for lower overhead (Postgres supports this), but this doesn't apply once client and server are physically remote (e.g., a cloud deployment). **No system the lecture is aware of uses UDP between client and server** — TCP's overhead (acknowledgements) is accepted because a lost/corrupted result set is unacceptable, unlike UDP's "throw it over and hope." (One exception noted for *backend*, not client-facing, communication: **Yellowbrick** uses UDP between its own worker nodes with its own custom retry/ack logic, trading engineering effort for speed in a fully backend-controlled environment — not applicable between an external client and the server.) The typical flow: client connects, authenticates (token or username/password, ideally over TLS/SSL to prevent packet sniffing), sends the query, the server runs it and serializes results back over the wire as they become available (cursors can let the client start consuming before the full result is ready, but most cloud systems the lecture is aware of wait for the full result; a query whose root operator is an ORDER BY + LIMIT must materialize before sending anything, since partial output could be wrong). **The focus of this lecture is specifically this step** — query request out, result set back — and the paper assigned for this class (the MonetDBLite/DuckDB-precursor paper, Section 8) and a related piece of work on **ConnectorX** (Section 23) both find this step is often the *most expensive* part of the whole query lifecycle, more than execution itself, because a SQL query string is small (the lecture's own example: a Google dashboard that concatenates checkbox selections into a giant `IN` clause reportedly produced a ~10MB SQL string, still far smaller than most result sets) while the serialized result set can be large and may require reshaping the server's native columnar storage back into whatever row/binary form the wire protocol demands.

### 7. Protocol compatibility: build your own, or reuse an existing one (19:59–22:28)
A new database system has two choices: implement a wire protocol from scratch (and then also have to build/maintain JDBC/ODBC client drivers to support it), or **reuse an existing database's wire protocol**, inheriting its entire client-driver ecosystem for free. Reuse requires more than just speaking the bytes correctly — client drivers generally don't inspect or validate the SQL text, so the bare minimum to be "compatible" really is just the wire protocol, though broader ecosystem compatibility (catalog queries, metadata functions) needs more. As of the lecture, it's roughly **50/50** which path new systems take; the two most commonly reused protocols are **MySQL's** and **Postgres's** (MySQL used to dominate; Postgres has grown because many newer systems — **Neon**, **Redshift** — are Postgres forks that keep the top (query-language and network) layer while rewriting the storage layer underneath). The third most-reused protocol is **Redis's** (the transcript's garbled "R rdus" is corrected here to Redis based on the described characteristics), prized for its extreme simplicity — plain text, basic GET/SET-style commands. **Snowflake** is the lecture's counterexample: founded ~2011-2012, Snowflake wrote its own wire protocol *and* its own SQL dialect entirely from scratch — a choice Pavlo calls "a hard decision" to justify for a new system today, given how much can be inherited by reusing an existing protocol.

### 8. The MonetDBLite / DuckDB-precursor paper, and why it exists (22:28–25:51)
The assigned paper (by **Hannes Mühleisen and Mark Raasveldt**, misheard in the transcript as "Hanis and Mark") grew out of the **MonetDBLite** project — the precursor system to **DuckDB** — as the same team tried to make MonetDB embeddable (callable in-process from Pandas/R programs). Even running in the *same process*, they hit real friction getting columnar data efficiently into and out of a host language's native data structures, and this friction is what eventually led them to abandon MonetDBLite and build DuckDB from scratch. The paper's scope is specifically **large, simple data exports** — `SELECT *` or a column subset, not complex joins/aggregations — the exact pattern of pulling a table out to feed a Pandas dataframe or train an ML model. A key engineering constraint threaded through the whole lecture: **every optimization on the server side must also be implemented in every client driver**, or the data is useless (compress on the server with nothing to decompress on the client, or transpose row→column on the server with no un-transpose on the client, and the result is garbage). This is exactly why client drivers stay conservative — a feature must be reimplemented in every target language's driver, and fragmentation across drivers is a real risk. A further modern pressure: **serverless/Lambda functions** that spin up, connect, authenticate, run a few queries, do minor local processing, and tear down — paying for compute time, so expensive client-side deserialization is directly a cost problem, not just a latency one.

### 9. Design dimension 1 — row- vs. column-oriented wire formats, and PAX (25:51–28:14)
ODBC and JDBC are inherently **row-oriented APIs** by historical accident: both were designed in the early 1990s, years before column stores existed as real systems (the first column-store *theory* paper is from the early 1980s; the first real implementation the lecture credits, Sybase IQ, is from 1997-98) — most applications of that era fetched single business records (one order, one customer), a naturally row-oriented access pattern. Consequence: even a server storing data as a column store must **materialize rows** before sending them, because the row-oriented wire protocol and the row-by-row client iteration pattern (`result.next(); result.getInt(1)`) expect it. Flipping naively to send raw columns instead creates the opposite problem: reconstructing one tuple's values now requires interleaved iteration across every column's buffer, awkward client-side code. The fix is the same **PAX / hybrid batch model** this course introduced earlier in the semester: send data in row groups/batches small enough that a given tuple's data stays physically close together, while the data within each batch remains column-oriented internally — letting the client still operate on whole columns efficiently while the natural "give me a row" access pattern stays cheap.

### 10. Design dimension 1, continued — Apache Arrow and ADBC (28:14–29:37)
This batch-of-columns idea is exactly what **Apache Arrow** is. Arrow's specification for database connectivity, the **Arrow Database Connectivity (ADBC)** API, is a JDBC/ODBC-equivalent programming interface, but one that returns results as native Arrow vectors. A system that implements ADBC (the lecture names **Snowflake** as an example) lets a client issue a query and get back data already in Arrow form — ready to use directly with zero copying or deserialization. ADBC postdates the assigned paper (which predates Arrow's connectivity work entirely) but is presented as exactly the vector-based API the paper's authors were gesturing toward wanting.

### 11. Design dimension 2 — compression over the wire (29:37–33:26)
Mirrors the course's earlier storage-layer tradeoff between heavyweight, general-purpose block compression and lightweight, data-type-aware encoding:
- **General-purpose compression** (gzip, Snappy, Zstandard): construct the wire message exactly as normal, then compress the whole payload immediately before sending; the client reverses it. **Not on by default** for most systems — Oracle (added gzip support ~2013) and MySQL support it as an opt-in; a patch to add this to Postgres in 2018 never landed, so **Postgres's wire protocol has no compression support at all** as of the lecture (workaround: tunnel over SSH and compress that — an extra hop, called out as a hack). BigQuery applies gzip as part of its HTTP client protocol layer rather than a protocol-native feature.
- **Lightweight, column-aware encoding** (dictionary, run-length, delta, frame-of-reference): "nobody does this" in practice, except that **Arrow supports dictionary encoding out of the box** (not RLE/delta on top). The reason nobody bothers: this requires every client driver to also understand the same encoding scheme, and protocol version negotiation (a handshake at connect time, like SSH, where client and server agree on the lowest mutually-supported feature set) means old client drivers force the system down to the lowest common denominator anyway.
- These two choices are **not mutually exclusive** — you can column-encode, then gzip the result — though how you serialize/pad the data first (Section 14) strongly affects how much a subsequent generic compression pass actually gains.
- The tradeoff mirrors storage: slow/expensive communication channels justify paying more CPU to compress harder; larger chunks of data compress better; a fast network (low latency) makes compression's CPU cost not worth paying.

### 12. Design dimension 3 — serialization: roll-your-own vs. Protobuf/Thrift/FlatBuffers (33:26–36:50)
For **binary encoding** (the common case), the server sends the client the data in close to its own low-level native binary representation; the **client**, not the server, is responsible for resolving endianness mismatches (if the server stores little-endian and the client happens to run on a big-endian machine) — justified because there are always more clients than servers, so spreading that conversion cost across clients is cheaper in aggregate. The assigned paper argues for **rolling your own serialization format** rather than adopting an existing schema/serialization library (Protocol Buffers, **Thrift**, the newer and reportedly better **FlatBuffers**, Cap'n Proto): those libraries bring along infrastructure (threading models, buffer pools, in Thrift's case notably) that adds computational and storage overhead you may not need, in exchange for conveniences like automatic schema-version tracking as message formats evolve. A genuinely real (if unusual) counterexample the instructor was emailed about after making exactly this "nobody would do that" claim in a past class: a toy project (rendered in the transcript as "profane neb" — likely a niche, little-known system; cited honestly as uncertain) that both serializes its wire protocol *and* stores its data internally as raw Protocol Buffers, skipping (de)serialization entirely on every request because the on-disk and on-wire representations are already identical bytes — not endorsed as a good idea, but real.

### 13. Design dimension 3, continued — text encoding tradeoffs (36:50–38:53)
The simplest possible approach: run the equivalent of `to_string()` on every value regardless of type and send plain ASCII/UTF-8 text. Advantages: no endianness concerns (text has none), and the client can parse it into whatever binary form it wants locally. A genuine open problem the lecture raises via class discussion rather than resolving outright: **how do you represent a NULL value in a text protocol when the column itself is a string type**, and the literal string `"null"` would be ambiguous with an actual null? Raised options include a separate out-of-band null bitmap (mirroring how storage formats track nulls) versus relying on the literal string `NULL`/empty-string conventions — the class flags this as the system-specific detail that MonetDB (the paper's subject) has to handle, without the lecture resolving exactly how.

### 14. Design dimension 4 — fixed vs. variable-length encoding, worked through live (38:53–42:09)
A Socratic sequence on how to represent a string's length in a text-encoded protocol surfaces several real tradeoffs:
1. **Length-prefixed strings**: store the string's byte length immediately before its characters; the client reads the length, then reads exactly that many bytes.
2. **Null-terminated strings** (C-style): the client scans forward until it finds a terminator byte. Downside, surfaced via the class discussion: this is strictly *more* data than a fixed-width binary integer would need to represent the same value (e.g., converting a 32-bit integer like `123456` to its 6-character ASCII text form plus a length/terminator byte is larger than the raw 4-byte binary form) — texifying data, in this specific sense, moves in the opposite direction from compression.
3. **Fixed-length, padded fields** (the approach the lecture attributes to MonetDB): pad every value out to a declared maximum column width (e.g., a `VARCHAR(16)` with a 4-character value gets padded with spaces/zeros to 16 bytes). Argued, through class discussion, to actually be the best of the three for two concrete reasons: padding with a repeated byte (zeros/spaces) **compresses extremely well under gzip** afterward, since general-purpose compressors exploit exactly this kind of repetition; and fixed-width fields let a client **jump directly to any field by arithmetic offset**, with no need to scan for a terminator or first decode a length prefix before accessing data. The obvious failure mode (raised and acknowledged directly): a column declared `VARCHAR(1024)` holding mostly 1-character strings wastes enormous space per row if you don't also compress — "people are stupid, you see all sorts of crazy things on real databases."
No system attempts to dynamically choose among these per-column or per-query based on the data's actual shape — that adaptive intelligence is explicitly called out as not worth the added engineering and client-driver-support burden for any system covered.

### 15. Benchmark results I — single-tuple protocol overhead across real systems (42:09–51:45)
The paper's first experiment measures pure protocol/infrastructure overhead by sending just **one tuple** from server to client, isolating message-construction cost from any actual data-volume cost. All systems except **Hive** (which uses JDBC) are accessed via **ODBC**. Findings, ranked fastest to slowest:
- **MonetDB**, despite using **text encoding** (the "worse" choice on paper), lands as the **second- or third-fastest** system overall — faster than most binary-protocol competitors — because its protocol construction is simply **simpler** with less infrastructure overhead layered on top, which dominates at this tiny message size.
- **Hive is the slowest**, attributed to its use of **Thrift**: Thrift requires copying data into and out of Thrift-specific buffers on both server and client (extra memory copies), and also transmits additional structural metadata describing the message's shape on every request — overhead that's fixed regardless of how little actual data is being sent, so it dominates for a single-tuple payload.
- **DB2 is the second-slowest** (with Oracle showing a related but less severe pattern): both are proprietary, closed-source protocols, but the paper's authors speculate (since they can't see the implementation) that both systems are **reimplementing their own acknowledgement/retransmission logic on top of TCP/IP's own** — redundant chattiness, not an inherent property of binary protocols, since other binary protocols in the same benchmark are much faster. (A class question about whether this might stem from a UDP-based design underneath is explicitly answered "I have no idea," flagged honestly as unconfirmed.)
- For context on scale: the actual TPC-H single-tuple payload here is under a kilobyte, yet protocol overhead alone drove multi-second latency differences for some systems — confirming overhead, not data volume, is the single-tuple experiment's entire story.

### 16. Historical digression — why Hive exists and why it's slow (50:02–51:45)
In the late 2000s, as Hadoop/MapReduce was ascendant and the relational-database research community was (in Pavlo's framing) pointing out that 1990s parallel-database ideas (declarative SQL, partition-aware processing) were being reinvented, **Hive** emerged as a SQL-to-MapReduce translator so people could avoid hand-writing MapReduce jobs in Java. It is explicitly characterized as "the stop-gap solution" of its era — "not a great system," which is why Facebook (Hive's original author) later replaced it internally with **Presto**. This context explains, rather than excuses, the single-tuple benchmark's finding that Hive is by far the slowest system tested.

### 17. Benchmark results II — scaling to a million tuples, and the compression crossover point (51:45–54:47)
The second experiment sends **one million tuples** from TPC-H while artificially varying simulated **network latency** along the x-axis (log scale). Key findings:
- Comparing **MySQL with gzip** vs. **MySQL without gzip**: on a fast network, the uncompressed version wins — the CPU cost of compression isn't worth paying when transfer itself is cheap, echoing the identical tradeoff this course covered for S3/object-store reads. As simulated latency rises (the lecture's own example: 100ms), the **compressed** version overtakes the uncompressed one, because at that point network transfer time, not CPU time, is the dominant cost, and sending fewer bytes wins even with the added compression overhead. **No system attempts to adaptively switch between these based on observed conditions** — it's a static, administrator-set choice per system.
- Across every protocol benchmarked except **Hive** and **MonetDB**, all systems are binary; at slow network speeds the ranking shifts: **Oracle**, one of the fastest systems on a fast network, becomes the **second-slowest** as the network gets slower — again speculated (not confirmed, since it's proprietary) to be its own redundant application-layer acknowledgement logic becoming the dominant cost once raw transfer time stops being the bottleneck. **DB2 remains the slowest regardless of network speed.** **Hive actually overtakes DB2** at slower network speeds. **MonetDB remains competitive (third-fastest) even at scale**, again due to protocol simplicity outweighing the theoretical inefficiency of text encoding.
- A class question about whether other proprietary binary protocols (e.g., Oracle's) would show the same compression-crossover benefit as MySQL's is answered as an educated "probably yes" — not independently verified in the lecture, since the exact bits differ but the underlying binary-protocol structure is comparable.

### 18. Benchmark results III — native Arrow transfer and RDMA, from the instructor's own research (54:47–58:29)
A second, separate paper — the instructor's own prior work with a former master's student (now a PhD student at MIT) and **Wes McKinney** (Apache Arrow's creator) — measured how fast a **7GB** `ORDER_LINE` table from TPC-C could be extracted into a client doing no computation of its own, purely to isolate transfer speed. Using the instructor's own prior system (**Peloton**/its successor **NoisePage**, which stored cold data natively as Apache Arrow internally), four configurations were compared, from slowest to fastest:
1. **Default Postgres wire protocol**, row-oriented, uncompressed — the baseline.
2. **A vectorized/PAX-style version of the Postgres wire protocol** — the paper's own proposed improvement, sending data in row-group batches rather than row-by-row.
3. **An early precursor to ADBC** — the data is already stored natively as Arrow in-memory, so results are shoved out directly in their native Arrow form with **zero translation step**, straight to the Python client.
4. **RDMA** (using, per the instructor's recollection, InfiniBand) — a network accelerator doing kernel bypass, moving data directly from memory onto the NIC with no intervening CPU copy, still sending native Arrow blocks.
Each successive step removes one layer of copying/translation, and the measured performance improves correspondingly; the lecture's framing is explicit that **native Arrow transfer, not raw network hardware tricks, is "the right way to go"** for a new system today, and that this is specifically compatible with (not opposed to) using a system's own internal storage format for inter-operator and inter-worker data exchange too — if everything inside the system is already Arrow, the same zero-copy infrastructure is reused for intermediate results, not just client-facing output.

### 19. OS networking bottlenecks: why the standard TCP/IP path is slow (58:29–1:00:56)
Standard OS networking relies on an **interrupt-driven model**: a context switch is triggered whenever new data arrives on the NIC, which is comparatively expensive; data then gets copied first into the **kernel's own internal buffers**, then copied *again* into the requesting application's **user-space buffers** before the application can touch it — at least two full memory copies plus scheduling overhead for every incoming message, on top of the kernel's own internal threads managing their own locks/latches for shared data structures. Pavlo's framing: the OS is needed for genuinely privileged operations (allocating memory, scheduling processes) but should otherwise be avoided as much as possible for performance-critical paths — explicitly generalizing the same philosophy this course has applied to disk I/O (direct I/O, bypassing the page cache) to the networking stack.

### 20. Kernel bypass approach 1 — DPDK and SPDK (1:00:56–1:05:11)
**DPDK** (Intel's **Data Plane Development Kit**) is a set of user-space libraries letting an application talk **directly to the NIC**, bypassing the kernel's network stack entirely; its storage-world analog is **SPDK** (**Storage Performance Development Kit**), also from Intel. Both treat the hardware device as a **raw device**, explicitly breaking the Unix "everything is a file" abstraction the OS normally provides. The direct consequence: with the kernel's TCP/IP stack removed from the picture, **the application itself must reimplement TCP/IP** (sequence numbers, acknowledgements, retransmission) from scratch or via an open-source user-space reimplementation like **F-Stack**. The benefit is zero-copy access to raw packet buffers; the cost is real engineering burden. Per the lecture, **only two real systems are known to actually use DPDK**: **ScyllaDB** (a C++ reimplementation of Cassandra's ideas, built on the **Seastar** framework) — whose own engineers reportedly described DPDK as "a total nightmare to deal with," now disabled by default; and **Yellowbrick**, used only in its backend between its own worker nodes, not client-facing. The instructor's own team directly attempted to use F-Stack to speed up a Postgres proxy and **could not make it work**: "the engineering cost is just way too high." The lecture's own summary metaphor for kernel bypass generally: promising a big win but delivering a worse experience ("like peeing your pants 'cause you're cold... you regret it pretty quickly").

### 21. Kernel bypass approach 2 — RDMA and RoCE (1:05:11–1:07:50)
**RDMA** (Remote Direct Memory Access) lets a client read/write memory on a *remote* machine's hardware as if it were local — analogous conceptually to NVMe for storage. The client must know the exact remote memory address it wants (given appropriate permissions); hardware handles fetching the data and returning it **without ever notifying the remote CPU** that the transfer happened, which raises but does not block a security question in class discussion (answered: mitigated by running strictly inside a private network, never exposed to the public internet — directly relevant to Oracle's deployment model below). RDMA historically required **InfiniBand** hardware (sold by **Mellanox**, since acquired by **Nvidia**, which separately also offers **NVLink**); **RoCE** (RDMA over Converged Ethernet) is a newer, more accessible variant running over standard Ethernet. The lecture's only named production example of RDMA being sold directly as a feature is **Oracle Exadata**, where customers buy a tightly-coupled rack of compute and storage hardware that uses RDMA between the two — justified by the scale of investment (described as "millions of dollars," on-premises, in a locked cage, with traffic confined strictly between those two pieces of hardware). AWS offers RDMA access, but only between machines you control directly, with meaningfully more setup effort than a managed service.

### 22. Kernel bypass approach 3 — io_uring, and the ClickHouse cautionary tale (1:07:50–1:13:35)
**io_uring** is a Linux extension (originally storage-only, extended to networking roughly two years before this lecture) that cleans up the older asynchronous I/O (AIO) API. Mechanically: the application submits a request (e.g., "fetch this data from this device") into a **circular buffer**, and is notified via a callback (or, per class discussion, can instead poll for completion or block, depending on which of several available library interfaces is used across Rust, C++, and other language bindings) once the kernel has completed it in its own kernel thread. This is explicitly **not full kernel bypass** — the OS still physically marshals data to/from the device — but it avoids the overhead of a blocking system call that stalls the calling thread while waiting. Known real adopters, per the lecture: **QuestDB** (a Java-on-top, JNI-to-C++ system built by London HFT engineers) added io_uring around 2022; **TigerBeetle** (written in **Zig**, not Rust) uses it for its transactional storage layer. The lecture's **extended cautionary case study is ClickHouse**: a 2021 ClickHouse engineering blog post promised io_uring would be "a big win" and the author submitted a pull request; by 2022, the **same original ClickHouse developer and then-CTO** commented on that very PR that the change had become "an engineering nightmare" — so complex that even the experienced engineer who wrote the code couldn't explain rare, intermittent query hangs it introduced through their own testing. ClickHouse **merged the code anyway**, and by a February 2023 livestream the same person was publicly describing it as "the magic pill to make I/O less slow" — yet a few months after *that*, the same developer posted on the same PR thread that he "didn't observe io_uring to me much slower, but also have no big expectations 'cause I wasn't able to find cases when it's faster," directly walking back the earlier framing in response to another user reporting io_uring made their queries *slower* when enabled. Pavlo's own diagnosis, confirmed by a class question: every one of these systems' core query-execution code remains fundamentally **synchronous/blocking** internally, so io_uring's only real available benefit in that architecture is **batched request submission** (issue several reads at once, process whichever complete first, rather than one-at-a-time blocking calls) — not genuine asynchronous overlap with ongoing computation, which would require a much deeper rewrite of the execution engine itself. Verdict: "the jury is still out... this is still pretty bleeding edge."

### 23. User-space bypass and eBPF (1:13:35–1:17:54)
A conceptually opposite strategy to kernel bypass: instead of pulling kernel-layer logic *up* into user space, push selected **database logic down into the kernel**, avoiding the user-space copy entirely for data that doesn't need to be retained long (e.g., forwarding a packet, or recording "I received this acknowledgement" without further processing). **Kernel modules** could technically do this for decades, but are painful: a bug crashes the entire kernel ("kernel panic"), and some environments refuse to load unsigned/unverified kernel code at all for security reasons. What makes this newly practical is **eBPF** (extended **Berkeley Packet Filter** — BPF itself dates to the early 1990s on BSD, later ported to Linux, originally just a DSL for specifying packet-filtering/forwarding rules). eBPF generalizes this into a way to write genuinely useful, safety-**verified** code that the kernel JIT-compiles and loads dynamically, without recompiling or rebooting the kernel. Safety is enforced by sharply restricting what an eBPF program is allowed to do (no dynamic memory allocation, no unbounded loops): the program is compiled to bytecode, then run through a **verifier** that performs branch-expansion analysis across every possible path the program could take and rejects it if the instruction count exceeds a limit — a deliberate, conservative static bound on worst-case behavior, specifically to prevent a buggy eBPF program from hanging or crashing the kernel it's loaded into. Already widely used in production for observability (Netflix is named as a heavy adopter for exactly this). As the API has expanded (the lecture credits ongoing work by a named CMU student, "Matt," referred to only by first name) it's become possible to push substantially more actual database logic into the kernel via eBPF than its packet-filtering origins would suggest — whether that's a *good* idea architecturally is described as an open research question, not a settled one.

### 24. eBPF applied to a real Postgres-protocol proxy (1:17:54–1:19:25)
A concrete benchmark from the CMU student's own research: reimplementing a **Postgres wire-protocol proxy** — a component that sits in front of the real Postgres server, holds the pool of actual backend connections, and simply forwards client packets to whichever backend connection they belong to, doing no computation of its own. Compared against: **PgBouncer**, the most common real-world Postgres proxy, which runs entirely in user space using hand-written assembly coroutines that directly overwrite other threads' call stacks to control which "thread" runs next (described as "very impressive but very complicated"); **Odyssey**, a Yandex-authored fork of PgBouncer; and the student's own **eBPF-based design**, where authentication and SSL setup still happen in user space (since those need richer logic than eBPF safely allows) but the actual steady-state packet forwarding happens entirely inside the kernel via eBPF, skipping the kernel→user-space copy for every forwarded packet. Headline result: **on small machines specifically, the eBPF version shows a meaningfully larger performance improvement**, precisely because it eliminates the copy overhead that dominates relatively more on constrained hardware. Pavlo's framing: eBPF won't solve everything this lecture covers, but is likely to see substantially more real-world database adoption over roughly the next decade as its capabilities keep expanding — a more promising bet than DPDK or (for some workloads) io_uring.

### 25. Client-side cost: Pandas, ADBC, and ConnectorX (1:19:25–1:21:34)
Running short on time, Pavlo compresses the client-side half of the story: for JDBC/ODBC-style row-at-a-time consumption, the client-side copying overhead into application data structures is comparatively minor; but for a **data scientist pulling a result set directly into a Pandas DataFrame**, it is not. A cited experiment (via MySQL's Pandas SQL API) shows the actual query execution time is small relative to the total cost of **copying result bytes off the wire and converting them into a DataFrame** — the dominant cost is the conversion step, not the database's own query processing. **ADBC with Arrow solves this directly**: if the client's Python code can operate natively on Arrow data with no conversion, this cost disappears entirely; if the target system doesn't support ADBC (as Pavlo notes MySQL and Postgres as named examples do not), the conversion penalty is unavoidable without restructuring the query itself. The described workaround, used by the real tool **ConnectorX** (via Rust, interoperating with Polars and the Modin DataFrame library among others): instead of issuing one query and letting a single thread populate the entire result DataFrame, the caller supplies partitioning hints (e.g., range-partitioning predicates), and ConnectorX **rewrites the one query into several range-restricted sub-queries**, dispatches them concurrently from multiple threads, and has each thread populate its own chunk of the destination DataFrame directly and in parallel — a practical alternative to ADBC for systems that don't support it.

### 26. Closing: takeaways and next class (1:21:34–1:22:53)
The wrap-up, verbatim in spirit: database networking protocols matter a lot (this is often the actual bottleneck, not query execution); kernel bypass can genuinely help, but the engineering cost is real and painful in practice; eBPF is the technology Pavlo expects to see the most real-world uptake from over roughly the next decade, as its API keeps expanding. Next class begins a three-lecture arc on **query optimization** ([[Lecture 13 - Query Optimizer Implementation 1]]), which Pavlo frames as core material the class needs before shifting to reading papers about real production systems for the remainder of the semester; he notes he hasn't yet finalized the reading for the very first optimizer lecture because no single paper fits well, promising to post an update.

> **Editorial note on transcript quality.** The auto-generated transcript's final ~15-20 seconds (roughly 1:22:53 onward, after the lecture's substantive close and a brief "[Music]" marker) consists of unrelated song lyrics — almost certainly outro-music bleed-through misrecognized as speech, the same artifact noted in [[Lecture 8 - Query Scheduling and Coordination]]'s transcript. It contains no instruction-like text and was not acted on; it is omitted from the summary above. The transcript also contains numerous automatic-speech-recognition (ASR) mis-transcriptions of proper nouns (e.g., "Kiki melon University" for "Carnegie Mellon University," "cbase" for "Sybase," "R rdus" for "Redis," "Scalia DBS" for "ScyllaDB," "sear" for "Seastar," "fin ban" for "InfiniBand," "melanox" for "Mellanox," "Rocky" for "RoCE," "EPF" for "eBPF," "profane neb" for an unidentified toy project, "Quest B"/"Quest EB" for "QuestDB"), which are corrected in this note's prose based on well-documented, verifiable real-world technology names matching the described characteristics; where a correction could not be confidently verified (the "profane neb" toy project), it is flagged explicitly rather than guessed at further.

## Core concepts (quick-scan version)

| Concept | What it is |
|---|---|
| ODBC | Microsoft + Simba Technologies' early-1990s database-agnostic C connectivity standard; device-driver model (vendor ships the driver). |
| JDBC | Java's equivalent of ODBC (mid-1990s); four historical bridging strategies, converging on pure-Java native wire-protocol drivers. |
| Wire protocol | The actual request/response bytes between client driver and database server — this lecture's real subject, independent of which connectivity API (ODBC/JDBC/raw) sent the query. |
| Protocol reuse | Building a new system atop an existing protocol (commonly Postgres's or MySQL's, ~50/50 split; Redis's a distant third) inherits that ecosystem's drivers for free; Snowflake is the notable exception, writing its own from scratch. |
| MonetDBLite paper | By Hannes Mühleisen and Mark Raasveldt (later DuckDB's creators); studies large simple data exports (not complex queries), from the project that directly preceded DuckDB. |
| Row- vs. column-oriented wire format | ODBC/JDBC are row-oriented by 1990s historical accident; naive columnar transmission is awkward for tuple reconstruction; PAX/batching is the fix. |
| Apache Arrow / ADBC | A standard in-memory columnar format plus a JDBC/ODBC-equivalent connectivity API (ADBC) that returns native Arrow vectors with zero copy/deserialization. |
| Wire compression | gzip/Snappy/Zstandard (generic, opt-in on few systems — not Postgres) vs. column-aware encoding (dictionary/RLE/delta — essentially unused except Arrow's built-in dictionary support); not mutually exclusive, but rarely combined in practice. |
| Serialization choice | Roll-your-own binary (paper's recommendation, avoids extra infrastructure) vs. Protobuf/Thrift/FlatBuffers/Cap'n Proto (schema versioning convenience, extra overhead). |
| Text vs. binary encoding | Text avoids endianness issues and eases client-side parsing but inflates size (texifying data moves opposite to compression) unless heavily compressed afterward. |
| Fixed vs. variable-length fields | Length-prefix or null-terminator (compact but requires scanning/arithmetic to skip) vs. fixed-width padding (wastes space on short values but compresses well and allows O(1) offset jumps). |
| Kernel bypass — DPDK/SPDK | User-space direct NIC/storage access, breaking "everything is a file"; requires reimplementing TCP/IP yourself; real-world adoption is rare and painful (ScyllaDB, Yellowbrick backend only). |
| RDMA / RoCE | Remote memory access without notifying the remote CPU; needs InfiniBand (RoCE: standard Ethernet); Oracle Exadata is the lecture's named production example. |
| io_uring | Linux async I/O via circular submission/completion buffers; not full kernel bypass; ClickHouse's own adoption saga shows the claimed benefit was walked back by its own author. |
| eBPF | Verified, dynamically-loadable kernel programs (descended from Berkeley Packet Filter); pushes selected database logic into the kernel; shows real wins on small machines for a Postgres proxy use case. |
| Client-side cost (Pandas) | DataFrame conversion, not query execution, dominates total time for data-science-style extraction; ADBC (Arrow-native) or ConnectorX's parallel range-partitioned sub-queries both work around it. |

## Explain it simply (the Feynman test)
Imagine a huge library (the database) and a reader (your application) who wants a stack of books. ODBC and JDBC are like a universal library-card system invented back when every reader only ever wanted *one book at a time, cover to cover* — so the whole check-out process is optimized around handing over one complete book, then the next. That worked fine in the 1990s. Today, a lot of readers (data scientists) don't want whole books one at a time — they want the **table of contents of every book at once**, as a giant spreadsheet, so they can crunch numbers on it. Making a 1990s one-book-at-a-time checkout desk hand over spreadsheets is clunky: the librarian has to re-staple everything into book form first (row materialization), hand it over, and then the reader has to un-staple it back into spreadsheet form on their end (client-side DataFrame conversion) — both steps cost real time and neither was ever necessary if you'd just handed over the spreadsheet directly. Apache Arrow is the "we now have a spreadsheet checkout desk" fix: both sides agree to speak spreadsheet natively, and the re-stapling disappears.

Kernel bypass (DPDK/RDMA/io_uring) and eBPF are a separate, lower-level problem: your librarian doesn't hand you books directly — there's a mailroom (the operating system) in between that photocopies every book twice (once into its own filing cabinet, once into yours) before you ever see it, because the mailroom's standard procedure assumes it has no idea who you are or what you want. Kernel bypass says "let me walk past the mailroom entirely and grab books straight off the shelf" — fast, but now you've taken over the mailroom's whole job (sorting, verifying addresses) yourself, which turns out to be a lot more work than it looked like. eBPF is a cleverer middle path: instead of walking past the mailroom, you leave the mailroom a small, pre-approved, can't-possibly-break-anything note ("if a package for address X shows up, just forward it to shelf Y, don't photocopy it twice") — you get some of kernel bypass's speed without having to run the whole mailroom yourself.

## First-principles breakdown
**Claim**: modern database systems should transmit query results as native Apache Arrow columnar batches rather than through ODBC/JDBC-heritage row-oriented wire protocols.

**Decomposition into more basic truths**:
1. *A protocol's "natural" shape is frozen at its design time, not re-derived later.* ODBC (early 1990s) and JDBC (mid-1990s) are row-oriented for a reason that has nothing to do with inherent correctness — column stores essentially didn't exist as production systems yet (Sybase IQ, ~1997-98, is the lecture's first real example). The protocols optimize for the dominant workload shape *of their era* (fetch-one-record business applications), not for any timeless property of data transmission.
2. *Every format conversion on one side requires the identical conversion capability on the other side, and this is a hard constraint, not a preference.* The lecture states this almost as a physical law of client-server protocols: compress on the server with no decompression on the client, and the data is simply unusable — not merely suboptimal. This single constraint is the root cause behind nearly every "nobody does X" finding in the lecture (column-aware wire encoding, non-default compression): the feature isn't technically hard to build once, it's hard to get adopted everywhere it must be adopted simultaneously.
3. *Removing a format mismatch removes real, measurable cost, not hypothetical cost.* The instructor's own Peloton/NoisePage/Arrow benchmark (Section 18) is a controlled progression — same data, same client, successively fewer translation steps — and each step removing one translation/copy measurably sped things up. This is a case where the chain of reasoning ("row materialization is wasted work if the underlying storage was already columnar") is independently confirmed by a real, not merely theoretical, experiment.
4. *Convergent industry behavior corroborates the claim independently of the lecture's own argument.* Arrow, ADBC, and Arrow Flight SQL (the latter not named directly in this lecture's transcript, but the de facto wire protocol most ADBC drivers actually use underneath — see community research below) emerging as a real, growing standard — rather than staying a one-off research idea — is evidence the underlying problem (expensive row/column impedance mismatch at the client boundary) is real and general, not specific to any one system's quirks.

**What's empirically grounded vs. anecdotal**: the single-tuple and million-tuple benchmark numbers (Sections 15, 17) come from the assigned paper's own published experiments — real, if from one specific paper's test harness. The Peloton/NoisePage/Arrow/RDMA comparison (Section 18) is the instructor's own co-authored research, presented without an independent third-party replication in this lecture. The DB2/Oracle "probably reimplementing their own acks" explanation is explicitly labeled speculation by the paper's own authors, since neither protocol's implementation is observable (closed source) — the lecture is careful to flag this itself rather than presenting it as confirmed fact.

**Where the rebuild reveals a boundary condition**: the claim "Arrow-native transfer is strictly better" has a real boundary the lecture itself surfaces without fully resolving: for small, row-at-a-time OLTP-style access (a single customer lookup via JDBC), the row-materialization overhead this lecture worries about barely matters — the entire motivating cost (Pandas DataFrame conversion dominating total time, Section 25) is specific to **bulk, columnar-shaped export workloads**, not to request/response database access generally. The fix is not "always use Arrow," it's "use Arrow when the workload's natural shape is columnar," which the lecture's own framing (focused entirely on `SELECT *`-style exports) implicitly concedes without stating the boundary explicitly.

## Visual representation

```mermaid
sequenceDiagram
    participant App as Application / Pandas
    participant Driver as ODBC/JDBC/ADBC Driver
    participant Net as Wire Protocol (TCP/IP)
    participant Server as Database Server

    App->>Driver: Execute SQL query
    Driver->>Net: Serialize query string
    Net->>Server: Query bytes arrive
    Server->>Server: Parse, plan, optimize, execute (columnar storage)
    Note over Server: Row-oriented wire protocol path:<br/>materialize columns back into rows
    Server->>Net: Row-oriented, text/binary-encoded result bytes
    Net->>Driver: Result bytes arrive
    Driver->>App: Row-by-row iteration (result.next(), getInt(1)...)

    Note over Server,App: Arrow/ADBC path — no row materialization, no client-side reconversion
    Server-->>Net: Native Arrow columnar batches, already in wire form
    Net-->>Driver: Same bytes, zero-copy
    Driver-->>App: Arrow vectors usable directly (e.g. DataFrame) — no deserialization step
```

```mermaid
flowchart TD
    A[Query result ready, columnar in memory] --> B{Wire format choice}
    B -->|ODBC/JDBC legacy path| C[Materialize to rows]
    C --> D[Text or binary encode]
    D --> E{Compress?}
    E -->|Fast network| F[Send uncompressed]
    E -->|Slow network| G[gzip/Snappy/Zstd, then send]
    F --> H[Client: parse rows, build app objects / DataFrame]
    G --> H

    B -->|Arrow/ADBC path| I[Send native Arrow batches directly]
    I --> J[Client: use Arrow vectors directly, zero-copy]

    classDef slow fill:#fdd,stroke:#a33;
    classDef fast fill:#dfd,stroke:#3a3;
    C:::slow
    H:::slow
    J:::fast
```

## Worked example — built directly in your vault
The lecture's central, most quantifiable claim is that row-oriented, text-serialized protocols cost real, measurable time versus columnar/binary serialization, and that this gap grows with result-set size. `Examples/Lecture12-protocol_comparison.py` builds a small, self-contained demo of exactly this effect using only the Python standard library:

1. **A "server"** holding a synthetic result set as separate column arrays (simulating columnar storage) — integers, floats, and fixed-width strings.
2. **A naive row-oriented, text-serialized protocol**: materializes rows from the columns, converts every value to its ASCII string form, length-prefixes each field, and concatenates everything into one byte string — mirroring the lecture's Section 9 (row materialization) and Section 13 (text encoding) combined.
3. **A batched, columnar, binary-serialized protocol**: packs each column directly using Python's `struct` module (fixed-width binary, no per-value text conversion, no row materialization) — mirroring the lecture's PAX/Arrow-style approach (Sections 9-10).
4. Both protocols are measured for **serialized size** and **wall-clock serialize+deserialize time** on the same underlying data, scaling from a few hundred to tens of thousands of rows, with a self-check assertion that the columnar/binary approach is faster to (de)serialize at every scale tested — reproducing the lecture's core timing finding in miniature (size alone is more nuanced: like the lecture's own MonetDB text-protocol result in Section 15, naive text encoding of small values can actually be *smaller* than fixed-width binary, which is why the self-check asserts on time, not size).

```python
"""
Lecture 12 — Row-oriented/text vs. columnar/binary wire-protocol serialization,
reproducing (in miniature) the lecture's core finding: materializing rows and
text-encoding them costs real, measurable time and space versus sending
columnar, binary-packed batches directly (the Arrow/ADBC-style approach).

shortcut: this models only serialization/deserialization cost, not actual
network transfer, compression, or the row/column impedance mismatch on a
real client API (e.g. JDBC's result.next()/getInt() pattern) — it isolates
just the encoding choice the lecture's Sections 9, 13, and 14 describe.
Upgrade: add a simulated network-latency parameter (time.sleep per chunk)
to also reproduce the lecture's Section 17 compression-crossover finding.
"""
import random
import struct
import time

random.seed(12)


def make_columnar_dataset(num_rows):
    """A 'server-side' result set already stored as separate columns."""
    ids = [i for i in range(num_rows)]
    values = [round(random.uniform(0, 1000), 3) for _ in range(num_rows)]
    names = [f"item_{i % 500:04d}" for i in range(num_rows)]  # fixed 9-char width
    return {"id": ids, "value": values, "name": names}


def serialize_row_oriented_text(columns):
    """Naive ODBC/JDBC-heritage path: materialize rows, text-encode every
    field, length-prefix each field (Sections 9 + 13 + 14, option 1)."""
    num_rows = len(columns["id"])
    out = bytearray()
    for i in range(num_rows):
        for col in ("id", "value", "name"):
            field_text = str(columns[col][i]).encode("ascii")
            out += len(field_text).to_bytes(2, "little")
            out += field_text
    return bytes(out)


def deserialize_row_oriented_text(blob):
    rows = []
    pos = 0
    row = []
    while pos < len(blob):
        length = int.from_bytes(blob[pos:pos + 2], "little")
        pos += 2
        field = blob[pos:pos + length].decode("ascii")
        pos += length
        row.append(field)
        if len(row) == 3:
            rows.append(tuple(row))
            row = []
    return rows


def serialize_columnar_binary(columns):
    """Arrow/ADBC-style path: pack each column directly as fixed-width
    binary, no text conversion, no row materialization (Section 9 + 10)."""
    num_rows = len(columns["id"])
    out = bytearray()
    out += struct.pack(f"<{num_rows}q", *columns["id"])          # int64 column
    out += struct.pack(f"<{num_rows}d", *columns["value"])        # float64 column
    for name in columns["name"]:
        out += name.encode("ascii").ljust(9, b"\x00")             # fixed-width string column
    return bytes(out)


def deserialize_columnar_binary(blob, num_rows):
    pos = 0
    ids = struct.unpack_from(f"<{num_rows}q", blob, pos)
    pos += 8 * num_rows
    values = struct.unpack_from(f"<{num_rows}d", blob, pos)
    pos += 8 * num_rows
    names = []
    for i in range(num_rows):
        chunk = blob[pos:pos + 9]
        names.append(chunk.rstrip(b"\x00").decode("ascii"))
        pos += 9
    return {"id": ids, "value": values, "name": names}


def benchmark(num_rows):
    columns = make_columnar_dataset(num_rows)

    t0 = time.perf_counter()
    text_blob = serialize_row_oriented_text(columns)
    _ = deserialize_row_oriented_text(text_blob)
    text_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    bin_blob = serialize_columnar_binary(columns)
    _ = deserialize_columnar_binary(bin_blob, num_rows)
    bin_time = time.perf_counter() - t0

    return len(text_blob), len(bin_blob), text_time, bin_time


def self_check():
    # Note: at small row counts, naive text encoding can actually be *smaller*
    # than fixed-width binary (e.g. a 2-digit int costs 3 text bytes vs. 8
    # binary bytes) — this mirrors the lecture's own finding (Section 15) that
    # MonetDB's text protocol was competitive, even faster, than some binary
    # ones, because raw size isn't the only cost. What the lecture's benchmarks
    # (Sections 15-18) consistently show instead is serialize+deserialize
    # *time*: per-value text conversion and length-prefix bookkeeping cost more
    # CPU per row than struct-packing whole columns at once, and that gap
    # should widen as row count grows.
    for n in (500, 5000, 20000):
        text_size, bin_size, text_time, bin_time = benchmark(n)
        print(f"rows={n:>6}  text: {text_size:>8}B {text_time*1000:7.2f}ms   "
              f"binary: {bin_size:>8}B {bin_time*1000:7.2f}ms")
        assert bin_time < text_time, (
            "Expected columnar binary (de)serialization to be faster than "
            "row-oriented text (de)serialization — if this fails, check "
            "whether per-row Python-level overhead changed."
        )
    print("Self-check passed: columnar/binary encoding beat row-oriented/text "
          "encoding on (de)serialization time at every scale tested.")


if __name__ == "__main__":
    self_check()
```

Run it with `python3 Examples/Lecture12-protocol_comparison.py`. Verified output (this session): at 500/5,000/20,000 rows, binary (de)serialization ran roughly 3-8x faster than text (0.29ms vs. 0.93ms at 500 rows, widening to 4.70ms vs. 36.64ms at 20,000), since struct-packing a whole column at once has far less per-value Python-level overhead than looping over text conversions and length-prefix bookkeeping per field per row. Payload size was mixed at small scale (text was actually ~200 bytes *smaller* at 500 rows, since small integers cost fewer ASCII digits than their fixed 8-byte binary form) but binary pulled ahead on size too by 20,000 rows — a small, local echo of the lecture's Section 15 finding that MonetDB's text protocol was genuinely competitive on overhead despite being "the worse choice on paper," and of Section 18's progressively-less-copying result.

## Real-world implementation guide
1. **Default to reusing an existing wire protocol (Postgres's or MySQL's) for a new system**, not inventing your own, per Section 7 — the driver-ecosystem inheritance is close to free and the lecture frames Snowflake's from-scratch choice as justifiable only given its specific era and resources, not as a template to copy by default today.
2. **If your workload is bulk/analytical export (data science, ML feature extraction, `SELECT *`-style access), check whether your database supports ADBC or any Arrow-native transfer path before accepting JDBC/ODBC's row-at-a-time default** — per Section 25, the DataFrame-conversion cost this avoids is frequently larger than the query execution cost itself.
3. **Treat wire compression as a network-latency-dependent, not CPU-availability-dependent, decision** — per Section 17's crossover finding, enable it only once your deployment's actual network path is slow enough that transfer time, not CPU time, dominates; don't enable it reflexively "for safety."
4. **Before reaching for DPDK, RDMA, or io_uring, read Sections 20-22 again and weigh the real adoption evidence**: DPDK's two known adopters both report serious pain, RDMA realistically requires either specialized hardware or a fully private network you control end-to-end, and io_uring's most visible real-world case study (ClickHouse) shows its own original advocate walking back the claimed benefit — none of these are "free wins," and for most teams the engineering cost will exceed the gain unless you are specifically latency-bound at the OS layer and have already exhausted protocol-level optimizations (Sections 9-14).
5. **If you're building any kind of database proxy, connection pooler, or protocol-forwarding layer, investigate eBPF before hand-rolling a user-space solution** (per Section 24) — the real benchmark the lecture cites shows measurable wins specifically on smaller machines, where copy overhead is proportionally more painful.
6. **If you roll your own binary serialization format (per Section 12's recommendation over Protobuf/Thrift/FlatBuffers), budget real engineering time for exactly the null-handling, data-type-size, and endianness bookkeeping Section 6 and 13 describe** — this is explicitly "more work" than adopting an existing library, chosen deliberately to avoid that library's unwanted infrastructure, not because it's less work overall.

## What the source doesn't tell you — community perspective
- **Arrow Flight SQL, not named in this lecture's transcript, is the actual wire protocol most real ADBC drivers use today.** The lecture discusses ADBC (Section 10) as a connectivity *API* but never names the gRPC-based **Arrow Flight SQL** protocol that most production ADBC driver implementations (Snowflake, BigQuery, and others) actually speak underneath that API as of 2024-2025. Per the Apache Arrow project's own documentation, Flight SQL is explicitly designed to let any client speak one protocol while querying many different Arrow-native or Arrow-adapted database backends — the same driver-ecosystem-inheritance benefit the lecture itself praises MySQL/Postgres wire-protocol reuse for (Section 7), now applied at the Arrow layer. Source: [Apache Arrow Flight SQL overview](https://arrow.apache.org/docs/format/FlightSql.html).
- **ADBC adoption is real but still partial, and growing specifically among cloud analytical warehouses, not general-purpose OLTP systems.** As of the Arrow project's own ADBC status documentation, drivers exist for Snowflake, BigQuery, PostgreSQL (via a community driver, notably *not* native), SQLite, DuckDB, and a handful of others — but mainstream OLTP systems like production MySQL and Postgres itself still lack first-party ADBC support, meaning the lecture's own Section 25 caveat ("if your system doesn't support ADBC... you have to pay this penalty") still applies broadly outside the analytical-warehouse niche as of this note's writing. Source: [Apache Arrow ADBC project documentation](https://arrow.apache.org/adbc/current/driver/status.html).
- **The io_uring + ClickHouse saga the lecture describes has continued evolving since 2024, with the pattern of qualified, workload-dependent benefit (not a clean win) persisting.** Community discussion on the ClickHouse GitHub issue tracker and associated blog commentary into 2024-2025 continues to show io_uring support remaining opt-in/experimental in ClickHouse rather than becoming a default, corroborating the lecture's own "jury is still out" framing rather than resolving it one way or the other. Source: [ClickHouse io_uring related GitHub discussion](https://github.com/ClickHouse/ClickHouse/issues/40820) (the PR/issue thread the lecture itself references).
- **eBPF's application to database-specific networking (not just general observability) remains a narrow, actively-researched niche rather than a widely shipped production technique**, consistent with the lecture's own framing of it as "going to get more uptick... as eBPF gets more expressive" rather than already mainstream. The broader eBPF ecosystem (Cilium, Netflix's own public tooling) is mature for general networking/observability use cases, but *database-protocol-specific* eBPF work (the Postgres-proxy benchmark the lecture cites) is still closer to academic research than a widely-adopted pattern, per general eBPF ecosystem documentation. Source: [eBPF.io — What is eBPF?](https://ebpf.io/what-is-ebpf/).

## Deeper commentary — how this applies to your setup specifically
No specific user project or system context is available for this note, so this stays general. The most actionable, broadly-applicable diagnostic from this lecture for any working engineer: the next time an analytical query or data export "feels slow" even though the database's own query-plan/EXPLAIN output looks fine, check where the time is actually going before assuming it's the query engine — per this lecture's own benchmark evidence (Sections 15-18, 25), it is routinely the *wire protocol and client-side deserialization*, not query execution, that dominates for exactly this access pattern (bulk export, data-science tooling, `SELECT *`-shaped workloads). Concretely: if you're moving data from a database into Pandas, Polars, or a similar tool regularly, actively check whether your database (or a tool like ConnectorX) supports ADBC or Arrow-native transfer before accepting the default JDBC/ODBC-based connector as "just how it is" — this lecture's own cited numbers suggest that's very frequently the actual bottleneck, not the query itself.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before optimizing a slow data-export pipeline's query, measure how much time is actually spent in serialization/deserialization and client-side DataFrame conversion versus query execution — this lecture's benchmarks suggest the former is routinely the larger cost.
- [ ] Check whether any database system you work with regularly supports ADBC or Arrow-native transfer, and whether your own client code is actually using it rather than falling back to a default JDBC/ODBC connector.
- [ ] If building or evaluating a new database system's client connectivity, default to reusing an existing wire protocol (Postgres's or MySQL's) rather than inventing a new one, unless you have a concrete, specific reason not to.
- [ ] Before adopting DPDK, RDMA, or io_uring for a performance problem, verify the bottleneck is genuinely at the OS/networking layer (not application logic) and weigh the real adoption evidence in Sections 20-22 against the likely engineering cost.
- [ ] If running Postgres and transferring large result sets over a genuinely slow network link, remember Postgres's wire protocol has no built-in compression support — evaluate whether an SSH tunnel or an alternate access path (e.g., a columnar export tool) is worth the complexity instead.

## Questions / things to decide for your own vault
- Should this vault eventually add a short cross-reference note tying together every lecture that touches Apache Arrow (this one, and any future lecture covering intermediate-result exchange or the storage layer), once enough of them exist, given how often Arrow recurs as "the answer" across different layers of this course?
- Does the `Examples/Lecture12-protocol_comparison.py` demo deserve a follow-up extension once a networking/eBPF-focused resource is available, to also measure actual socket-level transfer rather than only in-process serialization cost?

## Practice
- Exercises: [[Lecture 12 - Exercises]] / Answers: [[Lecture 12 - Exercises - Answers]]
- Quiz: [[Lecture 12 - Quiz]] / Answers: [[Lecture 12 - Quiz - Answers]]
- First-Principles Assignments: [[Lecture 12 - First-Principles Assignments]] / Answers: [[Lecture 12 - First-Principles Assignments - Answers]]

Flashcards for this course are in the source-wide deck, tagged `#flashcards/cmu-adb/lec12` — see [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]].

## Sources (external, beyond the original material)
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/)
- [Apache Arrow Flight SQL overview](https://arrow.apache.org/docs/format/FlightSql.html)
- [Apache Arrow ADBC project documentation — driver status](https://arrow.apache.org/adbc/current/driver/status.html)
- [ClickHouse io_uring GitHub discussion](https://github.com/ClickHouse/ClickHouse/issues/40820)
- [eBPF.io — What is eBPF?](https://ebpf.io/what-is-ebpf/)

## Footnotes
[^1]: The lecture's primary assigned paper is Mühleisen & Raasveldt's work on the MonetDBLite project (the direct precursor to DuckDB), studying client-server data-export efficiency across major database systems' wire protocols — referenced throughout Sections 8, 15, and 17 but not independently re-fetched in this session; all claims attributed to "the paper" reflect the lecture's own description of its contents and findings, not a separate reading of the paper itself.
[^2]: The instructor's own co-authored benchmark comparing Postgres wire protocol, a vectorized/PAX variant, native Arrow transfer, and RDMA (Section 18) is attributed in-lecture to work with a former master's student (now a PhD student at MIT) and Wes McKinney, creator of Apache Arrow and pandas — cited as described in the lecture, not independently located and verified as a specific published paper in this session.
[^3]: ODBC's origin (Microsoft + Simba Technologies, early 1990s) and its Sybase DB-Library predecessor are standard, well-documented database-history facts independent of this lecture; included here to correct the transcript's ASR mis-transcription ("cbase") rather than as a newly-sourced claim.

## Claude's pick — what I'd flag as most important
- The single most transferable idea in this lecture is that **protocol/serialization overhead is not a rounding error** — it is routinely the actual bottleneck for bulk/analytical data movement, and the benchmark evidence (Sections 15-18, 25) backing this up is unusually concrete for a topic that often gets hand-waved as "just networking stuff."
- The ClickHouse io_uring saga (Section 22) is worth remembering specifically as a case study in **how to read a vendor's own claimed performance win skeptically** — the same engineer's own public statements evolved from "big win" to "engineering nightmare" to "magic pill" to "couldn't find cases where it's faster," all on the same public GitHub thread, which is rare, genuinely traceable evidence of how claimed wins can erode under real production use.
- The "every optimization on the server requires matching support in every client driver" constraint (Section 8) is the single best explanation for *why* this lecture's landscape looks the way it does — most of the "nobody does X" findings throughout the lecture trace back to this one adoption-coordination problem, not to any technical difficulty in building the feature once.

## Related
- Previous: [[Lecture 11 - User-Defined Function Optimizations]]
- Next: [[Lecture 13 - Query Optimizer Implementation 1]]
- MOC: not yet built — this course's MOC note does not exist yet in this vault as of this unit's creation.
- Links note: [[CMU Advanced Database Systems (15-721, Spring 2024) - Links]]
- Flashcards: [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]]
