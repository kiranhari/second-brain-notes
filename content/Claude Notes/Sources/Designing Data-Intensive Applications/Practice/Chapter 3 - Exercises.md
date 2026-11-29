---
title: "Chapter 3 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 3
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 3 - Exercises

Work through these before checking [[Chapter 3 - Exercises - Answers]]. Chapter note: [[Chapter 3 - Data Models and Query Languages]].

1. You're designing storage for a note-taking app, where each note has a title, body text, and a list of tags. Would you model this as relational tables or a single JSON document? Justify your answer using the chapter's own "when to use which model" criteria.

2. A social app wants to answer "which of my friends' friends do I not already know" (friends-of-friends, excluding existing friends). Explain why this is awkward in plain SQL, and why it is a natural fit for a graph query language.

3. Explain, in your own words, why "schemaless" is a misleading term for document databases, using the chapter's own distinction between schema-on-read and schema-on-write.

4. A team is building an order-processing system with many states (placed, paid, shipped, returned, refunded). Using the chapter's event sourcing discussion, explain one concrete advantage and one concrete risk of modeling this as an event log instead of a single mutable "orders" table with a status column.

5. Explain why the book says GraphQL is deliberately more restrictive than Cypher, SPARQL, Datalog, or SQL, tying your answer to who is allowed to send each kind of query.

6. A table has a `country` column storing plain text strings like "USA", "United States", and "U.S.A." all referring to the same country. Using the chapter's normalization arguments, explain what's going wrong here and how you'd fix it.
