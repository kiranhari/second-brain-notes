---
title: "Chapter 1 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 1
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 1 - Quiz - Answers

Answer key and explanations for [[Chapter 1 - Quiz]].

## Medium

**M1. Correct: B.** OLTP's defining access pattern is a point query, looking up a small number of records by key. (A) describes OLAP instead. (C) describes how a data warehouse gets filled via ETL, not an OLTP read pattern. (D) describes an ad hoc analytical workflow, not the fixed, predefined queries OLTP systems actually run.

**M2. Correct: C.** A data warehouse holds a read-only copy of data pulled from the OLTP systems, specifically so analysts can query without affecting operations. (A) is wrong because it's read-only, not writable, and because the chapter stresses it uses an analysis-friendly schema, not a naive merge. (B) describes a data lake's raw, unprocessed files, not a warehouse's transformed schema. (D) describes a cache, a different derived-data concept entirely.

**M3. Correct: B.** This is the chapter's literal definition: the authoritative or canonical version of data, the tiebreaker if another copy disagrees. (A) is a size-based heuristic the chapter never makes. (C) is wrong because the chapter explicitly says the distinction depends on how you use a database, not merely that code writes to it. (D) is wrong because recency doesn't establish authority, a system of record can be updated rarely and still be authoritative.

**M4. Correct: C.** IaaS gives you virtual machines you administer yourself, similar in responsibility to physical computers, just faster to provision and more flexibly sized. (A) and (D) describe a fully managed service, the opposite end of the build-vs-buy spectrum from IaaS. (B) describes neither IaaS nor the book's framing; IaaS is infrastructure, not application logic.

**M5. Correct: A.** Cloud native means architecture designed from the ground up to take advantage of cloud services, not merely software that happens to run on a cloud VM. (B) is the exact distinction the chapter draws against: plenty of non-cloud-native software runs in the cloud. (C) confuses licensing with architecture; the chapter never ties cloud native to open source. (D) is backwards, cloud native systems lean into managed services, they don't avoid them.

**M6. Correct: B.** The chapter's stated difference is that a data lake imposes no particular file format, data model, or schema, unlike a warehouse's relational, analysis-friendly schema. (A) is wrong, the chapter explicitly lists images, video, sensor readings, and more as valid data-lake contents. (C) is backwards, the chapter notes a lake is often cheaper, since it uses commoditized object storage. (D) is wrong, the chapter ties data lakes to flexible access (Python, Spark, R), not only SQL.

## Hard

**H1. Correct: B.** The chapter is explicit that many HTAP systems internally consist of an OLTP system coupled with a separate analytical system, hidden behind one interface, so the OLTP/OLAP distinction stays useful for understanding how they actually work. (A) contradicts that sentence directly. (C) overstates HTAP's role, the chapter says it doesn't replace data warehouses, it's useful for workloads needing both patterns together. (D) is factually backwards, HTAP explicitly supports both transactional and analytical processing.

**H2. Correct: B.** Self-hosted software (PostgreSQL) run on a cloud VM you administer yourself is exactly the middle point on the spectrum: off-the-shelf software, in-house operations, IaaS. (A) would require writing the database yourself, not using PostgreSQL. (C) would mean a vendor operates it for you, which contradicts "administering it themselves." (D) describes a different axis entirely, cloud native architecture, not where self-hosted IaaS sits.

**H3. Correct: C.** The chapter lists latency explicitly: serving users from geographically close servers avoids long cross-continental network round trips. (A) is a real reason from the list, but it's about hardware specialization, not geography. (B) is real but about power/carbon timing, unrelated to user latency. (D) is also real but about legal data-residency requirements, a different justification than raw latency.

**H4. Correct: B.** The chapter's own framing: microservices solve a coordination problem between teams; with no such problem, the costs (deployment, monitoring, cross-service consistency) are paid with little benefit gained. (A) is the opposite of what the chapter predicts for a team with no coordination need. (C) confuses two unrelated chapter concepts, microservices don't automatically grant cloud native performance. (D) is backwards for a young system, API evolution across services is called out as harder, not easier, especially early on.

**H5. Correct: C.** The chapter states this precisely: many data systems rely on immutable, append-only constructs, and deleting data from the middle of something meant to be immutable is a genuine engineering challenge, directly in tension with the "right to be forgotten." (A) invents a claim the chapter never makes about encryption. (B) is false, GDPR is about personal data generally, not tied to any one storage technology. (D) is an unrelated, invented claim about geography.

## Very Hard

**V1. Correct: B.** The chapter's point is architectural: the OLTP/OLAP split describes how the system is built internally (two engines behind one interface), which remains true and useful regardless of how the vendor markets the product. (A) is an unsupported generalization the chapter never makes. (C) misstates the chapter, which never claims only OLTP systems can hold a system of record. (D) invents a legal requirement that doesn't appear in the chapter.

**V2. Correct: A.** The trade-off framing only earns its keep under genuine uncertainty or mixed demand; if a workload is provably simple and stable, there's nothing to trade off, and the "it depends" framing stops adding value (this is the first-principles boundary condition from the chapter note, not a line stated verbatim in the book). (B), (C), and (D) are arbitrary thresholds the chapter never ties the claim to.

**V3. Correct: B.** This combines two chapter ideas directly: when each service has its own database, keeping data consistent across services becomes the application's problem, and a timeout after an already-committed write is exactly the case where blind retries risk double-applying an operation, the idempotency issue. (A) pulls in two unrelated cloud-economics concepts. (C) combines two unrelated data-integration ideas that don't describe this scenario. (D) misapplies an HTAP-specific concept to a plain microservices scenario.

**V4. Correct: B.** The chapter makes this argument directly for spiky analytical workloads: provisioning for peak load leaves resources idle most of the time, which the cloud lets you avoid by returning unused capacity instead of owning it outright. (A) overgeneralizes a case-by-case cost comparison into an absolute claim the chapter doesn't make. (C) misapplies a supercomputing-specific technique (checkpoint-and-restart for long batch jobs) to a workload that needs quick interactive turnaround instead. (D) invents a legal obligation that doesn't exist in the chapter.

**V5. Correct: B.** Data minimization requires that personal data be collected only for a specific, justified purpose and not kept longer than necessary; reverse ETL quietly reintroducing derived outputs (and the training data behind them) into live systems is exactly the kind of flow the chapter says deserves scrutiny under that principle, even though the chapter doesn't condemn reverse ETL itself. (A) dismisses a real tension the chapter's own reasoning surfaces. (C) and (D) misapply unrelated classification questions (data lake vs. warehouse, system of record vs. derived data) to a privacy question they don't actually answer.
