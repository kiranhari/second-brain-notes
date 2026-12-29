---
title: "Lecture 12 - Quiz"
tags: [quiz, database-systems, networking, protocols, course-notes]
---

# Lecture 12 — Quiz

Multiple choice, three difficulty tiers. No answers here — see [[Lecture 12 - Quiz - Answers]].

## Medium

**M1.** Per the lecture, what is the single layer of the database access stack — regardless of whether an application uses ODBC, JDBC, or a native driver — that this lecture is actually about?
A. The SQL parser and query optimizer
B. The request/response bytes exchanged between client driver and database server (the wire protocol)
C. The operating system's virtual memory manager
D. The client-side ORM's object-relational mapping layer

**M2.** Why are ODBC and JDBC inherently row-oriented APIs, per the lecture?
A. Row orientation is mandated by the TCP/IP specification
B. They were designed in the early-to-mid 1990s, before column-store database systems existed as real production systems
C. Row orientation uses less network bandwidth than column orientation in all cases
D. Column stores cannot be queried using SQL, so a row-oriented API was required

**M3.** According to the lecture, what two wire protocols are most commonly reused by new database systems today, and roughly how often does a new system choose to reuse an existing protocol versus writing its own?
A. Oracle's and DB2's protocols; almost always reuse
B. MySQL's and Postgres's protocols; roughly 50/50 reuse versus building new
C. MongoDB's and Redis's protocols; almost always build new
D. Thrift and Protocol Buffers; roughly 50/50

**M4.** Why does the lecture say Postgres sends plain text data over the wire even to application clients, unlike most other systems?
A. Postgres has no binary protocol support at all for any client type
B. The lecture notes Postgres is one system that does this regardless of client type, contrasting it with systems that use binary data serialization for applications
C. Text encoding is required by the SQL standard
D. Postgres only supports terminal-based access, never application access

**M5.** What specific problem does the Apache Arrow Database Connectivity (ADBC) API solve relative to JDBC/ODBC, per the lecture?
A. It eliminates the need for authentication between client and server
B. It returns query results as native Arrow columnar vectors, usable directly without additional copying or deserialization
C. It replaces SQL entirely with a new declarative query language
D. It only works for write operations, not read queries

**M6.** Per the lecture's benchmark discussion, why is general-purpose wire compression (gzip/Snappy/Zstandard) not enabled by default on most database systems?
A. It is mathematically impossible to compress already-binary data
B. Compression is illegal under most database licensing agreements
C. It is a net loss specifically when the network is fast, since the CPU cost of compressing/decompressing then outweighs the time saved sending fewer bytes
D. Compression only works for string columns, never numeric ones

**M7.** What does the lecture identify as the real bottleneck in a data-scientist workload that runs a SQL query and loads the result into a Pandas DataFrame?
A. The database's query planner, which cannot optimize `SELECT *` queries efficiently
B. The copying and conversion of result bytes off the wire into DataFrame form, which dominates over the query's own execution time
C. Pandas' inability to store more than a fixed number of rows
D. The SQL parser's inability to handle Python-generated queries

## Hard

**H1.** The lecture describes four historical strategies for implementing JDBC drivers. Which of the following is NOT one of them?
A. A pure Java implementation speaking the database's native wire protocol directly
B. A Java wrapper invoking an existing ODBC C library underneath
C. JNI calls directly into a C-level wire-protocol implementation
D. A client-side query cache that rewrites every JDBC call into a cached ODBC call automatically

**H2.** Per the lecture's single-tuple benchmark, why is Hive the slowest system tested, even though the payload itself is small?
A. Hive runs every query through a full MapReduce job regardless of payload size
B. Hive uses Thrift, which requires extra memory copies into/out of Thrift buffers and transmits additional message-structure metadata on every request
C. Hive's SQL parser is implemented in an interpreted scripting language
D. Hive does not support ODBC or JDBC at all

**H3.** In the million-tuple, varying-network-latency benchmark, what surprising pattern does Oracle exhibit as simulated network latency increases?
A. Oracle's performance is completely unaffected by network latency at any scale
B. Oracle is one of the fastest systems at low latency but becomes the second-slowest as latency increases, speculated to be due to its own redundant acknowledgement logic layered on top of TCP/IP
C. Oracle automatically switches to UDP once latency crosses a threshold
D. Oracle's performance improves as latency increases, due to built-in request batching

