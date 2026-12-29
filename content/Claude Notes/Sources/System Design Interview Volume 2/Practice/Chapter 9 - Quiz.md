---
title: "Chapter 9 - Quiz"
chapter: 9
tags: [practice, quiz, sources/system-design-interview-vol2, chapter/9]
---

See [[Chapter 9 - S3-like Object Storage]]. Answers: [[Chapter 9 - Quiz - Answers]].

## Medium

**M1.** Which storage category are objects stored in, and what defining property distinguishes it?
- A) Block storage; raw disk blocks
- B) File storage; hierarchical directories
- C) Object storage; immutable, flat-structured data accessed via RESTful API
- D) Hybrid storage; mutable, hierarchical, SCSI-based

**M2.** What does the metadata store correspond to in the UNIX filesystem analogy?
- A) The disk blocks
- B) The inode
- C) The file descriptor table
- D) The swap partition

**M3.** Why are small objects packed into large append-only files rather than stored as individual files?
- A) To enable encryption
- B) To avoid wasting disk blocks and exhausting inode capacity
- C) To support versioning
- D) To reduce checksum computation

**M4.** What database is recommended for the per-data-node `object_mapping` table?
- A) RocksDB, because writes dominate
- B) A relational database (e.g., SQLite), because the access pattern is write-once, read-many
- C) Elasticsearch, for full-text search
- D) A distributed graph database

## Hard

**H1.** Why does (8+4) erasure coding achieve higher durability than 3x replication while using less storage overhead?
- A) It stores 3 exact copies spread across more nodes
- B) It mathematically reconstructs lost chunks from parity data distributed across 12 failure domains, tolerating up to 4 failures with only 50% storage overhead versus 200% for replication
- C) It compresses data before storing it
- D) It relies on faster disks

**H2.** Why is sharding the `object` table by `hash(bucket_name, object_name)` preferred over sharding by `bucket_id`?
- A) It avoids hotspot shards from very large buckets, while matching the URI-based access pattern most queries actually use
- B) It makes versioning unnecessary
- C) It eliminates the need for a metadata store
- D) It guarantees strong consistency

**H3.** Why does listing objects by prefix become difficult once the metadata table is sharded by `hash(bucket_name, object_name)`?
- A) Prefix matching is mathematically impossible in SQL
- B) Objects sharing a prefix are scattered across shards, requiring a fan-out query with per-shard pagination offsets that become unwieldy at scale
- C) Prefixes are not supported by any database
- D) Sharding disables the LIKE operator entirely

## Very Hard

**VH1.** Why does the chapter use a relational database for the write-once-read-many `object_mapping` table, while a different chapter uses an LSM-tree-based engine for a write-heavy table — without contradiction?
- A) Because one chapter is wrong
- B) Because each choice matches its own table's actual read/write ratio: B+tree-based engines favor read-heavy workloads, LSM-tree-based engines favor write-heavy workloads, and the two tables have genuinely different ratios
- C) Because SQLite and RocksDB are functionally identical
- D) Because the metadata store and data store must always use the same database

**VH2.** Why can't the listing-by-prefix problem be solved just by writing a smarter query against the existing `hash(bucket_name, object_name)`-sharded table?
- A) SQL does not support fan-out queries
- B) A sharding key chosen to spread related objects apart for load-balanced point lookups is structurally opposed to a query that needs those same related objects grouped together, so no query-level cleverness over that layout can satisfy both goals
- C) Prefix queries require a graph database
- D) The bucket table would need to be deleted first
