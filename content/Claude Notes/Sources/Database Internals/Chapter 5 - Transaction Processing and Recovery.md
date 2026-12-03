---
title: "Chapter 5 — Transaction Processing and Recovery"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 5
tags: [book-notes, databases, transactions, concurrency-control, recovery]
status: done
---

# Chapter 5 — Transaction Processing and Recovery

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Chapter 5: "Transaction Processing and Recovery," pages 79–110. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Transactions need two things that pull in opposite directions — concurrency for throughput and ACID correctness despite that concurrency — and nearly every mechanism in this chapter (page cache, WAL, steal/force policy, isolation levels, locks vs. latches) exists to buy back correctness that raw concurrency would otherwise destroy.

## Why this matters
Chapters 1–4 built the storage structure (B-Trees, pages, cells). This chapter adds the layer that sits above it: the **page cache** (buffer management), the **write-ahead log** (recovery), and **concurrency control** (isolation, locking, latching) — the components [[Chapter 1 - Introduction and Overview|Chapter 1]]'s architecture diagram labeled "transaction manager" and "lock manager." It's also the conceptual bridge to Part II: isolation and concurrency control reappear, transformed, as distributed transactions and consensus in Chapters 13–14.

## Direct quotes from the source
> [!quote] On what a transaction is
> "A transaction is an indivisible logical unit of work in a database management system, allowing you to represent multiple operations as a single step."

> [!quote] On the steal/force tradeoff
> "A recovery method that allows flushing a page modified by the transaction even before the transaction has committed is called a steal policy. ... A force policy requires all pages modified by the transactions to be flushed on disk before the transaction commits."

> [!quote] On locks vs. latches
> "Locks are used to isolate and schedule overlapping transactions and manage database contents but not the internal storage structure... Latches guard the physical representation... Any page has to be latched to allow safe concurrent access to it."

## The chapter in full (so you never need to go back to the source)

### ACID, and the components that implement it
A transaction bundles multiple read/write operations into one indivisible unit, guaranteeing:
- **Atomicity** — all steps succeed (commit) or none do (abort/rollback); commit is final, abort is retryable.
- **Consistency** — the one ACID property actually controlled by the *application*, not the database: a transaction must move the database between valid states, respecting its invariants (constraints, referential integrity).
- **Isolation** — concurrently executing transactions shouldn't observe each other's in-progress effects, as if running one at a time; real systems often use weaker isolation levels than this ideal, for performance (detailed below).
- **Durability** — once committed, state survives crashes, power loss, and restarts.

Implementing this needs several cooperating node-local components: the **transaction manager** (schedules/coordinates/tracks transactions), the **lock manager** (grants/denies access per transaction, blocking conflicting requests until release), the **page cache** (buffers in-memory page changes before they hit disk), and the **log manager** (records not-yet-persisted operations so they survive a crash, and so aborted transactions can be undone). Distributed (multi-partition) transactions need additional coordination, covered in Chapter 13.

### Buffer management (the page cache)
Because disk is slow and memory is fast, databases cache pages in memory — a **page cache** (the book deliberately prefers this term over the more common "buffer pool," arguing "buffer pool" undersells the fact that it caches actual page *contents*, not just reusable empty buffers). This concept isn't database-specific — operating systems do the same thing with their own OS-level page cache. A page not yet in memory is **paged in**; a cached page with uncommitted-to-disk modifications is **dirty**. Because the cache is smaller than the full dataset, it eventually fills and must **evict** something to make room for new pages. (Figure 5-1 shows the relation between logical B-Tree page order, their in-memory cached copies, and their on-disk positions — the cache loads pages into free slots out of order, so there's no fixed mapping between disk order and memory order.)

**Bypassing the kernel page cache.** Many engines open files with `O_DIRECT`, bypassing the OS's own page cache to use database-specific buffer management instead — controversially (Linus Torvalds has criticized `O_DIRECT` for lacking async I/O and readahead hints), but still commonly used absent a better OS-level mechanism. `fadvise` offers a softer, advisory way to influence kernel eviction without a hard guarantee; memory-mapped files avoid explicit syscalls but sacrifice fine-grained cache control.

**Caching semantics.** Page cache synchronization is one-directional (memory → disk only, since no other process is allowed to modify the backing file concurrently). A requested page is either already cached (return it) or paged in (translate logical page address → physical location, load, cache, return). A returned page is **referenced** until the caller hands it back (dereferences it); pages can be **pinned** to prevent eviction while still needed. Modifying a page sets its **dirty** flag.

