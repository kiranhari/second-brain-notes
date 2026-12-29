---
title: "Chapter 10 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 10 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 10 - Greedy Algorithms]]. No answers here — see [[Chapter 10 - Quiz - Answers]].

## Medium

**M1.** According to the chapter, what does a greedy algorithm do at each step?
A. It considers every possible remaining combination before deciding
B. It picks the locally optimal choice and hopes that leads to a globally optimal solution
C. It randomly selects among the available options
D. It always picks the option used most recently

**M2.** In the classroom scheduling algorithm, what is the very first class chosen?
A. The class that starts the earliest
B. The class with the most students
C. The class that ends the soonest
D. The longest class available

**M3.** In the knapsack example, why did picking the stereo system first (the most expensive single item) fail to produce the best result?
A. The stereo system didn't actually fit in the knapsack
B. It used up all the remaining capacity, leaving no room for the laptop and guitar, which together were worth more
C. The thief wasn't allowed to take electronics
D. The greedy algorithm crashed before finishing

**M4.** What is the "power set" of a collection of n stations, as the chapter describes it?
A. The set of stations with the most powerful radio signal
B. Every possible subset of the n stations, numbering 2ⁿ total
C. The single best subset of stations
D. A set containing only stations that cover more than one state

**M5.** What two criteria does the chapter say approximation algorithms are judged by?
A. Memory usage and code length
B. How fast they are, and how close they come to the optimal solution
C. How many lines of code they require and how popular the language is
D. Whether they use recursion and whether they use loops

## Hard

**H1.** Why does the book say the greedy set-covering algorithm runs in O(n²) time rather than O(2ⁿ)?
A. Because it skips checking most stations entirely
B. Because it repeatedly scans all stations (an O(n) loop) across at most roughly n rounds, rather than enumerating every possible subset
C. Because O(n²) and O(2ⁿ) are mathematically identical for this problem
D. Because the greedy algorithm only works for n less than 10

**H2.** A colleague says, "Since greedy failed to find the optimal answer for the knapsack problem, greedy algorithms must also fail to find the optimal answer for classroom scheduling." What is wrong with this reasoning, per the chapter?
A. Nothing — greedy always fails on both problems
B. The chapter explicitly states that classroom scheduling's greedy algorithm does find the actual globally optimal solution, unlike knapsack — the two problems have different structures
C. Classroom scheduling doesn't actually use a greedy algorithm
D. The knapsack problem and classroom scheduling are mathematically identical

**H3.** In the book's set-covering code, what does `covered = states_needed & states_for_station` compute?
A. The union of all states across every station
B. The set intersection: states that are both still needed and covered by this particular station
C. The states covered by this station that have already been covered by a previous pick
D. A boolean indicating whether this station covers every needed state

**H4.** Why does the chapter say the set-covering problem is NP-hard rather than simply "slow"?
A. Because no computer is fast enough to ever run it, even approximately
B. Because it belongs to a formally defined class of problems where, informally, every problem in NP can be reduced to it — making it at least as hard as the hardest problems with that verifiability property, as detailed in Appendix B
C. Because the code for it is unusually long
D. Because it was the first algorithm ever discovered to require a computer

**H5.** The chapter's two European-trip and truck-packing exercises (10.1, 10.2) both ask the reader to propose a greedy strategy. Based on how the chapter frames the knapsack problem, what should the reader actually investigate before assuming their proposed greedy rule is optimal?
A. Nothing — the chapter guarantees all greedy strategies are optimal
B. Whether an early greedy pick could end up blocking a better combination of other choices discovered later, the same risk demonstrated by the stereo/laptop/guitar example
C. Whether the problem involves radio stations specifically
D. Whether the greedy algorithm runs in under one second

## Very Hard

**V1.** Suppose a new problem's greedy rule has this property: "whatever locally-best choice I make now, the set of good options still available to me afterward is always at least as good as it would have been under any other valid choice I could have made instead." Based on the chapter's classroom-scheduling example, what does this property suggest about the greedy algorithm's correctness?
A. It suggests the greedy algorithm is likely to only approximate the optimal solution, the way knapsack's does
B. It suggests the greedy algorithm may actually be provably exact, similar to why picking the earliest-ending class first never loses access to any schedule a different first pick could have reached
C. It has no bearing on whether greedy will be exact or approximate
D. It proves the problem must be NP-hard

**V2.** Why does the book's own set-covering example note that stations {2, 3, 4, 5} would have also been a valid answer, alongside the actual computed answer of {1, 2, 3, 5} (kone, ktwo, kthree, kfive)?
A. Because the algorithm has a bug that produces random results
B. Because more than one minimum-size cover can exist for the same instance — greedy finding "a" good answer doesn't mean it's the unique one, nor does it tell you on its own whether a strictly smaller cover might exist elsewhere
C. Because the code must be run twice to get the correct answer
D. Because station naming order determines correctness

**V3.** Given the chapter's statement that the greedy set-covering algorithm "comes pretty close" to optimal without stating a specific numeric guarantee, which of the following best describes what's actually true about its worst-case approximation gap (based on well-established results beyond the chapter's own text)?
A. Greedy set-covering is always exactly optimal, with zero gap
B. Greedy set-covering's cover size is never more than roughly ln(n) (precisely, the n-th harmonic number) times the true optimal cover size in the worst case
C. Greedy set-covering's gap grows without any known bound at all
D. Greedy set-covering always produces exactly double the optimal number of stations

**V4.** A problem is described as "quick to verify a proposed solution, but not currently known to be quick to solve from scratch." Which complexity-class description, as introduced in this chapter (and detailed further in Appendix B), does this match?
A. P
B. NP
C. A sorting problem
D. A problem with no known solution of any kind

**V5.** The chapter's three worked examples — classroom scheduling, knapsack, and set-covering — occupy three different relationships between "greedy" and "truly optimal." Which option correctly matches all three?
A. All three: greedy is always exactly optimal
B. Classroom scheduling: greedy is exact; knapsack: greedy is a known approximation; set-covering: greedy is effectively the only practical option given its NP-hardness
C. All three: greedy is only ever a rough approximation with no exactness guarantees anywhere
D. Classroom scheduling: approximate; knapsack: exact; set-covering: unsolvable by any method
