---
title: "Chapter 3 - First-Principles Assignments"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 3
tags: [book-notes, first-principles, assignments, ddia]
status: done
---

# Chapter 3 - First-Principles Assignments

Derive these yourself before checking [[Chapter 3 - First-Principles Assignments - Answers]]. Chapter note: [[Chapter 3 - Data Models and Query Languages]].

## Assignment 1 - "No single data model is universally best"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the underlying physical-storage fact that would have to be true for this claim to hold.
4. Rebuild the argument in your own words, without using the words "document," "graph," or "relational."
5. Find one realistic situation where this advice would stop mattering (where the choice genuinely wouldn't matter much).

## Assignment 2 - "Schemaless document databases are misleadingly named"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the ground truth about how application code reads data that would have to hold for this claim to be true.
4. Rebuild the argument in your own words, without using the terms "schema-on-read" or "schema-on-write."
5. Find a boundary case where a document database genuinely has no implicit structure at all, if one exists, or explain why one basically never does.

## Assignment 3 - "Event sourcing reduces irreversible actions in a system"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the underlying mechanism (about logs, deletion, and reconstruction) that would have to hold for this claim to be true.
4. Rebuild the argument in your own words.
5. Find one realistic situation where event sourcing does NOT actually make an action reversible, despite the general claim.
