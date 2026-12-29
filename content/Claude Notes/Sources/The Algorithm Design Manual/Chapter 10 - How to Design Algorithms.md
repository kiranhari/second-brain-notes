---
title: "Chapter 10 — How to Design Algorithms"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 10
tags: [book-notes, algorithms, algorithm-design-manual]
status: done
---

# Chapter 10 — How to Design Algorithms

> [!cite] Source reference
> *The Algorithm Design Manual*, 2nd ed. — Steven S. Skiena. Chapter 10, "How to Design Algorithms," pp. 369–373. The closing chapter of Part I ("Practical Algorithm Design"), immediately before Part II's 75-problem catalog begins. Source: user's uploaded PDF (`The Algorithm Design Manual_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> This short wrap-up chapter doesn't teach a new algorithm — it hands you the actual checklist of questions (understand the problem → try brute force/simple heuristics → check the catalog → look for solvable special cases → match a design paradigm) that Skiena wants running in your head every time you face a new problem, and insists the discipline is to write down *why* an answer is "no" at each step, not just to ask the questions.

## Why this matters
Chapters 1–9 taught you the individual tools (induction, modeling, graph algorithms, dynamic programming, intractability, approximation). This chapter is the retrieval index for all of it — a sequenced checklist that tells you *when* to reach for which tool, and just as importantly, how to stay unstuck when you don't immediately know the answer. It is the chapter you're supposed to re-read, not once, but every time you sit down with a genuinely new problem — which is exactly why it's deliberately short and procedural rather than another worked example.

## Direct quotes from the source
> [!quote] On the nature of the task
> "Designing the right algorithm for a given application is a major creative act — that of taking a problem and pulling a solution out of the ether. The space of choices you can make in algorithm design is enormous, leaving you plenty of freedom to hang yourself."

> [!quote] On the discipline behind the checklist
> "The correct answer to 'Can I do it this way?' is never 'no,' but 'no, because. . ..' By clearly articulating your reasoning as to why something doesn't work, you can check whether you have glossed over a possibility that you didn't want to think hard enough about. It is amazing how often the reason you can't find a convincing explanation for something is because your conclusion is wrong."

> [!quote] On strategy vs. tactics
> "Strategy represents the quest for the big picture — the framework around which we construct our path to the goal. Tactics are used to win the minor battles we must fight along the way... An example of a strategic question is 'Can I model my application as a graph algorithm problem?' A tactical question might be, 'Should I use an adjacency list or adjacency matrix data structure to represent my graph?'"

> [!quote] On the Right Stuff
> "It concerned the radio transmissions from test pilots just before their planes crashed... Instead, the pilots ran through a list of what their possible actions could be. I've tried the flaps. I've checked the engine. Still got two wings. I've reset the —. They had 'the Right Stuff.' Because of this, they sometimes managed to miss the mountain."

## The chapter in full

This chapter has no sections or subheadings in the source — it is one continuous framing passage followed by a single numbered checklist (with lettered sub-questions). Walking through it in order:

**The framing.** Algorithm design is creative, not mechanical — Part I gave you the underlying techniques and Part II (the catalog) will tell you what's known about standard problems, but neither substitutes for a problem-solving *attitude*. That attitude is: keep asking "what if we do this?" and "why can't we do it this way?" rather than freezing when stuck. In group brainstorming, the valuable person keeps proposing approaches, not the one who shoots each down — because eventually one survives. Crucially, "no" is never a complete answer; it must come with a reason, written down in a log, because an unconvincing reason is often a sign the conclusion itself is wrong. The chapter also names the **strategy vs. tactics** distinction: strategy is the big-picture framing decision (e.g., "is this a graph problem?"); tactics are implementation-level choices (e.g., adjacency list vs. matrix) that only matter once the strategy is right. The chapter's own anecdote — test pilots in *The Right Stuff* working through a checklist instead of panicking — is the explicit model for why a procedural list, followed under pressure, beats freezing.

**The checklist itself, in order:**

1. **Do I really understand the problem?** — What is the input, exactly? What is the required output, exactly? Can I hand-construct a small instance and try solving it myself? How important is finding the *optimal* answer versus something close? How large are real instances (10? 1,000? 1,000,000)? How much time can the solution take (a second, a minute, a day)? How much implementation effort can I afford? Is this fundamentally a numerical, graph, geometric, string, or set problem — which framing is easiest?
2. **Can I find a simple algorithm or heuristic?** — Does brute force (search all subsets/arrangements, keep the best) solve it correctly, and can I argue why? Is it polynomial or exponential, and is my instance size small enough regardless? Is the problem even well-defined enough to have a correct answer? Separately: does repeatedly applying a simple rule (biggest first, smallest first, random first) work — and if so, on what kinds of inputs does it work well or badly, and can I show it always works, or find a counter-example (direct callback to Chapter 1's own discipline)?
3. **Is my problem in the catalog (Part II)?** — What's already known about it? Is there existing code? Did I actually look in the right place — browsed by picture, checked every plausible index keyword, searched the web and Google Scholar, checked the book's own companion site?
4. **Are there special cases I already know how to solve?** — Can I solve it efficiently by ignoring some input parameters, or setting some to trivial values (0 or 1)? Can I simplify until it becomes tractable — and if so, why can't that simplification generalize? Is my problem a special case of something broader already in the catalog?
5. **Which standard design paradigm fits?** — Can I sort the items and exploit that order? Can I split the problem in two (binary search, partitioning big/small or left/right) — divide-and-conquer? Do the inputs have a natural left-to-right order (string characters, permutation elements, tree leaves) that dynamic programming could exploit? Are operations (search, min/max) repeated often enough to warrant a data structure — a dictionary/hash table, or a heap/priority queue? Could random sampling, many random configurations plus pick-the-best, or directed randomness like simulated annealing help? Can it be phrased as a linear or integer program? Does it smell like satisfiability, TSP, or another NP-complete problem — i.e., should I check Garey & Johnson's NP-completeness list before sinking more effort into an efficient exact algorithm?

The chapter closes there in the extracted pages — pp. 369–373 is genuinely this short, deliberately: it's a checklist to return to, not a new topic to absorb once.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Strategy vs. tactics | Strategy = big-picture framing ("is this a graph problem?"); tactics = implementation detail (adjacency list vs. matrix) — get strategy right first |
| "No, because..." discipline | Never leave a rejected approach unexplained; write the reason down — an unconvincing reason often means the rejection itself was wrong |
| Checklist step 1 | Understand the problem: exact input/output, a hand-solvable small instance, how large, how fast, how optimal, how much effort, what kind of problem |
| Checklist step 2 | Try brute force (can you argue correctness? polynomial or exponential?) and simple greedy heuristics (on what inputs do they work or fail?) |
| Checklist step 3 | Check whether the problem is already in Part II's catalog, and whether you searched thoroughly enough to know |
| Checklist step 4 | Look for solvable special cases (trivial parameter values, ignored inputs) and ask why they can't generalize |
| Checklist step 5 | Match a standard paradigm: sorting, divide-and-conquer, dynamic programming, data structures, randomization, linear/integer programming, or recognizing NP-completeness |
| The Right Stuff anecdote | A procedural checklist, run calmly under pressure, is what separates "panic" from "working the problem" |

## Explain it simply (the Feynman test)
Imagine you're handed a weird new problem with no idea where to start. This chapter is Skiena's version of a pilot's pre-crash checklist: instead of freezing, you run through a fixed sequence of questions — what exactly am I being asked, have I tried the dumbest possible solution, has someone already solved this exact thing, can I cheat by simplifying, and does this look like a problem shape I already know a trick for? None of these questions require genius; they require discipline, and writing down *why* each "no" is a no, because a flimsy reason is often a sign you're giving up on an approach too early.

## First-principles breakdown

**Claim: a fixed, ordered checklist of questions beats ad hoc inspiration when facing a genuinely new algorithm-design problem.**
1. *Plain statement*: working through "do I understand the problem → have I tried the simple things → has someone solved this → are there easier special cases → which paradigm fits" in that order gets you unstuck more reliably than waiting for an idea to strike.
2. *Fundamentals it depends on*: most real design problems are not actually novel at the paradigm level — they're combinations or special cases of the small set of standard techniques covered in Part I (sorting, divide-and-conquer, dynamic programming, data structures, randomization, graph/geometric/string modeling) and the 75 problems cataloged in Part II; the checklist's order mirrors "cheapest-to-check things first" (understanding costs nothing; brute force costs little effort to at least state; the catalog may hand you the answer outright; special cases and paradigm-matching are where real design effort goes).
3. *Empirical vs. asserted*: the chapter itself doesn't prove this works — it's a distilled, experience-based heuristic from the author's own teaching, explicitly compared to a pilot's checklist rather than to any formal argument. It is asserted on authority/experience, not derived.
4. *Rebuild*: if you skip straight to step 5 (paradigm-matching) without doing steps 1–4, you risk solving the wrong problem well (because you never pinned down the actual input/output), or reinventing a known result (because you never checked the catalog), or missing an easy special case that would have made the "hard" version unnecessary.
5. *Hidden assumption / boundary*: the checklist assumes you already have Part I's technical vocabulary to recognize paradigms when you see them (step 5 is useless if you don't know what dynamic programming *is*) — which is exactly why this chapter is placed at the *end* of Part I rather than the beginning: it's a retrieval structure for knowledge you're assumed to already have, not a substitute for having it.

## Visual representation

```mermaid
flowchart TD
    A["New problem arrives"] --> B["1. Understand it:<br/>exact input/output, size,<br/>speed needs, optimal vs. close-enough"]
    B --> C["2. Try the simple things:<br/>brute force? simple greedy heuristic?<br/>can I argue correctness or find a counter-example?"]
    C --> D["3. Check the catalog (Part II):<br/>is this already a known, solved problem?"]
    D -->|"found it"| Z["Use/adapt the known result"]
    D -->|"not found, or not quite"| E["4. Look for solvable special cases:<br/>trivial parameters, ignored inputs,<br/>simplifications — why can't they generalize?"]
    E --> F["5. Match a design paradigm:<br/>sort? divide-and-conquer? DP?<br/>data structure? randomization?<br/>linear/integer program? NP-complete?"]
    F --> G["Design / adapt the algorithm"]
```

```mermaid
flowchart LR
    S["Strategic question<br/>(big picture)"] -->|"e.g. 'Can I model this<br/>as a graph problem?'"| T["Tactical question<br/>(implementation detail)"]
    T -->|"e.g. 'adjacency list<br/>or matrix?'"| U["Only worth optimizing<br/>once strategy is settled"]
```

## Real-world implementation guide
Since this chapter *is* a checklist rather than an algorithm, the "implementation" is simply using it as a literal pre-flight sequence the next time you face a genuinely new problem (at work, in an interview, or in your own projects):
1. Before writing any code, answer step 1's questions out loud or in a doc: exact input/output shape, realistic instance size, speed requirement, and whether optimal-vs-close-enough actually matters for this use case.
2. State a brute-force baseline explicitly, even if you never ship it — it tells you the correct answer on small cases (useful for testing) and gives you a concrete "why is this too slow" to measure any real solution against.
3. Before designing anything novel, spend five minutes actually checking whether this is a named, cataloged problem (search terms, not just intuition) — the chapter's own nagging question ("did I look in the right place?") is aimed at people who gave up on searching too early.
4. If stuck, deliberately simplify: drop a constraint, fix a parameter to 0/1, and ask whether the simplified version is tractable — then ask specifically *why* the simplification can't be undone, rather than assuming it can't.
5. When you reject an approach, write the "because" — not just "DP won't work here" but the specific structural reason, since articulating it often reveals the rejection was wrong (or reveals exactly what would need to change to make it right).

Checklist for this week:
- [ ] The next time you're stuck on a real design problem, run it through all five checklist steps in order before searching for a solution ad hoc, and note which step actually unstuck you.
- [ ] Pick one approach you've previously waved away with an unexamined "that won't work" and write down the actual "because" — check whether the reason holds up.

## What the source doesn't tell you — community perspective
- **Later editions reframe this chapter around four named paradigms rather than the same prose checklist.** The 3rd edition (2020, Springer, chapter renumbered as Ch. 13) restructures the same closing material; independent course material built on the book (e.g. NTNU's IDATA2302) distills "How to Design Algorithms" down to four named ideas — **brute force** ("try everything... always correct, easy to write, a baseline"), **divide-and-conquer** ("split the problem... binary search, merge sort, quicksort"), **greedy** ("make the best move now... only correct if the best move now leads to the best result in the end, which has to be proved for each problem"), and **randomize** ("pick a move at random... quicksort picks its pivot at random, so no input is systematically bad for it") — which is a cleaner, more teachable restatement of this chapter's step 2 and step 5 than the book's own prose. ([NTNU IDATA2302, "How to Design Algorithms?"](https://franckc.folk.ntnu.no/idata2302/2026/design/index.html))
- **Independent course slides built directly on this chapter preserve its exact checklist structure**, confirming the specification → requirements → strategy → brute force → heuristic → catalog-lookup sequence is the chapter's actual intended teaching shape, not an artifact of this extraction (useful cross-check given the PDF text here came from imperfect OCR/extraction). ([Hobart and William Smith Colleges CS327, "06-wrapup.odp" / "0505-howtodesignalgs.pdf"](https://math.hws.edu/bridgeman/courses/327/s25/inclass/0505-howtodesignalgs.pdf))
- **The greedy step's own warning ("only correct if... proved for each problem") is the book's Chapter 1 lesson resurfacing here** — this chapter never re-derives it, it just assumes you remember nearest-neighbor and earliest-job-first from Chapter 1 when step 2 asks "on what inputs does this heuristic work badly?"

## Deeper commentary — how this applies to your setup specifically
The single most transferable habit here isn't any item on the checklist — it's the "no, because..." discipline. It generalizes far outside algorithm design: any time you reject an approach (a library, a design, a plan) without articulating the specific reason, you're trusting an unexamined intuition that might be wrong. Pairing that with the strategy/tactics distinction is also worth carrying forward in any sufficiently large project: before debating implementation details, check whether the big-picture framing question has actually been settled — most unproductive arguments are tactics arguments happening before a strategy decision has been made.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] The next time you face a new problem, literally answer checklist step 1 (exact input/output, instance size, speed need, optimal-vs-close-enough) before writing any code.
- [ ] State a brute-force baseline explicitly, even unshipped, as both a correctness oracle on small cases and a "too slow by how much" yardstick.
- [ ] Before designing something novel, spend real effort checking whether the problem is already known/cataloged — don't let "I didn't find it in 30 seconds" count as "it doesn't exist."
- [ ] When you reject an approach, write down the specific "because" — treat an unconvincing reason as a signal to re-examine the rejection, not just restate it more confidently.
- [ ] Separate strategy decisions (big-picture framing) from tactics decisions (implementation detail) explicitly, and settle strategy first.

## Questions / things to decide for your own vault
- Do you want this chapter's 5-step checklist cross-linked directly from each of Chapters 2–9's notes (e.g., "this is what step 5's dynamic-programming branch refers to"), given it's explicitly meant to be the retrieval index for all of Part I?
- Since Part II (the catalog) is this chapter's step 3 ("is my problem in the catalog?") — do you want the planned MOC to foreground a searchable table of the catalog's 75 problems once that's built, specifically to make this chapter's checklist actually actionable in your vault?

## Practice
- Exercises: [[Chapter 10 - Exercises]] · Answers: [[Chapter 10 - Exercises - Answers]]
- Quiz: [[Chapter 10 - Quiz]] · Answers: [[Chapter 10 - Quiz - Answers]]
- First-principles assignments: [[Chapter 10 - First-Principles Assignments]] · Answers: [[Chapter 10 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithm-design-manual/ch10` — see [[The Algorithm Design Manual - Flashcards]]

## Video
- [Skiena's Algorithm Design / Analysis of Algorithms lecture videos (Stony Brook CSE 373, 2016 & 2020)](https://www3.cs.stonybrook.edu/~skiena/373/videos/) — the "How to Design Algorithms" / wrap-up topic is covered alongside the course's full lecture set, taught by the book's own author.

## Sources (external, beyond the original material)
- ["How to Design Algorithms?" (NTNU IDATA2302 course notes)](https://franckc.folk.ntnu.no/idata2302/2026/design/index.html) — a modern course's distillation of this chapter into four named paradigms (brute force, divide-and-conquer, greedy, randomize).
- [Hobart and William Smith Colleges CS327 wrap-up slides, "0505-howtodesignalgs.pdf"](https://math.hws.edu/bridgeman/courses/327/s25/inclass/0505-howtodesignalgs.pdf) — independent course slides built directly on this chapter's checklist, confirming its structure.
- [Springer: "How to Design Algorithms" (3rd ed., Ch. 13)](https://link.springer.com/10.1007/978-3-030-54256-6_13) — the later-edition version of this same chapter.

## Footnotes
The extracted source pages for this chapter cite no new external references of their own (no "Chapter Notes" section follows this chapter in the book — it leads directly into the Part II catalog). The chapter does reference, in passing, Garey & Johnson's NP-completeness problem list (covered fully in Chapter 9's own footnotes) and Wolfe's *The Right Stuff* ([Wol79]) as the inspiration for the checklist's framing anecdote.

## Claude's pick — what I'd flag as most important
- The **"no, because..." discipline** is the one habit from this chapter worth applying far outside algorithms — an unconvincing reason for rejecting an approach is itself a signal worth investigating.
- The **strategy vs. tactics distinction** is a cheap, reusable filter for any stuck discussion: check whether you're arguing tactics before strategy is actually settled.
- The **checklist's ordering** (understand → try simple things → check the catalog → find special cases → match a paradigm) is worth internalizing as a literal sequence, not just a vibe — it's deliberately cheapest-effort-first.

## Related
- Previous: [[Chapter 9 - Intractable Problems and Approximation Algorithms]]
- Next: Part II catalog (reference notes, not full chapters — see MOC)
- MOC: [[The Algorithm Design Manual - MOC]] (not yet built)
