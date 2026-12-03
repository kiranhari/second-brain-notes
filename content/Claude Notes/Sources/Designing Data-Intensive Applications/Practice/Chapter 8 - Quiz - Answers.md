---
title: "Chapter 8 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 8
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 8 - Quiz - Answers

Answers to [[Chapter 8 - Quiz]].

## Medium

**M1. B.** Atomicity describes what happens if a client wants to make several writes but a fault interrupts the process. The database must discard any partial writes so the transaction can safely be retried.

**M2. B.** Consistency in ACID means an application-defined invariant staying true. The database can only enforce invariants the application actually declares as constraints, so this property depends on the application, not the database alone.

**M3. B.** A dirty read means seeing data another transaction wrote before that transaction committed, even though it might later be rolled back.

**M4. C.** Snapshot isolation is the chapter's named solution for read skew. Each transaction reads from one consistent point-in-time view, so it never sees the database half-updated by a concurrent transaction.

**M5. A.** Multiversion concurrency control keeps several committed versions of each row side by side. Visibility rules decide which version each transaction sees, which is how most databases implement snapshot isolation.

**M6. C.** Read-committed isolation stops dirty reads and dirty writes (which covers the car-sale example) but does nothing about the lost-update race, since by the time the second write happens, the first transaction has already committed.

## Hard

**H1. B.** A lost update involves one object written twice. Write skew involves two different objects, so an exclusive lock on one object, or automatic lost-update detection tied to one row's version history, has nothing to catch.

**H2. B.** The overlap-check query finds zero existing bookings, so there is no row for the lock to attach to. The conflicting row (the other transaction's new booking) does not exist yet at the moment a lock would need to be placed.

**H3. A.** 2PL is pessimistic: it blocks a transaction the moment a lock conflict is possible, before any real conflict occurs. SSI is optimistic: it lets transactions run freely and only checks for a genuine serialization violation when a transaction tries to commit.

**H4. B.** Voting yes is an irrevocable promise. A participant must first durably write all its transaction data and confirm nothing (disk failure, constraint violation) can stop it from committing later, before it is allowed to vote yes.

**H5. A.** Three-phase commit depends on bounded network delay and bounded response times to work safely. Real networks and processes do not offer those bounds, so 3PC cannot reliably guarantee atomicity in practice.

## Very Hard

**V1. B.** Recording the processed message ID inside the same database transaction as the other writes makes message processing idempotent entirely within one system. Atomicity never has to span the broker and the database, since the broker only needs an acknowledgment after the single-node transaction already committed.

**V2. B.** No. Automatic lost-update detection tracks a single row's version history to notice when a second write clobbers a first. Write skew involves two transactions updating two different rows, so that same tracking mechanism has nothing to flag, and the chapter notes explicitly that write skew is not automatically detected even in databases that do detect lost updates.

**V3. B.** Under high contention, many optimistically-run transactions end up genuinely conflicting, so a large share get aborted and must retry at commit time. If the system is already near its capacity limit, that extra retried work adds more load on top of an already-strained system, which can make the overload worse rather than better.
