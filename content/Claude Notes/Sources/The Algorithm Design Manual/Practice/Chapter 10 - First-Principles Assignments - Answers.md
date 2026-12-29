---
title: "Chapter 10 — First-Principles Assignments — Answers"
tags: [book-notes, algorithm-design-manual, first-principles, answers]
---

# Chapter 10 — First-Principles Assignments — Answers
Unit note: [[Chapter 10 - How to Design Algorithms]] · Assignments: [[Chapter 10 - First-Principles Assignments]]

**1. A fixed, ordered checklist beats ad hoc inspiration when facing a new design problem.**

- *Plain restatement*: if you don't know where to start, running through a short list of standard questions in a fixed order gets you further than sitting and waiting for a clever idea, because most of those questions are cheap to answer and each one narrows the problem before you spend real effort.
- *Assumption it depends on*: that most new problems you'll actually face aren't truly novel at the paradigm level — they're combinations, special cases, or disguised versions of the small set of standard techniques (sorting, divide-and-conquer, DP, data structures, randomization, graph/geometric/string modeling) and the 75 cataloged problems in Part II. If a problem were genuinely unlike anything previously solved, the checklist's later steps (3: check the catalog, 5: match a paradigm) would have nothing to offer.
- *Ground truth*: algorithm design problems have enormous surface variety but a comparatively small number of underlying structural shapes — this is exactly why Part II can catalog "only" 75 problems and still cover most of what practitioners encounter. The checklist's order (understand first, since it's free; brute force next, since stating it costs little; catalog-check next, since it might hand you the whole answer; special cases and paradigm-matching last, since that's where real design effort is needed) reflects "resolve the cheap possibilities before spending on the expensive one."
- *Rebuild*: skipping to step 5 without steps 1–4 risks three distinct failures simultaneously — solving the wrong problem well (because you never pinned down exact input/output in step 1), reinventing a known, possibly better-understood result (because you skipped the catalog check in step 3), and missing an easy special case that would have made the general "hard" version of the problem unnecessary (step 4). None of these failures show up as an error message — they show up as wasted effort discovered much later.
- *Boundary case*: the checklist serves you poorly for genuinely unprecedented problems with no useful decomposition into known structure (rare, but they exist, e.g. some open problems in theoretical CS) — there, step 3's catalog check and step 5's paradigm-matching will both come up empty, and the "checklist" degenerates into just step 1 (understand deeply) plus actual research. The chapter implicitly concedes this: it says experience with the techniques determines how far the checklist can take you, not that the checklist guarantees an answer.
