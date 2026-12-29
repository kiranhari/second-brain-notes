---
title: "Lecture 21 - First-Principles Assignments"
tags: [book-notes, practice, cmu-db, first-principles]
---

# Lecture 21 — Write-Ahead Logging + Shadow Paging — First-Principles Assignments

Derive and defend, don't just recall. See [[Lecture 21 - Write-Ahead Logging and Shadow Paging]] for the full note's own first-principles breakdown (a worked example of the same process). Answers: [[Lecture 21 - First-Principles Assignments - Answers]].

Each assignment follows the same five-step shape: restate the claim, name an assumption it depends on, identify the ground truths, rebuild the argument in your own words, and find a boundary where it breaks.

---

### Assignment 1 — The write-ahead rule
**Claim**: "A log record must be durable before its corresponding data page may be written to disk."

1. Restate this claim in one sentence, with no jargon from the lecture.
2. Name one assumption this claim depends on (hint: think about what has to be true of the log's own durability guarantee for this rule to actually protect anything).
3. Identify the ground truths — what has to be true about hardware, ordering, and information availability for this rule to actually guarantee recoverability?
4. Rebuild the argument in your own words, without using the terms "steal," "no-force," or "write-ahead."
5. Find one realistic situation where this rule, even followed perfectly in software, would fail to protect data anyway.

### Assignment 2 — Shadow paging's atomicity trick
**Claim**: "Shadow paging achieves transactional atomicity across arbitrarily many modified pages using only a single atomic pointer write."

1. Restate this claim plainly.
2. Name one assumption it depends on (hint: think about what must be true of the thing being pointed *at*, not just the pointer itself).
3. Identify the ground truths about hardware atomicity guarantees and page-table indirection that make this possible.
4. Rebuild the argument from those ground truths, in your own words.
5. Find the boundary: under what condition does the single-atomic-pointer trick stop being sufficient on its own, even though the pointer write itself remains atomic?

### Assignment 3 — Why logical logging's replay-time bound is structural
**Claim**: "Logical logging's replay time is bounded below by the original query's execution time, and this is a structural property, not a fixable implementation detail."

1. Restate this claim in one sentence.
2. Name one assumption it depends on (hint: think about what "replay" has to mean under logical logging specifically, as opposed to physical or physiological logging).
3. Identify the ground truth about what a logical log record actually contains versus what a physical/physiological log record contains.
4. Rebuild the argument: why does this specific difference in what's stored directly cause the replay-time floor?
5. Find a boundary case: is there any category of logically-logged operation where replay could legitimately be *faster* than original execution? If so, what would have to be true?

### Assignment 4 — Checkpoints and the "how far back must I look" guarantee
**Claim**: "A checkpoint record guarantees that recovery never needs to examine log records written before it."

1. Restate this claim plainly.
2. Name one assumption it depends on (hint: think about exactly what work the checkpoint protocol itself must complete before writing the checkpoint record).
3. Identify the ground truth connecting "dirty pages flushed" to "this part of the log is now safe to ignore."
4. Rebuild the argument in your own words.
5. Find the boundary: construct a scenario (the lecture gestures at this in Q&A) where recovery, despite having a checkpoint record, still must scan further back than the checkpoint itself to be correct. What exactly breaks the naive version of the guarantee?
