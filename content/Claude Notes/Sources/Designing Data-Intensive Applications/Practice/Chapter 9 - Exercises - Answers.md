---
title: "Chapter 9 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 9
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 9 - Exercises - Answers

Detailed answers to [[Chapter 9 - Exercises]]. Try each question yourself first.

## 1. What a TCP acknowledgment actually guarantees

TCP's acknowledgment only confirms that the remote machine's operating system kernel received the bytes, it says nothing about whether the application running on that machine actually read, processed, or acted on them. The application itself could have crashed, deadlocked, or errored out immediately after the kernel accepted the packet, and the sender would still see a perfectly normal TCP acknowledgment. If the service genuinely needs to know the request was processed, it needs a positive response from the application layer itself, a business-level "done" message, not a transport-level acknowledgment, since those answer two entirely different questions.

## 2. Why both short and long timeouts are risky

A short timeout risks a false positive, declaring a node dead when it is actually alive but simply slow, perhaps due to a load spike or a brief network delay. This is dangerous because the system then transfers that node's responsibilities elsewhere, adding load to other nodes and potentially triggering the exact cascading-failure spiral the chapter warns about, where the "dead" node was never actually dead at all. A long timeout risks a false negative in the other direction, taking an unnecessarily long time to notice a node that is genuinely dead, during which users wait or see errors, and the system's actual recovery is delayed. Since real networks and real node response times are both unbounded, there is no timeout value that avoids both risks entirely, only an experimentally-tuned trade-off between them.

## 3. Clock skew silently losing a write

In Figure 9-3, client A's write of x = 1 happens first in real, causal time, and client B's increment to x = 2 genuinely depends on and follows it. But because node 1's clock and node 3's clock are not perfectly identical, even with a skew under 3 milliseconds, node 1 happens to tag the earlier write with a later timestamp (42.004s) than node 3 tags the later write (42.003s). Under last-write-wins, the conflict-resolution logic only looks at the timestamp number, not at actual causality, so when node 2 receives both writes, it keeps the one with the higher timestamp (x = 1) and discards the genuinely newer one (x = 2), silently losing the increment. The unsettling part is that this does not require a large clock discrepancy at all, even a near-perfect clock sync still leaves a nonzero window where this can happen, since the two events occurred close enough together in time that the clock error, however small, exceeded the real gap between them.

## 4. Monotonic vs. time-of-day clocks, and the lease danger

A time-of-day clock reports the actual calendar date and time, synchronized against external servers via NTP, and it can jump, forward or backward, whenever it gets resynchronized or hits a leap second. A monotonic clock only ever moves forward and is meant purely for measuring how much time has elapsed between two points, its absolute value has no real-world meaning and cannot be compared across machines. Using a time-of-day clock to check a lease's remaining time is dangerous for two separate reasons: first, the lease's expiry was calculated by a different machine's clock, so any disagreement between the two machines' clocks corrupts the comparison directly; second, even a perfectly synchronized time-of-day clock can suddenly jump due to an NTP correction, making a lease appear to expire early or late regardless of how much real time has actually passed. A monotonic clock avoids the second problem but still cannot, by itself, protect against a process simply being paused for an unknown length of time between the check and the action that follows it.

## 5. How a paused client corrupts data without the lock service misbehaving

The lock service did everything correctly: it granted client 1 a lease for a fixed duration, and later, once that lease genuinely expired, it granted the same lease to client 2. The problem is entirely on the client side. Client 1 is paused (for example, by a long garbage-collection pause) for longer than its lease's duration, so by the time it resumes, its lease has already expired and been reassigned, but client 1 itself has no way of knowing this happened, since nothing interrupted it or informed it mid-pause. It wakes up still believing it holds a valid lease and proceeds to write to the shared file exactly as it would have before pausing. Because client 2 has, by this point, already started writing to the same file under its own legitimately-granted lease, both clients' writes land on the same storage target and corrupt it, not because the lock service made a mistake, but because neither client nor lock service had any way to prevent the paused client's already-in-flight write from reaching storage after the fact.

## 6. Why Byzantine fault tolerance is out of scope, but weak lying still needs defenses

Byzantine fault tolerance defends against nodes that are actively malicious, deliberately sending contradictory or deceptive messages to subvert the protocol itself. In a company-controlled datacenter, every node is running software the company itself deployed and controls, so there is no realistic threat model where a node would deliberately lie about its own state, and building genuine Byzantine fault tolerance is both expensive to implement and requires a supermajority of correctly-functioning nodes to work at all, a cost that is simply not justified when the actual threat (malicious insiders sabotaging their own infrastructure) is not realistic. Weak forms of lying are different in kind: they are not malicious, they are ordinary corruption or error, a packet flipped by a hardware fault, a malformed or oversized input sent by an untrusted end-user client, or a single misconfigured NTP server reporting the wrong time. These can happen in a perfectly trustworthy datacenter simply because hardware and configuration are imperfect, so lightweight, cheap defenses (checksums, input validation, querying multiple NTP servers and discarding outliers) are worth having even though full Byzantine fault tolerance is not.
