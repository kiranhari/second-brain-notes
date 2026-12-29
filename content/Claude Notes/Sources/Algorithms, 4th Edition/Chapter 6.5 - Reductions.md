---
title: "Chapter 6.5 — Reductions"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 6.5
tags: [book-notes, algorithms, context, theory]
status: done
---

# Chapter 6.5 — Reductions

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 6 "Context," "Reduction," pp. 903–909. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> A problem "reduces to" another when you can solve it by transforming it into an instance of the other problem and reusing an existing solution — and sorting, shortest paths, maxflow, and (above all) linear programming form a hierarchy of increasingly powerful "problem-solving models" that an enormous range of seemingly unrelated problems reduce to.

## Why this matters
This section formalizes something the book has been doing implicitly throughout: reusing a general-purpose algorithm to solve a problem that doesn't superficially look like the one that algorithm was designed for. Recognizing when your problem reduces to a known, efficiently-solvable model is one of the highest-leverage skills in applied algorithm design — it can turn a problem you have no idea how to solve directly into one with decades of engineering already behind its solution.

## Direct quotes from the source
> [!quote] On the core definition
> "We say that a problem A reduces to another problem B if we can use an algorithm that solves B to develop an algorithm that solves A... when you use a library method to solve a problem, you are reducing your problem to the one solved by the library method."

> [!quote] On what makes a problem-solving model valuable
> "Sorting is valuable for three reasons: It is useful in its own right. We have efficient algorithms for solving it. Many problems reduce to it. Generally, we refer to a problem with these properties as a problem-solving model."

> [!quote] On the risk of over-relying on one model
> "One pitfall in focusing on problem-solving models is known as Maslow's hammer... If all you have is a hammer, everything seems to be a nail... we may use them... to solve every problem that comes along, depriving ourselves of the opportunity to discover better algorithms to solve the problem, or even new problem-solving models."

> [!quote] On linear programming's special status
> "In a very real sense, linear programming is the parent of problem-solving models, since so many problems reduce to it... If you can model your problem as a linear programming problem, you are likely to be able to solve it."

## The chapter in full (so you never need to go back to the source)

### 1. The core definition
**Problem A reduces to problem B** if an algorithm solving B can be used to build an algorithm solving A. Concretely, this means three steps: (1) transform an instance of A into an instance of B, (2) solve that instance of B, (3) transform B's solution back into a solution for A. If all three steps are efficient, solving A efficiently reduces to having an efficient algorithm for B. This is exactly what happens every time application code calls a library function — your problem reduces to whatever the library solves.

### 2. Problems reducing to sorting (Proposition H)
Revisiting Chapter 2's examples: finding the median, counting distinct values, and scheduling to minimize average completion time all reduce to sorting. The book flags an important nuance: reduction can cost more than a direct solution (finding the median directly is linear-time, but reducing to sorting costs linearithmic time) — the extra cost is often an acceptable price for reusing an already-correct, already-optimized implementation.

### 3. Problems reducing to shortest paths (Proposition I)
From Section 4.4: single-source shortest paths in undirected graphs with nonnegative weights, parallel precedence-constrained scheduling, and arbitrage detection in currency-conversion tables all reduce to shortest paths in weighted digraphs — despite looking entirely unrelated to "find a short path" on the surface.

### 4. Problems reducing to maxflow (Proposition J)
Job placement (maximum bipartite matching), product distribution, and network reliability all reduce to maxflow. The book works through the **bipartite matching reduction** in detail: given students and companies with mutual-interest edges, add a source connected to all students and a sink connected to all companies from all companies, give every edge capacity 1, and solve maxflow. Any integer maxflow solution (guaranteed integral per the integrality property, [[Chapter 6.4 - Network-Flow Algorithms]]) directly gives a maximum matching — because capacity-1 edges force each vertex to carry at most one unit of flow, which corresponds exactly to being matched at most once, and no matching could have more edges without implying a larger flow than the maxflow algorithm found (a direct contradiction). This reduction runs in time proportional to `VE`, since each augmenting path saturates one source edge and one sink edge, both capacity 1, giving at most `V` augmenting paths total.

