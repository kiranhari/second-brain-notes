---
title: "Lecture 1 — Quiz — Answers"
tags: [course-notes, databases, quiz]
---

# Lecture 1 — Quiz — Answers

## Medium

**M1. B** — A database models real-world data; the DBMS is the managing software.
- A: Wrong, reverses the definitions entirely.
- B: Correct — matches the lecture's explicit distinction (~17:39–18:20).
- C: Wrong — the lecture spends significant time insisting the distinction matters, precisely because people conflate them.
- D: Wrong — storage location (disk vs. memory) is unrelated to this distinction; both databases and DBMSs can involve either.

**M2. C** — No efficient lookup / no indexing.
- A: Wrong — durability concerns crash/data-loss safety, not lookup speed.
- B: Wrong — concurrency control concerns simultaneous writers, not single-reader scan time.
- C: Correct — the lecture explicitly calls this "a linear time" or "sequential scan" problem (~22:27–22:46).
- D: Wrong — referential integrity concerns dangling cross-file references, a separate issue.

**M3. A** — Schema is a specific instance; data model defines what's allowed.
- A: Correct — matches the blueprint/building-rules analogy (~30:08–31:49).
- B: Wrong — the lecture draws this distinction specifically because they are *not* interchangeable.
- C: Wrong — reverses the definitions.
- D: Wrong — both relational and NoSQL systems have schemas and data models; the lecture never claims otherwise.

**M4. B** — A single FK can't represent multi-artist albums.
- A: Wrong — junction tables are a design pattern, not a SQL syntax requirement.
- B: Correct — directly stated at ~54:39–55:31 (collaborations/mixtapes break the one-artist assumption).
- C: Wrong — the lecture never claims universal speed superiority; the reason is representational, not performance-based.
- D: Wrong — `album` can support foreign keys; the issue is cardinality, not FK support itself.

**M5. B** — Uniquely identifies a tuple.
- A: Wrong — a uniquely-valued column isn't automatically the primary key; primary key is a declared identifying role.
- B: Correct — matches the lecture's definition (~52:05–52:20).
- C: Wrong — that describes a domain/data type constraint, not a primary key's role.
- D: Wrong — that describes a foreign key, the next concept introduced.

**M6. B** — Natural keys (like names) can collide.
- A: Wrong — the lecture never makes a disk-space argument; the issue is uniqueness reliability.
- B: Correct — the Wu-Tang Clan name-collision example (~52:29–52:52) is the exact motivating case.
- C: Wrong — SQL does allow natural keys as primary keys; the lecture just advises against relying on unreliable ones.
- D: Wrong — foreign keys can reference any declared primary key, natural or surrogate.

**M7. C** — Every possible pairing, all attributes combined.
- A: Wrong — that describes a join, not a Cartesian product.
- B: Wrong — that describes union, which requires matching schemas, not combining attribute sets.
- C: Correct — matches the lecture's definition and warning about "noisy" combinatorial output (~1:10:20–1:11:06).
- D: Wrong — that describes intersection on tuples, not a cross-product of attributes.

## Hard

**H1. B** — Hardcoded traversal of actual data structures.
- A: Wrong — disk space is never the lecture's objection to CODASYL.
- B: Correct — "you as the programmer have to understand exactly how the data is being stored... and write code against those data structures" (~37:20–37:29).
- C: Wrong — the lecture discusses CODASYL predating SQL, not an incompatibility claim.
- D: Wrong — the critique applies regardless of whether the underlying structure is hierarchical, hash-based, or otherwise.

**H2. B** — Change physical layout without breaking logical/app layer.
- A: Wrong — that describes durability/crash-safety, a different concept covered earlier in the lecture.
- B: Correct — matches the lecture's data-independence diagram (~47:53–48:08).
- C: Wrong — that's closer to "external schema"/views, a separate, related-but-distinct concept.
- D: Wrong — physical data independence has nothing to do with number of machines; that's a distributed-systems concern for much later in the course.

**H3. B** — Select = WHERE, Projection = SELECT list.
- A: Wrong — join/Cartesian product relate to the `FROM` clause's combination logic, not filtering/column choice.
- B: Correct — explicitly stated (~1:04:37–1:04:51): "the relation operator and the select operator will give you that where clause... projection operator will give you that [column list]."
- C: Wrong — union/intersection map to `UNION`/`INTERSECT`, not `WHERE`/`SELECT`.
- D: Wrong — reverses the correct pairing (A).

