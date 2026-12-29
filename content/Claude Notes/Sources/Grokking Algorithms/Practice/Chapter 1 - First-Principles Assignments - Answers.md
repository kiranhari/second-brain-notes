---
title: "Chapter 1 - First-Principles Assignments - Answers"
tags: [book-notes, algorithms, practice, first-principles, trial-unit]
---

# Chapter 1 — First-Principles Assignments — Answers

Model answers for [[Chapter 1 - First-Principles Assignments]]. Check which assumptions/boundaries you found yourself against the ones the note's own first-principles breakdown surfaced.

### Assignment 1 — Binary search's speed advantage
1. **Plain restatement**: if you can throw away half of what's left on every step, you need far fewer steps to find something than if you check items one at a time.
2. **Assumption**: the data is already sorted, and you can jump to the middle of any remaining range instantly.
3. **If false**: if the data isn't sorted, "is my target bigger or smaller than the middle?" gives you no useful information, so you can't safely discard half — you'd have to check items one at a time (or sort first, paying an O(n log n) cost).
4. **Ground truths**: (a) a meaningful ordering exists over the data; (b) comparing two elements is cheap (O(1)); (c) you have O(1) random access to any index, not just sequential access.
5. **Where the advantage shrinks/reverses**: a single one-off lookup against unsorted data — sorting first costs more (O(n log n)) than a single plain linear scan (O(n)) would, so "sort then binary search" loses to "just scan once." (This matches the note's own first-principles breakdown and Quiz V1/Exercise 5.)

### Assignment 2 — "Big O measures growth, not seconds"
1. **Plain restatement**: Big O tells you how much *more* work an algorithm will need to do as its input grows, not how many seconds a particular run takes on a particular machine.
2. **Implicit assumption**: that "number of basic operations performed" is a fair proxy for "how the algorithm will behave as input grows," independent of hardware speed, language, or compiler.
3. **Ground truth**: different machines, languages, and even different runs of the same program execute a given number of operations at different absolute speeds — but the *relationship* between input size and operation count is a property of the algorithm's logic itself, not of the hardware running it. That's a much more stable, comparable thing to reason about across contexts.
4. **Rebuild**: because Big O deliberately discards constant factors (hardware speed, per-operation overhead), it isolates the *shape* of the growth curve — which is exactly the thing that determines whether an algorithm will still be usable when input grows by 10× or 1000×, regardless of which machine runs it.
5. **Boundary where this misleads**: for small, fixed-size inputs that will never grow, an algorithm with a worse Big O class but a much smaller constant factor can be faster in absolute terms (e.g., insertion sort, O(n²), is often faster than quicksort, O(n log n), for very small n, because quicksort's overhead per operation is higher). Picking purely by Big O class without considering realistic input size and constant factors can lead to a worse real-world choice.

### Assignment 3 — Big O as worst-case
1. **Plain restatement**: Big O tells you the most operations an algorithm could ever need, not how many it happened to need on one run.
2. **Assumption**: that you need a *guarantee*, not just a typical-case expectation — i.e., that the cost of an unexpectedly slow run is high enough to plan defensively around.
3. **Ground truth**: in safety-critical or hard-deadline systems (the chapter's own NASA-landing example), a single run that exceeds its time budget can be catastrophic, so you must plan for the worst input the algorithm could ever receive, not the average one — you don't get to "average out" a rocket landing over many attempts.
4. **When average-case matters more instead**: for a high-throughput, non-critical system (e.g., a web server answering millions of search requests where occasional slow outliers are acceptable), the *typical* total cost across many requests matters more than any single worst-case request — this is exactly why the book defers average-case analysis to chapter 4's treatment of quicksort, whose average case (O(n log n)) is far better than its worst case (O(n²)), and which is still widely used in practice specifically *because* its average case is usually what you experience.
5. **Boundary where worst-case-only reasoning misleads**: quicksort is the textbook example — if you only ever looked at its O(n²) worst case, you might wrongly avoid it in favor of a "safer" O(n log n)-worst-case algorithm like merge sort, even though quicksort usually outperforms merge sort in practice due to better constant factors and typical-case behavior. Relying purely on worst-case Big O, without also knowing how *likely* the worst case is, can lead to the wrong practical algorithm choice.

### Assignment 4 — The traveling salesperson problem as "genuinely hard"
1. **Plain restatement**: checking every possible travel order for n cities to find the shortest one requires checking n! different orders, which grows faster than almost any other common growth rate as n increases.
2. **Assumption**: that "no known fast exact algorithm" reflects the genuine state of mathematical/computer-science knowledge (widely believed, via NP-hardness theory, to be fundamental — not merely "nobody's gotten around to finding one yet"), though this remains formally unproven (P vs. NP is an open problem).
3. **Ground truth**: the number of distinct orderings of n distinct items is exactly n! (a basic fact of combinatorics — permutations), and brute-force TSP by definition must consider every one of them to guarantee finding the true optimum, since discarding any untried ordering without justification risks missing the actual best route.
4. **Rebuild**: doubling n from, say, 10 to 20 doesn't double the work (as it would for O(n) or even O(n²), where it would roughly quadruple) — it multiplies the number of permutations by a factor related to all the new numbers introduced into the factorial product (20!/10! is itself astronomically larger than 2), because each additional city multiplies the total count of orderings by that city's own rank in the sequence, not by a fixed constant. This compounding is what makes factorial growth categorically worse than polynomial growth, not just "a bit worse."
5. **Boundary where O(n!) brute force is actually fine**: for genuinely small n (the book's own example uses 5–7 cities, where 120–5,040 operations is trivial for a modern computer), brute-force TSP is a perfectly reasonable, simple, and exactly-optimal choice — the "unsolvable" framing only bites once n grows into the dozens or hundreds, which is exactly the threshold the chapter names explicitly ("Once you're dealing with 100+ cities, it's impossible to calculate the answer in time").
