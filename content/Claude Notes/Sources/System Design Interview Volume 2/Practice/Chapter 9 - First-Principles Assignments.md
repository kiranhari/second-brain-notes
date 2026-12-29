---
title: "Chapter 9 - First-Principles Assignments"
chapter: 9
tags: [practice, first-principles, sources/system-design-interview-vol2, chapter/9]
---

See [[Chapter 9 - S3-like Object Storage]]. Answers: [[Chapter 9 - First-Principles Assignments - Answers]].

1. **Derive the small-file problem from disk block size alone.** Without citing the chapter, derive mathematically how much space is wasted storing one billion 1KB objects as individual files on a filesystem with a fixed 4KB block size, and show why this scales linearly (not sub-linearly) with object count.
2. **Re-derive the 3-copy durability formula and generalize it.** Starting from a single annual per-drive failure probability `p`, derive the general formula for N-way replication's annual failure probability, then show why adding a 4th replica provides diminishing returns compared to going from 1 to 3 copies.
3. **Challenge erasure coding's "free lunch" framing.** The chapter shows erasure coding beats replication on both durability and storage cost. Derive, from first principles, what this trade-off must be costing instead (the chapter names compute and read performance) — specifically, derive why reading a single object under (8+4) erasure coding under normal (non-failure) operation requires touching more nodes than reading under 3x replication.
4. **Derive why sharding key choice is a single, non-negotiable trade-off.** Generalize beyond this chapter: given any sharding key `K` and two distinct query patterns, one that needs records with the same value of some field `A` colocated and another that needs load spread evenly regardless of `A`, derive why no single choice of `K` can satisfy both, and state the only two ways to resolve this tension.
5. **Derive object versioning's TIMEUUID choice from the "no update" constraint.** Starting from "objects in this store are immutable, so a version history must be append-only," derive why a TIMEUUID (rather than, say, an auto-incrementing integer) is a good choice for `object_version` in a sharded, horizontally-distributed system specifically — i.e., what property does a central auto-increment counter lack that a TIMEUUID has?
