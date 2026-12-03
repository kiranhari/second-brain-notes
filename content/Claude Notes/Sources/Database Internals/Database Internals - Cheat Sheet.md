---
title: "Database Internals - Cheat Sheet"
tags: [book-notes, cheat-sheet, reference]
---

# Database Internals — Cheat Sheet

One-page, low-prose quick reference, organized by chapter. Built incrementally as each chapter is finished.

## Chapter 1 — Introduction and Overview
See [[Chapter 1 - Introduction and Overview]] for full explanations.

| Term | One-line definition |
|---|---|
| Transport subsystem | Accepts client queries, handles inter-node cluster comms |
| Query optimizer | Picks cheapest execution plan from several equivalent options |
| Storage engine | Transaction mgr + lock mgr + access methods + buffer mgr + recovery mgr |
| In-memory DBMS | Data lives primarily in RAM; disk only for log/backup |
| Disk-based DBMS | Data lives primarily on disk; memory is cache |
| Checkpointing | Apply log batches to on-disk backup, discard old log entries |
| Row-oriented store | Whole-record storage; good for point queries / full-record access |
| Column-oriented store | Per-column storage; good for scans/aggregates over few columns |
| Wide column store | Row key → column family → column key → timestamped values (BigTable/HBase/Cassandra) |
| Heap file | Unordered (write-order) records; needs an index to be searchable |
| Hashed file | Records bucketed by key hash |
| Index-organized table (IOT) | Data lives inside the index itself, in key order; always clustered |
| Primary index | Index over the primary key; one entry per key |
| Secondary index | Any non-primary index; nonclustered by definition; may hold multiple entries per key |
| Clustered index | Data's physical order follows index key order |
| Nonclustered index | Data stored separately, not in key order |
| Tombstone | Deletion marker (key + timestamp), not an immediate physical delete |
| Direct-offset secondary index | Fast read (one seek); every index updates on record move |
| Primary-key-indirection index | One extra lookup per read; only primary index updates on record move |
| Buffering | Deliberate in-memory batching before disk write |
| Immutability | Append-only or copy-on-write; never overwrite a file location in place |
| Ordering | Whether on-disk records preserve key order (enables range scans) |

## Chapter 2 — B-Tree Basics
See [[Chapter 2 - B-Tree Basics]] for full explanations.

| Term | One-line definition |
|---|---|
| Binary search tree (BST) | 2 children/node, O(log N) average, O(N) worst case unbalanced |
| Balanced tree | Height = log₂N, subtree height difference ≤ 1 |
| Fanout | Max children/keys per node |
| Sector (HDD) | Smallest HDD transfer unit, 512 B–4 KB |
| Page (SSD) | Smallest SSD read/write unit, 2–16 KB |
| Block / erase block (SSD) | Smallest SSD erase unit, 64–512 pages |
| FTL (Flash Translation Layer) | SSD firmware: page mapping + garbage collection |
| B-Tree | High-fanout, low-height, sorted, page-organized tree |
| B+-Tree | B-Tree variant: values only at leaves, internal nodes hold only separator keys |
| Root / internal / leaf node | The 3 structural node roles |
| Occupancy | Actual keys held ÷ node capacity (can be ~50% without hurting performance) |
| Separator key | Routes search to the correct child subtree |
| Sibling pointer | Leaf-level pointer enabling range scans without parent traversal |
| Split | Overflow handling: new sibling, move half the entries, promote split-point key |
| Merge | Underflow handling: combine siblings, demote separator key |

## Chapter 3 — File Formats
See [[Chapter 3 - File Formats]] for full explanations.

| Term | One-line definition |
|---|---|
| Endianness | Big-endian (MSB first) vs. little-endian (LSB first) byte order |
| Pascal string | Length-prefixed string; O(1) length lookup |
| Flags | Packed independent named booleans via power-of-two bitmasks |
| Slotted page | Sorted pointer array + insertion-ordered cells, growing toward each other |
| Key cell | Separator key + child page ID (internal/nonleaf nodes) |
| Key-value cell | Key + data record (leaf nodes) |
| Availability list / freeblocks | Tracked freed offset+size segments for reuse |
| First fit / best fit | Reuse first segment big enough / segment with smallest leftover |
| Defragmentation | Rewrite a page to reclaim scattered free space |
| Overflow page | Extra page when a cell doesn't fit even after defragmenting |
| Checksum / CRC | Accidental-corruption detection; NOT tamper/security detection |
| Cryptographic hash | Tamper-detection grade integrity check |

## Chapter 4 — Implementing B-Trees
See [[Chapter 4 - Implementing B-Trees]] for full explanations.

