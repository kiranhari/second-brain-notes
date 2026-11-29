---
title: "Chapter 1 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 1
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 1 - Exercises

Work through these before checking [[Chapter 1 - Exercises - Answers]]. Chapter note: [[Chapter 1 - Trade-Offs in Data Systems Architecture]].

1. You are building a small personal expense tracker used only by you. Is this OLTP-shaped or OLAP-shaped? Would you ever need a data warehouse for it? Explain why or why not.

2. A startup stores all its user data in one PostgreSQL database that both serves the live app and runs the founder's nightly revenue report query. Using the chapter's own reasons for separating OLTP from analytics, name two concrete problems this setup could run into as the company grows, and explain the mechanism behind each.

3. Explain the difference between a "system of record" and "derived data" using an example that is not a cache (the book's own example) and not one already used in the chapter note.

4. A team wants to move their self-hosted PostgreSQL database to a managed cloud database service. List three questions from this chapter they should answer before deciding, and explain what a "yes" vs. "no" answer to each would imply about the right choice.

5. Trace through what happens when a request fails partway across a network call between two microservices (the request reaches the server, the server updates a database, but the response never reaches the client). What does the client know, and not know, afterward? Why is "just retry it" not automatically safe in general?

6. A small two-person startup is debating whether to split their one application into five microservices "to be ready to scale." Using the chapter's own framing of microservices as a solution to a specific problem, argue for or against this decision.
