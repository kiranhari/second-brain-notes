---
title: "Chapter 9 - Exercises"
chapter: 9
tags: [practice, exercises, sources/system-design-interview-vol2, chapter/9]
---

See [[Chapter 9 - S3-like Object Storage]]. Answers: [[Chapter 9 - Exercises - Answers]].

1. Explain the UNIX inode analogy for object storage, mapping each UNIX concept to its object-storage equivalent.
2. Describe why storing each small object as its own file on disk fails at scale, and how the write-ahead-log-style file-packing design fixes it.
3. Compare the three replication acknowledgment policies (3-of-3, 2-of-3, 1-of-3) in terms of consistency and latency.
4. Walk through the math behind "3x replication gives 6 nines of durability," and explain how erasure coding achieves higher durability with less storage overhead.
5. Explain why the `object` table is sharded by `hash(bucket_name, object_name)` rather than by `bucket_id` or by `object_id` alone.
6. Why does listing objects by prefix become hard once the metadata table is sharded, and what is the chosen fix?
7. Describe how object versioning is implemented using a TIMEUUID column, including how deletion works.
8. Explain the multipart upload process and why it's necessary for large objects.
9. What is the role of checksums in this design, and what specific failure mode do they detect that replication/erasure coding alone cannot catch?
10. Why does the chapter recommend a relational database (not RocksDB) for the per-node `object_mapping` table, while Chapter 8 recommended an LSM-tree-based engine for email search?
