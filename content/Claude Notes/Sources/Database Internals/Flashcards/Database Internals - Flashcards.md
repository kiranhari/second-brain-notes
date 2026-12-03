---
title: "Database Internals - Flashcards"
tags: [book-notes, flashcards, spaced-repetition]
---

# Database Internals — Flashcards

Uses the [Obsidian Spaced Repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition) community plugin syntax. Install it via Settings → Community plugins → browse → "Spaced Repetition" to get automated daily scheduling (FSRS or SM-2). The cards below work as plain Markdown even without the plugin.

## Chapter 1 — Introduction and Overview
#flashcards/database-internals/ch1

What is a tombstone in a storage engine?::A deletion marker (containing a key and a timestamp) written instead of immediately erasing a record; the space is reclaimed later during garbage collection.

An index is ==clustered== when its data's physical order follows the index's key order.

What is the difference between a primary index and a secondary index?::A primary index is built over the primary key and has one entry per key; a secondary index is built over any other field and may have several entries per key.

Index-organized tables (IOTs) are always clustered, because::the data record is stored directly inside the index, in key order, rather than in a separate file.

What is the main tradeoff between direct-offset and primary-key-indirection secondary indexes?:::Direct offsets give faster reads (one seek) but require updating every secondary index when a record moves; indirection costs one extra lookup per read but confines updates-on-move to the primary index only.

What are the three axes the book uses to classify every storage structure?::Buffering, mutability/immutability, and ordering.

==Buffering== means deliberately collecting data in memory before writing it to disk, beyond the unavoidable block-write minimum.

What does "immutable" mean for a storage file?::The file is append-only; existing data is never overwritten in place, only appended to or replaced via copy-on-write to a new location.

What is checkpointing?::Periodically applying write-ahead log batches to an on-disk backup, so the backup stays close to current and old log entries can be discarded.

Why is "in-memory database = disk database with a huge page cache" an unfair comparison, per the book?::Even with pages cached, the on-disk serialization format and layout still impose overhead that a true in-memory-native design avoids.

What is the chapter's decision rule for row- vs. column-oriented storage?::Row-oriented is better when queries read/write whole records (point queries, range scans over full rows); column-oriented is better when queries scan many rows but aggregate over a few columns.

A wide column store (e.g., BigTable, HBase) differs from an analytical column store (e.g., ClickHouse) because::wide column stores group columns into families and store data row-wise within each family, optimized for key-based lookup, not full-column scans.

What is spatial locality, and which storage layout does it favor?::The principle that accessing one memory/disk location makes nearby locations likely to be accessed soon after; it favors row-oriented storage for whole-record access patterns.

What are the three reasons databases use specialized file organization instead of flat files?::Storage efficiency, access efficiency, and update efficiency.

Heap-organized tables (heap files) store records::in no particular order, typically write/insertion order, requiring a separate index to make them searchable.

## Chapter 2 — B-Tree Basics
#flashcards/database-internals/ch2

Why are binary search trees impractical as on-disk structures?::Low fanout (2 children/node) causes frequent, expensive rebalancing, and random insertion order means poor locality between a node and its parent on disk.

What two properties does the book say a disk-friendly search tree needs?::High fanout (to improve locality) and low height (to reduce the number of seeks).

==Fanout== is the maximum number of children (or keys) a B-Tree node can hold.

B-Tree lookup complexity can be measured two ways: in terms of::block transfers (log base N, the fanout) and comparisons (log base 2, from binary search within a node).

What is the key difference between a B-Tree and a B+-Tree?::A B-Tree can store values at any level (root, internal, leaf); a B+-Tree stores values only at leaf nodes, with internal nodes holding only separator keys.

What is a separator key?::A key stored in a B-Tree node that splits the tree into subtrees and routes the search to the correct child pointer.

What is the purpose of sibling pointers at the leaf level?::They let a range scan move to the next leaf directly, without climbing back up to the parent node.

B-Trees are built ==bottom-up==: growth starts at the leaf level and only then propagates upward to internal nodes and, eventually, the root.