**H4.** What does the lecture say distinguishes DPDK/SPDK-style kernel bypass from the Unix "everything is a file" philosophy?
A. DPDK/SPDK require every device to still be accessed exclusively through file descriptors
B. DPDK/SPDK treat the hardware device as a raw device the application interacts with directly, bypassing the standard file-based OS abstraction entirely
C. DPDK/SPDK only apply to files stored on network-attached storage
D. DPDK/SPDK is a Windows-only technology with no Unix equivalent

**H5.** According to the lecture's description of io_uring, what is the real, available performance benefit for systems like ClickHouse whose query execution engine remains fundamentally synchronous/blocking internally?
A. True asynchronous overlap between I/O and ongoing computation, with no further engine changes required
B. Batched request submission — issuing several I/O requests at once rather than one blocking call at a time — not genuine overlap with computation
C. Elimination of all kernel involvement in data transfer, identical to full kernel bypass
D. Automatic multi-threading of the query executor with no code changes

**H6.** What safety mechanism does eBPF's verifier use to prevent a loaded program from hanging or crashing the kernel, per the lecture?
A. It runs the program in a fully isolated virtual machine with its own separate kernel
B. It performs branch-expansion analysis across every possible code path and rejects the program if the instruction count exceeds a limit, while also disallowing things like dynamic memory allocation and unbounded loops
C. It requires the program to be digitally signed by the Linux kernel maintainers before loading
D. It limits the program to read-only operations with no ability to modify any data

## Very Hard

**V1.** The lecture's RDMA discussion notes that the remote CPU is not notified when its memory is read via RDMA. Combined with the lecture's own framing of where RDMA is actually deployed (e.g. Oracle Exadata), which of the following best explains why this lack of CPU notification is not treated as a practical security problem in those deployments?
A. RDMA hardware encrypts all transferred data automatically, making interception irrelevant
B. The deployments confine RDMA traffic to a private, physically controlled network (e.g. an on-premises locked-cage rack) never exposed to the public internet, rather than relying on the remote CPU to police access
C. RDMA requires the remote CPU's explicit approval for every single memory access, contradicting the premise
D. Security is handled by requiring a fresh TLS handshake before every individual RDMA read

**V2.** The lecture traces the same ClickHouse developer's public statements about io_uring evolving from an initial 2021 blog post ("a big win") through a 2022 PR comment ("an engineering nightmare... rare hangs") through a February 2023 livestream ("the magic pill") to a later PR comment ("couldn't find cases when it's faster"). What is the most defensible interpretation of this sequence, per the lecture's own framing?
A. io_uring's performance characteristics changed over time due to kernel updates, fully explaining the shifting statements
B. The developer was deliberately misleading the community at each stage for marketing purposes
C. The claimed benefit was unstable and workload/condition-dependent enough that even the same engineer's own assessment fluctuated substantially over time, supporting the lecture's explicit "jury is still out" conclusion rather than a clean verdict either way
D. ClickHouse never actually merged io_uring support, making the entire sequence purely hypothetical

**V3.** Consider a column store sending a result set over a text-encoded wire protocol with fixed-length, zero-padded fields (MonetDB's approach per the lecture), versus the same data sent length-prefixed with no padding, both then compressed with gzip. Under what data characteristic would the lecture's own reasoning (Section 14 of the note) predict fixed-length padding to retain its compression advantage most strongly?
A. When the column holds highly variable-length values with little length skew, all close to the maximum declared width
B. When the column holds a few very long values and many very short values, with the short values making up the overwhelming majority of rows (high length skew toward short)
C. When the column holds purely numeric data with no strings at all
D. When compression is disabled entirely, since the comparison is then moot

**V4.** The lecture's own historical framing credits Hive as a "stop-gap solution" from the late-2000s MapReduce era, contrasted with the relational-database community's critique that Hadoop was "reinventing" ideas from where?
A. 1970s mainframe batch-processing systems with no relevance to Hive's actual design
B. 1990s-era parallel/distributed relational databases and declarative query languages like SQL
C. 2000s-era NoSQL key-value stores, which Hive was designed to directly replace
D. The lecture does not make any such historical comparison

**V5.** Based on the lecture's overall argument across Sections 9-10 and 18 (row/column wire formats and the Peloton/NoisePage/Arrow/RDMA benchmark), which of the following best characterizes the *general principle* the lecture is building toward, beyond any single technology choice?
A. Compression should always be enabled regardless of network conditions
B. Removing a data-format translation step (row materialization, text encoding, protocol-specific copying) that exists only for historical/legacy-compatibility reasons tends to measurably reduce cost, and native Arrow transfer is presented as the current best realization of that principle for columnar workloads
C. Every database system should abandon SQL in favor of a vector-native query language
D. Kernel bypass techniques should always be preferred over software-level protocol optimizations
