---
title: "Chapter 10 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 10 — Quiz — Answers

Questions in [[Chapter 10 - Quiz]].

## Medium

1. **B.** A leader's identity must be broadcast and known to all participants; a lock holder's identity is unimportant as long as the lock is eventually released.
2. **B.** The bully algorithm elects whichever live process currently holds the highest rank.
3. **B.** Split brain is two or more independently elected leaders, each unaware the other exists — typically caused by a network partition.
4. **B.** The invitation algorithm allows multiple leaders by design, since every group has its own leader until groups merge via invitation.
5. **B.** The chapter identifies obtaining a cluster-wide majority of votes (a quorum) as the specific mechanism needed to prevent split brain, which none of the classical algorithms covered actually use.

## Hard

6. **B.** Only candidate-role processes need to be contacted during an election; ordinary processes merely trigger and observe, cutting the total number of processes an election has to reach compared to bullying every higher-ranked process.
7. **B.** The tiebreaker δ staggers when different ordinary processes start their own election attempts, reducing the chance that multiple redundant elections run simultaneously.
8. **B.** Keeping the larger group's leader in place after a merge minimizes the number of processes that need to be notified of a leadership change, since only the smaller group's members need updating.
9. **B.** A partitioned ring can split into separate, disconnected arcs, each of which can independently complete its own full traversal and elect its own leader — the same structural vulnerability as the bully algorithm, via a different mechanism.
10. **B.** Next-in-line failover adds a pre-published ordered alternates list, letting the detecting process contact the top alternate directly and skip the full multi-step election round.

## Very Hard

11. **B.** Electing a leader requires every correct process to converge on exactly one agreed value (the leader's identity) — precisely the definition of consensus — so any mechanism solving this specific case generalizes to agreeing on arbitrary other values too.
12. **B.** Allowing brief multiple leadership and resolving the resulting conflict quickly (a second quorum in Multi-Paxos, term comparison in Raft) costs less coordination overhead than strictly preventing multiple leadership from ever arising in the first place — a deliberate performance tradeoff.
13. **B.** This produces a repeating reelection loop, since a consistently unstable but top-ranked node keeps winning and then crashing again; the suggested fix is incorporating real host-quality metrics into the ranking rather than relying on a static rank alone.
14. **B.** A leader's identity can change via crash and re-election without every process immediately learning about it, so ongoing failure detection is needed to keep each process's belief about "who is the current leader" valid over time, not just correct at the moment of the original election.
15. **B.** Each optimization narrows which processes must actually be contacted or notified by exploiting some known structure (a pre-published failover list, a designated candidate subset, or relative group size), rather than requiring the full process set to participate every time.
