# Lecture 4 - Quiz

## Medium

**M1.** What is the primary purpose of a pin (reference) counter on a page in the buffer pool?
A) To track how many times the page has ever been read from disk
B) To prevent a page from being evicted while something is still using it
C) To determine the page's position in the LRU list
D) To count how many transactions have written to the page

**M2.** Which of the following best distinguishes a "latch" from a "lock" in this lecture's terminology?
A) A latch is slower than a lock but safer
B) A latch protects internal data structures from the system's own threads; a lock protects logical entities from other transactions
C) A latch is used only during crash recovery; a lock is used only during normal operation
D) A latch and a lock are interchangeable terms for the same mechanism

**M3.** What does the page table map, as distinct from the page directory?
A) Page ID to disk block offset
B) Transaction ID to lock status
C) Page ID to frame location and in-memory metadata
D) Frame location to transaction ID

**M4.** Why does the lecture argue that memory-mapped I/O (mmap) is a poor fit for a database's buffer management?
A) mmap cannot be used with SSDs
B) mmap requires a license fee from the OS vendor
C) The OS controls eviction/writeback timing with no knowledge of the database's own semantics
D) mmap only works on single-threaded applications

**M5.** What problem does "sequential flooding" describe?
A) Too many write transactions committing at once
B) A full scan filling the buffer pool with pages it will only use once, evicting genuinely hot pages
C) A disk controller queue overflowing with pending writes
D) Two threads trying to pin the same page simultaneously

**M6.** In the Clock replacement algorithm, what happens when the clock hand finds a page whose reference bit is set to 1?
A) The page is immediately evicted
B) The bit is cleared to 0 and the hand moves on
C) The page is pinned permanently
D) The hand resets to the beginning of the list

**M7.** Why does Postgres recommend a smaller `shared_buffers` setting (around 25% of RAM) compared to most other database systems (around 80%)?
A) Postgres uses less efficient compression
B) Postgres still relies on the OS page cache in addition to its own buffer pool
C) Postgres requires extra memory for its query planner
D) Postgres's page size is larger than other systems'

## Hard

**H1.** A database using plain LRU for replacement runs a nightly full-table backup scan. The next morning, OLTP query latency spikes even though the dataset and query pattern haven't changed. What is the most likely cause, and which replacement policy family is specifically designed to resist it?
A) Disk fragmentation; defragmentation-aware LRU
B) Sequential flooding evicted the hot working set; scan-resistant policies like LRU-K or ARC
C) A latch deadlock in the page table; latch-free hash tables
D) The pin counter overflowed; 64-bit reference counters

**H2.** In LRU-K with K=2, a page has been accessed only once, at timestamp 5. The current logical clock is 12. What distance value does the eviction algorithm use for this page's second-most-recent access?
A) 7 (12 minus 5)
B) 0
C) Infinity, because there is no second access recorded
D) 5, the raw timestamp of the only access

**H3.** What specific failure mode does a "ghost cache" prevent when a previously evicted page is read back into memory?
A) It prevents the page from ever being evicted again
B) It prevents the page's access history from being reset to zero, so its prior hotness is recognized immediately
C) It prevents the page from being marked dirty
D) It prevents other transactions from pinning the page

**H4.** Why specifically did PostgreSQL replace its ARC-based buffer manager within weeks of shipping it in version 8.0.0?
A) ARC's hit ratio was empirically worse than LRU in Postgres's benchmarks
B) ARC required more memory per page entry than Postgres could allocate
C) Concerns over an active IBM patent on the ARC algorithm
D) ARC was incompatible with Postgres's WAL format

**H5.** What is the core mechanism behind the pre-2018 Linux fsync-gate bug?
A) fsync() always returned success regardless of actual hardware state
B) A failed writeback cleared the kernel's per-file error flag and marked the page clean, so a subsequent fsync() retry could report success for data that was never actually written
C) fsync() was deprecated and silently became a no-op
D) The page cache ran out of memory and silently dropped dirty pages without any error reporting mechanism at all

**H6.** Why does direct I/O (`O_DIRECT`) specifically address the "double buffering" problem that a database-managed buffer pool alone cannot solve?
A) Because the buffer pool is too small to hold a full copy of the dataset
B) Because normal read()/write() calls still pass through the OS page cache even when the database maintains its own buffer pool, creating two in-memory copies of the same page
C) Because direct I/O compresses data before storing it in the buffer pool
D) Because the OS page cache is disabled by default on most Linux distributions

## Very Hard

**VH1.** A database engineer argues: "Since Clock and LRU both achieve O(1) per-access complexity, they should perform identically in production." What is the strongest first-principles rebuttal the lecture provides to this claim?
A) Clock is actually O(log n), not O(1), so the premise is false
B) Constant factors matter a great deal in systems work — a 1ms vs. 10ms difference between algorithms both labeled O(1) is still a 10x real-world cost difference, which asymptotic analysis alone does not capture
C) LRU is never actually implemented as O(1) in real systems, so the comparison is moot
D) Clock and LRU use different units of memory, making direct comparison invalid

**VH2.** The lecture claims a database can "always" make better memory-management decisions than the OS. Which of the following best identifies the boundary condition this claim glosses over, based on Postgres's multi-decade reliance on the OS page cache?
A) The claim is simply false; Postgres proves the OS is always better
B) The claim is true in principle (the database has strictly more information), but the actual engineering cost of building and maintaining custom memory management is a real, separate constraint that can delay or limit how fully a system acts on that advantage
C) The claim only applies to databases written in C, not managed languages
D) The claim is only true for OLAP workloads, never OLTP

**VH3.** Why does LRU-K's eviction rule use the *K-th* most recent access (not the most recent, and not a simple count) as its distance metric, given that simpler alternatives (plain LRU, plain LFU) already exist?
A) It is purely a historical convention with no technical justification
B) It combines a recency signal (how long ago, specifically, did a sustained pattern of access last hold) with a frequency-like filter (a page must have been accessed K times to be judged by this stricter standard at all), avoiding both LRU's vulnerability to one-off scans and LFU's vulnerability to permanently "earned" stale popularity
C) K was chosen to minimize memory usage only, with no effect on eviction quality
D) The K-th access is used only to break ties between otherwise identical pages

**VH4.** Postgres's upcoming move to direct I/O depends on first shipping asynchronous I/O (AIO). What first-principles reason does the lecture (and surrounding community sources) give for this dependency ordering?
A) AIO and direct I/O are unrelated; the ordering is arbitrary
B) Direct I/O, used alone, forfeits OS-provided benefits like read-ahead and write buffering; without AIO to replace those benefits with database-managed asynchronous prefetching/writeback, direct I/O alone would be slower, not faster
C) The Linux kernel requires AIO to be enabled before the O_DIRECT flag is recognized at all
D) AIO is required only for WAL files, which is unrelated to data file direct I/O
