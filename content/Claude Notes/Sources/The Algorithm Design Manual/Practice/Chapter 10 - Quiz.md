---
title: "Chapter 10 — Quiz"
tags: [book-notes, algorithm-design-manual, quiz]
---

# Chapter 10 — Quiz
Unit note: [[Chapter 10 - How to Design Algorithms]] · Answers: [[Chapter 10 - Quiz - Answers]]

## Medium

**M1.** What does the chapter say is the correct answer to "Can I do it this way?" when an approach is rejected?
A. "No" is sufficient on its own
B. "No, because..." — the reason must be articulated and written down
C. "Maybe" — rejections should always be left open
D. "Yes" — the chapter says you should never reject an approach

**M2.** What distinguishes a "strategic" question from a "tactical" question in the chapter's framing?
A. Strategic questions are harder than tactical ones
B. Strategic questions concern the big-picture framing (e.g., "is this a graph problem?"); tactical questions concern implementation detail (e.g., data structure choice) that only matters once strategy is settled
C. Tactical questions must always be answered first
D. There is no real difference — the terms are used interchangeably

**M3.** According to checklist step 3, before concluding your problem isn't in the catalog, what should you check?
A. Whether you browsed all pictures, checked all plausible index keywords, and searched the web/Google Scholar and the book's companion site
B. Whether the problem has at least 1,000,000 instances
C. Whether a brute-force solution already exists
D. Nothing — the catalog only covers problems explicitly named in Chapter 1

## Hard

**H1.** Checklist step 4 asks about "special cases I already know how to solve." What follow-up question does the chapter attach to finding such a special case?
A. None — finding a special case ends the process
B. Why can't this special-case algorithm be generalized to a wider class of inputs?
C. Whether the special case is NP-complete
D. Whether the special case can be solved with brute force instead

**H2.** The chapter's "Right Stuff" anecdote about test pilots is used to illustrate what point?
A. That panic is an unavoidable part of algorithm design
B. That a procedural checklist, worked through calmly under pressure, is what lets you avoid "crashing" (freezing up) when facing a new problem
C. That pilots and algorithm designers have identical training
D. That checklists are only useful in emergencies, not everyday design work

## Very Hard

**V1.** Checklist step 2 asks both "will brute force work" and "can a simple heuristic (biggest/smallest/random first) work." What earlier chapter's lesson is this second sub-question implicitly invoking, and why?
A. Chapter 9's NP-completeness reductions — because all heuristics are approximation algorithms
B. Chapter 1's counter-example discipline — because step 2 explicitly asks on what inputs the heuristic works badly, which only has a real answer if you've hunted for a counter-example rather than assumed correctness
C. Chapter 5's graph traversal — because heuristics are a form of graph search
D. No earlier chapter — this is a wholly new idea introduced in Chapter 10

**V2.** Why does this chapter arrive at the *end* of Part I rather than the beginning of the book?
A. Because it's the longest and most technical chapter, requiring all prior material as prerequisite
B. Because the checklist is a retrieval structure for the techniques taught in Chapters 1–9 (sorting, divide-and-conquer, dynamic programming, data structures, graph/geometric modeling, intractability) — step 5's paradigm-matching is meaningless without already knowing what those paradigms are
C. Because the publisher required all "summary" chapters to be placed last
D. Because it introduces NP-completeness for the first time
