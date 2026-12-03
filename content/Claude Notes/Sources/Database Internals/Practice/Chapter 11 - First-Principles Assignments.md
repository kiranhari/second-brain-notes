---
title: "Chapter 11 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 11 — First-Principles Assignments

No answers here — see [[Chapter 11 - First-Principles Assignments - Answers]].

### Assignment 1 — "CAP's 'partition tolerance' isn't really a choice, so CAP is really just a CP-vs-AP choice"
1. Restate this claim in one sentence, without using the word "partition."
2. Name the assumption about real-world network reliability this claim depends on.
3. What are the ground truths about how networks actually fail that make partition tolerance non-optional?
4. Rebuild the argument for why "the CAP triangle" is a misleading way to visualize this trade-off.
5. Find the boundary: describe a deployment context (if any) where partition tolerance genuinely could be deprioritized as a design choice.

### Assignment 2 — "CRDTs make conflict resolution unnecessary"
1. Restate this claim plainly, in one sentence.
2. Name the assumption about what kinds of conflicts CRDTs actually resolve automatically.
3. What are the ground truths about commutativity that let CRDT merges avoid manual reconciliation?
4. Rebuild a more precise version of the claim: what CRDTs actually guarantee versus what they don't.
5. Find the boundary: describe an application-level conflict (a business-logic conflict, not a data-structure-merge conflict) that CRDTs cannot resolve, even though the underlying data type merges cleanly.
