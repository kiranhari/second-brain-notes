---
title: "Designing Data-Intensive Applications - Links"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
tags: [book-notes, links, references, ddia]
status: in-progress
---

# Designing Data-Intensive Applications - Links

Every external link used across this book's chapter notes, collected in one place for quick reference later. Updated as each chapter is completed. See each chapter note's own "Sources" section for links in their original context.

## Chapter 1 - Trade-Offs in Data Systems Architecture

- [DDIA #1: Trade-Offs in Data Systems Architecture — DEV Community](https://dev.to/lis-r-barreto/ddia-1-trade-offs-in-data-systems-architecture-2ij7) — independent chapter review/summary
- [DDIA 2nd Edition: Chapter 1 Review — Medium](https://medium.com/@nikk_jcubz/ddia-2nd-edition-chapter-1-review-ce09134f597f) — independent chapter review
- [Designing Data-Intensive Applications: The Cloud & Doing the Right Thing — The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/designing-data-intensive-applications-book-excerpt) — book excerpt covering cloud and ethics chapters
- [Designing Data-intensive Applications with Martin Kleppmann — Pragmatic Engineer podcast](https://newsletter.pragmaticengineer.com/p/designing-data-intensive-applications) — author interview on what changed in the 2nd edition
- [Designing Data-Intensive Applications - Martin Kleppmann, Chris Riccomini (YouTube)](https://www.youtube.com/watch?v=EG1ZPJCEZ1I) — Chapter 1 video, talk with both authors

## Chapter 2 - Defining Nonfunctional Requirements

- [Chapter 2 - defining nonfunctional requirements - llimllib notes](https://notes.billmill.org/book_notes/Designing_Data-Intensive_Applications/Chapter_2_-_defining_nonfunctional_requirements.html) — independent chapter notes
- ["How NOT to Measure Latency" by Gil Tene (YouTube)](https://www.youtube.com/watch?v=lJ8ydIuPFeU) — Chapter 2 video, percentile/latency measurement pitfalls, by the creator of HdrHistogram (cited in the chapter's own footnotes)
- [The Tail at Scale - Jeffrey Dean & Luiz André Barroso, Communications of the ACM](https://cacm.acm.org/research/the-tail-at-scale/) — the chapter's own cited source on tail latency amplification

## Chapter 3 - Data Models and Query Languages

- [Designing Data-Intensive Applications Chapter 2/3 notes — DEV Community](https://dev.to/saksham_malhotra_27/designing-data-intensive-applications-chapter-2-graph-like-data-models-and-query-languages--28e1) — independent chapter notes on graph data models
- [Book notes: Designing Data-Intensive Applications — DEV Community](https://dev.to/danlebrero/book-notes-designing-data-intensive-applications-2bp2) — independent chapter notes
- [Neo4j Live: Graph Data Processing with Cypher (YouTube)](https://www.youtube.com/watch?v=X9izvIMlvk0) — Chapter 3 video, official Neo4j video on the Cypher query language

## Chapter 4 - Storage and Retrieval

- [DDIA Chapter 4 Notes: Storage and Retrieval — blog.joannefei.com](https://blog.joannefei.com/ddia-ch4-storage-b-tree-lsm-tree/) — independent chapter notes
- [How Databases Actually Store Your Data (B-Trees vs LSM Trees Explained) (YouTube)](https://www.youtube.com/watch?v=Q9xD4J3tezw) — Chapter 4 video

## Chapter 5 - Encoding and Evolution

- [DDIA Chapter 5 Guide — Encoding and Evolution, Part 2 — ExplainThis](https://www.explainthis.io/en/swe/ddia-ch5-encoding-evolution-part-2) — independent chapter guide
- ["Getting to know Temporal" (YouTube)](https://www.youtube.com/watch?v=wIpz4ioK0gI) — Chapter 5 video, Temporal's co-founder/CEO on durable execution

## Chapter 6 - Replication

- [Designing Data-Intensive Applications — 2. Distributed Data (Medium)](https://luuu-xu.medium.com/designing-data-intensive-applications-2-distributed-data-e9f715fd39c4) — independent chapter notes
- ["CRDTs: The Hard Parts" - Martin Kleppmann (YouTube)](https://www.youtube.com/watch?v=x7drE24geUw) — Chapter 6 video, by the book's own co-author

## Chapter 7 - Sharding

- [Sharding Postgres at Notion — Notion Engineering Blog](https://www.notion.com/blog/sharding-postgres-at-notion) — community perspective on real-world key-range/hash sharding trade-offs, hot-spot handling, and resharding at scale
- [Shard Manager: A Generic Shard Management Framework for Distributed Applications (Meta, SOSP 2021)](https://research.facebook.com/publications/shard-manager-a-generic-shard-management-framework-for-distributed-applications/) — primary-source paper on automatic shard rebalancing at scale, referenced for Chapter 7's rebalancing discussion

## Chapter 8 - Transactions

- [Write Skew: The Anomaly Snapshot Isolation Does Not Catch — The Augmented Dev](https://theaugmenteddev.com/blog/write-skew-snapshot-isolation-anomaly) — community perspective on why mixed isolation levels reopen the write-skew hole, and why the ANSI SQL anomaly list itself is incomplete
- ["Transactions: myths, surprises and opportunities" — Martin Kleppmann (YouTube)](https://www.youtube.com/watch?v=5ZjhNTM8XU8) — Chapter 8 video, by the book's own co-author, verified via his own blog post linking to it

## Chapter 9 - The Trouble with Distributed Systems

- ["Protocol-Aware Deterministic Simulation Testing" — TigerBeetle blog, August 2026](https://tigerbeetle.com/blog/2026-08-20-protocol-aware-dst/) — community perspective on how deterministic simulation testing has advanced since the book's own framing, including concrete DST scale numbers from FoundationDB and TigerBeetle
- ["Call Me Maybe: Carly Rae Jepsen and the Perils of Network Partitions" — Kyle Kingsbury, RICON 2013 (YouTube)](https://www.youtube.com/watch?v=vFDjTd9G6Xo) — Chapter 9 video, by the creator of the Jepsen testing framework the book itself cites

## Chapter 10 - Consistency and Consensus

- ["Distributed Systems lecture series" by Martin Kleppmann — Class Central](https://www.classcentral.com/course/youtube-distributed-systems-lecture-series-53062) — the book's own co-author's full Cambridge university course, directly covering linearizability and consensus
- ["Distributed Systems 7.2: Linearizability" — Martin Kleppmann (YouTube)](https://www.youtube.com/watch?v=noUNH3jDLC0) — Chapter 10 video, by the book's own co-author

## Chapter 11 - Batch Processing

- ["DDIA: Chp 10. Batch Processing" — Murat Demirbas's blog](http://muratbuffalo.blogspot.com/2024/11/ddia-chp-10-batch-processing.html) — community perspective from a researcher the book itself cites elsewhere, on MapReduce's real scalability story and Google's own migration away from it
- ["MapReduce Explained (Dean & Ghemawat, 2004)" (YouTube)](https://www.youtube.com/watch?v=JTPLfD84qZk) — Chapter 11 video, walking through the original Google paper this chapter's historical arc is built on

## Chapter 12 - Stream Processing

- ["'Change Data Capture Breaks Encapsulation'. Does it, though?" — Gunnar Morling](https://www.morling.dev/blog/change-data-capture-breaks-encapsulation-does-it-though/) — the book's own cited rebuttal to the encapsulation critique, arguing the outbox pattern specifically preserves encapsulation
- ["Turning the database inside out with Apache Samza" — Martin Kleppmann (YouTube)](https://www.youtube.com/watch?v=fU9hR3kiOK0) — Chapter 12 video, by the book's own co-author, directly on this chapter's central theme

## Chapter 13 - A Philosophy of Streaming Systems

- ["The Road to Composable Data Systems: Thoughts on the Last 15 Years and the Future" — Wes McKinney](https://wesmckinney.com/blog/looking-back-15-years/) — the book's own cited source, extended with concrete 2026-era tooling (Arrow, ADBC, Substrait) that makes database unbundling technically standardized
- ["Life Beyond Distributed Transactions: An Apostate's Opinion" — Sean T. Allen, Papers We Love SF, 2018 (YouTube)](https://www.youtube.com/watch?v=xI56ox7dcRQ) — Chapter 13 video, engaging directly with Pat Helland's paper, which the book itself cites

## Chapter 14 - Doing the Right Thing

- ["Shoshana Zuboff Honored with Sage 10-Year Impact Award" — Harvard Kennedy School Carr-Ryan Center](https://www.hks.harvard.edu/centers/carr-ryan/our-work/news-announcements/shoshana-zuboff-honored-sage-10-year-impact-award) — 2026 update on the book's own cited surveillance-capitalism source, including ongoing scholarly critique of the framework
- ["The era of blind faith in big data must end" — Cathy O'Neil, TED](https://www.ted.com/talks/cathy_o_neil_the_era_of_blind_faith_in_big_data_must_end) — Chapter 14 video, by the author of *Weapons of Math Destruction*, the book this chapter cites most heavily