**Cache eviction.** A clean, unpinned, unreferenced page can be evicted immediately; a dirty page must be flushed first; a referenced page must not be evicted while in use. Triggering a flush on every single eviction is bad for performance, so many engines run a background process cycling through likely-to-be-evicted dirty pages proactively (e.g., PostgreSQL's background flush writer). Durability requires that flushes be coordinated by the **checkpoint process**, which keeps the WAL and page cache in lockstep — only WAL records for operations whose pages are *actually flushed* can be discarded, and dirty pages can't be evicted until checkpointing completes for them. This creates a genuine five-way tension: postponing flushes (fewer disk accesses) vs. preemptive flushing (faster eviction) vs. optimal eviction ordering vs. staying within memory bounds vs. never losing unpersisted data.

**Locking pages in cache (pinning for performance, not just correctness).** Since B-Trees narrow toward the root, higher-level nodes are hit by nearly every read, and splits/merges eventually propagate upward through them too — so pinning the upper levels in memory means most lookups only pay disk-access cost for the *lower* levels not already cached, rather than the full tree height *h*. Structural changes from different parts of the tree, or contradictory sequential changes to the same subtree (e.g., several deletes causing merges, then writes causing splits), can be buffered and applied purely in memory, amortizing what would otherwise be multiple separate disk writes into one.

**Prefetching and immediate eviction.** The engine can also instruct the cache proactively: preloading likely-next pages (e.g., the next leaves during a range scan) or evicting a page immediately after a one-off maintenance read, since it's unlikely to be useful again soon. Some engines (PostgreSQL) use a circular-buffer (FIFO) replacement policy specifically for large sequential scans, to avoid a bulk scan evicting the entire cache's useful working set.

**Page replacement algorithms.** An ideal eviction policy would need to predict future access perfectly, which isn't possible in general — so real policies approximate "likely not needed again soon":
- **FIFO** — evict whatever was paged in longest ago, ignoring subsequent accesses entirely. Naive: e.g., a B-Tree's own root (paged in first) would be an early eviction candidate despite being hit on nearly every query.
- **LRU** (least recently used) — like FIFO, but re-queues a page to the tail on every access, so "recently used" pages survive. Downside: updating the queue on every access is costly to do safely under concurrency.
- **2Q** — two queues, distinguishing recently-accessed-once from accessed-more-than-once ("hot") pages.
- **LRU-K** — tracks the last K accesses per page to better estimate true access frequency, not just recency.
- **CLOCK / CLOCK-sweep** — a compact, cache-friendly, concurrency-friendly LRU approximation (used by Linux): pages sit in a circular buffer with access bits; the "clock hand" sweeps around, clearing a set bit (giving the page a second chance) or evicting a page whose bit is already 0; a currently-referenced page's bit is never touched, making it effectively unevictable while in use (Figure 5-2). Its clock-hand/content updates can use compare-and-swap, avoiding extra locking.
- **Bélády's anomaly** — a genuinely counterintuitive result: with a non-optimal replacement algorithm, *increasing* cache size can *increase* the number of evictions, because pages needed soon get evicted and reloaded, competing for space — so "just add more cache" isn't a universally safe fix; the algorithm matters independently of size.
- **LFU / TinyLFU** — track access *frequency* instead of recency, on the theory that under heavy load, recency alone isn't very predictive. TinyLFU (used in the popular Java Caffeine library) keeps a compact frequency histogram (a count-min-sketch-style structure, since tracking full history is too expensive) and organizes candidates into three queues: **admission** (newly added, LRU-managed), **probation** (likely eviction candidates), and **protected** (long-term retention) — items are promoted from probation to protected on repeat access, with protected-queue overflow demoted back to probation; critically, an item is only promoted *if* its frequency exceeds whatever it would displace, rather than deciding evictions directly (Figure 5-3).

### Recovery
A **write-ahead log (WAL)**, a.k.a. commit log, is an append-only disk-resident structure recording operations before they're reflected in flushed pages — it's the durable record of in-flight changes between "applied to the cached page" and "flushed to disk." Its three jobs: let the page cache buffer updates while still preserving durability semantics; persist every state-modifying operation on disk *before* the corresponding page content changes; and let crash recovery reconstruct lost in-memory state by replaying the log. ARIES (Algorithm for Recovery and Isolation Exploiting Semantics) is the book's running example of a mature, widely cited recovery algorithm.

**PostgreSQL vs. `fsync()` (the book's own sidebar).** PostgreSQL's checkpoint process periodically flushes all dirty pages via `fsync()`. On Linux (and some other OSes, circa the book's writing), `fsync()` could clear a page's dirty flag even when the underlying flush actually *failed*, and would only report the error to file descriptors that were *already open* at the time of the failure — so a checkpointer that doesn't keep every file open continuously could silently miss the error notification entirely, wrongly believing data was durably written when it wasn't. The book flags this as a real source of potential data loss/corruption and a caution to "always take extra care... think through and attempt to test every possible failure scenario" when building recovery mechanisms — see "What the source doesn't tell you" for how this specific issue was actually resolved after the book's writing.

**Log semantics.** The WAL is append-only and immutable once written, so readers can safely read up to the latest write boundary while a writer keeps appending. Every log record has a unique, monotonically increasing **LSN** (log sequence number). Records are buffered in a log buffer and flushed to disk as a **force** operation (requested by the transaction manager or page cache as buffers fill); all records must be flushed in strict LSN order. A transaction isn't considered committed until the log is forced up through its commit record's LSN. **Compensation log records (CLRs)** let some systems safely survive a crash occurring *during* an undo or recovery itself. **Checkpoints** let the log discard old records it no longer needs for recovery, bounding startup/recovery time. A **sync checkpoint** (flush everything, pause all operations) is simple but impractical at scale; real systems use **fuzzy checkpoints** instead: a `begin_checkpoint` record marks the start, pages are flushed *asynchronously* (not blocking ongoing work), and an `end_checkpoint` record captures the dirty-page list and transaction table — the checkpoint is only complete once every page it names is actually flushed, after which `last_checkpoint` is updated to point at the matching `begin_checkpoint` LSN, which is where recovery restarts from after a crash.

**Operation log vs. data log (physical vs. logical).** An alternative recovery technique, **shadow paging** (used by System R), is copy-on-write at the page level: new content goes into an unpublished shadow page, made live via a single pointer flip. More generally, any state change can be described as a before-image/after-image pair, or equivalently as redo/undo operations (redo: before→after; undo: after→before). **Physical logs** record complete page states or byte-level diffs; **logical logs** record the *operation* to apply (e.g., "insert record X for key Y" / "remove the value for Y"). Many real systems mix both: **logical undo** (cheaper for concurrency, since logical undo operations can apply to pages independently) and **physical redo** (cheaper for recovery speed, since physical changes install faster) — this exact combination is what ARIES itself uses.

**Steal and force policies.** These determine *when* in-memory changes must hit disk, and directly shape what recovery has to do:
- **Steal / no-steal** — whether a page modified by a *still-uncommitted* transaction is allowed to be flushed ("stolen," i.e., evicted+flushed) to disk at all.
- **Force / no-force** — whether *all* pages touched by a transaction must be flushed *before* that transaction is allowed to commit.

No-steal means recovery never needs undo for committed data (an uncommitted change was never on disk in the first place) — only redo is needed, since the old value is already what's on disk and the log describes the modification. No-force defers writes, trading a potentially larger required page cache for fewer synchronous flushes. Force eliminates the need to redo committed transactions on crash recovery (their pages are already durably flushed by the time of commit) at the cost of slower commits (paying I/O latency synchronously, every commit). More generally: until a transaction commits, the system needs *either* enough undo information logged (if any of its pages were already flushed) *or* enough redo information logged (otherwise) — and the transaction cannot commit until whichever of those is durably written.

**ARIES specifically** is a **steal/no-force** algorithm, using **physical redo** (fast recovery) and **logical undo** (better concurrency during normal operation), WAL-based "repeating history" during recovery, and CLRs during undo. Recovery after a crash/restart runs in three phases:
1. **Analysis** — scans the log to identify which pages were dirty and which transactions were in-flight at crash time; this determines where redo should start and which transactions undo needs to roll back.
2. **Redo** — replays history up to the crash point, reconstructing the pre-crash state, for *both* incomplete transactions and committed-but-not-yet-flushed ones.
3. **Undo** — rolls back all transactions that were still incomplete at crash time, in reverse chronological order, restoring the last fully consistent state; undo operations are themselves logged (as CLRs), so a second crash during recovery doesn't repeat already-undone work.

Despite being a 1992 paper, ARIES's core concepts remain broadly relevant in production transaction-processing systems today.

### Concurrency control
Concurrency control is the set of techniques managing how concurrently executing transactions interact, roughly grouped into:
- **Optimistic concurrency control (OCC)** — let transactions run concurrently without blocking, then validate for conflicts before commit; abort on conflict.
- **Multiversion concurrency control (MVCC)** — keep multiple timestamped record versions, so readers can see a consistent past snapshot without blocking on writers.
- **Pessimistic (conservative) concurrency control (PCC)** — block/abort conflicting operations proactively, via locks or non-locking schedule restrictions; lock-based variants risk deadlock.

(Chapter 13 covers distributed concurrency control approaches, including deterministic schemes like Calvin.)

**Serializability.** A **schedule** is the database-visible sequence of operations (reads, writes, commits, aborts) needed to execute a set of transactions — everything else is assumed side-effect-free. A schedule is **serial** if transactions run one fully to completion before the next starts (easy to reason about, bad for throughput). A schedule is **serializable** if its outcome is equivalent to *some* serial ordering of the same transactions, even though its actual execution may interleave operations across transactions — this is the property that lets you get concurrency's throughput while keeping serial execution's correctness guarantees (Figure 5-4 shows 3 concurrent transactions and their 3! = 6 possible equivalent serial orderings).

**Read and write anomalies** the SQL standard names:
- **Dirty read** — reading another transaction's *uncommitted* write (which might later abort, meaning you read a value that never "really" existed).
- **Nonrepeatable (fuzzy) read** — re-reading the same row within one transaction and getting a different value, because another transaction committed a change in between.
- **Phantom read** — the range-query analogue of a nonrepeatable read: re-running the same range query within one transaction yields a different *set* of rows.
- **Lost update** — two transactions both read a value, each independently updates and commits based on their stale read, and one update silently overwrites the other.
- **Dirty write** — basing a write on a value that was itself a dirty read (never committed).
- **Write skew** — each transaction individually preserves its own invariant, but their *combination* violates a shared invariant. The book's example: two bank accounts A₁=$100, A₂=$150, invariant A₁+A₂≥0; T₁ and T₂ each independently withdraw $200 from a different account, each correctly observing $250 total available and proceeding — after both commit, A₁=−$100 and A₂=−$50, violating the combined invariant neither transaction individually broke.

**Isolation levels**, weakest to strongest: **read uncommitted** (dirty reads allowed) → **read committed** (no dirty reads, but nonrepeatable/phantom reads allowed) → **repeatable read** (no dirty or nonrepeatable reads, but phantoms still possible) → **serializable** (the strongest: outcomes must be equivalent to *some* serial order; ACID's "I" formally means serializability) (Figure 5-5 maps isolation levels to which anomalies each one still allows). Serializability doesn't impose any *particular* order — unrelated transactions remain free to run in any order — but achieving it does require real coordination, which is exactly the performance cost isolation buys correctness with. Some engines instead offer **snapshot isolation**: each transaction reads from a fixed snapshot (everything committed before it started) and can only commit if nothing it modified changed concurrently (otherwise it aborts and must retry) — this specifically prevents lost updates, but **write skew remains possible** under snapshot isolation, since two transactions reading from the same snapshot, modifying *independent* records, and each preserving their own local invariant can both still commit (exactly the chapter's bank-account example).

**Optimistic concurrency control, in detail.** Three phases: **read** (execute privately, accumulating a read set and write set, nothing visible yet) → **validation** (check this transaction's read/write sets against other transactions' for conflicts that would break serializability; a conflict restarts the read phase) → **write** (commit the write set, only if validation found no conflict). Validation can be **backward-oriented** (check against already-committed transactions) or **forward-oriented** (check against transactions *currently* validating); validation+write must be atomic across transactions (no transaction commits while another is validating) — acceptable since those two phases are typically much shorter than the read phase. OCC works best when conflicts (and therefore retries) are actually rare, since retries are expensive.

**Multiversion concurrency control, in detail.** Keep multiple record versions tagged by monotonically increasing transaction IDs/timestamps, distinguishing committed from uncommitted versions (the latest *committed* version is "current"); readers can keep reading older committed versions without blocking on in-flight writers. Depending on isolation level, reads may or may not be permitted to see uncommitted versions. MVCC can be implemented via locking/scheduling (e.g., two-phase locking) or timestamp ordering, and is one of the standard mechanisms for implementing snapshot isolation.

**Pessimistic concurrency control, in detail.** One lock-free pessimistic scheme is **timestamp ordering**: each transaction gets a timestamp; the engine tracks `max_read_timestamp`/`max_write_timestamp` per value; a read with a timestamp older than the value's `max_write_timestamp` aborts (a newer value already exists, reading the "wrong" one would violate ordering); a write with a timestamp older than `max_read_timestamp` similarly aborts (conflicts with a more recent read); but a write older than `max_write_timestamp` is simply *ignored* rather than aborted (the **Thomas Write Rule**) — since it's already obsolete, there's no harm in silently dropping it. Aborted transactions must restart with a *new* timestamp, or they're guaranteed to abort again.

**Lock-based concurrency control.** Uses explicit locks rather than resolving schedules after the fact (contention/scalability being the known tradeoff). **Two-phase locking (2PL)** splits lock management into a **growing phase** (acquire locks, release none) and a **shrinking phase** (release locks, acquire none) — once a transaction releases its first lock, it may never acquire another. (2PL ≠ two-phase *commit*, despite the similar name — 2PL is node-local concurrency control; 2PC, covered in Chapter 13, is a distributed-transaction commit protocol.)

**Deadlocks.** Two transactions can each hold a lock the other is waiting for, forming a cycle with no way forward (Figure 5-6). Handling strategies: timeouts (simple, assumes long-running = probably deadlocked, imprecise); **conservative 2PL** (acquire *all* needed locks upfront or abort, trading concurrency for deadlock-freedom); or, most commonly, explicit **detection** via a **waits-for graph** tracking which transaction is waiting on which — a *cycle* in this graph is a deadlock, checked either periodically or on every graph update, resolved by aborting one transaction in the cycle (usually the most recently blocked one). Alternatively, **avoidance** via timestamp-based priority rules, preventing cycles from forming at all: **wait-die** (an older transaction may wait for a younger one's lock; a younger transaction requesting a lock held by an older one is aborted instead of waiting) or **wound-wait** (the mirror image: an older transaction can force-abort ["wound"] a younger one holding a lock it wants; a younger transaction must wait for an older one).

### Locks vs. latches
A subtlety the book is careful to disambiguate (noting the naming is confusing relative to general systems programming, where "latch" often just means "lock"): **locks** guard *logical* data integrity (keys/ranges, held for the duration of a transaction, managed by the lock manager, outside the tree implementation); **latches** guard *physical* data-structure integrity (page contents and tree structure during splits/merges/inserts/deletes, held only as briefly as the actual read/write takes, obtained at the page level). Even lockless concurrency control schemes still need latches, since the *physical* page representation still has to be protected from concurrent corruption regardless of how logical conflicts are resolved. Interference patterns fall into three categories: concurrent reads (safe, no coordination needed beyond preventing a double page-cache fetch), concurrent writes (need isolating from each other), and read-while-write (need isolating from each other too).

**Readers-writer (RW) locks.** Since concurrent reads of an unmodified page are harmless, but writes need true exclusivity, an RW lock lets many readers share access while a writer needs exclusive access (Figures 5-7 and 5-8 show the compatibility table and two example access patterns: multiple readers blocking a waiting writer, and one writer blocking everyone else).

**Busy-wait vs. queueing.** Threads can either be descheduled and woken on availability (blocking) or spin briefly instead of yielding to the scheduler (busy-wait); queueing is typically implemented via compare-and-swap, where a thread either gets immediate access (empty queue) or appends itself and spins on a variable only its queue-predecessor can update — reducing lock-related CPU/bus traffic versus naive spinning.

**Latch crabbing (latch coupling).** Grabbing every latch from root to target leaf and holding them all is a correctness-safe but severe concurrency bottleneck. Latch crabbing fixes this: acquire the child's latch, then release the parent's *as soon as it's provably safe* — on reads, immediately after the child is located and latched; on inserts, once the child is confirmed *not full* (so it can't trigger a structural change propagating to the parent); on deletes, once the child is confirmed to have enough elements that a merge won't be needed (Figure 5-9 walks a 3-level insert, releasing each parent latch as soon as the next level down is confirmed safe). This is an optimistic strategy: since most inserts/deletes don't actually cause multi-level structural changes (and the *probability* of propagation shrinks further at higher levels), holding the parent latch "just in case" is usually unnecessary — and when a needed child page isn't yet cached, the engine can either latch the pending load or release the parent latch and restart the traversal once the page is ready, trading a (rare) restart for reduced contention.

**Latch upgrading and the root bottleneck.** An alternative to crabbing: acquire *shared* latches along the whole search path, upgrading to exclusive only where actually needed (writes take exclusive locks starting at the leaf, then walk upward upgrading shared→exclusive only as far as the actual split/merge propagates). Since every single request passes through the root, and the root is always the *last* node in the tree to ever need a split (all of its children must fill first), the root can safely be latched optimistically nearly all the time — the cost of occasionally being wrong and having to retry ("pointer chasing") is rarely paid in practice.

**Blink-Trees.** Build on B\*-Trees (Chapter 4) plus high keys (Chapter 4) plus sibling link pointers: every non-root node has both a parent-descent child pointer *and* a same-level sibling link. This enables a transient, explicitly-tolerated inconsistent state called **half-split**: a new sibling node exists and is reachable via the sibling link, but the parent doesn't yet point to it directly. A search detects this by checking the high key — if the search key exceeds the current node's high key, the structure must have changed concurrently, and the search simply follows the sibling link rather than failing or restarting. The parent pointer is eventually added (for best future performance), but correctness never depends on it being added immediately, since every element remains reachable via the sibling chain the whole time. This specifically means a thread descending through the tree never needs to hold the parent's latch across a child's split — trading one extra page access in the rare half-split case for dramatically reduced contention, a constant bound on locks held during any structural change, genuine concurrent reads during structural modification, and avoiding the specific deadlock risk that purely-parent-latch-based designs can hit.

### Summary (the book's own)
Transaction processing has to solve two pulling-in-opposite-directions problems at once: allow enough concurrency for throughput, while preserving ACID correctness despite that concurrency. Concurrent execution introduces read/write anomalies, which isolation levels define and bound; concurrency control approaches (OCC/MVCC/PCC) determine how transactions are actually scheduled. The page cache reduces disk access by buffering pages in memory and evicting under capacity pressure; the write-ahead log guarantees unflushed changes survive crashes and supports rollback; steal/force policies coordinate the two, shaping exactly what recovery does and doesn't need to redo or undo.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| ACID | Atomicity, Consistency, Isolation, Durability — the transaction guarantee set |
| Page cache (buffer pool) | In-memory cache of disk pages; buffers writes, serves reads |
| Dirty page | A cached page with modifications not yet flushed to disk |
| Pinning | Preventing a cached page from being evicted |
| Eviction policy | Algorithm choosing which cached page to replace (FIFO, LRU, CLOCK, TinyLFU, …) |
| Bélády's anomaly | More cache can mean more evictions, under a non-optimal replacement policy |
| Write-ahead log (WAL) | Append-only log of operations, written before the corresponding page change |
| LSN | Log sequence number — unique, monotonically increasing ID per log record |
| Fuzzy checkpoint | Asynchronous, non-blocking checkpoint bounding recovery's replay distance |
| Physical vs. logical log | Full/byte-level page state vs. described operation + inverse |
| Steal / no-steal | Whether an uncommitted transaction's dirty pages may be flushed early |
| Force / no-force | Whether all of a transaction's pages must flush before it may commit |
| ARIES | Steal/no-force recovery algorithm: physical redo, logical undo, 3-phase recovery |
| Serializability | A concurrent schedule's outcome matches some fully serial ordering |
| Dirty read / nonrepeatable read / phantom read | Named read anomalies under weak isolation |
| Lost update / dirty write / write skew | Named write anomalies under weak isolation |
| Isolation levels | Read uncommitted → read committed → repeatable read → serializable |
| Snapshot isolation | Read from a fixed past snapshot; prevents lost updates, allows write skew |
| OCC | Optimistic concurrency control: run freely, validate before commit |
| MVCC | Multiversion concurrency control: multiple timestamped record versions |
| PCC | Pessimistic concurrency control: block/abort via locks or ordering rules |
| Two-phase locking (2PL) | Growing phase (acquire only) then shrinking phase (release only) |
| Deadlock | Cycle of transactions each waiting on a lock the other holds |
| Waits-for graph | Structure used to detect deadlocks via cycle detection |
| Wait-die / wound-wait | Timestamp-based deadlock *avoidance* schemes |
| Lock | Guards logical data integrity (keys/ranges); held for transaction duration |
| Latch | Guards physical page/structure integrity; held briefly, at page granularity |
| Readers-writer (RW) lock | Many concurrent readers OR one exclusive writer |
| Latch crabbing | Release a parent latch as soon as the child is provably safe |
| Blink-Tree / half-split | High keys + sibling links; tolerates a transient parent-not-yet-updated state |

## Explain it simply (the Feynman test)
Imagine a shared whiteboard (the database) that many people (transactions) want to scribble on at once. If everyone just writes whatever they want whenever they want, you get chaos — someone erases a half-finished calculation another person was relying on, two people both try to update the same running total and one overwrite wins silently, and so on. **ACID** is the whiteboard's house rules: either your whole edit goes through or none of it does (atomicity), your edit has to leave the board making sense (consistency), you shouldn't see someone else's half-finished scribble (isolation), and once your edit is accepted, it survives even if the lights go out (durability).

The **page cache** is a small scratch notepad you keep instead of walking to the (much slower) permanent filing cabinet (disk) every single time you want to check or change something — you make your edits on the notepad, and only periodically copy the notepad's current state back into the filing cabinet.

The **write-ahead log** is a running diary you keep next to the notepad: "I'm about to change X to Y" — written down *before* you actually make the change on the notepad. If the building catches fire (crash) before you've copied the notepad into the filing cabinet, you can read the diary afterward and redo everything it says, reconstructing exactly what the notepad looked like, instead of losing all that work.

**Locks vs. latches**: a lock is like reserving a whole conference room for your meeting (a transaction) — nobody else can use *that room* until your meeting ends. A latch is more like briefly putting your hand on a single door as you walk through it, just long enough to make sure nobody else slams it on you mid-step — you let go the instant you're safely through, because holding every door in the building the whole time you're walking across it would grind all foot traffic to a halt.

**Write skew**, the trickiest anomaly: imagine a house rule that "at least one parent must always be home with the kids." Both parents independently check "is the other one home right now?", both see yes, and both leave at the same time, each individually following the rule as they understood it in the moment — yet the combined result breaks the rule. Neither parent did anything wrong *by themselves*; the problem only exists when you look at both decisions together.

## First-principles breakdown

**Claim: "Snapshot isolation prevents lost updates but still permits write skew."**

1. **State it plainly.** Reading from a fixed, frozen view of the past protects you from *overwriting* someone else's already-committed change, but it does nothing to protect a *shared invariant* that spans multiple independently-read, independently-modified records.
2. **Ground truths.** Snapshot isolation's actual mechanism is: read from a frozen snapshot, then check at commit time whether *the specific values you wrote* were concurrently changed by someone else. It checks for conflicting writes to the *same* record, not for violations of any broader invariant the application happens to care about that spans multiple records.
3. **What's empirical vs. assumed.** This is a structural, provable consequence of the mechanism's actual conflict-detection scope, not an empirical tendency — any invariant that depends on the combined state of two or more records neither transaction individually wrote to in conflict will be invisible to this check, by construction, regardless of workload.
4. **Rebuild.** A guarantee only covers what its actual check examines. Snapshot isolation's check examines "did someone else write what *I* wrote" — so it correctly prevents the narrower lost-update anomaly, but a shared constraint across *different* records that two transactions touch independently is simply outside what that specific check was ever built to catch.
5. **Boundary condition.** True serializability closes this gap, because it checks for *any* ordering-violating dependency between transactions' full read/write sets, not just same-record write conflicts — at a real coordination cost (the whole reason weaker isolation levels like snapshot isolation exist in the first place). The practical decision point, per the book's own framing, is: does your application have any invariant spanning multiple independently-updatable records? If yes, snapshot isolation alone is not sufficient, regardless of how rare conflicts "feel" in practice.

## Visual representation

![Page cache](../Database%20Internals/Images/Ch5-Figure-5-1-Page-Cache.png)
*Figure 5-1 (book's original). Logical page order vs. cached copies vs. on-disk order — no fixed mapping between them.*

```mermaid
flowchart TD
    A[Storage engine requests a page] --> B{Already cached?}
    B -- Yes --> C[Return cached copy]
    B -- No --> D{Free cache slot available?}
    D -- Yes --> E[Page in from disk, cache it, return it]
    D -- No --> F[Evict a page per replacement policy]
    F --> G{Evicted page dirty?}
    G -- Yes --> H[Flush to disk first]
    G -- No --> E
    H --> E
```

![CLOCK-sweep](../Database%20Internals/Images/Ch5-Figure-5-2-CLOCK-Sweep.png)
*Figure 5-2 (book's original). CLOCK-sweep: circular buffer of access bits, hand advancing to find an eviction candidate.*

![TinyLFU queues](../Database%20Internals/Images/Ch5-Figure-5-3-TinyLFU-Queues.png)
*Figure 5-3 (book's original). TinyLFU's admission, probation, and protected queues.*

![Concurrent transaction histories](../Database%20Internals/Images/Ch5-Figure-5-4-Concurrent-Tx-Histories.png)
*Figure 5-4 (book's original). Three concurrent transactions and their 3! = 6 possible equivalent serial orderings.*

![Isolation levels and anomalies](../Database%20Internals/Images/Ch5-Figure-5-5-Isolation-Levels-Anomalies.png)
*Figure 5-5 (book's original). Isolation levels mapped against which anomalies each one still allows.*

```mermaid
flowchart LR
    RU["Read Uncommitted\n(dirty reads allowed)"] --> RC["Read Committed\n(no dirty reads)"]
    RC --> RR["Repeatable Read\n(no nonrepeatable reads)"]
    RR --> S["Serializable\n(no phantoms, full serial equivalence)"]
```

![Deadlock example](../Database%20Internals/Images/Ch5-Figure-5-6-Deadlock-Example.png)
*Figure 5-6 (book's original). T1 holds L1, waits for L2; T2 holds L2, waits for L1 — a cycle.*

![RW lock compatibility table](../Database%20Internals/Images/Ch5-Figure-5-7-RW-Lock-Compatibility.png)
*Figure 5-7 (book's original). Readers-writer lock compatibility: only reader-reader is shareable.*

![RW locks in action](../Database%20Internals/Images/Ch5-Figure-5-8-RW-Locks.png)
*Figure 5-8 (book's original). (a) Multiple readers block a waiting writer. (b) One writer blocks everyone else.*

![Latch crabbing during insert](../Database%20Internals/Images/Ch5-Figure-5-9-Latch-Crabbing.png)
*Figure 5-9 (book's original). Root-to-leaf insert: each parent latch is released as soon as the child below is confirmed not full.*

```mermaid
sequenceDiagram
    participant T as Thread
    participant Root
    participant Internal as Internal node
    participant Leaf
    T->>Root: Acquire latch
    T->>Internal: Acquire latch
    T->>Root: Release latch (Internal is not full)
    T->>Leaf: Acquire latch
    T->>Internal: Release latch (Leaf is not full)
    T->>Leaf: Perform insert, release latch
    Note over T,Leaf: Only the leaf's latch is held during the actual write
```

## Worked example — built directly in your vault
This chapter is systems/protocol-heavy rather than byte-layout-heavy, so no new runnable artifact was built. If the cumulative toy B-Tree (flagged since Chapter 1) proceeds, this chapter's latch-crabbing logic is a natural next addition once the base structure exists — tracked in "Questions" below.

## Real-world implementation guide
1. Next time you choose a transaction isolation level for a real workload, explicitly check it against this chapter's anomaly table rather than trusting the level's *name* — see "What the source doesn't tell you" below for why engine-specific naming can be actively misleading.
2. If you're debugging a "two transactions both passed their own check, but the combined result is wrong" bug, check specifically for write skew (not lost update) — it's the anomaly that survives under snapshot isolation, which is what many real engines actually default to.
3. If your service does retries on deadlock/serialization-failure errors, confirm your retry logic requests a *fresh* read (not reusing stale reads from the aborted attempt) — directly analogous to the chapter's point that aborted timestamp-ordered transactions must restart with a new timestamp, not simply re-attempt with the old one.
4. If you're tuning a cache (not just a database page cache — any LRU-style cache), remember Bélády's anomaly: before assuming "just increase the cache size" will help, check whether the eviction policy is actually a sound approximation of future access patterns.

Checklist for this week:
- [ ] Look up your primary production database's actual default isolation level (not its documented ideal) and check it against this chapter's anomaly table.
- [ ] Identify one place in your own code that silently assumes "my transaction's invariant check is enough," and check whether a write-skew-style combination with another transaction could violate it.
- [ ] If you maintain a custom in-process cache, identify which eviction policy it uses and whether it's vulnerable to Bélády's anomaly.

## What the source doesn't tell you — community perspective (2025–2026)
- **The exact PostgreSQL/`fsync()` failure mode this chapter's sidebar describes ("fsyncgate") was a real, confirmed bug — and it was fixed differently than a first intuition might suggest.** The issue: on Linux, a failed async write-back could cause the kernel to mark the dirty page clean and discard it, while only reporting the error once, to whichever file descriptor happened to be open at that moment — exactly matching this chapter's description. The actual fix, landed in November 2018 (shortly after the book's publication) and backpatched across all supported PostgreSQL versions: on an `fsync()` failure on a data file, PostgreSQL does **not** attempt to retry or reason about partial success — it **PANICs** immediately and lets crash recovery redo the failed write from the WAL, specifically because the OS API gives no reliable way to determine *which* page actually failed. PostgreSQL 12 later improved this further by keeping files with dirty data open continuously rather than closing and reopening descriptors. As of the most recent available reporting, the fully agreed-upon long-term fix (Direct I/O for the main data path, bypassing the kernel page cache's error-reporting ambiguity entirely) is still unfinished — described by a PostgreSQL contributor as "a metric ton of work." [Starting from PostgreSQL's fsync Failure (Medium)](https://medium.com/@baotiao/starting-from-postgresqls-fsync-failure-840af156585c), [Fsync Errors (PostgreSQL wiki)](https://wiki.postgresql.org/wiki/Fsync_Errors), [fsync durability guarantees: How Postgres got it wrong for 20 years (Medium)](https://medium.com/@sudojha/fsync-durability-guarantees-how-postgres-got-it-wrong-for-20-years-d50bb392b794)
- **Real engines' isolation-level names don't always mean what this chapter's clean theoretical ladder implies — and this has been independently, empirically verified.** PostgreSQL defaults to **read committed**, and its "repeatable read" is implemented as genuine snapshot isolation (plus, since version 9.1, an even stronger **serializable snapshot isolation** that detects and aborts dangerous read-write dependency cycles). MySQL/InnoDB defaults to **repeatable read** too, but a widely cited 2023 Jepsen analysis of MySQL 8.0.34 found that its "repeatable read" actually **permits lost updates and write skew**, and can let a transaction observe two different values for what should be the same, stable row read twice — undermining the plain-English promise the isolation level's own name makes. Oracle's situation is similarly named-but-different: Oracle's "Serializable" is actually snapshot isolation under the hood and silently permits write skew, same as this chapter's own snapshot-isolation discussion predicts. The practical lesson directly extending this chapter: always verify an engine's *actual tested behavior* against the anomaly table, not just the label on its isolation-level setting. [Database MVCC & Isolation Levels Complete Guide 2025 (TT Lab Blog)](https://ttlab.hopto.org/blog/culture/2026-04-15-database-mvcc-isolation-levels-snapshot-serializable-guide-2025?lang=en), [Database isolation levels explained: pitfalls in distributed databases (PlanetScale)](https://planetscale.com/blog/pitfalls-of-isolation-levels-in-distributed-databases)

## Deeper commentary — how this applies to your setup specifically
Same open item as prior chapters. One genuinely useful, concrete exercise once you share your stack: pick one production table/service with a business invariant spanning more than one row (an account balance pair, an inventory-plus-reservation count, etc.) and I can walk through, specifically, whether your database's actual isolation level (not its documented name) protects that invariant or is vulnerable to write skew — this chapter gives you the exact vocabulary and checklist to do that audit yourself, too.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to explain, from memory, the difference between a lock and a latch, and why lockless concurrency control still needs latches.
- [ ] Be able to name all six read/write anomalies (dirty read, nonrepeatable read, phantom read, lost update, dirty write, write skew) and which isolation levels permit each.
- [ ] Check your primary database's actual default isolation level and whether it matches what its name implies, using the Jepsen-style findings above as a prompt to verify rather than assume.

## Questions / things to decide for your own vault
- Still open from Chapters 1–4: should the cumulative toy B-Tree implementation (if pursued) extend into this chapter's latch-crabbing and page-cache logic, or stay scoped to pure on-disk structure?
- Would a dedicated note auditing your own production systems' actual isolation levels (vs. documented defaults) against this chapter's anomaly table be useful as a follow-up artifact?

## Practice
- Exercises: [[Claude Notes/Sources/Database Internals/Practice/Chapter 5 - Exercises]] · Answers: [[Claude Notes/Sources/Database Internals/Practice/Chapter 5 - Exercises - Answers]]
- Quiz: [[Claude Notes/Sources/Database Internals/Practice/Chapter 5 - Quiz]] · Answers: [[Claude Notes/Sources/Database Internals/Practice/Chapter 5 - Quiz - Answers]]
- First-principles assignments: [[Claude Notes/Sources/Database Internals/Practice/Chapter 5 - First-Principles Assignments]] · Answers: [[Claude Notes/Sources/Database Internals/Practice/Chapter 5 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch5` — see [[Database Internals - Flashcards]]

## Sources (external, beyond the original material)
- [Starting from PostgreSQL's fsync Failure (Medium)](https://medium.com/@baotiao/starting-from-postgresqls-fsync-failure-840af156585c)
- [Fsync Errors (PostgreSQL wiki)](https://wiki.postgresql.org/wiki/Fsync_Errors)
- [fsync durability guarantees: How Postgres got it wrong for 20 years (Medium)](https://medium.com/@sudojha/fsync-durability-guarantees-how-postgres-got-it-wrong-for-20-years-d50bb392b794)
- [Database MVCC & Isolation Levels Complete Guide 2025 (TT Lab Blog)](https://ttlab.hopto.org/blog/culture/2026-04-15-database-mvcc-isolation-levels-snapshot-serializable-guide-2025?lang=en)
- [Database isolation levels explained: pitfalls in distributed databases (PlanetScale)](https://planetscale.com/blog/pitfalls-of-isolation-levels-in-distributed-databases)

## Footnotes
[^1]: Haerder, Theo, and Andreas Reuter. 1983. "Principles of transaction-oriented database recovery." *ACM Computing Surveys* 15, no. 4 (December): 287-317. The original ACID paper.
[^2]: Mohan, C., Don Haderle, Bruce Lindsay, Hamid Pirahesh, and Peter Schwarz. 1992. "ARIES: a transaction recovery method supporting fine-granularity locking and partial rollbacks using write-ahead logging." *ACM Transactions on Database Systems* 17, no. 1 (March): 94-162. The source for the ARIES algorithm discussed at length in this chapter.
[^3]: Corbet, Jonathan. 2018. "PostgreSQL's fsync() surprise." Cited for the fsync/checkpointer error-handling discussion.
[^4]: Chamberlin, Donald D., et al. 1981. System R citation. Cited for shadow paging.
[^5]: Belady, L. A., R. A. Nelson, and G. S. Shedler. 1969. "An anomaly in space-time characteristics of certain programs running in a paging machine." *Communications of the ACM* 12, no. 6 (June): 349-353. The original Bélády's anomaly paper.
[^6]: Johnson, Theodore, and Dennis Shasha. 1994. "2Q: A Low Overhead High Performance Buffer Management Replacement Algorithm." *VLDB '94*. Source of the 2Q eviction policy.
[^7]: O'Neil, Elizabeth J., Patrick E. O'Neil, and Gerhard Weikum. 1993. "The LRU-K page replacement algorithm for database disk buffering." Source of LRU-K.
[^8]: Einziger, Gil, Roy Friedman, and Ben Manes. 2017. "TinyLFU: A Highly Efficient Cache Admission Policy." Source of the TinyLFU algorithm (used in Caffeine).
[^9]: Melton, Jim. 2006. "Database Language SQL." Source of the SQL-standard anomaly definitions (dirty/nonrepeatable/phantom reads).
[^10]: Fekete, Alan, Elizabeth O'Neil, and Patrick O'Neil. 2004. "A read-only transaction anomaly under snapshot isolation." Source of the write-skew example and snapshot isolation's limits.
[^11]: Bailis, Peter. 2014. "Linearizability versus Serializability." Cited for isolation-as-serializability and the contrast with linearizability (covered later, Chapter 9).
[^12]: Thomas, Robert H. 1979. "A majority consensus approach to concurrency control for multiple copy databases." Source of the Thomas Write Rule.
[^13]: Lehman, Philip L., and S. Bing Yao. 1981. "Efficient locking for concurrent operations on B-trees." The foundational Blink-Tree paper.
[^14]: Graefe, Goetz. 2010. "A survey of B-tree locking techniques." *ACM Transactions on Database Systems* 35, no. 3 (July). Cited extensively for latch crabbing, latch upgrading, and Blink-Tree concurrency.

## Claude's pick — what I'd flag as most important
- The locks-vs-latches distinction is the single most practically confusable concept in this chapter — many engineers use "lock" for both, and the distinct cost/duration/scope tradeoffs (transaction-duration + logical vs. operation-duration + physical) matter for reasoning about real contention.
- Write skew surviving under snapshot isolation is the sharpest, most underappreciated correctness gap in this chapter — "my database uses MVCC/snapshot isolation" is not the same claim as "my multi-record invariants are safe."
- The steal/force 2×2 matrix is a compact, high-leverage mental model: once you know which quadrant a system is in, you immediately know what its crash recovery does and doesn't need to do.

## Related
- Previous: [[Chapter 4 - Implementing B-Trees]]
- Next: [[Chapter 6 - B-Tree Variants]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