What are the four steps of a B-Tree node split?::1. Allocate a new node. 2. Copy half the elements to it. 3. Insert the new element into the correct node. 4. Promote a separator key and pointer to the parent.

What triggers a B-Tree node merge?::Underflow — when a node's occupancy falls below a threshold, and its combined contents with a sibling fit within one node's capacity.

What is the smallest writable/readable unit on an SSD, and the smallest erasable unit?:::A page is the smallest writable/readable unit; a block (containing many pages) is the smallest erasable unit.

What does the Flash Translation Layer (FTL) do?::Maps logical page IDs to physical locations, tracks empty/written/discarded pages, and performs garbage collection on SSDs.

Why does B-Tree occupancy as low as ~50% not hurt performance?::Nodes intentionally reserve space for future insertions/updates; the reserved space doesn't change traversal/lookup cost, which depends on height, not fill ratio.

## Chapter 3 — File Formats
#flashcards/database-internals/ch3

What is the difference between big-endian and little-endian byte order?::Big-endian stores the most significant byte first (lowest address); little-endian stores the least significant byte first.

What is a Pascal string, and why is it preferred over a null-terminated string?::A length-prefixed string encoding (size followed by that many data bytes); it allows O(1) length lookup instead of scanning for a terminator.

==Flags== are packed, independent named booleans stored in one integer, manipulated using power-of-two bitmasks.

What problem does the original (1972) fixed-size triplet B-Tree page layout have?::Inserting anywhere but the rightmost position requires relocating existing elements, and it cannot handle variable-size records efficiently.

What are the two regions a slotted page splits into?::A sorted pointer array (addressing cells by key order) and the actual cells (stored in insertion order), growing toward each other from opposite ends of the page.

How does a slotted page support binary search despite cells being stored in insertion order?::The pointer array (not the cells) is kept sorted by key; binary search operates on the pointer array, which then points to the cell's actual physical location.

