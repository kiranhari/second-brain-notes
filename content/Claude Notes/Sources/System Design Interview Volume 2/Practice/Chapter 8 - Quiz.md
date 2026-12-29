---
title: "Chapter 8 - Quiz"
chapter: 8
tags: [practice, quiz, sources/system-design-interview-vol2, chapter/8]
---

See [[Chapter 8 - Distributed Email Service]]. Answers: [[Chapter 8 - Quiz - Answers]].

## Medium

**M1.** Why is email described as a "storage-heavy" application?
- A) Because emails require a lot of CPU to render
- B) Because the back-of-the-envelope estimate shows metadata and attachment storage reach the petabyte scale per year
- C) Because email search requires GPUs
- D) Because SMTP requires large in-memory buffers

**M2.** Why is Cassandra rejected as the attachment store?
- A) Cassandra cannot store binary data at all
- B) Its blob type's practical size limit is far below its theoretical max, and large blobs hurt row-cache efficiency
- C) Cassandra does not support replication
- D) Cassandra is not open source

**M3.** What is the purpose of the `TIMEUUID` clustering key in `emails_by_folder`?
- A) To encrypt the email
- B) To sort emails chronologically within a partition
- C) To deduplicate attachments
- D) To shard data across data centers

**M4.** What does IMAP do differently from POP?
- A) IMAP deletes emails from the server after download; POP does not
- B) IMAP leaves emails on the server and supports multi-device access; POP downloads and deletes
- C) IMAP only works over HTTPS
- D) IMAP does not support attachments

## Hard

**H1.** Why does the design denormalize `emails_by_folder` into separate `read_emails` and `unread_emails` tables?
- A) To reduce total storage used
- B) Because NoSQL databases generally can't efficiently filter on a non-partition/non-clustering column like `is_read`
- C) Because relational databases require this pattern
- D) To support multi-user mailbox sharing

**H2.** Why is reindexing for email search handled asynchronously via Kafka rather than synchronously during send/receive?
- A) Kafka is required by Elasticsearch
- B) Because search results don't need to be returned to the client as part of a send/receive/delete event, so there's no need to block on reindexing
- C) Because synchronous reindexing is technically impossible
- D) Because Kafka guarantees exactly-once search results

**H3.** Why does the design choose a single primary per mailbox rather than multi-primary writes?
- A) Multi-primary databases do not exist
- B) Correctness matters more than availability for a mailbox; a single primary avoids conflicting writes during a partition, at the cost of availability during failover
- C) Single-primary setups are always faster
- D) Email providers are legally required to use single primaries

## Very Hard

**VH1.** Why is an LSM tree a good structural fit for a custom email search index, beyond "it's used by Bigtable/Cassandra"?
- A) LSM trees eliminate the need for any merging
- B) Index-building for email is write-heavy (every send/receive/delete triggers reindexing), and LSM trees optimize specifically for fast sequential writes via an in-memory buffer merged down to disk levels, matching that access pattern
- C) LSM trees are read-optimized, matching email's read-heavy pattern
- D) LSM trees avoid the need for partitioning

**VH2.** The chapter argues none of relational, object storage, or stock NoSQL databases "perfectly" fits email metadata at Gmail/Outlook scale. What is the actual recommended interview strategy, given this?
- A) Spend the full interview designing a brand-new custom distributed database from scratch
- B) Pick MySQL anyway, since perfection isn't required
- C) Name the required characteristics a custom-built store should have (I/O minimization, strong consistency, high availability, easy backups, support for large column values) rather than attempting to fully design a new database under interview time constraints
- D) Avoid answering the database question entirely
