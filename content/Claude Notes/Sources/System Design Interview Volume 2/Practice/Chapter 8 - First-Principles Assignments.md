---
title: "Chapter 8 - First-Principles Assignments"
chapter: 8
tags: [practice, first-principles, sources/system-design-interview-vol2, chapter/8]
---

See [[Chapter 8 - Distributed Email Service]]. Answers: [[Chapter 8 - First-Principles Assignments - Answers]].

1. **Derive the denormalization requirement from the partition/clustering-key model alone.** Without citing the chapter, start from "a NoSQL database only efficiently answers queries along its partition and clustering keys" and derive why *any* attribute an application needs to filter by at scale (not just `is_read`) will eventually require either a denormalized table or a secondary index — and explain what trade-off each of those two options makes differently.
2. **Challenge the "82% of reads target data under 16 days old" statistic as a design lever.** Derive, from first principles, what storage/caching architecture this statistic alone would justify (without being told the chapter's specific answer), and state what would have to be true about write patterns for that architecture to actually pay off.
3. **Re-derive why email deliverability can't be solved by better architecture.** Starting from "a receiving mail server independently decides whether to trust an unfamiliar sender," derive why no amount of internal engineering (queueing, retries, database design) can substitute for the specific remedies the chapter lists (IP warm-up, SPF/DKIM/DMARC, dedicated IPs) — i.e., show why this is a trust/reputation problem rather than a throughput or correctness problem.
4. **Derive the LSM tree's write-optimization from the read/write ratio.** Given that email search reindexing is triggered far more often than search queries are run, derive from first principles why a data structure that makes writes cheap at the cost of making reads (and merges) comparatively more expensive is the correct trade-off here — and identify the one access pattern (not mentioned as central in the chapter) where this trade-off would actually be the wrong one.
5. **Question the single-primary-per-mailbox choice.** Derive the general rule (independent of email) for when a system should choose single-primary consistency over multi-primary availability, in terms of how costly and how reconcilable a conflicting write would be — then apply it to decide whether a "draft folder" (as opposed to the inbox) should follow the same single-primary rule, or could reasonably use a different trade-off.
