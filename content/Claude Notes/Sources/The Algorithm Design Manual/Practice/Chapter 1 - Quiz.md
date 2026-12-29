---
title: "Chapter 1 — Quiz"
tags: [book-notes, algorithm-design-manual, quiz]
---

# Chapter 1 — Quiz
Unit note: [[Chapter 1 - Introduction to Algorithm Design]] · Answers: [[Chapter 1 - Quiz - Answers]]

## Medium

**M1.** According to the chapter, what distinguishes an "algorithm" from a "heuristic"?
A. An algorithm is written in pseudocode; a heuristic is written in English
B. An algorithm always produces a correct result; a heuristic may usually do a good job but provides no guarantee
C. An algorithm is always faster than a heuristic
D. There is no real distinction — the terms are interchangeable

**M2.** What is the fundamental distinction the chapter draws between a "problem" and an "instance"?
A. A problem is always harder to solve than an instance
B. A problem is the complete set of allowed inputs plus required output properties; an instance is one specific input
C. An instance is a problem that has already been solved
D. A problem only exists in theory, while an instance exists in real code

**M3.** Why does the brute-force `OptimalTSP` algorithm (trying all `n!` orderings) fail to be useful in practice, despite being correct?
A. It produces the wrong answer for large n
B. It requires more memory than any computer has
C. The number of orderings grows factorially, making it computationally infeasible for realistic n (e.g., n ≈ 1,000)
D. It only works for points on a 2D plane, not higher dimensions

**M4.** What two properties does the chapter say a good counter-example needs?
A. Length and complexity
B. Verifiability and simplicity
C. Elegance and brevity
D. Randomness and scale

**M5.** In the movie scheduling problem, what rule does the correct and efficient `OptimalScheduling` algorithm use to decide which job to accept next?
A. The job with the earliest start time
B. The job with the shortest duration
C. The job with the earliest completion (finish) date
D. The job with the fewest conflicts with other jobs

## Hard

**H1.** Why does the nearest-neighbor TSP heuristic fail on points spaced along a line, even if you always start from the leftmost point?
A. It doesn't fail in that case — starting from the leftmost point always fixes it
B. Rotating the same example 90 degrees makes all points equally "leftmost," so no fixed starting-point rule avoids the hopscotching failure
C. The heuristic only works on points with integer coordinates
D. The heuristic requires at least 10 points to fail

**H2.** What specifically goes wrong with the closest-pair heuristic on two parallel rows of points spaced slightly closer together (across the gap) than within each row?
A. It connects pairs across the gap first, causing the final tour to zig-zag across the gap repeatedly, over 20% longer than optimal
B. It fails to terminate, looping indefinitely
C. It only works correctly when e = 0 exactly
D. It produces a tour that is disconnected (not a single cycle)

**H3.** In the "Stop and Think: Incremental Correctness" proof of the recursive `Increment(y)` function, why is the naive inductive hypothesis "assume Increment works correctly for y = n-1" insufficient?
A. Because `Increment` has no base case
B. Because the recursive call for odd y lands on roughly y/2, not n-1, so the hypothesis must be strengthened to cover all y ≤ n-1
C. Because induction cannot be used to prove correctness of recursive functions
D. Because `Increment` is actually incorrect for all odd inputs

**H4.** Why does the book say that allowing film "shoots" to have internal gaps (filming in September and November, with a hiatus in October) breaks the chapter's efficient scheduling algorithm?
A. It doesn't break anything — `OptimalScheduling` still works unmodified
B. Gapped intervals turn the problem into a case where no efficient algorithm is known, because the simple "earliest finish time" argument no longer guarantees correctness
C. It only breaks the algorithm if there are more than 100 films
D. It requires switching from intervals to polygons as the modeling object

**H5.** What is the chapter's central claim about the relationship between recursion and mathematical induction?
A. They are unrelated techniques that happen to both use the word "base case"
B. Recursion is strictly more powerful than induction
C. They are the same underlying idea — both have base/boundary conditions and a general condition that reduces the problem to smaller pieces
D. Induction is only used for proving algorithms wrong, never right

## Very Hard

**V1.** Why did the Psychic Modeling team's first lottery-ticket model turn out to be wrong, even though the search algorithm itself (brute-force then randomized search) was implemented correctly?
A. The search algorithm had a bug in the randomized annealing step
B. They modeled the problem as covering *every* possible l-subset of S, which was stronger (more expensive) than what the actual guarantee (at least j of S's numbers are correct) required
C. They used the wrong value of n
D. The bit-vector data structure couldn't represent subsets larger than 15 elements

**V2.** Consider a greedy algorithm that always accepts the job with the *most remaining time until its own deadline* first (i.e., the opposite of earliest-finish). Based on the chapter's own counter-example-hunting technique of "hunting for the weakness" in any greedy "always pick the X-est" rule, which best describes why this would need the same scrutiny as `EarliestJobFirst` or `ShortestJobFirst`?
A. It needs no scrutiny — any rule that isn't literally `OptimalScheduling`'s exact rule is automatically wrong on every instance
B. It needs scrutiny because, like the other two broken heuristics, it makes a locally-plausible-sounding choice with no proof that the choice can never block a better global outcome — only `OptimalScheduling`'s earliest-finish rule has an actual correctness argument attached
C. It needs no scrutiny because any greedy rule based on time (rather than number of conflicts) is automatically correct
D. It needs scrutiny only if n > 20, matching the TSP brute-force threshold

**V3.** The chapter proves `Σ(i=0 to n) a^i = (a^(n+1)-1)/(a-1)` converges to a constant as `n → ∞` when `a < 1`, calling this the "free lunch" of algorithm analysis. Which of the following best explains *why* this matters for algorithm analysis specifically (not just as a math fact)?
A. It means all geometric series are irrelevant to algorithm analysis
B. It means a process whose work shrinks by a constant fraction at each step (e.g., halving) can do a linear-looking "number of steps" amount of total work that is actually bounded by a constant, not growing with n
C. It means recursive algorithms are always faster than iterative ones
D. It only applies when a is exactly 1/2

**V4.** Both of Section 1.1's TSP heuristics (nearest-neighbor and closest-pair) and both of Section 1.2's scheduling heuristics (earliest-job-first and shortest-job-first) are disproven by counter-example rather than by a general theorem saying "all greedy rules fail." What does this pattern, repeated across two unrelated problems, most strongly suggest about the chapter's actual thesis?
A. That greedy algorithms are always wrong and should never be used
B. That every problem has exactly two plausible wrong heuristics and one correct one
C. That no single "obviously sensible" local rule can be trusted without either a specific correctness proof or an exhaustive counter-example search — correctness is rule-specific and problem-specific, not a property you can assume from a rule merely sounding reasonable
D. That TSP and scheduling are secretly the same problem in disguise