| Term | One-line definition |
|---|---|
| Magic number | Constant byte sequence used as a header sanity/alignment check |
| Rightmost pointer | Child pointer with no paired separator key |
| High key (Blink-Tree) | Explicit upper-bound key paired with every pointer, including the last |
| Overflow page | Linked extra page for payload exceeding max_payload_size |
| Binary search w/ indirection | Binary search over the pointer array, following pointers to compare real cells |
| Breadcrumbs | In-memory stack of (node, cell index) for backtracking during split/merge propagation |
| Rebalancing / B*-Tree | Moving elements between siblings to postpone splits / 2-into-3 redistribution |
| Right-only append (fastpath/quickbalance) | Optimized insert path for monotonic keys hitting the rightmost leaf |
| Bulk loading | Build tree bottom-up from presorted data, zero splits/merges, 100% occupancy |
| Garbage / live record | Unreachable-from-root vs. reachable-from-root data on a page |
| Defragmentation / vacuum | Rewrite a page to reclaim scattered dead-cell space |
| Freelist | Persisted list of reclaimed, reusable page IDs |

## Chapter 5 — Transaction Processing and Recovery
See [[Chapter 5 - Transaction Processing and Recovery]] for full explanations.

| Term | One-line definition |
|---|---|
| ACID | Atomicity, Consistency, Isolation, Durability |
| Page cache / buffer pool | In-memory cache of disk pages |
| Steal / no-steal | May / may not flush an uncommitted transaction's dirty pages early |
| Force / no-force | Must / need not flush all pages before commit |
| ARIES | Steal/no-force recovery: physical redo, logical undo, 3-phase (analysis/redo/undo) |
| WAL / LSN | Write-ahead log; log sequence number identifying each record |
| Fuzzy checkpoint | Async, non-blocking checkpoint bounding recovery replay distance |
| Dirty / nonrepeatable / phantom read | Read anomalies under weak isolation |
| Lost update / dirty write / write skew | Write anomalies under weak isolation |
| Isolation levels | Read uncommitted → read committed → repeatable read → serializable |
| Snapshot isolation | Prevents lost update, still allows write skew |
| OCC / MVCC / PCC | Optimistic / multiversion / pessimistic concurrency control |
| Two-phase locking (2PL) | Growing phase (acquire only), then shrinking phase (release only) |
| Deadlock / waits-for graph | Lock-wait cycle / structure used to detect it |
| Wait-die / wound-wait | Timestamp-based deadlock avoidance schemes |
| Lock vs. latch | Logical, transaction-duration vs. physical, operation-duration |
| Latch crabbing | Release parent latch once child is confirmed safe |
| Blink-Tree / half-split | High key + sibling links; tolerates transient parent-not-updated state |

## Chapter 6 — B-Tree Variants
See [[Chapter 6 - B-Tree Variants]] for full explanations.

| Variant | One-line definition |
|---|---|
| Copy-on-write (LMDB) | Immutable pages; modify a copy, swap root pointer atomically |
| Lazy B-Tree (WiredTiger) | Per-node update buffer (skiplist), reconciled on flush |
| Lazy-Adaptive Tree (LA-Tree) | Per-subtree cascaded update buffers |
| FD-Tree | Small mutable head tree + immutable logarithmic runs + fractional cascading |
| Bw-Tree | Append-only delta chains + CAS-based mapping table; latch-free |
| Cache-oblivious B-Tree | van Emde Boas layout + packed array; no tuned parameters |
| Delta node | A Bw-Tree update record prepended to a chain, base node never modified |
| Mapping table | Bw-Tree's logical-ID → physical-location table, updated via CAS |
| SMO | Structural modification operation (Bw-Tree split/merge via delta nodes) |
| Epoch-based reclamation | Defer freeing replaced nodes until active readers finish |
| Tombstone (filter entry) | Deletion marker shadowing older copies across FD-Tree levels |

## Chapter 7 — Log-Structured Storage
See [[Chapter 7 - Log-Structured Storage]] for full explanations.

| Term | One-line definition |
|---|---|
| Memtable | Mutable, in-memory sorted buffer; flushed to disk at a threshold |
| SSTable | Sorted String Table: index file + data file, written once sequentially |
| Tombstone / range tombstone | Explicit delete marker for a key / key range |
| Merge-iteration | Multiway merge-sort via priority queue over sorted sources |
| Reconciliation | Resolving same-key collisions, typically by timestamp precedence |
| Compaction | Periodic merge of disk tables; leveled (non-overlapping) vs. size-tiered |
| Table starvation | Size-tiered compaction's small-result-never-compacts-again failure mode |
| Read / write / space amplification | Multi-table read cost / compaction rewrite cost / redundant-copy cost |
| RUM Conjecture | Read, Update, Memory overheads trade off; can't minimize all three |
| Bloom filter | Probabilistic set membership; no false negatives, tunable false positives |
| Skiplist | Probabilistically-balanced linked structure; common memtable implementation |
| Bitcask / keydir | Unordered log-structured KV store / its in-memory key→location hashmap |
| WiscKey / vLog | Sorted-key LSM + unordered value log, decoupling sort from GC |
| FTL (Flash Translation Layer) | SSD firmware: page mapping, garbage collection, wear leveling |
| Log stacking | Multiple independent log-structured layers (FTL, filesystem, DB) atop each other |
| LLAMA | Latch-free, log-structured, access-method-aware storage subsystem (Bw-Trees) |
| Open-Channel SSD / ZNS | Exposing SSD internals directly to software, bypassing FTL layers |

