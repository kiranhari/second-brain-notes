---
title: "Chapter 9 - Quiz - Answers"
chapter: 9
tags: [practice, quiz, answers, sources/system-design-interview-vol2, chapter/9]
---

Quiz: [[Chapter 9 - Quiz]].

## Medium
- **M1: C.** Object storage; immutable, flat-structured data accessed via RESTful API.
- **M2: B.** The inode — it stores metadata and location pointers, analogous to the metadata store.
- **M3: B.** To avoid wasting disk blocks (each file consumes at least one full block) and to avoid exhausting the filesystem's fixed inode capacity.
- **M4: B.** A relational database (e.g., SQLite), because the access pattern is write-once, read-many, which favors a B+tree-based engine.

## Hard
- **H1: B.** It mathematically reconstructs lost chunks from parity data distributed across 12 independent failure domains, tolerating up to 4 simultaneous failures while needing only 50% storage overhead versus replication's 200%.
- **H2: A.** It avoids hotspot shards from very large buckets while matching the URI-based access pattern (bucket name + object name) that most queries actually use.
- **H3: B.** Objects sharing a prefix end up scattered across many shards, requiring a fan-out-and-aggregate query whose pagination needs a separate offset tracked per shard — unwieldy once there are hundreds of shards.

## Very Hard
- **VH1: B.** Each database choice matches its own table's actual read/write ratio — B+tree-based (relational) engines favor read-heavy workloads, LSM-tree-based engines favor write-heavy workloads — and the `object_mapping` table (write-once, read-many) and the email search index (reindexed on every mutation) genuinely have different ratios, so the opposite choices are both correct for their own context.
- **VH2: B.** A sharding key chosen specifically to spread related objects apart (for load-balanced point lookups) is structurally opposed to a query that needs those same related objects grouped together (prefix listing) — no amount of query-level cleverness over that same physical layout can serve a goal the layout was deliberately built to avoid; only a second, differently-sharded copy of the data can.
