# Lecture 4 - Quiz - Answers

## Medium
- M1: B — the pin counter prevents eviction while a page is still in use by some caller.
- M2: B — latches protect internal data structures from the system's own threads; locks protect logical entities from other transactions.
- M3: C — the page table maps page ID to frame location + in-memory metadata; the page directory (Lecture 3) maps page ID to disk offset.
- M4: C — the core mmap problem is that the OS manages eviction/writeback with zero semantic knowledge of the database's own query/transaction dependencies.
- M5: B — sequential flooding is a full scan polluting the buffer pool with one-time-use pages, evicting genuinely hot pages in the process.
- M6: B — Clock clears the bit to 0 (giving the page a second chance) and continues sweeping rather than evicting immediately.
- M7: B — Postgres still relies on the OS page cache alongside its own buffer pool, so it reserves less of RAM for `shared_buffers` to leave room for the OS cache.

## Hard
- H1: B — the backup scan sequentially floods the buffer pool, evicting the OLTP working set; LRU-K and ARC are specifically designed to resist this via frequency/history tracking.
- H2: C — with only one recorded access, there is no second-most-recent access, so the algorithm uses infinity, not a numeric distance.
- H3: B — the ghost cache preserves access history across eviction so a re-admitted page's hotness is recognized immediately rather than starting from zero.
- H4: C — Postgres pulled ARC due to active IBM patent concerns (US 6,996,676), not a technical or performance failure.
- H5: B — the bug was that a failed writeback cleared the kernel's error flag and marked the page clean, so a retried fsync() could falsely report success on data that was never written.
- H6: B — direct I/O avoids the double copy created when normal read()/write() calls still pass through the OS page cache in addition to the database's own buffer pool.

## Very Hard
- VH1: B — the rebuttal is about constant factors: both being O(1) doesn't mean equal real-world cost; a 1ms vs. 10ms gap is a 10x practical difference systems engineers must account for.
- VH2: B — the claim holds in principle (more information → better decisions possible), but Postgres's history shows the engineering cost of fully acting on that advantage is a real, separate constraint, not a free win.
- VH3: B — LRU-K's K-th-access distance blends a recency check with an implicit frequency filter (must have K accesses to even be measured this way), avoiding LRU's one-off-scan vulnerability and LFU's "permanently stale popularity" problem simultaneously.
- VH4: B — direct I/O alone forfeits OS read-ahead and write buffering; AIO must come first so the database can replace those lost benefits with its own asynchronous prefetch/writeback, or direct I/O would be a net slowdown.
