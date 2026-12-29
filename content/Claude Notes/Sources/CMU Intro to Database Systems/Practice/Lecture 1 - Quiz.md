---
title: "Lecture 1 — Quiz"
tags: [course-notes, databases, quiz]
---

# Lecture 1 — Quiz

No answers here — see [[Lecture 1 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the key difference between a "database" and a "database management system (DBMS)"?
A. A database is the software; a DBMS is the data itself
B. A database is a collection of interrelated data modeling some part of the real world; a DBMS is the software that manages that data
C. There is no difference — the terms are formally interchangeable in computer science
D. A database only exists on disk; a DBMS only exists in memory

**M2.** In the lecture's flat-file ("CSV files") strawman example, which problem is illustrated by the fact that finding one artist's record requires reading every line of the file in order?
A. Lack of durability
B. Lack of concurrency control
C. Lack of efficient lookup (no indexing)
D. Lack of referential integrity

**M3.** What is a "schema," as distinguished from a "data model" in this lecture?
A. A schema is a specific description of a database under some data model; the data model defines what a schema is allowed to contain
B. A schema and a data model are the same thing, just different names used by different vendors
C. A data model is a specific table definition; a schema is the abstract category of models a system supports
D. A schema only applies to NoSQL systems; relational systems use data models instead

**M4.** Why does the lecture's music-store example introduce a separate `artist_album` junction table instead of just adding an `artist_id` column to the `album` table?
A. Junction tables are required by SQL syntax for any foreign key
B. A single `artist_id` column on `album` cannot represent albums with more than one artist (collaborations, mixtapes)
C. Junction tables are faster to query in every case
D. The `album` table does not support foreign keys at all

**M5.** What does a "primary key" do in a relation?
A. It is any column that happens to contain unique values, whether or not it's used for identification
B. It uniquely identifies a single tuple within that relation
C. It specifies the data type allowed for a given attribute
D. It links two different relations together

**M6.** Why does the lecture recommend synthetic/surrogate keys (e.g., an auto-incrementing ID) over natural keys like a person's name?
A. Surrogate keys take up less disk space in every database system
B. Natural keys like names can collide between different real-world entities, breaking uniqueness
C. SQL does not allow natural keys to be declared as primary keys
D. Surrogate keys are required for a table to have any foreign keys pointing to it

**M7.** What does a Cartesian product (×) of two relations produce?
A. Only the tuples that match on some shared attribute value
B. The union of both relations' attributes, deduplicated
C. Every possible pairing of a tuple from the first relation with a tuple from the second, combining all attributes
D. The intersection of the two relations' tuples

## Hard

**H1.** The lecture contrasts "the programmer as navigator" (CODASYL) with the relational model. What was the core problem with the navigational approach, according to the lecture?
A. It required too much disk space to store the navigation paths
B. The programmer had to write code that explicitly traversed the system's actual underlying data structures, hardcoding an execution plan that could become wrong as data changed
C. It was incompatible with any declarative query language, including early SQL
D. It only worked for hierarchical data, never for simple key-value lookups

**H2.** What is meant by "physical data independence" in this lecture?
A. The guarantee that a database will never lose data even during a crash
B. The ability to change the physical storage layout (e.g., file structure, indexing) without having to change the logical schema or application code above it
C. The fact that two different applications can use entirely different schemas against the same physical files
D. The requirement that a database run on at least two physically separate machines

**H3.** In relational algebra, which pair of operators corresponds most directly to a SQL query's `WHERE` clause and `SELECT` column list, respectively?
A. Join (⋈) and Cartesian product (×)
B. Select (σ) and Projection (π)
C. Union (∪) and Intersection (∩)
D. Projection (π) and Select (σ)

**H4.** Why does the lecture recommend using an explicit join predicate rather than relying on a "natural join"?
A. Natural joins are not supported by most modern SQL engines
B. A natural join silently infers matching attributes by name and type, which can produce an unintended match (or miss one) if the schema changes, whereas an explicit predicate states the intended match directly
C. Natural joins always perform a full Cartesian product internally, making them slower by definition
D. Natural joins cannot be used with more than two relations at once

**H5.** Why do Union, Intersection, and Difference require their two input relations to have the exact same attributes?
A. SQL enforces this as an arbitrary syntax rule unrelated to the relational model
B. Because the output relation must have a well-defined schema, and the operators only make sense if both inputs describe the same kind of tuple
C. Because these operators physically merge the two relations' storage files together on disk
D. Because only Union requires matching attributes; Intersection and Difference do not

**H6.** The lecture states that relational algebra, taken literally, specifies an exact execution order — and argues this is actually a problem. Why?
A. Because relational algebra cannot be translated into SQL at all
B. Because an exact, hardcoded execution order defeats the purpose of a declarative system, where the optimizer — not the programmer — should choose the most efficient plan as data changes over time
C. Because relational algebra operators are not deterministic
D. Because SQL requires a completely different set of operators than relational algebra provides

## Very Hard

**VH1.** A query joins relations R (1,000,000 rows) and S (10 rows), then filters the joined result down to the 10 rows matching a predicate that only references attributes of S. Which reordering would a cost-aware optimizer prefer, and why?
A. Join first, then filter — joins should always run before filters regardless of relation size
B. Filter S first (producing at most 10 rows), then join the filtered S against R — this avoids ever materializing the full 1,000,000-row join
C. It makes no difference, since relational algebra operators always execute in the order written
D. Filter R first, since R is the larger relation, regardless of which relation the predicate references

**VH2.** The lecture notes that Codd's seven original relational algebra operators include no notion of sorting or aggregation (e.g., "average of"). From first principles, why are these capabilities absent from the base algebra?
A. Sorting and aggregation were patented by a competing company and could not legally be included in 1970
B. A relation is defined as an unordered set of tuples; sorting requires imposing sequence on something inherently orderless, and aggregation requires collapsing multiple tuples into a derived summary value, neither of which any of σ, π, ×, ⋈, ∪, ∩, or − is defined to do
C. Sorting and aggregation require a programming language with loops, which relational algebra's operators already provide
D. They were omitted only because Codd considered them trivial extensions not worth formalizing

**VH3.** Consider a relation `R(A, B)` with tuples `{(1, 10), (2, 20)}`. Applying projection `π_B(R)` and then trying to apply a select operator `σ_{B-100}(...)` (using the same raw expression that worked fine inside a projection list) on the result would be invalid relational algebra. Why, according to the lecture's own discussion of this exact scenario?
A. Because projection cannot be followed by a select operator under any circumstances
B. Because `B - 100` is an arithmetic expression, not a Boolean predicate — select requires an expression that evaluates to true/false for each tuple, which a bare arithmetic expression does not meaningfully provide
C. Because the attribute B no longer exists after projection
D. Because select operators can only be applied to the original base relation, never to intermediate results

**VH4.** The 1974 Ann Arbor conference is described as a "pivotal point" where the relational camp prevailed over the CODASYL/navigational camp in argument, decades before most of today's relational systems existed. What does this gap between winning the argument (1974) and relational systems becoming dominant (the following decades) actually demonstrate?
A. That the CODASYL camp was factually correct and the relational camp's later dominance was due to marketing, not technical merit
B. That winning a theoretical/design argument about data independence and declarative access is a separate achievement from proving, via real working systems (e.g., System R, Ingres), that a query optimizer could translate declarative queries into competitively performant execution plans
C. That the relational model was not actually implemented in any real system until the 2000s
D. That the debate was purely about storage hardware costs, unrelated to data modeling at all

**VH5.** Suppose a startup argues: "NoSQL document databases have fully replaced the need for the relational model since they offer schema flexibility." Based on the lecture's framing plus the community-research context in this note, what is the strongest counter to this claim?
A. Document databases have never achieved any commercial adoption, making the claim moot
B. Modern relational systems have absorbed JSON/semi-structured storage and querying directly, while document databases have added back multi-document transactions — the two models have converged rather than one simply replacing the other
C. The relational model cannot store any semi-structured data under any circumstances, so the claim is self-evidently false in the opposite direction
D. Schema flexibility is impossible to achieve in any database system, relational or otherwise
