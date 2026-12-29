---
title: "Lecture 21 - Exercises"
tags: [book-notes, practice, cmu-db]
---

# Lecture 21 — Write-Ahead Logging + Shadow Paging — Exercises

Applied, open-ended questions. See [[Lecture 21 - Write-Ahead Logging and Shadow Paging]] for the full note. Answers: [[Lecture 21 - Exercises - Answers]].

1. **Explain how you would** implement crash recovery for a database that uses **no-steal + force** as its buffer-pool policy, *without* any write-ahead log at all. Why does this combination make a separate log file structurally unnecessary for durability — and what specific operational problem does it create instead?

2. **Design/trace through** what happens if a database violates the write-ahead rule exactly once: a single dirty page is flushed to disk *before* its corresponding log record is durable, and then the system crashes one instant later. Walk through recovery step by step and explain precisely what goes wrong and why it's unrecoverable.

3. **What would happen if** a system used **logical logging** for a stored procedure that internally calls `NOW()` (the current timestamp) three separate times during its execution, and the procedure crashes and must be recovered via log replay? Be specific about what could differ between the original execution and the replayed one, and propose one fix.

4. **Design/trace through** a checkpoint scenario with four transactions: T1 commits before the checkpoint, T2 starts before the checkpoint and commits after it, T3 starts after the checkpoint and never commits, T4 starts before the checkpoint and is still running (uncommitted) when the crash happens. For each transaction, state whether recovery should ignore it, redo it, or undo it, and justify each answer from the checkpoint-bounded recovery algorithm in §10 of the lecture note.

5. **Explain how you would** decide, for a brand-new OLTP database you're designing from scratch, whether to use physical, logical, or physiological logging for its data pages — and under what circumstances (if any) you would deviate from physiological logging, the scheme most production systems use.

6. **What would happen if** shadow paging were combined with **multiple concurrent writer transactions** modifying different pages, with no page-level locking at all? Trace through a scenario where this produces an incorrect outcome, and explain what minimal addition (from §4 of the lecture) would fix it.
