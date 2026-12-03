---
title: "Chapter 10 - First-Principles Assignments"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 10
tags: [book-notes, first-principles, ddia]
status: done
---

# Chapter 10 - First-Principles Assignments

Formal assignments. Each asks you to decompose a claim from [[Chapter 10 - Consistency and Consensus]] into its underlying mechanism, rather than restate the book's own framing. Write your own answer before checking [[Chapter 10 - First-Principles Assignments - Answers]].

## Assignment 1 - Decompose: "CAP theorem means pick two of three"

State the precise, narrow scope of what the CAP theorem actually constrains (which consistency model, which kind of fault). Then explain why "partition tolerance" is not actually a choice available to a system designer in the way the slogan implies, and restate the real, narrower choice CAP actually describes.

## Assignment 2 - Decompose: "Quorums (w + r > n) give you strong consistency"

Derive, from first principles, exactly what the quorum overlap condition mathematically guarantees (what kind of overlap, between what two sets of nodes). Then explain precisely why that overlap guarantee is not sufficient to guarantee linearizability, identifying the specific timing gap Figure 10-6 exploits.

## Assignment 3 - Decompose: "Linearizability is just slower serializability"

This framing conflates two genuinely different guarantees. Restate, from the ground up, what each guarantee is actually defined over (objects vs. transactions) and what each one promises about time (recency vs. serial equivalence). Then construct one example (not from the book) where a system could be linearizable but not serializable, and one where it could be serializable but not linearizable.

## Assignment 4 - Decompose: "Consensus requires a majority of nodes"

Derive why a majority quorum specifically (not some smaller or larger fraction) is the minimum requirement for a fault-tolerant consensus algorithm's termination property. Reason from the risk of two disjoint groups of nodes each believing they have reached a valid decision, and explain what fraction of nodes would make that risk unavoidable.
