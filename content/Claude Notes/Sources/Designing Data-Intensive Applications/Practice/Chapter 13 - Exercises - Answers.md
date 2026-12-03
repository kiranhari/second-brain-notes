---
title: "Chapter 13 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 13
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 13 - Exercises - Answers

Detailed answers to [[Chapter 13 - Exercises]]. Try each question yourself first.

## 1. Why a single system of record avoids the dual-write race

The dual-write race happens specifically because two independent systems each decide their own write order, with nothing reconciling the two. Funneling all writes through one system of record removes this ambiguity at its root, that one system alone decides the true order of every write, records that order in its own replication log, and every other system (search index, cache, warehouse) consumes that same log via CDC and applies changes in the exact same order. Since there is now only one authority deciding order, there is no longer any possibility of two systems disagreeing about which write happened first, the race condition requires two independent orderings to exist in the first place, and this architecture simply never creates a second one.

## 2. Why total ordering doesn't scale

Two of the chapter's own named limitations: first, a single totally ordered log generally requires every event to pass through one leader node, once event throughput exceeds what one machine can handle, the log itself must be sharded, and there is no defined ordering between events in different shards. Second, geographically distributed deployments typically need a separate leader per region for latency reasons, since synchronous cross-region coordination is too slow to be practical, which means events originating in different regions have no defined relative order either. Both limitations trace back to the same root cause, a total order fundamentally requires funneling everything through one decision-making point, and that single point becomes a bottleneck the moment throughput or geographic distribution exceeds what it alone can handle.

## 3. Federated vs. unbundled databases

A federated database (or polystore) solves the read problem, it provides one unified query interface across several different underlying storage engines, so a user can query data that actually lives in different systems as though it were all in one place. It does not, by itself, solve the problem of keeping writes to those different systems in sync with each other. An unbundled database solves the write problem instead, using CDC and event logs to synchronize changes across genuinely different storage technologies, essentially taking a single database's own internal index-maintenance machinery and making it work across separate, independently-run systems. The two are complementary, not competing, federation handles unified reading, unbundling handles unified, consistent writing.

## 4. Why TCP and 2PC can't prevent a user-level duplicate submission

TCP's own duplicate suppression only operates within the lifetime of one specific TCP connection, the moment the user's browser loses its connection and the user manually reconnects to resubmit the form, that is a brand new connection with no memory of the old one, so TCP's deduplication simply does not apply anymore. Two-phase commit is designed to solve a different problem, letting a transaction coordinator reconnect to a database after a network fault and correctly resolve an in-doubt transaction, but this still operates below the level of the actual end user, it has no visibility into whether the user's own browser already received a response the first time. The gap that actually causes the duplicate exists entirely outside of both of these mechanisms, between the user's intent and the server, which neither TCP nor 2PC can see into at all. The chapter's actual fix is to generate a unique request ID in the client itself (the true origin of the user's action), pass that ID through every subsequent layer, and enforce a uniqueness constraint on it at the database, so that even a fully independent, from-scratch resubmission carries the same ID and gets safely rejected as a duplicate.

## 5. Timeliness vs. integrity, applied to a bank statement

Timeliness is about whether you are seeing up-to-date information, a violation here is temporary, since waiting and checking again eventually resolves it on its own. Integrity is about whether the information is ever actually wrong or self-contradictory, a violation here is permanent until someone explicitly notices and fixes it, waiting does nothing to repair it. A transaction from the last 24 hours not yet showing up on your statement is purely a timeliness issue, the data simply hasn't propagated yet, and it will appear on its own given enough time, exactly the kind of lag banks already expect and tolerate in their settlement processes. A statement whose own total doesn't match the sum of its listed transactions is an integrity issue instead, that is not a matter of anything still being "on its way," it is a genuine, standing error in the data itself, and no amount of waiting will ever make the numbers add up correctly on their own, it requires an actual investigation and correction.

## 6. Compensating transactions and airline overbooking

A compensating transaction is a later, corrective action taken to fix up a constraint that was allowed to be temporarily violated, rather than preventing the violation from ever happening in the first place. Airlines deliberately oversell seats on the assumption that some booked passengers won't show up, this is a conscious choice to let the "one seat per passenger" constraint be violated sometimes, in exchange for better average seat utilization and availability. When the constraint actually is violated, the airline applies a compensating transaction, rebooking the bumped passenger, offering a refund or upgrade, or providing other compensation. This preserves integrity completely, no seat ever ends up double-occupied, no money ever simply vanishes, while deliberately sacrificing a form of timeliness, the "no overbooking" guarantee is not enforced the instant a booking is made, only reconciled and corrected after the fact if a real conflict actually materializes.
