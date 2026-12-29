---
tags: ["algorithms", "practice", "first-principles"]
---

# Chapter 1.4 — First-Principles Assignments

1. **Restate the claim.** Restate "ThreeSum is O(N³)" as a tilde approximation claim that is strictly more informative, and explain exactly what extra information the tilde form carries that the Big-O form does not.

2. **Name the assumption.** The doubling-ratio method assumes that `T(N) ~ aN^b` for constants `a` and `b` — i.e., that the running time follows a clean power law. Name one realistic situation (described or implied in the chapter) where this assumption would fail, and explain what the experimenter would observe in that case.

3. **Ground truths.** List the two "ground truths" about how computers execute programs that justify predicting running time from source code alone, without running the program (see First-principles breakdown in the chapter note). Then explain, from those two ground truths alone, why tilde approximation (discarding lower-order terms) is a legitimate simplification and not just a convenient shortcut.

4. **Rebuild the idea.** Without looking at the chapter note, rebuild Proposition E's amortized-analysis argument for `ResizingArrayStack` from scratch: state why a single resize costs O(N), state why resizes cannot happen too often in a row, and combine those two facts into the O(M)-total conclusion for M operations.

5. **Find the boundary.** The chapter claims worst-case performance guarantees, randomization, and amortized analysis are three different tools for "coping with dependence on inputs." Describe a realistic scenario where none of the three tools would actually help — i.e., where even a worst-case guarantee and amortized analysis would both still leave the algorithm with genuinely unpredictable, input-dependent performance.
