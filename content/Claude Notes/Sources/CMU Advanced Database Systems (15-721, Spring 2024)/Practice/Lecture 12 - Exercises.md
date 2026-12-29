---
title: "Lecture 12 - Exercises"
tags: [exercises, database-systems, networking, protocols, course-notes]
---

# Lecture 12 — Exercises

Open-ended exercises for [[Lecture 12 - Database Networking Protocols]]. No answers here — see [[Lecture 12 - Exercises - Answers]].

1. The lecture argues that client drivers stay deliberately conservative about supporting advanced wire-protocol features (compression, column-aware encoding) because "every optimization on the server side must also be implemented in every client driver." Design a protocol-versioning/negotiation scheme (in words, no code needed) that would let a server ship a new optional feature (e.g. a new compression scheme) without breaking older clients that don't know about it, and without requiring every client to upgrade simultaneously.

2. Section 17's benchmark shows MySQL-with-gzip beats MySQL-without-gzip only once simulated network latency crosses some threshold. Describe what information a database server would need to measure or estimate, and when it would need to measure it, to make this compression decision dynamically and correctly per-connection rather than as one static, administrator-set setting.

3. The lecture frames fixed-length, padded string encoding (MonetDB's approach) as the best of the three string-encoding options discussed, because padding compresses well under gzip and allows O(1) offset-based field access. Construct a realistic column (data distribution and a chosen max width) where this approach would actually perform *worse* than length-prefixed variable-length encoding, even after gzip compression, and explain why.

4. ClickHouse's own developer publicly described io_uring as "a big win," then later "an engineering nightmare," then later still "the magic pill," then later still could not find cases where it was actually faster. Propose a concrete experiment design (what you'd measure, under what conditions, with what baseline) that could have surfaced this instability *before* the code was merged into production, rather than after.

5. The lecture claims eBPF shows its biggest wins specifically "on small machines." Explain, from the mechanics of the kernel-bypass-vs-copy-overhead tradeoff described in Sections 19-20 of the note, why you would expect this effect to shrink (or even reverse) on a much larger, many-core machine — and describe what you would need to measure to confirm or refute your prediction.

6. Suppose you're asked to add ADBC support to an existing database system that currently only speaks a row-oriented, JDBC-compatible wire protocol, and that stores its data on disk in a row-oriented format (not columnar). Identify the single biggest architectural obstacle this creates (distinct from "writing the ADBC driver code itself"), and propose one concrete, minimal change that would let you ship genuine Arrow-native transfer without a full storage-engine rewrite.