### 5. Linear programming: the "parent" model
**Linear programming (LP)**: given M linear inequalities/equations over N variables and a linear objective function, find variable values maximizing the objective (or report infeasibility). The book proves **Proposition K** — maxflow and shortest paths both reduce to LP — by directly translating a flow network into an LP instance: one variable per edge (the edge's flow), two inequalities per edge (`0 ≤ flow ≤ capacity`), and one equation per non-source/sink vertex (local equilibrium). LP is specifically singled out as needing no "useful in its own right" justification in its problem-solving-model credentials, because so many problems reduce to it that this property alone secures its importance. Reduction's transitivity means everything reducing to shortest paths or maxflow automatically also reduces to LP. Classic LP solvers: **simplex** (Dantzig, 1940s — not difficult to understand, though a full implementation is beyond this book's scope) and the **ellipsoid algorithm** (Khachian, 1979), which led to modern interior-point methods — both still central to industrial-scale optimization today.

### 6. The boundary: what doesn't reduce to linear programming
The book poses **load balancing** (schedule jobs on two identical processors to minimize total completion time) as an example problem that does *not* reduce to LP — motivating the question of whether an even more general, still-efficiently-solvable model exists, which leads directly into [[Chapter 6.6 - Intractability]]'s discussion of P, NP, and NP-completeness.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Reduction | A reduces to B if an algorithm for B can be used (via transform-solve-transform-back) to solve A |
| Problem-solving model | A problem that is useful in its own right, has efficient algorithms, and many other problems reduce to it |
| Maslow's hammer | The risk of over-applying one familiar model/tool to every problem, at the cost of missing better-fitting solutions |
| Sorting / shortest paths / maxflow | Three problem-solving models the book builds up through, each with many real reductions |
| Bipartite matching → maxflow | Add source→students (cap 1), students→companies (existing edges), companies→sink (cap 1); maxflow = max matching |
| Linear programming | The "parent" model — shortest paths and maxflow (and therefore everything that reduces to them) reduce to LP |
| Simplex / ellipsoid algorithms | Classic efficient LP solvers (Dantzig 1940s; Khachian 1979, leading to interior-point methods) |
| Load balancing | An example problem that does *not* reduce to LP — motivating the search for even more general models |

## Explain it simply (the Feynman test)
Imagine you've built an incredibly good hammer (sorting, or shortest paths, or maxflow) and you've spent years making it faster and more reliable. Reduction is the realization that a surprising number of totally different-looking jobs — screwing in a bolt, cracking a nut, leveling a shelf — can actually be done with your hammer if you just build the right adapter first. The adapter (the "transform into an instance of B" step) might take a little extra effort, but it means you never have to invent a brand-new tool from scratch for each new job. Linear programming is like discovering a universal adapter kit that fits almost every tool you've ever built — which is why it's treated as the "parent" of all the problem-solving models in this chapter.

## First-principles breakdown
**Claim: a problem that "looks nothing like" sorting/shortest-paths/maxflow can still reduce to one of them.**
1. *Plain statement*: two problems can look completely different on the surface (bipartite matching vs. oil flowing through pipes) while being, underneath, exactly the same mathematical structure in disguise.
2. *Fundamentals it depends on*: a reduction only needs three ingredients — a way to translate any instance of your problem into an instance of the target problem, a solver for the target problem, and a way to translate the target's answer back. None of these ingredients requires the two problems to "feel" similar.
3. *Ground truth*: the maxflow-mincut theorem and the integrality property ([[Chapter 6.4 - Network-Flow Algorithms]]) are what actually make the bipartite-matching reduction work — specifically, that an integer-capacity network always has an integer maxflow, so the flow found translates cleanly back into a valid matching with no fractional "half-matches" to worry about.
4. *Rebuild*: because the reduction's correctness rests on a general theorem (not a coincidence specific to one example), the same translate-solve-translate-back pattern generalizes to the whole class of problems sharing that same underlying structure — which is exactly why Proposition J lists multiple, seemingly-unrelated problems (job placement, product distribution, network reliability) all reducing to the same target.
5. *Boundary*: a reduction is only useful if the transformation steps themselves are efficient — a reduction that requires exponential-time preprocessing to set up the target instance defeats the purpose, even if the target problem itself is efficiently solvable. This is why later, in intractability theory, *poly-time* reduction specifically (not just "any" reduction) becomes the formal tool of choice.

## Visual representation

```mermaid
flowchart TD
    Sort["Sorting"] -->|"problems reduce to it"| SortApps["Median, distinct values,\nscheduling to minimize completion time"]
    SP["Shortest paths"] -->|"problems reduce to it"| SPApps["Undirected shortest paths,\nparallel scheduling, arbitrage"]
    MF["Maxflow"] -->|"problems reduce to it"| MFApps["Bipartite matching,\nproduct distribution,\nnetwork reliability"]
    SP -->|"reduces to"| LP["Linear programming"]
    MF -->|"reduces to"| LP
    LP -->|"'parent' of problem-solving models"| Everything["Virtually every\noptimization problem"]
```

```mermaid
flowchart LR
    Students(("students")) --> S((source))
    S -.->|"cap 1 each"| St1[Student A]
    S -.->|"cap 1 each"| St2[Student B]
    St1 -->|"existing interview edges"| C1[Company X]
    St2 -->|"existing interview edges"| C2[Company Y]
    C1 -.->|"cap 1 each"| Sink((sink))
    C2 -.->|"cap 1 each"| Sink
```

## Worked example — built directly in your vault
This section is conceptual by design (the book itself presents reductions as proofs and translations, not runnable client programs) — no separate runnable Java example was built, since the actual mechanics of maxflow were already verified directly in [[Chapter 6.4 - Network-Flow Algorithms]]'s `FordFulkerson.java`. To make the bipartite-matching reduction concrete without duplicating that work, trace through it by hand: take the book's own `tinyFN.txt`-style network structure and reinterpret vertices 1–2 as "students," 3–4 as "companies" — adding a capacity-1 edge from source to each student and from each company to sink reduces the matching problem to exactly the maxflow computation already verified working in that unit.

## Real-world implementation guide
1. Before implementing a bespoke algorithm for a new problem, explicitly ask whether it resembles sorting, shortest paths, maxflow, or (if those don't fit) linear programming — a surprising fraction of "novel-seeming" business problems (resource allocation, scheduling, matching) reduce cleanly to one of these.
2. Modern LP solvers (e.g., Google OR-Tools, Gurobi, CPLEX, the open-source `scipy.optimize.linprog`) are production-grade and handle problems with millions of variables — reducing your problem to LP and calling one of these is almost always more practical than hand-rolling a specialized algorithm.
3. Watch for Maslow's hammer in your own habits: if you find yourself forcing every new problem into the same familiar model (e.g., always reaching for a greedy heuristic, or always reaching for a specific library), periodically check whether a cleaner, more directly-fitting algorithm exists instead.

Checklist:
- [ ] When facing a new optimization or matching problem, explicitly check whether it reduces to a model you already have an efficient solver for, before designing something from scratch.
- [ ] If modeling a problem as an LP, check whether a production LP/MIP solver (OR-Tools, Gurobi, CPLEX) is available before writing your own simplex implementation.

## What the source doesn't tell you — community perspective (2024–2025)
- **Modern combinatorial optimization has moved substantially toward mixed-integer programming (MIP) solvers** (which combine LP relaxations with branch-and-bound over integer variables) as the default industrial tool for the kinds of scheduling and matching problems this section discusses — commercial solvers like Gurobi and CPLEX, and open-source ones like HiGHS and OR-Tools, are now standard infrastructure in logistics, airline scheduling, and operations research roles.
- **The "many problems reduce to LP" idea has a modern machine-learning counterpart**: a comparable dynamic exists in deep learning, where "reduce your problem to a differentiable loss function and gradient descent" plays a structurally similar "parent problem-solving model" role for a huge swath of modern applications, decades after this book's maxflow/LP framing — worth recognizing as the same underlying pattern (find the universal-enough model, then specialize to it) recurring in a very different domain.
- **Reduction-based NP-hardness proofs (expanded in [[Chapter 6.6 - Intractability]]) remain the standard way new problems are classified** — thousands of new NP-completeness results are still published yearly across computational biology, game theory, and other fields, using exactly the poly-time reduction technique this section introduces.

## Deeper commentary — how this applies to your setup specifically
The instinct this section teaches — "can I reduce this unfamiliar problem to something I already know how to solve well?" — is one of the most transferable habits in all of software engineering, far beyond algorithms specifically: recognizing that a gnarly business requirement is "secretly" a graph problem, a constraint-satisfaction problem, or a matching problem, and then reaching for an existing, well-tested solver rather than hand-rolling bespoke logic, routinely saves enormous engineering effort.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before building a bespoke algorithm, ask whether the problem reduces to sorting, shortest paths, maxflow, or linear programming.
- [ ] Remember the bipartite-matching-to-maxflow reduction as a concrete, memorable template for "add a source/sink with capacity-1 edges" style reductions.
- [ ] Recognize Maslow's hammer in your own habits — periodically double-check that your default go-to model/tool is actually the best fit, not just the most familiar.
- [ ] Know that reduction is transitive — anything reducing to shortest paths or maxflow also automatically reduces to linear programming.

## Questions / things to decide for your own vault
- Do you want a dedicated note comparing this section's LP framing to modern MIP solvers (Gurobi, OR-Tools, HiGHS), given how central they've become to real-world operations research since this book's 2011-era edition?

## Practice
- Exercises: [[Chapter 6.5 - Exercises]] · Answers: [[Chapter 6.5 - Exercises - Answers]]
- Quiz: [[Chapter 6.5 - Quiz]] · Answers: [[Chapter 6.5 - Quiz - Answers]]
- First-principles assignments: [[Chapter 6.5 - First-Principles Assignments]] · Answers: [[Chapter 6.5 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithms-4e/ch6-5` — see [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
- General, widely known facts about modern MIP solvers (Gurobi, OR-Tools, HiGHS) and the structural analogy to deep learning as a "parent problem-solving model" are referenced above as background context rather than from a single specific citation.

## Footnotes
No numbered endnotes in the book's own back matter correspond specifically to this section.

## Claude's pick — what I'd flag as most important
- The bipartite-matching-to-maxflow reduction is the single most useful concrete template in this section — it's a pattern (source/sink with unit-capacity edges) that recurs constantly in real scheduling and allocation problems.
- Maslow's hammer is a genuinely important meta-lesson: the whole chapter is simultaneously teaching powerful models *and* warning against over-applying them, which is a rare and valuable kind of intellectual honesty for a textbook to include.

## Related
- Previous: [[Chapter 6.4 - Network-Flow Algorithms]]
- Next: [[Chapter 6.6 - Intractability]]
- MOC: [[Algorithms, 4th Edition - MOC]]