## Chapter 8 — Introduction and Overview (Distributed Systems)
See [[Chapter 8 - Introduction and Overview (Distributed Systems)]] for full explanations.

| Term | One-line definition |
|---|---|
| Fair-loss link | Weakest link: delivered, lost, or pending — sender can't tell which |
| Stubborn link | Fair-loss + retransmission; guarantees eventual delivery, risks duplicates |
| Perfect link | Reliable delivery + no duplication + no creation |
| Idempotent operation | Repeatable with no additional effect beyond the first application |
| Two Generals' Problem | Certain agreement is unattainable over an asynchronous, unreliable channel |
| FLP Impossibility | No deterministic consensus in bounded time under pure asynchrony |
| Agreement / Validity / Termination | The 3 properties a correct consensus protocol must satisfy |
| Asynchronous / Synchronous / Partially synchronous | No timing bound / bounded delay+speed / bounds hold most of the time |
| Crash-stop / Crash-recovery | Never resumes after failing / can resume with durable state + recovery protocol |
| Omission fault | Skips/misses steps or messages without necessarily crashing fully |
| Byzantine (arbitrary) fault | Actively contradicts the algorithm; by bug or adversarial intent |
| Backoff / Jitter | Longer waits between one client's retries / randomized across clients |
| Circuit breaker | Stop calling a failing dependency; allow graceful fallback + recovery time |

## Chapter 9 — Failure Detection
See [[Chapter 9 - Failure Detection]] for full explanations.

| Term | One-line definition |
|---|---|
| Liveness / Safety | Required event must occur / unintended event must never occur |
| Completeness / Accuracy | Every failure eventually noticed / no live process falsely accused |
| Ping / Heartbeat | Active query expecting a reply / proactive periodic self-announcement |
| Timeout-free (Heartbeat algorithm) | Propagated counters over fair paths; works under pure asynchrony |
| Outsourced heartbeats (SWIM) | Random peers probe a suspected process indirectly before declaring it dead |
| Phi-accrual (φ-accrual) | Continuous suspicion score from a sliding window of arrival times |
| Gossip-style detection | Periodic random pairwise exchange of a shared liveness table |
| FUSE | Converts individual failure into group failure via propagated non-responsiveness |

## Chapter 10 — Leader Election
See [[Chapter 10 - Leader Election]] for full explanations.

| Term | One-line definition |
|---|---|
| Split brain | Two+ leaders elected independently, unaware of each other |
| Bully algorithm | Highest-ranked live process wins |
| Next-in-line failover | Pre-published alternates list skips a full election round |
| Candidate/ordinary optimization | Only candidates can win; tiebreaker δ avoids simultaneous elections |
| Invitation algorithm | Processes merge into groups via invitation; allows multiple leaders by design |
| Ring algorithm | Election message traverses a ring, collecting (or maxing) live ranks |
| Quorum (majority) | The missing ingredient that actually prevents split brain |

## Chapter 11 — Replication and Consistency
See [[Chapter 11 - Replication and Consistency]] for full explanations.

| Term | One-line definition |
|---|---|
| CAP / PACELEC | Consistency+Availability impossible under partition / else, Latency vs. Consistency |
| Harvest / Yield | Response completeness / fraction of requests that succeed |
| Safe / Regular / Atomic register | Arbitrary / last-completed-or-overlapping / fully linearizable value |
| Linearizability | Strongest model: real-time-ordered, instantaneous-looking operations |
| Sequential consistency | Total order consistent with each process's own order; no real-time bound |
| Causal consistency | Only causally-related operations ordered |
| Vector clock | Per-process logical clock vector reconstructing causal order |
| Session models | Read-own-writes, monotonic reads, monotonic writes, writes-follow-reads |
| PRAM/FIFO | Same-origin writes ordered; cross-origin writes may differ by observer |
| Eventual consistency | No ordering guarantee; converges eventually, no hard time bound |
| Tunable consistency (N,W,R) | R+W>N guarantees read/write quorum overlap |
| Quorum | ⌊N/2⌋+1, majority needed to prevent split-brain-style conflicts |
| Witness replica | Stores only a write marker; upgradable when copy replicas fail |
| CRDT | Commutative, side-effect-free, causally-ordered merge; guarantees SEC |

