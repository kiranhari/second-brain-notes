---
title: "Lecture 10 — Worked Example: Network Bytes, Mirrored MySQL vs. Aurora"
tags: [example, mit-6824, lecture10]
---

# Worked example — bytes over the network per transaction

This is a worked, concrete-numbers illustration (built for this vault, not lifted from the paper, which doesn't show this arithmetic explicitly) of why shipping log records instead of full data pages produces such a large win. Numbers are deliberately simple, round figures chosen to be illustrative and consistent with what the lecture describes, not exact figures from the paper itself.

## Assumptions
- One transaction modifies 2 account balances (X and Y), each living on its own 8 KB data page.
- Data page size: 8 KB (8,192 bytes) — a typical database block size, as described in the lecture.
- A log record describing one old/new value change: ~40 bytes (field id, old value, new value, transaction id, a little framing overhead) — "not vastly more than a couple of dozen bytes," per the lecture.
- A commit record: ~20 bytes.

## Scenario A — RDS / "Figure 2" mirrored-MySQL setup (the lecture's slow baseline)
- The database server writes **full modified data pages** (not just log records) out to storage, because this configuration treats the remote volumes as if they were a local disk.
- Each write of a page goes to **4 replicas** (2 EBS servers in the local AZ, 2 EBS servers in a mirrored AZ), with this transaction touching 2 pages (X's page and Y's page).
- Bytes sent over the network for this transaction:
  - 2 pages × 8,192 bytes = 16,384 bytes of *page data*, sent to 4 replicas each = 16,384 × 4 = **65,536 bytes**
  - (This ignores log bytes also written locally in this configuration, which only make the real total worse, not better, for this baseline.)

## Scenario B — Aurora (log-record shipping + quorum)
- The database server writes only the small **log records** describing the change, never the full page.
- This transaction generates 2 update log records (~40 bytes each) + 1 commit record (~20 bytes) = 100 bytes of log data.
- Each log record is sent to **6 replicas** (not 4), but the database server only needs to *wait* for 4 of the 6 acknowledgments (the write quorum) before proceeding — all 6 still receive the record, but the extra 2 don't block progress.
- Bytes sent over the network for this transaction:
  - 100 bytes × 6 replicas = **600 bytes**

## The comparison
| | Bytes sent | Replicas written to | Replicas waited on |
|---|---|---|---|
| Scenario A (mirrored MySQL / RDS) | 65,536 bytes | 4 | 4 (all of them) |
| Scenario B (Aurora) | 600 bytes | 6 | 4 (quorum, not all 6) |
| **Ratio** | **~109x fewer bytes** | more replicas, but... | ...same wait requirement |

This single-transaction illustration already produces a bytes-sent ratio in the same order of magnitude as the paper's reported 35x *throughput* improvement (not a byte-for-byte reproduction of that number — throughput depends on more than raw bytes, including latency, CPU cost of applying log records, and queuing effects — but it demonstrates concretely *where* a double-digit multiplier plausibly comes from: the page-vs-log-record size gap, not the replica count, which if anything went up).

## What changes the ratio
- **Larger transactions that touch more of each page's content** shrink this gap — if a bulk update rewrites most of an 8 KB page's bytes, the log record describing it approaches the page's own size, and the log-shipping advantage shrinks.
- **More replicas written per record** (Aurora's 6 vs. RDS's 4) partially works *against* Aurora's byte savings, but is far outweighed by the ~164x per-message size reduction (8,192+ bytes per page vs. ~40-60 bytes per log record) in this example.
- **Quorum (4-of-6) vs. all-replicas (4-of-4) waiting** doesn't change total bytes sent, but changes *latency*: Aurora's write only waits for the fastest 4 of 6, so a slow or dead replica never blocks the critical path, whereas the RDS baseline waits for literally every replica it writes to.

## Related
- [[Lecture 10 - Cloud Replicated DB, Aurora]] — Section 2 (RDS/Figure 2 setup) and Section 4 (Aurora's architecture) for the narrative version of this comparison.
