---
title: "Chapter 3 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 3
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 3 - Quiz

Multiple choice. No answers here, check [[Chapter 3 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 3 - Data Models and Query Languages]].

## Medium

**M1.** Per the chapter, what does it mean for a query language to be declarative?
A. It requires writing an explicit step-by-step algorithm
B. It specifies the desired result, not how to compute it
C. It can only be used with graph databases
D. It cannot be optimized by the database engine

**M2.** What is the "impedance mismatch" the chapter describes?
A. A performance gap between SQL and NoSQL databases
B. The awkward translation between object-oriented code and relational tables
C. A mismatch between a database's read speed and write speed
D. The difference between declarative and imperative query languages

**M3.** Per the chapter's definitions, what does normalization mean?
A. Storing the same text string in every record that needs it
B. Storing a fact once, referenced by ID everywhere else it's needed
C. Converting a document database into a relational one
D. Compressing data to save disk space

**M4.** In a property graph, what does an edge's label describe?
A. The unique identifier of the edge
B. The kind of relationship between the two connected vertices
C. The physical storage location of the edge
D. The number of properties the edge has

**M5.** What is the core idea of event sourcing?
A. Storing only the current state of each record, overwritten on every change
B. Treating an immutable, append-only log of events as the source of truth
C. Replacing SQL with a graph query language
D. Compressing historical data to save storage costs

**M6.** Per the chapter, what is GraphQL primarily designed for?
A. Analytical queries scanning millions of rows
B. Letting untrusted client apps request a specific JSON shape for OLTP use
C. Recursive graph traversals of arbitrary depth
D. Replacing relational databases entirely

## Hard

**H1.** A document database stores JSON records with no enforced schema, but the application code always expects a `title` field. Per the chapter, what is the most accurate way to describe this situation?
A. The data is genuinely schemaless, with no structure at all
B. There is an implicit schema, enforced on read rather than on write
C. The database is broken, since schemas are always mandatory
D. This only works if the field is indexed

**H2.** A team wants to query "all organizations a person worked for" and "all people who worked at an organization," efficiently in both directions. Per the chapter, what relational technique makes this possible?
A. Storing the relationship only in the person's document
B. A normalized join table with secondary indexes on both foreign-key columns
C. Converting the data into a star schema
D. Using GraphQL instead of SQL

**H3.** A query needs to follow a chain of "within" relationships of unknown depth (city, within region, within country, within continent). Why does the chapter say this is notably harder to express in plain SQL than in Cypher?
A. SQL cannot represent hierarchical data under any circumstances
B. SQL requires a fixed, known number of joins, while the traversal depth is variable here
C. SQL does not support WHERE clauses on foreign keys
D. Cypher does not support hierarchical data at all

**H4.** A startup denormalizes a user's current username directly into every post they've ever made, for fast reads. Per the chapter's reasoning (including the timeline case study), what is the main risk of this choice?
A. None, denormalization has no downsides for frequently-changing data
B. Every username change now requires updating every post that denormalized it, which is exactly the cost the book warns changes most often
C. It will make the posts table impossible to query
D. It automatically violates GDPR regulations

**H5.** Per the chapter, what is the key difference between a star-schema fact table and an event-sourced event log, even though both record things that happened in the past?
A. Fact tables cannot be queried with SQL
B. Event logs are unordered, while fact tables must be strictly ordered
C. Fact tables share one uniform column set and are unordered; event logs have varying event shapes and ordering is essential
D. Event logs can only be used for financial transactions

## Very Hard

**V1.** A team's materialized view-building code had a bug for three months before anyone noticed. Per the chapter's event sourcing advantages, what is the most precise reason this is more recoverable than it would be with a mutable orders table updated in place?
A. Event sourcing prevents bugs from ever being written in the first place
B. The view can be deleted and recomputed from the original event log with corrected code, since the log itself was never corrupted
C. Mutable tables are always easier to fix than event logs
D. The bug would have been impossible if GraphQL were used instead

**V2.** A triple store and a property graph are described as "mostly equivalent." Under what precise condition does a triple in a triple store correspond to an edge, rather than to a vertex's property, per the chapter?
A. Whenever the predicate is a URI rather than a plain string
B. Whenever the object of the triple is another vertex, rather than a primitive value like a string or number
C. Whenever the subject has more than one outgoing triple
D. Whenever the triple is written in Turtle format rather than RDF/XML

**V3.** A company's personal data is stored in a shared, multi-user event log. A user requests deletion of their data under privacy regulation. Per the chapter, why can't the company simply delete that user's events from the log the way they could if each user had their own separate log?
A. Because event logs can never be edited under any circumstances, for any reason
B. Because immutability is only a convention, not a technical requirement, so deletion is always trivial regardless of log structure
C. Because a shared log mixes multiple users' events together, so removing one user's events without disturbing the log's required strict ordering and other users' data is nontrivial
D. Because GDPR does not apply to event-sourced systems

**V4.** Combining the chapter's schema-on-read/schema-on-write discussion with its normalization discussion, which claim best describes a genuine boundary condition where enforcing a strict schema would actively hurt, not help?
A. When all records in a collection are guaranteed to have identical structure forever
B. When the data's structure is dictated by an external system outside your control and may change unpredictably
C. When the database is relational rather than document-based
D. When the application only ever performs reads, never writes

**V5.** The chapter shows the same "people who emigrated from the US to Europe" query taking 4 lines in Cypher versus 31 lines in SQL using recursive CTEs. What is the most precise, first-principles reason for this gap, rather than just "Cypher is more concise"?
A. SQL's recursive CTE syntax is poorly designed compared to its other features
B. Cypher's pattern-matching syntax has built-in notation for variable-length traversal, while SQL must manually construct and union recursive sets to simulate the same capability
C. Cypher queries always execute faster than equivalent SQL queries
D. SQL cannot represent graph data under any circumstances
