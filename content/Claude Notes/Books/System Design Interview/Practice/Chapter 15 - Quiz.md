---
title: "Chapter 15 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 15 quiz

Multiple choice, no answers here — see [[Chapter 15 - Quiz - Answers]].

## Medium

1. What does block-level storage mean in this chapter?
   - A. Storing each user's files in a single large opaque file
   - B. Splitting a file into smaller chunks, each independently stored and hashed
   - C. Storing only file metadata, never file content
   - D. Encrypting an entire file as one unit before upload

2. What is delta sync?
   - A. Syncing the entire file on every single edit
   - B. Syncing only the specific blocks that actually changed
   - C. A backup strategy for cold storage
   - D. A conflict-resolution rule for simultaneous edits

3. Why does the chapter choose a relational database for metadata?
   - A. Relational databases are always faster than NoSQL
   - B. It natively provides the ACID properties this system's strong-consistency requirement needs
   - C. NoSQL databases cannot store text data
   - D. The book has no stated reason; it is an arbitrary choice

4. What happens when a sync conflict occurs, per the chapter's rule?
   - A. The system automatically merges both versions without asking the user
   - B. The first-processed update wins; the other is shown both versions and must choose how to reconcile
   - C. Both updates are silently discarded
   - D. The system always keeps the newer timestamp, regardless of processing order

5. What is the purpose of a pre-signed/resumable upload URL in this chapter's API design?
   - A. To support resuming a large upload from where it left off after an interruption
   - B. To permanently store file metadata
   - C. To replace the need for block servers
   - D. To encrypt files at rest

## Hard

6. Why does the chapter recommend moving file storage to Amazon S3 instead of simply sharding local disk storage by user_id?
   - A. Sharding by user_id does not address the risk of a single storage server going down and losing data permanently
   - B. S3 is required by law for cloud storage products
   - C. Sharding by user_id is technically impossible
   - D. S3 eliminates the need for a metadata database

7. What specifically makes achieving strong consistency "easy" in a relational database, per the chapter?
   - A. Relational databases have no replication at all
   - B. Native ACID (Atomicity, Consistency, Isolation, Durability) properties are built in
   - C. Relational databases never use caching
   - D. Relational databases always run on a single server

8. In the metadata schema, what does the File_version table being "read-only" preserve?
   - A. Faster write throughput
   - B. The integrity of file revision history, since existing version rows are never modified
   - C. Lower storage cost
   - D. Compatibility with NoSQL databases

9. Why does a downed notification server cause a uniquely disruptive failure compared to a downed API server, per the chapter?
   - A. Notification servers hold the only copy of file content
   - B. Every online client holds its own long-poll connection, so a downed server drops all of them at once, and reconnecting all affected clients is a comparatively slow process
   - C. Notification servers are the only stateful component in the data tier
   - D. A downed notification server corrupts the metadata database

10. What is the stated tradeoff of letting clients upload directly to cloud storage, skipping block servers entirely?
    - A. It is strictly worse in every way, with no benefit at all
    - B. Uploads become faster (one transfer instead of two), but chunking/compression/encryption logic must be reimplemented per client platform, and client-side encryption is less trustworthy
    - C. It removes the need for a metadata database
    - D. It is the architecture the book actually recommends by default

## Very Hard

11. A system deduplicates blocks at the account level only (not globally across all users). Two different users upload byte-identical files. What happens, per the chapter's stated deduplication scope?
    - A. The duplicate is detected and only one copy is stored overall, across both users
    - B. Each user's account stores its own copy, since deduplication in this chapter's design operates at the account level, not globally
    - C. The second user's upload is rejected outright
    - D. The file is automatically shared between the two users

12. A file has been edited 1,200 times in one day by an automated process. Applying the chapter's recency-weighted version retention strategy, what is the most accurate description of the outcome?
    - A. All 1,200 versions are preserved indefinitely, since the chapter requires full history
    - B. Only the very first version is kept; all others are discarded
    - C. A smaller set of versions is kept, weighted toward the most recent, with the exact cutoff determined experimentally rather than fixed by the book
    - D. The file is automatically moved to cold storage after 1,200 edits

13. Why is "first-processed-wins plus show both copies" specifically NOT a sufficient conflict strategy for real-time collaborative document editing, per this chapter's own stated boundary?
    - A. Because conflicts in collaborative editing would be constant and continuous, not rare, occasional events between otherwise-independent edits, which is the assumption the simpler rule depends on
    - B. Because collaborative editing never produces conflicts in the first place
    - C. Because collaborative editing does not involve a metadata database
    - D. Because the rule only works for binary files, not text documents

14. The chapter picks relational over NoSQL for metadata, while Chapter 6 picked NoSQL (eventual consistency) for its key-value store. What is the correct generalization of why these two chapters reach opposite conclusions?
    - A. Relational databases are strictly better and Chapter 6 made a mistake
    - B. The right choice follows from each system's specific, stated hardest requirement — Chapter 6 could tolerate eventual consistency, this chapter explicitly could not — not from a fixed preference for one database family
    - C. NoSQL databases cannot be used for metadata under any circumstances
    - D. The two chapters actually reach the same conclusion

15. A downed metadata DB master gets a slave promoted in its place. What implicit assumption does this recovery mechanism depend on, per the chapter's own replication model (consistent with Chapter 1's treatment of the same mechanism)?
    - A. That the promoted slave's data is reasonably current, since a slave lagging far behind the dead master could serve stale metadata after promotion
    - B. That the master never actually needs replicas in the first place
    - C. That block servers automatically re-encrypt all blocks after a promotion
    - D. That the CDN automatically repopulates from the new master
