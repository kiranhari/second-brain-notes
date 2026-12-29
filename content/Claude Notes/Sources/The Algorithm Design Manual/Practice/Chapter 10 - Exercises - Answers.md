---
title: "Chapter 10 — Exercises — Answers"
tags: [book-notes, algorithm-design-manual, exercises, answers]
---

# Chapter 10 — Exercises — Answers
Unit note: [[Chapter 10 - How to Design Algorithms]] · Exercises: [[Chapter 10 - Exercises]]

These exercises are reflective/applied rather than having single correct answers — the "answer" is a worked model response showing what good engagement looks like.

1. **Run the checklist on a real problem.** A good answer names a concrete problem (e.g., "assign incoming support tickets to agents") and answers every sub-question concretely: input = ticket queue + agent skill tags; output = an assignment; small instance = 3 tickets, 2 agents, worked by hand; realistic size = hundreds per day; optimal vs. close-enough = close-enough is fine since this isn't safety-critical. A weak answer leaves any sub-question unanswered ("it's probably fine either way") — the chapter's whole point is that vague answers here propagate into a vague or wrong design later.

2. **State the brute-force baseline.** For the ticket-assignment example: try every assignment of tickets to agents, score each by some fairness/skill-match metric, keep the best. This is exponential in the number of tickets (assignments ≈ agents^tickets), infeasible past a handful — which is itself useful information: it tells you a greedy or matching-based approach is *necessary*, not just nice-to-have, and gives you a correctness oracle on toy instances (3 tickets, 2 agents) to test any faster algorithm against.

3. **Practice "no, because...".** Example: "I rejected a fully random assignment because [it ignores skill match entirely, which would tank quality]." Checking that reason: is skill match actually required by the business, or just assumed? If it turns out the quality bar is lower than assumed, the rejection might be too strong — exactly the kind of re-examination the chapter is pushing for.

4. **Strategy vs. tactics.** Strategic: "should I model this as a bipartite matching problem (tickets vs. agents) or as a simple priority queue (process tickets in arrival order, assign to the next free agent)?" Tactical: "should the priority queue be a binary heap or a sorted list?" The tactical question is premature until the strategic one (matching vs. queue) is settled — this is the diagnostic test itself.

5. **Catalog check.** A good answer reports the actual search ("searched 'ticket assignment algorithm', 'bipartite matching', checked Part II's Independent Set / Assignment entries") and what was found (e.g., this is structurally the **assignment problem** / weighted bipartite matching, Section 18.3's territory) or honestly reports a non-match rather than assuming uniqueness.
