---
title: "Chapter 3 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 3 first-principles assignments — answers

Assignments: [[Chapter 3 - First-Principles Assignments]].

## Assignment 1: process over artifact

1. **Restated claim:** How you think through an ambiguous problem matters more, for grading purposes, than what specific design you land on.
2. **Assumption:** The problem genuinely has no single correct final design that every good candidate would independently converge on.
3. **Ground truth:** System design prompts are deliberately open-ended, under-specified, and dependent on business context (a startup's needs differ from an established company's), so there is no fixed, objectively correct target design to compare a candidate's answer against, the way there would be for, say, a well-defined algorithm problem with one provably correct output.
4. **Rebuilt argument:** If there is no single right destination, you cannot grade someone on whether they reached it. The only thing left to observe and compare across different candidates, each of whom might reasonably land on a different but equally valid design, is how carefully and clearly they got there: the questions they asked, the tradeoffs they weighed, how they responded when challenged.
5. **Boundary where grading the artifact directly makes more sense:** A coding interview question with a single well-defined correct output (for example, "write a function that reverses a linked list") has exactly this property in reverse: there genuinely is a provably correct answer, so grading the final artifact (does the code work, is it efficient) is both possible and more informative than grading the process alone, though process still matters there too, just less decisively, since correctness is actually checkable.

## Assignment 2: depth calibration

1. **Restated claim:** Explaining a detail correctly is not enough to make it a good answer; the detail also has to be the right one to spend scarce time on.
2. **Assumption:** Interview time is a genuinely scarce, non-renewable resource, and every minute spent on one detail is a minute unavailable for a different, potentially more informative detail.
3. **Ground truth:** Interviewers are trying to distinguish strong system designers from weaker ones within a fixed, short window (45-60 minutes), and not every correct piece of knowledge actually discriminates between those two groups; some details (hash function design for a URL shortener) are exactly the kind of decision a strong designer handles well and a weak one fumbles, while others (an existing algorithm's internal mechanics) do not reveal design skill at all, just memorized trivia.
4. **Rebuilt argument:** Being right is necessary but not sufficient. In a fixed time window, every correct-but-low-signal answer actively displaces time that could have gone to a correct-and-high-signal answer, so the real cost of a "correct but wrong-to-focus-on" detail is not being wrong, it is the opportunity cost of what you didn't get to show instead.
5. **Boundary where going deep on EdgeRank-style internals would be right:** If the interviewer explicitly asks, as a direct, deliberate deep-dive request, "walk me through exactly how a feed-ranking algorithm like EdgeRank works internally," that changes the situation entirely: now the interviewer has signaled this is precisely the signal they want to assess, converting what would otherwise be a low-signal tangent into the actual deep dive itself. The chapter's caution is against volunteering that depth unprompted, not against ever going there.
