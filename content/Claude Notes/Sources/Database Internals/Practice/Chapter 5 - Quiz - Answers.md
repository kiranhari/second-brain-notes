---
title: "Chapter 5 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 5 — Quiz — Answers

Questions in [[Claude Notes/Sources/Database Internals/Practice/Chapter 5 - Quiz]].

## Medium

1. **B — Consistency.** The chapter explicitly notes consistency is the most weakly defined ACID property, since it's controlled by the application's own invariants rather than enforced purely by the database engine.
2. **B.** A dirty page is one whose cached contents have been modified but not yet flushed/synchronized back to disk.
3. **B.** The WAL's defining purpose is persisting every state-modifying operation to disk *before* the corresponding page is modified, so a crash can be recovered from by replaying the log.
4. **A.** A dirty read observes another transaction's uncommitted (possibly-to-be-aborted) data; a nonrepeatable read observes a *committed* change made by another transaction between two reads within the same transaction.
5. **A.** Locks guard logical data (keys/ranges), held for the duration of a transaction, managed by the lock manager; latches guard physical page/structure integrity, held only as briefly as the actual operation requires.

## Hard

6. **B.** Under no-steal, a transaction's dirty pages are never written to disk before it commits — so if it aborts, there's simply nothing on disk reflecting its uncommitted changes to undo in the first place.
7. **B.** Snapshot isolation specifically prevents lost updates (via its commit-time conflict check on values actually written) but does not prevent write skew, since that anomaly arises from a shared invariant across records neither transaction wrote in conflict.
8. **B.** The validation phase checks the transaction's accumulated read and write sets against other transactions for conflicts that would violate serializability, aborting and restarting the transaction if a conflict is found.
9. **B.** Bélády's anomaly is the counterintuitive finding that, under certain non-optimal page-replacement policies, adding more cache capacity can actually increase the number of evictions rather than decrease it.
10. **B.** Latch crabbing lets a thread release a parent's latch once the child below is confirmed not full (for inserts) — at that point, no structural change triggered by this operation can possibly propagate up to affect the parent, so holding its latch any longer serves no purpose.

## Very Hard

11. **B.** The Thomas Write Rule specifically permits silently ignoring (not aborting, not applying) a write whose timestamp is older than the current max_write_timestamp, since a strictly newer value is already present and the outdated write cannot have any correctness-relevant effect on the final state.
12. **B.** Exceeding the high key signals that a concurrent split has happened since this node was last consistent with the reader's expectations; the reader follows the sibling link to reach the correct (newly split-off) node, rather than failing or restarting.
13. **B.** Because the root is structurally guaranteed to be the very last node that could ever need to split (every child beneath it must fill first), the probability that a given operation actually needs to modify the root is extremely low, making optimistic (shared) latching of the root nearly always correct, with retries being rare.
14. **B.** ARIES's redo phase repeats history for everything logged — committed and still-in-progress transactions alike — to fully reconstruct the exact pre-crash state first; only afterward does the separate undo phase roll back whichever transactions turn out to have still been incomplete at crash time.
15. **B.** This chapter's framework treats isolation-level *names* as conventions that real engines may implement inconsistently with the formal anomaly definitions — the actual anomaly table, checked against an engine's verified, tested behavior (not its documentation's wording), is the reliable source of truth for what protection it actually provides.
