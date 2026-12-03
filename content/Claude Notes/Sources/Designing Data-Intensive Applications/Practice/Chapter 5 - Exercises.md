---
title: "Chapter 5 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 5
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 5 - Exercises

Work through these before checking [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - Exercises - Answers]]. Chapter note: [[Chapter 5 - Encoding and Evolution]].

1. A team adds a new optional field to their Protocol Buffers schema and assigns it the next unused tag number. Explain why this change is both backward and forward compatible, tracing through what happens when old code reads new data and new code reads old data.

2. A team removes a field from their Avro schema, and that field had no default value declared. Explain exactly which compatibility direction breaks, and why.

3. Explain why Avro decoding absolutely requires knowing the exact writer's schema, while Protocol Buffers decoding does not require the exact schema used at write time.

4. A mobile app calls a backend service directly over RPC, written as though it were a local function call in the client code. List two concrete ways a network call can fail or behave differently from a local function call, drawing on the chapter's own reasoning.

5. A payment workflow debits a credit card, then crashes before depositing the funds into a bank account. Explain how a durable execution framework like Temporal prevents the credit card step from being charged twice when the workflow is retried.

6. Explain the "data outlives code" principle using a concrete example of your own (not the chapter's), and explain why this makes database schema changes harder to manage than application code deploys.
