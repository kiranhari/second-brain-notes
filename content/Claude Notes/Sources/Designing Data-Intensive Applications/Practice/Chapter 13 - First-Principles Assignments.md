---
title: "Chapter 13 - First-Principles Assignments"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 13
tags: [book-notes, first-principles, ddia]
status: done
---

# Chapter 13 - First-Principles Assignments

Formal assignments. Each asks you to decompose a claim from [[Chapter 13 - A Philosophy of Streaming Systems]] into its underlying mechanism, rather than restate the book's own framing. Write your own answer before checking [[Chapter 13 - First-Principles Assignments - Answers]].

## Assignment 1 - Decompose: "Consistency" into timeliness and integrity

State precisely why the two properties have fundamentally different recovery characteristics (one self-heals, one does not). Then construct one real-world example (not from the book) of a guarantee that is purely about timeliness, and one that is purely about integrity, and explain how you would tell the difference if someone handed you an ambiguous requirement like "make sure this stays consistent."

## Assignment 2 - Decompose: "The end-to-end argument means lower layers are useless"

This is a common misreading of the principle. Restate what the end-to-end argument actually claims about lower-layer mechanisms (TCP's dedup, checksums, encryption), distinguishing "cannot fully solve the problem" from "provides no value." Then explain, using the chapter's own HTTP-retry example, what would break if the end-to-end layer (the request ID) existed but the lower layers (TCP, hardware checksums) did not.

## Assignment 3 - Decompose: "Unbundling databases just means using more tools"

This framing misses the actual engineering content of the idea. Identify the one specific mechanism (not merely "using several databases") that the chapter says must exist for unbundling to actually preserve the guarantees a single integrated database would have given you for free. Then explain why simply running several independent databases side by side, without that mechanism, does not count as unbundling in the chapter's sense.

## Assignment 4 - Decompose: "Total ordering doesn't scale"

Derive, from first principles, the specific structural reason a single total order requires a single point of decision-making (tie this back to Chapter 10's consensus requirements). Then explain precisely what is given up, and what is kept, when a system shards its event log instead of maintaining one global order, and identify the one condition under which sharding the log causes no real problems at all.
