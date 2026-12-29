---
title: "Chapter 10 — First-Principles Assignments"
tags: [book-notes, kafka, first-principles]
---

# Chapter 10 — First-Principles Assignments

Source chapter: [[Chapter 10 - Organizing a Kafka project]]
Answers: [[Chapter 10 - First-Principles Assignments - Answers]]

1. **Restate the claim.** The chapter claims "the most important advantage of GitOps is that it forces us to store the state of our target system" rather than scripts that create it. Restate this in your own words, being precise about the difference between "a script that creates a topic" and "a declarative definition of the desired topic state," and what practical capability is lost if you only ever had the former.

2. **Name the hidden assumption.** The chapter recommends setting `auto.create.topics.enable` and `auto.register.schemas` to `false` on shared production clusters to enforce controlled provisioning. Name the further assumption this recommendation depends on for it to actually achieve governance (hint: disabling auto-creation alone doesn't audit or control anything) — and describe what silently goes wrong if that assumption is false.

3. **Ground truths.** What are the two or three irreducible ground truths that force the chapter to split Kafka integration testing into "EmbeddedKafkaBroker for Spring apps" versus "Testcontainers for cross-language/high-fidelity needs," rather than recommending one universal solution for every team?

4. **Rebuild the argument.** Rebuild, from scratch and without the book's wording, the argument for why the chapter places business-first event modeling (10.1.1) *before* any functional requirement gathering (10.1.3), rather than letting teams define Kafka topics directly from their immediate technical needs. What specifically breaks if a team skips straight to 10.1.3?

5. **Find the boundary.** The chapter frames GitOps as the solution to configuration drift and lack of auditability. Identify specifically where this solution breaks down — i.e., under what real-world condition does a fully adopted GitOps pipeline still fail to prevent a bad or unauthorized configuration from reaching production — and state what additional mechanism (not just "use GitOps more") would be needed to close that gap.
