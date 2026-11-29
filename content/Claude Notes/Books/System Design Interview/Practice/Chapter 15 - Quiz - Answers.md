---
title: "Chapter 15 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 15 quiz — answers

Quiz: [[Chapter 15 - Quiz]].

## Medium

1. **B.** Block-level storage splits a file into independently stored, hashed chunks. (A) is the opposite, treating a file as one opaque unit. (C) describes metadata-only storage, a different concept. (D) describes whole-file encryption, not the chapter's per-block approach.

2. **B.** Delta sync transfers only the blocks that actually changed. (A) describes the wasteful whole-file approach delta sync replaces. (C) and (D) describe unrelated mechanisms.

3. **B.** ACID properties, native to relational databases, directly satisfy the chapter's hard strong-consistency requirement. (A) overstates a general claim the book does not make. (C) is false. (D) ignores the book's explicit, stated reasoning.

4. **B.** The first-processed update wins; the other party sees both versions and chooses how to reconcile. (A) and (C) misstate the mechanism, no silent automatic merge or discard happens. (D) is false, processing order, not timestamp, decides the winner.

5. **A.** Resumable upload URLs support resuming an interrupted large upload from where it left off. (B), (C), and (D) describe unrelated functions.

## Hard

6. **A.** Sharding by user_id solves the immediate space problem but leaves unresolved the risk that a single storage server going down could permanently lose that shard's data; S3's replication (same-region and cross-region) addresses that specific risk. (B), (C), and (D) are false or irrelevant.

7. **B.** Native ACID properties are the specific, stated reason. (A) is false, relational databases commonly use replication. (C) is false. (D) is false, relational databases are routinely distributed/replicated.

8. **B.** Read-only version rows preserve the integrity of the revision history, since past versions can never be silently altered. (A), (C), and (D) are not what the book states this property is for.

9. **B.** Because every online client holds its own persistent long-poll connection, a downed notification server drops all of them simultaneously, and reconnecting every affected client is reportedly a comparatively slow process, unlike a stateless API server, which simply redirects to a healthy instance. (A), (C), and (D) are false claims not made by the book.

10. **B.** Faster uploads (one transfer, not two) trade off against needing to reimplement chunking/compression/encryption per client platform, and client-side encryption being less trustworthy than server-side. (A) overstates it as having no benefit. (C) is false, metadata still needs tracking regardless. (D) is false, the book's default design uses block servers.

## Very Hard

11. **B.** The chapter specifies deduplication at the account level, so two different users' byte-identical files are each stored separately under their own accounts, even though the content is identical; the hash-matching only dedupes within the same account's own blocks. (A) describes global deduplication, which is not what this chapter's design implements. (C) and (D) are not described behaviors.

12. **C.** The chapter explicitly rejects keeping every version for extremely frequently edited files, favoring a smaller, recency-weighted set with the exact cutoff "determined experimentally," not a fixed number stated in the book. (A) contradicts this directly. (B) and (D) overstate or misstate the actual recommendation.

13. **A.** The simpler rule assumes conflicts are rare, occasional events between otherwise-independent edits; real-time collaborative editing breaks that assumption completely, since conflicts there would be constant and continuous rather than occasional, which is exactly the boundary condition this chapter names explicitly. (B), (C), and (D) are false or irrelevant claims.

14. **B.** The correct generalization is requirement-driven: Chapter 6's system could tolerate eventual consistency as an acceptable tradeoff, while this chapter states strong consistency as a hard, non-negotiable requirement; the database choice follows from each system's specific hardest requirement, not a universal preference. (A) and (C) overstate things into false absolutes. (D) is factually wrong, the two chapters make opposite choices for principled reasons.

15. **A.** The recovery mechanism (promoting a slave to master) implicitly depends on that slave's data being reasonably current; if it lagged significantly behind the dead master, the newly promoted master could serve stale metadata immediately after promotion, which is exactly why Chapter 1's version of this same mechanism flags a potential need for a data-recovery backfill step. (B), (C), and (D) are false or irrelevant to this mechanism.
