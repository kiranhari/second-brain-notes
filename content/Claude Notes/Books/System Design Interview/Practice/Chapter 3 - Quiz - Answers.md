---
title: "Chapter 3 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 3 quiz — answers

Quiz: [[Chapter 3 - Quiz]].

## Medium

1. **B.** The book states directly that the interview simulates two coworkers collaborating on an ambiguous problem toward a shared goal. (A) misdescribes it as solo and strictly timed in a punitive sense. (C) and (D) both misrepresent the collaborative, conversational nature the book emphasizes.

2. **B.** Jimmy's flaw was answering fast regardless of whether he understood the actual requirements, used as a direct warning against skipping Step 1. (A), (C), and (D) are not the point of the Jimmy story at all.

3. **B.** The book is explicit: write the assumption down visibly, since you may need to refer back to it, and keep moving. (A) would stall the interview unnecessarily. (C) is an unwarranted, uncharitable assumption. (D) abandons the clarifying process entirely.

4. **B.** The book's own time-allocation guide gives Step 2 roughly 10-15 minutes of a 45-minute session. (A) is too short to accomplish anything, (C) and (D) would crowd out the other steps entirely.

5. **B.** Over-engineering, favoring design purity while ignoring tradeoffs, is named directly as a red flag. (A) is the opposite of a red flag, clarifying questions are encouraged. (C) is a recommended practice, not a red flag. (D) is explicitly recommended under the Dos list.

## Hard

6. **B.** The interviewer tells the candidate to assume reverse chronological order, to keep things simple, explicitly contrasted against a more complex weighted-ranking alternative. (A), (C), and (D) do not match the book's stated example.

7. **B.** The book's own reasoning is that this level of detail does not prove the ability to design a scalable system, and it costs time needed for higher-value parts of the conversation. (A) is not the book's stated reason. (C) is factually false, EdgeRank is directly relevant to feed ranking. (D) is an assumption the book does not make.

8. **B.** The Don'ts list explicitly says: if you get stuck, don't hesitate to ask for hints. (A) is precisely what the Don'ts list warns against (don't think in silence). (C) and (D) are not guidance the book gives.

9. **C.** The book is explicit that this depends entirely on the problem's scope, citing a multiplayer poker game backend as appropriate for this depth and Google's search engine as too broad for it. (A) and (B) are absolute claims the book does not make. (D) misattributes the decision entirely to the interviewer alone, when the book frames it as something to communicate about jointly.

10. **B.** The Dos list explicitly recommends suggesting multiple approaches where it makes sense to. (A) directly contradicts this. (C) and (D) impose restrictions the book does not state.

## Very Hard

11. **B.** The chapter note's first-principles section argues that because the problem is deliberately under-specified and time-boxed with no single correct answer to converge on, the reasoning process itself is the only thing that can be reliably and fairly measured across different candidates facing the same ambiguous prompt. (A), (C), and (D) misattribute the reasoning to something other than the actual structural argument the chapter note makes.

12. **B.** The chapter note's community-research section explicitly documents that real interview formats vary by company and seniority level (citing Google, Netflix, and Amazon's differing formats), framing the book's 4-step structure as a strong generic default rather than a universal guarantee, which matches exactly this scenario. (A), (C), and (D) overstate the situation or contradict the documented variability.

13. **B.** The chapter note frames depth calibration this way specifically because the EdgeRank example fails not from a knowledge gap but from a mismatch between the detail's value as a discriminating signal and the time it costs, unlike a well-chosen detail like hash-function design which does discriminate skill level effectively. (A), (C), and (D) misstate or dismiss this specific reasoning.

14. **A.** Both rules guard against the same underlying risk: committing too deeply or too narrowly to one single path before the interviewer has actually bought into the high-level direction, whether that risk shows up as refusing to offer alternatives or as diving too deep too early. (B), (C), and (D) either invent an unrelated pairing or deny any real connection exists.

15. **B.** The chapter note argues explicitly that this rule is not merely etiquette but a factual claim about open systems: every real system genuinely has further scale curves, failure modes, and operational concerns worth naming, so claiming completeness is actually an incorrect statement about reality, not just a matter of how confident or humble it sounds. (A), (C), and (D) misrepresent or narrow this reasoning incorrectly.
