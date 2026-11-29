---
title: "Chapter 3 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 3
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 3 - Quiz - Answers

Answer key and explanations for [[Chapter 3 - Quiz]].

## Medium

**M1. Correct: B.** Declarative means specifying the pattern/result you want, leaving the "how" to the query optimizer. (A) describes imperative languages instead. (C) is false, SQL is declarative and is not a graph language. (D) is backwards, declarative languages are specifically what *enables* the database to optimize execution freely.

**M2. Correct: B.** The impedance mismatch is the awkward translation layer between object-oriented application code and relational tables/rows/columns. (A) and (C) invent unrelated performance comparisons the chapter never makes. (D) describes a different chapter topic entirely.

**M3. Correct: B.** Normalization means storing a fact once and referencing it by ID everywhere it's needed. (A) describes denormalization, the opposite. (C) and (D) are unrelated operations the chapter never equates with normalization.

**M4. Correct: B.** An edge's label describes the kind of relationship between its tail and head vertices (e.g., WITHIN, MARRIED). (A) is a separate field (the edge's unique identifier). (C) is not part of the property graph model as described. (D) confuses label with the properties collection, a different field entirely.

**M5. Correct: B.** Event sourcing treats an immutable, append-only event log as the actual source of truth. (A) describes the opposite, traditional mutable-state storage. (C) and (D) are unrelated claims the chapter never makes about event sourcing.

**M6. Correct: B.** GraphQL is designed to let client apps (often untrusted, running on user devices) request exactly the JSON shape they need for OLTP use. (A) describes analytical workloads, the opposite of GraphQL's target. (C) is false, GraphQL explicitly does not allow recursive queries. (D) overstates GraphQL's role; it can run on top of any backing database, not replace them.

## Hard

**H1. Correct: B.** The chapter is explicit that "schemaless" is misleading, there is an implicit schema the application code assumes, just not enforced on write, this is schema-on-read. (A) is the misleading claim the chapter specifically corrects. (C) is an invented overstatement. (D) introduces an unrelated indexing claim.

**H2. Correct: B.** The chapter states this directly: a normalized join table with indexes on both foreign-key columns (e.g., both `user_id` and `org_id`) allows efficient querying in both directions. (A) only supports one direction efficiently. (C) misapplies an analytics-specific schema to an OLTP bidirectional-query problem. (D) is unrelated, GraphQL is a query language choice, not what enables bidirectional indexing.

**H3. Correct: B.** SQL normally expects a fixed, known number of joins per query; a variable-depth traversal (unknown how many "within" hops) breaks that assumption, requiring recursive CTEs to simulate what Cypher expresses natively with `*0..` notation. (A) overstates the limitation, SQL *can* represent hierarchical data, just awkwardly for variable depth. (C) is an invented, unrelated claim. (D) is factually backwards, Cypher is specifically good at hierarchical traversal.

**H4. Correct: B.** This mirrors the chapter's own timeline case study logic: denormalizing fast-changing data (a username, here) means every change requires updating every duplicated copy, exactly the cost-benefit the book weighs against for frequently-changing fields. (A) ignores the exact downside the book describes. (C) is an unsupported technical claim. (D) invents a legal consequence the chapter never states.

**H5. Correct: C.** The chapter states this precisely: a fact table's rows share one column set and are unordered, while event logs can have many different event shapes and order is semantically essential. (A) is false, fact tables are standard relational tables, fully SQL-queryable. (B) inverts the actual distinction. (D) invents an unsupported restriction.

## Very Hard

**V1. Correct: B.** The chapter's precise advantage: since the event log itself was never corrupted (only the view-building code had a bug), you can delete the flawed materialized view and rebuild it correctly from the same untouched event log, recovering fully. (A) overclaims, event sourcing doesn't prevent bugs, it makes recovering from them easier. (C) is an unsupported generalization. (D) is an invented, unrelated claim about GraphQL.

**V2. Correct: B.** The chapter states precisely: when a triple's object is another vertex, the predicate functions as an edge; when the object is a primitive value (a string or number), the predicate functions as a property key. (A) misapplies an RDF implementation detail (URIs) to this distinction. (C) is an invented, irrelevant condition. (D) confuses an encoding format (Turtle vs. RDF/XML) with the underlying data model distinction, which is format-independent.

**V3. Correct: C.** The chapter's actual concern is that a shared, multi-user event log mixes many users' events together, and event order is semantically essential, so surgically removing one user's events without breaking that ordering or other users' derived state is a genuinely hard technical problem, not a simple deletion. (A) overstates the claim, the chapter discusses real mitigations (per-user logs, crypto-shredding), so deletion isn't flatly impossible. (B) misreads the chapter's actual point, which treats this as a real, nontrivial challenge, not a trivial one. (D) is false, the chapter explicitly discusses GDPR as directly relevant to event sourcing.

**V4. Correct: B.** The chapter explicitly names this as a condition favoring schema-on-read: when structure is "determined by external systems over which you have no control and that may change at any time," enforcing a strict schema would reject or mishandle legitimately varying data. (A) is the opposite condition, one where schema-on-write actually works well. (C) and (D) are unrelated, invented conditions the chapter never ties to this trade-off.

**V5. Correct: B.** The precise, first-principles reason is that Cypher's pattern-matching syntax has built-in notation (`*0..`) specifically for variable-length traversal, directly expressing "follow this edge type zero or more times," whereas SQL has no equivalent native construct and must manually build up recursive sets via `WITH RECURSIVE` to simulate the same capability, hence the length gap. (A) is a vague value judgment, not the structural reason. (C) is an unsupported performance claim the chapter never makes, the comparison is about expressiveness/line count, not runtime speed. (D) is false, the chapter shows SQL *can* represent this, just far more verbosely.
