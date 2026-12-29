---
title: "Lecture 1 — Exercises"
tags: [course-notes, databases, exercises]
---

# Lecture 1 — Exercises

Open-ended, applied questions. No answers here — see [[Lecture 1 - Exercises - Answers]].

1. Take a flat-file ("CSV files on disk") system you've designed or maintained yourself (or imagine one tracking a real-world domain you know well — e.g., inventory, orders, users). List three concrete failure modes from the lecture's "strawman" critique (no efficient lookup, no schema/typing, no integrity guarantees, no concurrency control, no durability, no cross-application consistency) that would actually bite that specific system, and describe a realistic scenario where each one causes a real bug.

2. The lecture's music-store example initially modeled one artist per album, then had to introduce a junction table (`artist_album`) once collaborations/mixtapes broke that assumption. Think of a schema you've built (at work, in a side project, or a class) that made a similar "this relationship is 1-to-many" assumption. Was that assumption ever violated in practice? If you had to retrofit a many-to-many junction table onto a live system today, what would break along the way?

3. Explain, in your own words and without using the words "select" or "projection," what each of these two relational algebra operators actually does, and give a non-database, everyday analogy for each that is *different* from the "index cards" and "library catalog" analogies used in this note.

4. The lecture argues that relational algebra (procedural) and SQL (declarative) differ in who decides the execution order. Pick a SQL query you've written before (or write a plausible one against the worked example's `artist`/`album`/`artist_album` schema) and manually write out two different relational-algebra orderings that would both produce the same correct result. Which ordering do you think a real optimizer would prefer, and why?

5. Pavlo claims "your first choice should be Postgres" for nearly any new application. Construct the strongest counter-example you can: a realistic scenario where starting with Postgres would be the wrong choice from day one. Be specific about what requirement actually rules it out (not just "it doesn't scale," which the lecture would push back on).

6. The lecture notes that relational algebra's seven original operators have no built-in way to express sorting or aggregation (e.g., "average of"), and community sources note it can't express recursive queries at all. Pick one of these three gaps (sorting, aggregation, or recursion) and explain, from first principles, *why* the gap exists — i.e., what property of "a relation is just an unordered set of tuples" makes that specific feature impossible to express using only σ, π, ×, ⋈, ∪, ∩, and −.
