---
title: "Chapter 6.6 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 6.6 — First-Principles Assignments
Unit note: [[Chapter 6.6 - Intractability]] · Answers: [[Chapter 6.6 - First-Principles Assignments - Answers]]

**1. Why NP-completeness is practically actionable even though P vs. NP is unsolved.**
Restate, in one plain-English sentence, why a programmer can act on "this problem is NP-complete" as useful, practical information, even though nobody has proven P ≠ NP. Name the assumption this practical advice quietly relies on. Identify the ground truth (what the Cook-Levin theorem and 50+ years of failed search genuinely do and do not establish) that separates "well-justified practical advice" from "mathematical certainty" here. Rebuild the argument for why treating NP-completeness as "probably intractable" is a reasonable, well-calibrated engineering decision despite the formal uncertainty. Find the boundary: describe a (hypothetical) scenario where this practical heuristic would mislead you.

**2. The asymmetry between finding and checking.**
Restate, in your own words, the core asymmetry that defines NP: some problems let you check a given answer far faster than you could ever find one yourself. Name the assumption someone makes if they think "fast to check" should obviously imply "fast to find." Identify the ground truth (think about what the P vs. NP question is actually asking) that shows this implication is exactly the open question, not a settled fact in either direction. Rebuild why boolean satisfiability's specific structure (clauses of ANDs/ORs over boolean variables) makes it easy to picture both sides of this asymmetry concretely — easy to check a guess, seemingly hard to find one by anything better than trial and error. Find the boundary: name one other problem from earlier in this book (not from this section) where finding and checking a solution are, in fact, comparably easy — i.e., where this NP-style asymmetry does NOT apply — and explain why it doesn't.