What is an availability list (or SQLite's freeblocks)?::A tracked list of freed offset+size segments within a page, available for reuse by future inserts.

What is the difference between first-fit and best-fit free-space reuse?:::First-fit uses the first free segment large enough, risking wasted unusable leftovers; best-fit finds the segment that leaves the smallest leftover remainder.

Why should cross-page pointers reference a page ID (resolved via a lookup table) rather than a raw file offset?::A raw offset becomes stale the instant the target page is relocated (e.g., during defragmentation); a page ID only requires updating one lookup-table entry when a page moves.

What is the key difference between a checksum/CRC and a cryptographic hash?::Checksums/CRCs detect accidental corruption but are not designed to resist deliberate tampering; cryptographic hashes are specifically designed to make deliberate forgery computationally infeasible.

Why are page checksums usually computed per-page rather than over a whole file?::Checksumming a whole file is often impractical, and per-page checksums localize the impact of detected corruption to a single page instead of invalidating the entire file.

Name three ways a storage engine can identify which version a file's format is.::Filename-based versioning (e.g., Cassandra's prefix codes), a separate version file (e.g., PostgreSQL's PG_VERSION), or an in-header version/magic number.

## Chapter 4 — Implementing B-Trees
#flashcards/database-internals/ch4

What is a magic number used for in a page/file header?::A sanity/alignment check — a constant byte sequence unlikely to appear by chance, confirming a read landed at the correct offset.

Why do many B-Tree implementations store the rightmost child pointer separately from a key?::A node always has one more pointer than separator keys, so the last pointer has no natural key partner.

What is a ==high key== in a Blink-Tree?::An explicit upper-bound key paired with a node's last pointer, removing the "last pointer has no key" special case.

What triggers the creation of an overflow page?::A node's payload exceeds max_payload_size and no existing linked overflow page has room for the extra bytes.

What does a negative binary search result encode?::The insertion point — the index where the searched key would need to go to preserve sorted order.

What is the purpose of breadcrumbs collected during a root-to-leaf traversal?::They allow backtracking up the tree to propagate a split or merge, without re-traversing from the root.

Why don't parent pointers strictly need to be persisted to disk?::A child page is only ever reached by first paging in its parent, so the parent is already in memory whenever it would be needed.

What do B*-Trees do differently from standard B-Tree splits?::They redistribute elements between two full siblings until both are full, then split two nodes into three ~two-thirds-full nodes, instead of splitting one node into two half-empty ones.

What access pattern do right-only-append optimizations (PostgreSQL's fastpath, SQLite's quickbalance) exploit?::Monotonically increasing primary keys, where nearly all inserts land in the rightmost leaf.

Why can bulk-loaded B-Tree pages be filled to 100% occupancy?::There's no need to reserve space for future unknown inserts, since the presorted input and final tree structure are already fully known in advance.

What is the difference between a live (addressable) record and garbage on a page?::A live record is reachable by following pointers from the root; garbage is unreferenced, unreadable data still physically present on the page.

Why does deleting a cell from a slotted page not immediately reclaim its space?::Delete only removes the cell's offset from the pointer array; the cell's bytes remain physically in place until a later defragmentation/vacuum pass.

## Chapter 5 — Transaction Processing and Recovery
#flashcards/database-internals/ch5

What do the four ACID properties stand for?::Atomicity, Consistency, Isolation, Durability.

Which ACID property is primarily controlled by the application rather than the database?::Consistency.

What is the difference between a steal and a no-steal policy?::Steal allows flushing an uncommitted transaction's dirty pages to disk; no-steal never flushes uncommitted pages.

What is the difference between a force and a no-force policy?::Force requires all of a transaction's modified pages to be flushed before commit; no-force allows committing without flushing them yet.

ARIES is a ==steal/no-force== recovery algorithm using physical redo and logical undo.

What are ARIES's three recovery phases, in order?::Analysis (identify dirty pages and in-progress transactions), Redo (replay history to reconstruct pre-crash state), Undo (roll back incomplete transactions in reverse order).

What is a dirty read?::A transaction reads another transaction's uncommitted changes, which may later be rolled back.

What is write skew?::Each transaction individually preserves its own invariant, but the combination of both transactions' commits violates a shared invariant neither broke alone.

What anomaly does snapshot isolation prevent, and what anomaly can it still allow?:::It prevents lost updates but can still allow write skew.

What is the difference between a lock and a latch?::A lock guards logical data integrity (keys/ranges) and is held for a transaction's duration; a latch guards physical page/structure integrity and is held only briefly, at page granularity.

What is latch crabbing?::Releasing a parent node's latch as soon as the child below it is confirmed safe (not full for inserts, not under-occupied for deletes), since no structural change can then propagate upward.

What is a Blink-Tree's "half-split" state?::A transient state where a new sibling node is reachable via its sibling link but the parent doesn't yet point to it directly; readers detect this via the high key and follow the sibling link instead of failing.

What is Bélády's anomaly?::The counterintuitive result that increasing cache size can increase the number of evictions, if the page-replacement algorithm is not optimal.

What is the Thomas Write Rule?::Under timestamp ordering, a write older than the current max_write_timestamp is silently ignored rather than aborted, since it's already obsolete and harmless to drop.

What is the difference between wait-die and wound-wait deadlock avoidance?::Wait-die lets an older transaction wait for a younger one (younger requester aborts instead); wound-wait lets an older transaction force-abort a younger one holding its needed lock (younger must wait for older).

## Chapter 6 — B-Tree Variants
#flashcards/database-internals/ch6

Why do readers in a copy-on-write B-Tree need no synchronization?::Written pages are immutable, so a page can never be observed in a partially-modified state; the root pointer swap is the only atomic, all-or-nothing step.

Why does LMDB only ever need two versions of the root node?::Every write passes through the root, so there's only ever "the current version readers are using" and "the next version being built" — never more.

What is a ==lazy B-Tree==?::A B-Tree variant (e.g., WiredTiger) that buffers updates in a lightweight in-memory structure and propagates them to the actual node with a delay, reducing I/O.

What does WiredTiger's reconciliation process do?::Merges an update buffer's contents into on-disk page contents before persisting, overwriting the original page (splitting it if the result is too large).

How does an FD-Tree limit random write I/O?::It confines all mutable, randomly-located writes to a small head tree; once full, the head tree's contents are written out as an immutable sorted run.

What is fractional cascading used for?::Reducing the cost of searching across multiple sorted levels, by building bridges (pulled elements) so each level's search can start near the right position instead of from scratch.

Why do FD-Trees need tombstones even though updates never happen in place?::A key's data can exist in multiple levels simultaneously; a tombstone explicitly marks a key deleted so older copies in lower levels are known to be shadowed.

What is a Bw-Tree delta node?::A record of a single update (insert, update, or delete) prepended to a node's chain, without ever modifying the base node.

How does a Bw-Tree update a node without using latches?::It uses compare-and-swap on an in-memory mapping table entry (logical ID → physical location), atomically installing a pointer to the new delta node.

What is epoch-based reclamation, and why do Bw-Trees need it?::A technique deferring the freeing of replaced nodes until every reader active at replacement time has finished; needed because Bw-Trees have no latches to track which readers might still reference old nodes.

What three problems does the Bw-Tree solve simultaneously that buffering-only approaches do not?::Write amplification, space amplification, AND concurrency/latching complexity (buffering alone addresses only the first two).

What is the defining property of a cache-oblivious data structure?::It gives asymptotically optimal performance across memory hierarchies without needing to know block or cache-line sizes in advance.

What two structures make up a cache-oblivious B-Tree?::A static B-Tree built with the van Emde Boas layout, and a dynamic packed array with reserved gaps for inserts.

## Chapter 7 — Log-Structured Storage
#flashcards/database-internals/ch7

What is a memtable?::A mutable, in-memory, sorted buffer for reads and writes, flushed to disk as an immutable table once it crosses a size threshold.

Why must LSM Tree deletes be recorded as explicit tombstones rather than simple removals?::Simply removing a key from the memtable could resurrect an older, still-present value from an already-flushed disk table.

What is the difference between read, write, and space amplification?:::Read amplification is the cost of checking multiple tables per query; write amplification is compaction repeatedly rewriting data across levels; space amplification is redundant, not-yet-reconciled copies occupying disk.

What does the ==RUM Conjecture== state?::Reducing two of Read, Update, and Memory overhead inevitably worsens the third; no storage engine can minimize all three simultaneously.

What guarantee does a Bloom filter provide?::No false negatives (a negative result is always correct); false positives are possible (a positive result might be wrong).

What is an SSTable?::A Sorted String Table: an immutable disk-resident component with an index file and a data file, written once, sequentially, in key order.

What is the key difference between leveled and size-tiered compaction?::Leveled compaction groups tables by level with non-overlapping ranges above level 0 (bounds read amplification, more write amplification); size-tiered groups tables by size (less write amplification, more potential read amplification).

What is table starvation?::In size-tiered compaction, a compacted result stays too small to accumulate enough same-tier peers to trigger further compaction, stranding its tombstones and inflating read cost.

What is Bitcask's keydir, and what is its main limitation?::An in-memory hashmap tracking each key's latest record location; it must hold every key in memory and be fully rebuilt from logfiles on startup, and supports no range scans.

How does WiscKey solve Bitcask's limitations?::By keeping keys sorted in an ordinary LSM Tree (enabling range scans, no full in-memory key set) while storing values in unordered append-only vLog files.

What does the SSD Flash Translation Layer (FTL) have to do before erasing a block with live pages?::Relocate the live pages to a block with empty pages first, since erasure happens only at block granularity.

What does "access-method aware" garbage collection (LLAMA, underlying Bw-Trees) do beyond generic log-structured GC?::It can logically consolidate chained delta nodes into one base node, and cancel out logically-negating operation pairs (e.g., insert then delete), not just physically relocate data contiguously.

Why can interleaved write streams (e.g., WAL + data files) still cause fragmentation even though each stream is individually sequential?::The hardware sees the interleaved arrival order, not each stream's internal order, so blocks from different streams end up physically intermixed within the same erase blocks.

## Part I Conclusion
#flashcards/database-internals/part1-conclusion

What are the three properties Figure I-1 scores every Part I storage structure against?::Buffered, Mutable, Ordered.

Does immutability eliminate write amplification, or just change it?::It can defer it — the rewrite cost reappears later as compaction/merge work moving data between immutable levels, rather than being eliminated.

Why are WiscKey and Bw-Trees marked as mixed/partial cases rather than a plain yes/no for ordering?::Different parts of each structure sit at different points on the ordering axis (WiscKey's keys vs. values; Bw-Trees' consolidated vs. unconsolidated nodes).

## Chapter 8 — Introduction and Overview (Distributed Systems)
#flashcards/database-internals/ch8

What is the key structural difference between concurrent and distributed systems?::Concurrent systems can share memory directly; distributed systems cannot — each participant has only local state and communicates via message passing.

Why can't a client tell whether a non-responding remote process crashed, is slow, or lost a message?::All of these produce the exact same observable signal (no response within the timeout); the information needed to distinguish them never reaches the client.

What are the three properties of a fair-loss link?::Fair loss (eventual delivery if both parties are correct and the sender retransmits infinitely), finite duplication (not delivered infinitely many times), and no creation (never fabricates a message that was never sent).

What does a ==stubborn link== add to a fair-loss link, and what's the cost?::Retransmission, guaranteeing a message is never irrecoverably lost; the cost is likely duplicate deliveries, requiring idempotence or deduplication.

What three guarantees define a perfect link?::Reliable delivery, no duplication, no creation.

What is the Two Generals' Problem's core conclusion?::It is impossible to achieve certain agreement between two parties over an asynchronous, unreliable channel, no matter how many acknowledgments are exchanged — every new ACK has the same uncertainty as the first message.

What does FLP Impossibility actually prove?::No deterministic consensus protocol can guarantee agreement in bounded time under pure asynchrony, even tolerating a single crash failure — not that consensus is impossible in general.

What three properties must a correct consensus protocol satisfy?::Agreement (unanimous decision), Validity (the decided value was actually proposed by a participant), and Termination (every correct process eventually decides).

What is the difference between the synchronous, asynchronous, and partially synchronous timing models?:::Asynchronous has no bound on delivery time or process speed; synchronous has bounded delay and speed, enabling reliable timeouts; partially synchronous has bounds that hold most, not all, of the time.

What is the difference between crash-stop and crash-recovery failure models?::Crash-stop assumes a failed process never resumes; crash-recovery assumes it can resume and continue from where it left off, requiring durable state and a recovery protocol.

What is an omission fault?::A process skips steps, fails to send/receive specific messages, or its execution isn't visible to others, without necessarily crashing entirely — this also models network partitions.

What is a Byzantine (arbitrary) fault, and why is it harder to tolerate than a crash fault?::A process actively contradicts the algorithm (e.g., proposing a value nobody suggested) rather than simply going silent, requiring cross-validation rather than just detecting absence.

What is the difference between backoff and jitter?::Backoff increases the wait time between a single client's retries; jitter randomizes that wait across different clients to avoid synchronized retry storms.

## Chapter 9 — Failure Detection
#flashcards/database-internals/ch9

What is the fundamental tradeoff a failure detector cannot escape?::Accuracy vs. efficiency — it cannot be both perfectly accurate (no false positives) and maximally fast simultaneously; this is provable, not a current-algorithm limitation.

What is the difference between liveness and safety for a failure detector?::Liveness requires that a real failure eventually be detected; safety requires that a process marked dead actually be dead.

What is the difference between a ping and a heartbeat?::A ping actively queries a peer and expects a reply; a heartbeat is the peer proactively, periodically announcing its own aliveness.

What makes the timeout-free Heartbeat algorithm (Aguilera et al.) able to operate under pure asynchrony?::It propagates heartbeat counters over fair paths and detects failure from relative counter comparisons, with no reliance on timing bounds at all.

What does SWIM's ==outsourced heartbeats== mechanism add beyond direct pinging?::When a direct ping fails, random other members are asked to probe the suspected process indirectly before it's declared failed — capturing both direct and indirect reachability.

What does a phi-accrual failure detector output instead of a binary up/down status?::A continuous suspicion score φ, computed by comparing actual heartbeat arrival time against a predicted distribution from a sliding window of recent samples.

Why can gossip-style failure detection avoid a false positive from a single broken link?::Liveness information propagates transitively through other cluster members, so an observer can learn a process is alive via an indirect path even if its own direct link to it is broken.

What is FUSE's core mechanism for propagating failure?::The absence of communication itself — a process unable to reach a failed peer stops responding to its own incoming pings, cascading the appearance of failure outward to the whole group.

What does Chandra and Toueg's 1996 result establish about failure detectors and consensus?::Consensus is solvable even with a failure detector that makes infinitely many mistakes, as long as it eventually stops permanently suspecting at least one correct process.

## Chapter 10 — Leader Election
#flashcards/database-internals/ch10

What is the key difference between leader election and distributed locking?::A leader's identity must be known to all participants; a lock holder's identity doesn't need to be, as long as the lock is eventually released.

What is ==split brain==?::Two or more leaders elected independently, unaware of each other's existence — a safety violation most classical election algorithms are vulnerable to.

How does the bully algorithm choose a new leader?::The highest-ranked live process wins; a process sends Election messages to higher-ranked peers, defers to any that respond, and declares itself leader if none do.

What is next-in-line failover?::A pre-published ordered list of alternates that lets the detecting process contact the top alternate directly, skipping a full election round.

What does the candidate/ordinary optimization do, and what is the tiebreaker δ for?::Only candidate-role processes can become leader (fewer processes contacted); δ is a process-specific delay staggering election starts to avoid multiple simultaneous redundant elections.

How does the invitation algorithm differ structurally from the bully algorithm?::Processes merge into groups via invitation rather than competing to outrank each other; it allows multiple leaders by design, since each group has its own leader until groups merge.

How does the ring algorithm elect a leader?::An election message traverses a logical ring (skipping unreachable nodes), collecting the live node set; after a full traversal, the highest-ranked live node is declared leader.

What single mechanism does the chapter identify as necessary to prevent split brain?::Obtaining a cluster-wide majority of votes (a quorum) — none of bully, invitation, or ring use this, which is why all three are vulnerable to split brain.

Why does the book argue leader election IS a form of consensus, not just similar to it?::Electing a leader requires all correct processes to agree on exactly one value (the leader's identity) — the defining property of consensus; the same machinery generalizes to agreeing on any other value.

## Chapter 11 — Replication and Consistency
#flashcards/database-internals/ch11

What does the CAP conjecture state?::You cannot simultaneously guarantee full consistency (linearizability) and full availability (every nonfailing node responds) in the presence of a network partition.

What is PACELEC?::CAP's extension: given a Partition, choose Availability or Consistency; Else (normal operation), choose between Latency and Consistency.

What is the difference between harvest and yield?::Harvest measures how complete a response is (e.g., 99 of 100 rows); yield measures the fraction of attempted requests that succeed.

What is a linearization point?::The single, well-defined instant at which a write's effects become visible to all subsequent readers.

What is the key difference between linearizability and sequential consistency?::Linearizability requires real-time operation order to match the total order; sequential consistency only requires a total order consistent with each process's own program order, not real time.

Why are sequentially consistent histories not composable, while linearizable ones are?::Sequential consistency ignores real time, so combining two independently-consistent objects' histories can have no single valid total order; linearizability's real-time anchor prevents this.

What does causal consistency guarantee, and what does it NOT guarantee?:::It guarantees causally related operations are seen in the same order by all processes; concurrent, causally-unrelated operations can be seen in different orders by different processes.

What is a ==vector clock== used for?::Reconstructing causal order between events by tracking per-process logical clocks, buffering messages until all their dependencies have arrived.

What does R+W>N guarantee in a tunable-consistency system, and what does it NOT guarantee?::It guarantees any read quorum overlaps with any write quorum (the latest write is reachable); it does NOT guarantee monotonic reads over time if a write only partially completed.

What is a witness replica?::A replica that normally stores only a marker that a write occurred (not the full data), reducing storage cost while still counting toward quorums; it can be temporarily upgraded to hold real data if copy replicas fail.

What are the three required properties of a CmRDT operation?::Side-effect-free, commutative, and causally ordered.

What is the difference between vector-clock-based conflict handling and last-write-wins?::Vector clocks detect and expose genuine conflicts for explicit reconciliation, preserving all conflicting writes; last-write-wins resolves automatically but silently discards one conflicting write.

## Chapter 12 — Anti-Entropy and Dissemination
#flashcards/database-internals/ch12

What are the three broad communication patterns for propagating updates cluster-wide?::Broadcast (one-to-all), anti-entropy (periodic pairwise exchange), and gossip (cooperative broadcast).

What is read repair?::Detecting and fixing replica divergence during an already-occurring read, by comparing replica responses and sending missing updates to lagging replicas — scoped only to the queried data.

Why does blocking read repair restore monotonicity while async read repair does not?::Blocking repair confirms contacted replicas are synced before the read returns, guaranteeing a subsequent read sees at least as recent a value; async repair offers no such guarantee at return time.

What is a digest read?::A read where most replicas return only a hash of their local data instead of the full response; full reads happen only on a digest mismatch.

What is ==hinted handoff==?::A write-side repair mechanism: a hint (earmarked record) is stored for a target replica that's down, and replayed once it recovers.

What is a sloppy quorum, and what does it trade away?::Satisfying a write using a healthy non-target node when a target replica is down; it trades consistency for availability, since reads against the original targets may miss the latest write.

How does a Merkle tree let two replicas confirm they're in sync without comparing every record?::Root hashes are recursively derived from every underlying data range's hash; matching root hashes imply matching underlying data across the whole tree.

What is a bitmap version vector's "dot"?::A single write, identified by (node-local sequence number, coordinating node); gaps in a node's seen-dots set indicate missing replicated writes.

What are the three "states" in gossip's epidemic model?::Infective (holds an update, actively spreading it), susceptible (hasn't received it yet), and removed (stopped spreading after being confident it propagated).

What is gossip's "convergent consistency"?::Nodes have a higher probability of agreeing about events further in the past than about more recent events still actively propagating.

What is the structural weakness of a spanning-tree overlay, and how does Plumtree address it?::A single broken link disconnects an entire downstream subtree; Plumtree's lazy-push gossip layer provides a fallback path to detect and repair the tree.

What does HyParView's active/passive view split solve?::Avoiding the cost of a full, synchronized membership list under high churn — a small active view handles dissemination, a larger passive view serves as a recovery reserve.

## Chapter 13 — Distributed Transactions
#flashcards/database-internals/ch13

What is the key difference between atomic commitment and consensus?::Atomic commitment agrees on whether to accept one externally-proposed value (yes/no, no alternatives); consensus agrees on what the value itself should be, among possibly many candidates.

Why do atomic commitment algorithms not work under Byzantine failures?::They rely on unanimity among honestly-voting participants; a lying participant directly breaks the protocol's core guarantee.

What are 2PC's two phases?::Prepare (coordinator collects votes from cohorts) and commit/abort (coordinator finalizes based on whether all votes were positive).

Why is 2PC called a ==blocking== protocol?::A coordinator that permanently fails after collecting votes but before broadcasting any decision leaves cohorts stuck indefinitely, with no way to learn the outcome.

What extra phase does 3PC add, and what does it enable?::A prepare phase broadcasting the vote outcome itself, letting cohorts safely default to commit or abort on timeout instead of waiting indefinitely for the coordinator.

Why is 3PC vulnerable to split brain under a network partition?::Cohorts still connected to the coordinator can correctly reach prepared and commit after timeout, while cohorts cut off never reach prepared and correctly abort — both following the protocol but reaching contradictory outcomes.

What is Calvin's core strategy for avoiding execution-time coordination?::Pre-agreeing on a deterministic global transaction order (via a sequencer) before execution, so replicas given the same inputs in the same order produce equivalent results independently.

What does Spanner's TrueTime API provide beyond an ordinary timestamp?::An explicit uncertainty bound, allowing the system to wait out that bound (commit-wait) before exposing a commit's results, guaranteeing real-time transaction ordering.

Why does Spanner run 2PC over Paxos groups instead of individual nodes?::So a single node's failure within a group doesn't block the transaction, since the group's Paxos-elected leader can represent it even if some members are down.

What is Percolator, and how does it implement transactions?::A transactional API layered on top of Bigtable, storing locks/write-metadata/data in extra columns, using a client-driven two-phase commit (prewrite + commit) and a timestamp oracle.

What is Invariant Confluence (I-Confluence)?::A property guaranteeing that any two independently-diverged, individually valid database states can always be merged into a single valid state, making coordination unnecessary for such operations.

What does RAMP's "read atomic" isolation level guarantee?::A transaction either sees all of another transaction's writes or none of them, precluding fractured reads (seeing only a subset of another transaction's effects).

Why does consistent hashing relocate fewer keys on resize than naive modulo hashing?::Naive modulo hashing changes nearly every key's target when N changes; consistent hashing confines disturbance to roughly K/n keys, affecting only the joining/leaving node's ring neighbors.

## Chapter 14 — Consensus
#flashcards/database-internals/ch14

What are the three required properties of a consensus algorithm?::Agreement (unanimous decision), validity (the value was actually proposed), and termination (correct processes eventually decide).

Why is validity essential to a meaningful consensus definition?::Without it, processes could trivially agree on a fixed default value regardless of what was proposed, satisfying agreement vacuously but uselessly.

What are the three roles in Paxos?::Proposer (drives proposals), acceptor (votes, only a quorum needed for liveness), learner (records the agreed outcome).

What is Paxos's core safety rule during the replication phase?::A proposer must adopt the value of the highest-numbered already-accepted proposal reported by any acceptor, rather than its own value, once any value has been accepted anywhere.

Why do any two Paxos quorums (majorities) always overlap?::Two disjoint majorities of the same fixed total population would together exceed the total, which is impossible — guaranteeing at least one shared node.

What does Multi-Paxos add to single-decree Paxos?::A distinguished leader that, once established, can skip the propose phase for subsequent values and go straight to replication.

Why are leases in Multi-Paxos a performance optimization, not a safety guarantee?::Their correctness depends on bounded clock drift between participants; if clocks drift too far, linearizability can break despite the lease.

What does Flexible Paxos relax compared to classic Paxos?::Only requires the propose-phase quorum (Q1) and accept-phase quorum (Q2) to overlap (Q1+Q2>N), not both independently being majorities.

What are Raft's three roles, and what is a "term"?:::Candidate (temporary, electing), leader (per-term coordinator), follower (passive); a term is a monotonically numbered epoch with at most one leader.

In Raft, when does a voter deny a candidate's vote request?::If the voter's own log is more up-to-date than the candidate's (higher term, or same term with a longer log).

What is Raft's log matching property?::If two logs share an identical entry at a given (term, index), every entry preceding it in both logs is also guaranteed to be identical.

Why does PBFT require n ≥ 3f+1 nodes to tolerate f Byzantine failures?::The system must tolerate up to f actively malicious nodes plus up to f more merely unresponsive honest nodes, while retaining enough correct nodes to outvote the faulty ones.

What are PBFT's three phases?::Pre-prepare (primary broadcasts request + digest), Prepare (2f matching responses needed), Commit (2f+1 matching responses needed).

Why do Byzantine-tolerant algorithms need O(N²) messages per step while crash-tolerant ones need only O(N) or quorum-sized coordination?::Crash-tolerant algorithms can trust any response as honest; Byzantine-tolerant algorithms cannot trust any single node's report and must cross-validate messages directly among nodes.

## Part II Conclusion
#flashcards/database-internals/part2-conclusion

What primarily determines local database performance vs. cluster scalability?::The storage engine primarily determines local performance; cluster communication/coordination primarily determines scalability — two independent bottlenecks.

What are the six distributed-algorithm classes Part II covers?::Failure detection, leader election, dissemination, anti-entropy, distributed transactions, and consensus.