## Chapter 12 — Anti-Entropy and Dissemination
See [[Chapter 12 - Anti-Entropy and Dissemination]] for full explanations.

| Term | One-line definition |
|---|---|
| Entropy | Degree of state divergence between replicas |
| Read repair (blocking / async) | Fix divergence during a read; blocking restores monotonicity, async doesn't |
| Digest read | Hash-only response from most replicas; full read only on mismatch |
| Hinted handoff | Write-side repair: store a hint for a down replica, replay on recovery |
| Sloppy quorum | Satisfy a write via a non-target node; trades consistency for availability |
| Merkle tree | Hierarchical hash tree; compare roots first, recursively narrow divergence |
| Bitmap version vector / dot | Precisely tracks missing writes via (sequence number, coordinating node) |
| Gossip (infective/susceptible/removed) | Epidemic-style cooperative propagation |
| Fanout | Number of random peers contacted per gossip round |
| Spanning tree overlay | Fixed topology; efficient but one broken link disconnects a subtree |
| Plumtree (hybrid gossip) | Eager-push tree + lazy-push gossip for repair |
| HyParView (active/passive views) | Small dissemination view + larger recovery-reserve view |

## Chapter 13 — Distributed Transactions
See [[Chapter 13 - Distributed Transactions]] for full explanations.

| Term | One-line definition |
|---|---|
| Atomic commitment | Unanimous accept/reject on one proposed transaction; no Byzantine tolerance |
| 2PC (prepare, commit/abort) | Collect votes, then commit if unanimous or abort if any negative |
| 2PC blocking failure | Permanent coordinator failure before broadcasting a decision leaves cohorts stuck |
| 3PC (propose, prepare, commit) | Adds prepare broadcast + timeouts; vulnerable to split brain under partition |
| Calvin | Deterministic pre-agreed transaction order; avoids execution-time coordination |
| Spanner | 2PC over Paxos groups + TrueTime for externally-consistent ordering |
| TrueTime / commit-wait | Timestamp + uncertainty bound; wait out the bound before exposing a commit |
| External consistency | Linearizability's real-time property applied to distributed transaction order |
| Percolator | Transactional API atop Bigtable; client-driven 2PC with lock columns |
| Coordination avoidance / I-Confluence | Operations whose divergent valid states always merge validly need no coordination |
| RAMP transactions | MVCC + in-flight metadata; read atomic isolation; no blocking locks |
| Consistent hashing | Ring-based partitioning; resize disturbs only a joining/leaving node's neighbors |

## Chapter 14 — Consensus
See [[Chapter 14 - Consensus]] for full explanations.

| Term | One-line definition |
|---|---|
| Agreement / Validity / Termination | Unanimous / actually-proposed / eventually-decided — the 3 consensus properties |
| Best-effort / Reliable / Atomic broadcast | No fallback / flooding fallback / + guaranteed total order |
| ZAB | ZooKeeper's atomic broadcast: Discovery → Synchronization → Broadcast |
| Paxos (proposer/acceptor/learner) | Propose (Prepare/Promise) → Replicate (Accept!/Accepted) |
| Paxos safety rule | Adopt the highest-numbered already-accepted value, never your own, once one exists |
| Multi-Paxos | Reuses an established leader across many values |
| Fast Paxos | Proposers contact acceptors directly; bigger quorum; collision risk |
| EPaxos | Dependency + sequence-number ordering; fast path vs. slow path |
| Flexible Paxos | Only Q1+Q2>N required, not both universal majorities |
| Raft (candidate/leader/follower) | Term-based; explicit leader election, log replication, safety |
| PBFT | Byzantine-tolerant; n≥3f+1; Pre-prepare → Prepare → Commit |

### If you're trying to do X, see technique Y
| If you want to... | Use... |
|---|---|
| Decide row vs. column layout | Check access pattern: whole-record ops → row; few-column aggregates over many rows → column |
| Avoid confusing BigTable-style stores with analytical column stores | Remember: wide column stores are row-wise *within* a column family, keyed for lookup, not scan |
| Reduce index-update cost under heavy writes with many secondary indexes | Use primary-key indirection, not direct offsets |
| Make copy-on-write crash-safe | Ensure a durable atomic marker names the new page valid before reclaiming the old one |
| Choose between B-Tree and LSM Tree | Read-heavy/low-write → B-Tree; write-heavy/read-amplification-tolerant → LSM Tree (RUM Conjecture, Ch.7) |
| Reduce LSM read amplification | Bloom filters (Ch.7) + leveled compaction's non-overlapping ranges |