**H4. B** — Natural joins silently infer matches, risking unintended behavior.
- A: Wrong — natural joins are supported by most SQL engines; the lecture's objection isn't about support.
- B: Correct — matches the lecture's explicit recommendation at ~1:12:00–1:12:16 to specify the join predicate explicitly rather than rely on implicit name/type matching.
- C: Wrong — the lecture doesn't claim natural joins always perform a full Cartesian product internally as an implementation detail; its concern is about correctness/clarity of intent.
- D: Wrong — natural joins are not inherently limited to exactly two relations.

**H5. B** — Output schema must be well-defined; inputs must match.
- A: Wrong — this is a relational-model requirement (closure under the operator), not an arbitrary SQL quirk.
- B: Correct — "you have to have the same attributes in the two relations because otherwise it doesn't match up" (~1:09:06–1:09:20).
- C: Wrong — the requirement is about schema (attribute) compatibility, not a literal disk-file merge operation.
- D: Wrong — the lecture states this requirement applies to all three (union, intersection, difference) equally.

**H6. B** — Hardcoded order defeats declarative freedom.
- A: Wrong — relational algebra does map onto SQL concepts; the lecture uses this mapping throughout.
- B: Correct — matches the lecture's closing argument (~1:07:40–1:07:59, 1:13:42–1:13:58): taking algebra literally as an execution plan removes the optimizer's freedom to choose a better plan as data changes.
- C: Wrong — determinism isn't the issue raised; execution-order rigidity is.
- D: Wrong — SQL is built using the same conceptual operators, not a wholly different set.

## Very Hard

**VH1. B** — Filter the small relation first, then join.
- A: Wrong — contradicts the lecture's own "always think of extremes" heuristic; joining the full million rows first wastes enormous work.
- B: Correct — filtering S (max 10 rows matching) before joining against R avoids ever materializing or scanning the full 1,000,000-row joined relation unnecessarily; this directly matches the lecture's closing performance discussion (~1:12:46–1:13:42).
- C: Wrong — this describes literal relational algebra execution, which the lecture explicitly argues is the *wrong* way to think about query execution; SQL/optimizers choose order freely.
- D: Wrong — filtering R would be pointless here since the predicate only references S's attributes; size alone isn't the deciding factor, relevance to the predicate is.

**VH2. B** — A relation is an unordered set; neither operator produces sequence or collapses tuples.
- A: Wrong — no such patent claim exists or is referenced by the lecture; this is a distractor with no basis.
- B: Correct — matches the first-principles reasoning in this note's breakdown section: relations are defined as unordered sets, so none of the seven base operators have any mechanism for imposing order or for collapsing multiple tuples into one derived summary value.
- C: Wrong — relational algebra operators are defined set-theoretically, not via imperative loops; this reasoning doesn't hold.
- D: Wrong — the lecture frames sorting/aggregation as later *extensions* added because real querying needs them, not as things Codd dismissed as trivial.

**VH3. B** — Select needs a Boolean predicate, not a bare arithmetic expression.
- A: Wrong — projection followed by select is generally valid; the issue here is specific to the expression type used, not operator sequencing in general.
- B: Correct — directly discussed in the lecture (~1:05:19–1:05:53): "what does it mean to evaluate that from boolean logic... that would always [evaluate to] true. But the semantics are not the same. You just can't swap them out."
- C: Wrong — B still exists after `π_B(R)`; the problem isn't attribute availability.
- D: Wrong — select operators are routinely applied to intermediate (derived) relations in the lecture's own chained examples.

**VH4. B** — Winning the argument and proving it via working optimizers are separate achievements.
- A: Wrong — the lecture frames the relational camp's eventual dominance as decisively earned (every modern system is relational), not as a marketing artifact contradicting technical merit.
- B: Correct — matches the first-principles breakdown's distinction between the 1974 theoretical victory and the subsequent, separate engineering achievement of building performant relational query optimizers (System R, Ingres) over the following decade.
- C: Wrong — System R and Ingres were built starting in the mid-1970s, not the 2000s.
- D: Wrong — the conference explicitly centered on data modeling and query-access philosophy, not storage hardware economics.

**VH5. B** — Convergence, not replacement.
- A: Wrong — document databases (e.g., MongoDB) have substantial commercial adoption; this distractor is factually false.
- B: Correct — matches the community-research section's synthesis: relational systems absorbed JSON storage/querying while document databases added back multi-document transactions, so the historical trend is convergence rather than a one-sided replacement.
- C: Wrong — modern relational databases (Postgres, MySQL, SQL Server) do support JSON/semi-structured columns, contradicting this absolute claim.
- D: Wrong — schema flexibility is achievable (that's precisely what document databases and JSON columns both provide); the claim overstates an impossibility that doesn't exist.
