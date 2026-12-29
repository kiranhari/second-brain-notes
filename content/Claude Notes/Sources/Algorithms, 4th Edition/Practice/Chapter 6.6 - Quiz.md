---
title: "Chapter 6.6 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 6.6 — Quiz
Unit note: [[Chapter 6.6 - Intractability]] · Answers: [[Chapter 6.6 - Quiz - Answers]]

## Medium

**M1.** What does "N" stand for in NP?
A. "Not," since NP means problems that are not solvable in polynomial time
B. Nondeterminism
C. "Natural," referring to naturally-occurring problems
D. "Numeric," referring to problems involving numeric optimization

**M2.** What is the defining property of a search problem?
A. It must be solvable in linear time
B. Any proposed solution can be certified correct in polynomial time in the input size
C. It must involve searching an array or list
D. It must have a unique solution

**M3.** What does it mean for a problem to be in P?
A. It is a search problem solvable in worst-case polynomial time
B. It can be verified in polynomial time, regardless of how long it takes to solve
C. It is NP-complete
D. It requires a nondeterministic machine to solve efficiently

## Hard

**H1.** Why is P considered a subset of NP?
A. It isn't; P and NP are disjoint by definition
B. Any problem solvable in polynomial time can trivially also have its solutions certified in polynomial time (just solve it and compare)
C. P only contains problems that are also NP-complete
D. This relationship has never been established either way

**H2.** What is the significance of the Cook-Levin theorem?
A. It proves P ≠ NP conclusively
B. It directly proves boolean satisfiability is NP-complete, without relying on reduction from any other problem — providing the foundational result that all later NP-completeness proofs (via reduction) build on
C. It proves that nondeterministic machines are strictly more powerful than real computers
D. It shows that all NP-complete problems can be solved in polynomial time

**H3.** Why does the book distinguish longest-path length (an optimization problem) from Hamiltonian path (a search problem) when discussing NP?
A. There is no meaningful distinction; both fit NP's definition identically
B. Longest-path length lacks an efficient way to certify a proposed answer as truly optimal, so it doesn't fit the search-problem definition directly, while Hamiltonian path's proposed solution (a specific path) can be checked efficiently
C. Hamiltonian path is actually harder to verify than longest-path length
D. Optimization problems are always in P, unlike search problems

## Very Hard

**V1.** If someone proved that a specific NP-complete problem (say, boolean satisfiability) has an efficient polynomial-time algorithm, what would follow, and why?
A. Nothing beyond that one problem — NP-completeness doesn't generalize
B. P = NP would follow immediately, because by the definition of NP-complete, every problem in NP poly-time reduces to this one, so an efficient algorithm for it gives an efficient algorithm for every problem in NP
C. It would only prove that problem is in P, leaving the status of all other NP-complete problems unaffected
D. It would disprove the Church-Turing thesis

**V2.** The book states that the decades-long failure to find an efficient algorithm for any NP-complete problem is "strong evidence" that P ≠ NP, yet also says this remains unproven. Why can't this failure alone count as a proof?
A. It actually does count as a formal proof; the book is being overly cautious
B. Failing to find something after extensive effort is circumstantial, inductive evidence, not a deductive proof that no such algorithm could ever exist — a proof would need to show, for all possible algorithms, that none can solve the problem in polynomial time, which is a fundamentally different (and far harder) kind of argument than reporting an unsuccessful search
C. The failure is only evidence for problems proven NP-complete after 2000
D. No one has actually tried hard to find efficient algorithms for NP-complete problems, which is why no proof exists

