---
title: "Chapter 11 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 11 — Quiz — Answers

Questions in [[Chapter 11 - Quiz]].

## Medium

1. **B.** CAP specifically shows that full linearizable consistency and full availability (every nonfailing node responds) cannot both be guaranteed simultaneously once a network partition occurs.
2. **B.** Safe registers permit arbitrary values during concurrent writes; regular registers return the last completed write or one that overlaps the read; atomic (linearizable) registers guarantee one well-defined moment at which visibility switches.
3. **B.** The linearization point is the single instant between a write's invocation and completion at which its effects become visible to every subsequent reader.
4. **B.** Sequential consistency requires a total order consistent with each process's own program order, but that order need not match real/wall-clock time — unlike linearizability, which does require real-time ordering.
5. **B.** A vector clock lets a system reconstruct causal order among events, buffering messages whose dependencies haven't yet arrived rather than applying them prematurely.

## Hard

6. **B.** Sequential consistency's lack of real-time ordering means combining two independently-consistent objects' histories can produce a combined history with no single valid total order; linearizability's real-time anchor prevents exactly this kind of cross-object ordering conflict.
7. **B.** R+W>N guarantees overlap between any read and write quorum (so the latest completed write is always reachable by some read), but does not guarantee monotonic reads over time if a write only partially completed, since different reads may contact different quorum subsets.
8. **B.** A witness replica normally stores only a marker that a write occurred (not the full data), reducing storage cost while still counting toward quorums, and can be temporarily upgraded to hold real data if copy replicas fail.
9. **B.** CmRDT operations must be side-effect-free, commutative, and causally ordered — the three properties guaranteeing any arrival order produces the same final state.
10. **B.** Causal consistency orders any operations that are causally related, even across different processes; PRAM/FIFO only guarantees ordering among operations originating from the same single process.

## Very Hard

11. **B.** CAP's formal definitions of availability (no latency bound, every nonfailing node responds) and consistency (linearizability) are stricter and narrower than how these terms are often used colloquially, so an "AP" label should be checked against actual tested behavior, not assumed from the label alone.
12. **B.** Linearizability composes at the level of individual objects — combining linearizable histories of independent objects remains linearizable — but any operation spanning multiple objects still needs its own additional synchronization beyond what each object's individual guarantee provides.
13. **B.** PN-Counters maintain two separate, independently mergeable vectors (P for increments, N for decrements), with the counter's current value computed as the sum of P minus the sum of N, letting decrements be tracked without breaking the simple max-based merge rule.
14. **B.** A stronger guarantee built on top of a weaker one can be silently undermined, since the upper layer has no way to detect or compensate for violations introduced by the weaker layer beneath it — exactly why layering guarantees requires explicit attention, not assumption.
15. **B.** Vector clocks detect genuine conflicts and expose all conflicting writes for reconciliation (often requiring application-specific logic), preserving information; last-write-wins resolves conflicts automatically by simply discarding the losing write, trading reconciliation complexity for potential silent data loss.
