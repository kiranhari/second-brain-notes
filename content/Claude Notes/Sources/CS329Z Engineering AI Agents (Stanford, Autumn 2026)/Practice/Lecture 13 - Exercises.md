---
title: "Lecture 13 - Exercises"
tags: [practice, exercises, cs329z, lecture13]
---

# Lecture 13 — Exercises

No answers here — see [[Lecture 13 - Exercises - Answers]].

1. Using the lecture's grader-type spectrum (section 4), pick a task you've personally graded or evaluated (in or outside this course) and decide where it sits between "pure unit test" and "pure human judgment." Name the specific invariant a unit test could check, and the specific remaining ambiguity that would still need a human or an LLM judge.

2. Section 4 describes ProgramBench's trick of moving verification "one level of abstraction up" (checking a compiled executable's behavior rather than the source code's shape) to loosen unit testing's prescriptiveness without abandoning it. Pick a coding task you know well and describe one way to raise its verification's abstraction level similarly — what do you check instead of the literal implementation, and what do you gain or lose by doing so?

3. Section 11 describes two documented LLM-judge biases (position, length) and the validation method for each (swap-consistency, length-controlled comparison). Design a validation method, analogous in spirit, for self-preference bias (a judge favoring outputs from its own model family) — what would you swap or control for, and what result would indicate the bias is present?

4. Section 10 reports that out-of-the-box LLM judges are "not particularly good" at telling whether an agent trajectory succeeded, even when the vision-judging architecture is given screenshots and the full trajectory. Propose one concrete experiment (not from the lecture) that would help you measure how much to trust a trajectory judge before relying on it for a real decision (e.g., training signal or leaderboard ranking).

5. A colleague says: "We should just always average our model's score across every rollout — it's the simplest, most honest number." Using the lecture's pass@k/pass^k discussion (sections 3 and 12), construct one task where this advice would actively mislead a stakeholder reading the result, and state what they would wrongly conclude.

6. The lecture frames the prescriptiveness-vs-comprehensiveness tension (section 5) as something human grading "breaks out of... at the cost of expense." Pick one real task (not GDPval or Co-Gym) where you think an LLM-as-a-judge, rather than a human, could break out of the same tension at lower cost — explain specifically what rubric or reference you'd give the judge, and name one risk that a human grader wouldn't have but an LLM judge would.
