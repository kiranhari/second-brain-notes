---
title: "Chapter 10 — Greedy Algorithms"
book: "[[Grokking Algorithms - MOC|Grokking Algorithms]]"
chapter: 10
tags: [book-notes, algorithms, python, greedy-algorithms, np-complete, approximation]
status: done
---

# Chapter 10 — Greedy Algorithms

> [!cite] Source reference
> *Grokking Algorithms*, 2nd Edition — Aditya Y. Bhargava. Chapter 10, "Greedy Algorithms" (pp. 191–202 of the chapter / PDF pages 216–227), covering "The classroom scheduling problem," "The knapsack problem," and "The set-covering problem." Source: user's uploaded PDF (`Grokking Algorithms, Second_ (Z-Library).pdf`). Brief cross-check of Appendix B, "NP-hard problems" (PDF pages 292–301), used only for context on NP/NP-hard/NP-complete terminology this chapter references but doesn't fully define.

> [!summary] One-line takeaway
> A greedy algorithm picks the locally best choice at every single step and hopes that adds up to a globally optimal answer — which happens to be exactly true for classroom scheduling, false (but "good enough") for the knapsack problem, and the only practical option at all for NP-hard problems like set-covering, where exact brute force is O(2ⁿ).

## Why this matters
This chapter is the book's pivot from "algorithms that are provably optimal and fast" (everything through chapter 9) to "algorithms for problems that may not have a fast exact solution at all." It introduces greedy algorithms as a *strategy* rather than one specific technique, then immediately shows the strategy's two faces: sometimes it's provably exact (classroom scheduling), sometimes it's merely a useful approximation (knapsack, set-covering). The set-covering example is the chapter's real payload — it's the first time the book treats "we cannot solve this exactly in a reasonable time, so settle for pretty good, fast" as the correct engineering answer rather than a failure, a framing that recurs throughout real-world systems work (scheduling, resource allocation, compression, routing).

## Direct quotes from the source
> [!quote] On what a greedy algorithm is
> "A greedy algorithm is simple: at each step, pick the optimal move. In this case, each time you pick a class, you pick the class that ends the soonest. In technical terms, at each step, you pick the locally optimal solution, and in the end, you're left with the globally optimal solution."

> [!quote] On the knapsack problem's greedy failure
> "Except this time, it doesn't work! ... Clearly, the greedy strategy doesn't give you the optimal solution here. Sometimes, it gives poor results. But sometimes, it can get you close."

> [!quote] On why greedy approximation is the right tool
> "Here's the takeaway from this second example: sometimes perfect is the enemy of good. Sometimes all you need is an algorithm that solves the problem pretty well. And that's where greedy algorithms shine because they're simple to write and get results that are often good enough."

> [!quote] On the set-covering problem's brute-force cost
> "List every possible subset of stations. This is called the power set. There are 2ⁿ possible subsets... The problem is that it takes a long time to calculate every possible subset of stations. It takes O(2ⁿ) time... There's no known algorithm that solves it fast enough!"

> [!quote] On approximation algorithms, defined
> "This is called an approximation algorithm. When calculating the exact solution will take too much time, an approximation algorithm will work. Approximation algorithms are judged by: How fast they are; How close they are to the optimal solution."

## The chapter in full (so you never need to go back to the source)

### 1. What a greedy algorithm is, as a general strategy
The chapter opens by naming the strategy before giving any example: at every single step of solving a problem, a greedy algorithm picks whatever choice looks best *right now* — the **locally optimal** choice — without reconsidering it later, in the hope that chaining locally optimal choices together produces a **globally optimal** solution for the whole problem. This is deliberately framed as "so easy it might surprise you" and "too obvious, so it must be wrong" — the chapter's own acknowledgment that readers' first instinct is to distrust how simple greedy algorithms are to write. The three worked examples that follow are chosen specifically to show that this simple strategy is sometimes exactly right, sometimes only approximately right, and in one case (set-covering) the *only* practical option at all.

### 2. The classroom scheduling problem — greedy that happens to be optimal
The setup: one classroom, a list of candidate classes with start/end times, several of which overlap, and the goal of scheduling the **maximum number of non-overlapping classes** in that single room. The greedy algorithm: (1) pick the class that **ends the soonest** — that's the first class scheduled; (2) among all remaining classes that start *after* the one just picked ends, again pick whichever one ends soonest; (3) repeat until no more classes can be added.

The book's own worked trace, using Art/English/Math/CS/Music (see the timeline figure below): **Art** ends soonest (10:00 a.m.), so it's picked first. English is immediately ruled out because it overlaps Art, but **Math** starts after 10:00 and ends soonest among what's left, so it's picked second. CS overlaps Math and is ruled out, but **Music** works and is picked third. Final schedule: Art, Math, Music — three classes, out of five candidates, with zero overlaps.

The chapter is explicit that this one **does** produce the actual global optimum, not merely something close to it: "at each step, you pick the locally optimal solution, and in the end, you're left with the globally optimal solution." (The book doesn't walk through *why* this particular greedy rule is provably optimal — the mechanical reason, sometimes called the "interval scheduling" exchange argument, is: picking the earliest-ending class always leaves at least as much remaining room for future classes as any other valid first pick could, so you never lose anything by choosing it first. This note's own First-principles breakdown below unpacks that argument in more depth than the book does.)

### 3. The knapsack problem — greedy that looks right but isn't
The setup is reframed as a "greedy thief" with a knapsack that holds 35 pounds, standing in front of several items of different weight and dollar value, trying to **maximize total value** of what fits. The proposed greedy strategy, by direct analogy to classroom scheduling: (1) pick the single most expensive item that still fits; (2) pick the next most expensive item that still fits; repeat.

The book's own counter-example (three items: a stereo system, a laptop, and a guitar, with the stereo being the single most expensive item) shows this rule failing concretely: greedily grabbing the stereo first (because it's the priciest single item) fills the entire 35-pound capacity, leaving **no room for anything else** — total value **$3,000**. But picking the laptop and the guitar together instead would have fit in the same 35 pounds and yielded **$3,500** — strictly more value, using the *same* capacity. The greedy "biggest single item first" rule is provably not optimal here because it never considers *combinations* of smaller, individually-less-valuable items that together beat one large item on value-per-pound.

The chapter's framing of this result is deliberately upbeat rather than treating it as a dead end: "sometimes perfect is the enemy of good... that's where greedy algorithms shine because they're simple to write and get results that are often good enough." It explicitly defers the *exact* solution to chapter 11, naming **dynamic programming** as the technique that actually solves knapsack optimally (by considering combinations systematically, rather than greedily locking in one choice at a time and never revisiting it).

Two chapter-ending exercises extend this same tension to new scenarios without giving answers: packing moving-truck boxes to maximize used space (10.1), and picking which European sightseeing items to prioritize within a 7-day trip to maximize total "want to see" points (10.2) — both explicitly asking the reader to propose a greedy strategy and judge for themselves whether it would actually be optimal.

### 4. The set-covering problem — where brute force is infeasible and greedy is necessary, not just convenient
The setup: a radio show wants to reach listeners in all 50 US states, choosing which stations to broadcast on while **minimizing the number of stations used** (each station costs money, and stations' coverage areas overlap). Framed as a decision: which smallest subset of available stations covers every state that needs covering?

The *exact* approach the book walks through first, specifically to show why it's a bad idea: list **every possible subset** of the available stations (this is called the **power set** — illustrated in the book's own figure of "SET #1," "SET #8," ..., "SET #500" as different subsets of station names), then pick whichever subset is both (a) a full cover and (b) has the fewest stations. For *n* stations there are **2ⁿ** possible subsets, so this exact method costs **O(2ⁿ)** — "possible to do if you have a small set of 5 to 10 stations," but the book is explicit that this blows up catastrophically as the number of candidate stations grows (it gives a "suppose you can calculate 10 subsets per second" framing to make the blow-up concrete without printing exact minutes/hours/years). **"There's no known algorithm that solves it fast enough!"**

The fix — a **greedy approximation algorithm**, not an exact one: (1) pick whichever station covers the most states that **haven't been covered yet** (it's fine if that station also re-covers some already-covered states — only the *new* coverage counts for this comparison); (2) repeat until every state is covered. The chapter names this precisely as an **approximation algorithm**: "when calculating the exact solution will take too much time, an approximation algorithm will work," judged on two axes — **how fast it runs** and **how close it lands to the true optimum**. Greedy algorithms are specifically well-suited to this role because their simplicity (as a strategy) tends to translate directly into speed: this particular greedy set-covering algorithm runs in **O(n²)** time, where *n* is the number of stations — astronomically better than O(2ⁿ) for anything but a tiny *n*.

### 5. The set-covering problem's full Python implementation, built incrementally
The book's own worked code, using a deliberately small subset of 8 western US states and 5 stations to keep the example hand-traceable:
```python
states_needed = set(["mt", "wa", "or", "id", "nv", "ut", "ca", "az"])

stations = {}
stations["kone"] = set(["id", "nv", "ut"])
stations["ktwo"] = set(["wa", "id", "mt"])
stations["kthree"] = set(["or", "nv", "ca"])
stations["kfour"] = set(["nv", "ut"])
stations["kfive"] = set(["ca", "az"])

final_stations = set()
```
`states_needed` is built from a plain list converted to a `set` specifically *because* sets automatically drop duplicates (the book's own aside: `set([1, 2, 2, 3, 3, 3])` becomes `set([1, 2, 3])`) — every state only needs to be "needed" once, never counted twice. `stations` is a `dict` mapping each station's name to the `set` of states it covers, again deliberately using sets (not lists) for every value, because the algorithm's core operation is a **set intersection**.

The loop body, built up piece by piece in the book: for every candidate station, compute `covered = states_needed & states_for_station` — a **set intersection** giving exactly the subset of still-needed states this particular station would newly cover. If that intersection is bigger than the best one found so far this round (`len(covered) > len(states_covered)`), this station becomes the new `best_station` for this round. After checking every station, `best_station` is added to `final_stations`, and `states_needed -= states_covered` removes everything that station just covered (a **set difference**) so the next round only has to worry about what's genuinely still uncovered. The whole thing repeats in a `while states_needed:` loop until nothing is left to cover:
```python
while states_needed:
    best_station = None
    states_covered = set()
    for station, states in stations.items():
        covered = states_needed & states
        if len(covered) > len(states_covered):
            best_station = station
            states_covered = covered
    states_needed -= states_covered
    final_stations.add(best_station)
```
Running this on the book's own 5-station example prints `set(['ktwo', 'kthree', 'kone', 'kfive'])` — **four** stations. The book flags explicitly that this isn't the *only* valid 4-station answer: choosing stations 2, 3, 4, and 5 instead would also have fully covered all 8 states — a reminder that greedy approximation algorithms can land on *a* good answer without it being *the unique* optimal one, and without even being told whether it's the exact optimum at all without separately checking.

### 6. A short detour: set operations (union, intersection, difference)
Because the whole algorithm leans on set operations, the chapter inserts a standalone primer using a fruits/vegetables example: given `fruits = set(["avocado", "tomato", "banana"])` and `vegetables = set(["beets", "carrots", "tomato"])` — **union** (`fruits | vegetables`) combines both sets into one (removing duplicates, so `"tomato"` appears once); **intersection** (`fruits & vegetables`) keeps only what's in *both* sets (just `"tomato"` here); **difference** (`fruits - vegetables`) keeps what's in the first set but *not* the second (`"avocado"`, `"banana"`). The chapter poses `vegetables - fruits` as a "what do you think this will do?" check-your-understanding moment without stating the answer in the main text (it would be `set(["beets", "carrots"])` — everything in `vegetables` that isn't also in `fruits`). The set-covering algorithm uses exactly two of these three operations: intersection to measure new coverage, difference to shrink what's still needed.

### 7. Naming the set-covering problem's real difficulty: NP-hard
The chapter closes by naming what kind of hard problem set-covering actually is: **"The set-covering problem is known as an NP-hard problem."** It explicitly defers the full explanation to **Appendix B**, but the core idea Appendix B supplies (briefly cross-checked for this note, since the chapter leans on the term without defining it) is this: a problem is in **NP** if a proposed solution to it can be *verified* quickly (in polynomial time), even if *finding* that solution from scratch might be slow; a problem is **NP-hard** if every problem in NP could, in principle, be restated ("reduced") into it; and a problem is **NP-complete** if it's both — simultaneously one of the hardest problems to solve and, despite that, quick to check once you're handed a candidate answer. Appendix B's own three worked NP-hard/NP-complete examples are the **set-covering problem**, the **(decision version of the) traveling salesperson problem**, and the **Boolean satisfiability (SAT) problem** — the chapter proper only uses set-covering and (via chapter 1's forward reference) traveling salesperson.

> [!note] What this chapter does *not* itself state — the "how do I recognize an NP-complete problem?" checklist
> The chapter names set-covering as NP-hard but never gives the reader a general checklist for *spotting* an NP-complete problem on sight. A widely-circulated set of practical rules of thumb — "runs fine with a few items, slows drastically as the item count grows"; "all combinations of X" language shows up in the problem statement; the problem resists being broken into independent smaller subproblems and seems to require considering every possible arrangement; and it involves a sequence (ordering cities, assigning items) or a set (picking stations) that's hard to solve exactly but easy to verify once you're handed a candidate answer — comes from this book's **1st edition**, not this 2nd-edition PDF (confirmed: searched this PDF's own text for "handful," "slows down," and "rules of thumb" and found no match in chapters 1–10 or Appendix B). It's included here, clearly flagged as supplementary rather than verbatim, because it's exactly the practical skill this chapter's and Appendix B's content are building toward, and it's widely repeated in community discussion of the book (see Sources below).

### 8. Recap (the book's own closing bullets)
- Greedy algorithms optimize locally, hoping to end up with a global optimum.
- If you have an NP-hard problem, your best bet is to use an approximation algorithm.
- Greedy algorithms are easy to write and fast to run, so they make good approximation algorithms.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Greedy algorithm | At each step, pick the locally optimal choice; never reconsider it later |
| Locally vs. globally optimal | "Best right now" vs. "best overall" — greedy only guarantees the former |
| Classroom scheduling | Pick the class ending soonest, repeat — greedy here *is* provably optimal |
| Knapsack problem | Pick the most valuable item that fits, repeat — greedy here is only approximate |
| Why knapsack's greedy fails | It can't see that several smaller items together beat one large item on value |
| Exact knapsack solution | Dynamic programming (chapter 11), not covered in this chapter |
| Set-covering problem | Pick the fewest sets (stations) whose union covers every needed element (state) |
| Brute-force set-covering | Try every subset (the power set) — O(2ⁿ), infeasible past a small n |
| Greedy set-covering | Repeatedly pick the set covering the most still-uncovered elements — O(n²) |
| Approximation algorithm | Trades a guarantee of exactness for speed; judged on speed + closeness to optimal |
| NP-hard | Every problem in NP can be "reduced" (restated) into it — at least as hard as anything in NP |
| NP-complete | Both NP-hard *and* in NP — hard to solve, but easy to verify a given answer |
| Set operations used here | Union (`|`, combine), intersection (`&`, what's in both), difference (`-`, subtract) |
| Other NP-complete example (ch. 1 callback) | The traveling salesperson problem — O(n!) brute force |

## Explain it simply (the Feynman test)
**Making change with the fewest coins** is the cleanest everyday greedy algorithm: if you owe $0.41 and have quarters, dimes, nickels, and pennies, you grab the biggest coin that doesn't overshoot (a quarter, leaving $0.16), then the next biggest that fits (a dime, leaving $0.06), then a nickel (leaving $0.01), then a penny. At every step you grab the single best coin available *right now* and never go back to reconsider — and for US coin denominations specifically, this greedy approach happens to always produce the fewest possible coins, the exact same flavor of "locally optimal choices add up to a globally optimal answer" as the book's classroom-scheduling example. (It's worth knowing this isn't universal: with a made-up coin system of, say, 1¢, 10¢, and 25¢ denominations and a target of 30¢, greedy would grab a 25¢ coin then five 1¢ coins — six coins total — when three 10¢ coins would have been optimal. Whether greedy coin-making is exact depends entirely on the specific denominations available, exactly mirroring why classroom scheduling's greedy rule is exact but knapsack's isn't.)

**Packing a suitcase greedily** is the knapsack problem in miniature: if you greedily pack your single favorite (most "valuable" to you) item first, then your next favorite, and so on, you can easily end up with one huge favorite sweater eating all your remaining space — when three smaller items you'd have been almost as happy to bring would have fit together and added up to more total "value" for the same suitcase space. That's precisely the stereo-vs-laptop-and-guitar trap the chapter walks through.

**NP-hard, in plain terms**: imagine a word search puzzle so enormous that *finding* a hidden word by scanning every possible position would take you all week — but if a friend simply points at one specific spot and says "the word is right there," you can **verify** that in two seconds just by reading it. That gap — brutally slow to solve from scratch, trivially fast to check a proposed answer — is the entire intuition behind NP-hard/NP-complete problems. Set-covering has exactly this shape: finding the best set of radio stations from scratch means checking a mountain of possibilities, but if someone hands you a specific list of 4 stations and asks "does this cover all 50 states?", checking that is fast.

## First-principles breakdown

**Claim: a greedy algorithm's "locally optimal choice, never revisited" strategy produces the true global optimum only when the problem has a specific structural property — it is not a general-purpose correctness guarantee, and the chapter's own three examples are deliberately chosen to straddle both sides of that line.**

1. **Plain statement**: making the best-looking choice at every single step, and never going back to reconsider it, gives you the actual best overall answer only if an early "good enough" choice can never end up blocking a better combination of choices later.
2. **Decomposition into fundamentals**: the property that makes this work is sometimes called the **exchange argument** / **matroid-like structure**: for classroom scheduling specifically, picking the class that ends soonest is always *at least as good* as picking any other valid first class, because ending soonest leaves the largest possible remaining time window open for everything that comes after — any other valid first choice's remaining window is a *subset* of that one, so it can never lead to strictly more classes being scheduled. This "my choice's future options are a superset of any alternative's future options" property is exactly what's missing from the knapsack problem: picking the single most expensive item that fits does *not* leave behind a capacity/value trade-off that's always at least as good as any alternative first pick, because weight and value don't trade off along a single dimension the way "time remaining" does for scheduling.
3. **Empirically grounded vs. merely asserted**: the chapter doesn't prove classroom scheduling's optimality mathematically — it asserts it and shows one worked trace. The *proof* (not given in the book) is the exchange argument above: for any optimal schedule that doesn't start with the earliest-ending class, you can always swap in the earliest-ending class as the first pick without reducing the total count, because its end time is ≤ every other candidate's end time, so anything compatible with the original first pick is still compatible with this swap. Repeating this swap argument inductively shows greedy's schedule is never worse than any alternative. The knapsack counter-example (stereo vs. laptop+guitar) is the empirical demonstration that no equivalent swap argument can exist for knapsack — a concrete case where it provably fails, not just a hand-wavy "sometimes it's bad."
4. **Rebuild in plain language, independent of the book's framing**: before trusting a greedy strategy on a new problem, ask specifically "if I make the locally-best choice now, does doing so ever *reduce* the set of good options available to me later, compared to some other valid choice I could have made instead?" If the answer is "no, my choice's remaining options are always at least as good as any alternative's" (true for interval/classroom scheduling, and for the set-covering approximation's *goal* of maximizing newly-covered elements each round, though not for its *optimality*), greedy is likely to be exact or near-exact. If the answer is "it depends on what I haven't picked yet, in a way my current choice can't see" (true for knapsack, where a cheap item's weight-efficiency only matters relative to combinations you haven't considered), greedy will generally only approximate.
5. **Hidden assumption / boundary this reveals**: the chapter's own three examples quietly span three entirely different relationships between "greedy" and "optimal": (a) classroom scheduling — greedy is **provably exact**, full stop; (b) knapsack — greedy is **provably inexact**, with a concrete counter-example, but still useful as an approximation; (c) set-covering — greedy isn't even being *compared* against an exact solution in practice, because the exact solution is computationally infeasible past a small input size, so "how close to optimal" becomes a theoretical question (addressed by the harmonic-number approximation bound discussed in "What the source doesn't tell you" below) rather than something you'd ever verify directly on a real 50-state, many-station instance. Conflating these three very different relationships — "greedy is correct," "greedy is a known-imperfect approximation," and "greedy is the only feasible choice full stop" — is the single easiest mistake to make when applying this chapter's lessons to a new problem.

## Visual representation

The book's own original figures for this chapter, extracted directly from the PDF:

![A timeline from 9:00 to 12:00 showing five overlapping classes (Art, English, Math, CS, Music) as horizontal bars, each starting as the previous ends.](../Grokking%20Algorithms/Images/Ch10-Fig-classroom-scheduling-timeline.png)
*Figure (book, p. 193) — the classroom-scheduling timeline; Art ends soonest (10:00), then Math, then Music are greedily picked in that order.*

![Three labeled subset illustrations - "SET #1," "SET #8," "SET #500" - each showing a different handful of station names (KONE, KTHREE, KFIVE / KTEN, KFIFTY, KTWENTY / KMIL, KHUNDRED, KTHOU) as members of that particular subset.](../Grokking%20Algorithms/Images/Ch10-Fig-power-set-illustration.png)
*Figure (book, p. 196) — illustrating the power set: every possible subset of stations, of which there are 2ⁿ, that exact brute force would have to check.*

![A Venn-style diagram of five overlapping regions labeled MT, WA, OR, ID, NV, UT, CA, AZ, with numbered circles 1-5 marking which station (kone through kfive) covers which overlapping cluster of states.](../Grokking%20Algorithms/Images/Ch10-Fig-radio-station-venn-diagram.png)
*Figure (book, p. 199) — the radio-station coverage map used to visually predict the greedy algorithm's station picks before the code computes them.*

```mermaid
flowchart TD
    Start(["greedy_set_cover(states_needed, stations)"]) --> Check{"states_needed non-empty?"}
    Check -- No --> Done(["return final_stations"])
    Check -- Yes --> Loop["For each station:<br/>covered = states_needed & states_for_station"]
    Loop --> Compare{"len(covered) > len(states_covered) so far?"}
    Compare -- Yes --> Update["best_station = station<br/>states_covered = covered"]
    Compare -- No --> NextStation["try next station"]
    Update --> NextStation
    NextStation --> AllChecked{"all stations checked this round?"}
    AllChecked -- No --> Loop
    AllChecked -- Yes --> Commit["final_stations.add(best_station)<br/>states_needed -= states_covered"]
    Commit --> Check
```

```mermaid
flowchart LR
    subgraph RoundByRound["Set-covering state-coverage process (book's 5-station example)"]
    direction LR
    R0["Round 0<br/>Needed: mt,wa,or,id,nv,ut,ca,az (8)"] --> R1["Round 1: pick ktwo or kone/kthree<br/>(ties broken by iteration order)<br/>Needed shrinks"]
    R1 --> R2["Round 2: pick next-best<br/>covering remaining states"]
    R2 --> R3["Round 3: pick next-best"]
    R3 --> R4["Round 4: pick kfive<br/>covers ca, az -> Needed empty"]
    R4 --> Done["final_stations = {kone, ktwo, kthree, kfive}<br/>(4 stations, matches book's own answer)"]
    end
    style Done fill:#cdeccd
```

```mermaid
flowchart LR
    subgraph Spectrum["Where this chapter's three examples sit"]
    direction LR
    A["Classroom scheduling<br/>greedy = exact optimum"] --- B["Knapsack<br/>greedy = known-imperfect approximation"] --- C["Set-covering<br/>greedy = the only feasible option at all (NP-hard)"]
    end
    style A fill:#cdeccd
    style B fill:#f5e6b8
    style C fill:#f0a8a8
```

## Worked example — built directly in your vault
Built a runnable Python demo at `Examples/greedy_set_cover.py` reproducing the book's exact `greedy_set_cover()` logic over its own 5-station example, plus a brute-force O(2ⁿ) exact solver used only for the correctness check (never used at scale — that's the whole point of this chapter), and a second constructed instance demonstrating a case where greedy's station *count* is strictly worse than the true optimum:

```python
# Examples/greedy_set_cover.py (excerpt)
def greedy_set_cover(states_needed, stations):
    states_needed = set(states_needed)
    final_stations = set()
    while states_needed:
        best_station = None
        states_covered = set()
        for station, states_for_station in stations.items():
            covered = states_needed & states_for_station
            if len(covered) > len(states_covered):
                best_station = station
                states_covered = covered
        if best_station is None:
            break
        states_needed -= states_covered
        final_stations.add(best_station)
    return final_stations
```

Running `python3 Examples/greedy_set_cover.py` prints:
```
Greedy picked: {'ktwo', 'kone', 'kthree', 'kfive'}
Optimal (brute force) size: 4 - {'ktwo', 'kone', 'kthree', 'kfive'}
Gap example -- greedy: {'b', 'a', 'big'} optimal: {'b', 'a'}
All greedy_set_cover checks passed.
```
The self-check asserts three things: (1) greedy reproduces the book's own stated answer exactly on the book's own 5-station example; (2) on that same small, hand-verifiable instance, greedy's station **count** ties the true optimum found by brute force (4 stations either way — matching the book's own note that stations {2,3,4,5} would also have worked); (3) on a separate constructed 3-station instance, greedy picks the single largest set first (`big`, covering 6 of 10 elements) and ends up needing 3 total stations, while the true optimum only needs 2 (`a` and `b` together) — a concrete, numeric demonstration of the approximation gap the chapter describes narratively but never shows failing with real numbers.

## Real-world implementation guide
The pattern underneath this chapter — "when exact is too slow, pick the greedy approximation and know its tradeoffs" — shows up constantly in production scheduling, resource-allocation, and compression systems. Concrete steps to apply the thinking:
1. Before reaching for a greedy strategy on a new optimization problem, explicitly test whether it has the classroom-scheduling property (an exchange argument: is the locally-best choice's set of future options always at least as good as any alternative's?) or the knapsack property (the best choice now can foreclose a better combination later). This single question predicts whether your greedy algorithm will be exact or merely approximate — know which one you're building before you ship it.
2. For genuinely NP-hard problems (scheduling with complex constraints, facility/resource placement, bin-packing, crew scheduling), don't chase an exact solution past the input sizes where it's actually feasible — reach for a greedy or other approximation algorithm deliberately, and document the approximation's known bound (see "What the source doesn't tell you" below for set-cover's specific bound) rather than silently hoping it's close enough.
3. In real Python code, prefer the standard library's set operations (`|`, `&`, `-`, and `set.intersection`/`union`/`difference`) exactly as the book does — they're implemented in C and are both faster and less error-prone than manually looping to compute set intersections.
4. If you need a tighter (but still fast) approximation than naive greedy set-covering provides, look into **weighted greedy** variants (pick by cost-effectiveness — elements newly covered per unit cost — rather than raw count) when stations/sets have unequal costs, which the plain book algorithm doesn't model.
5. Always separately verify, for your actual problem instance, whether exact brute force is *really* infeasible before reaching for approximation — the chapter's own "10 subsets per second" framing is a reminder to do this math explicitly (2ⁿ at n=20 is already over a million subsets; at n=40 it's over a trillion) rather than assuming.

Checklist for this week:
- [ ] Run `Examples/greedy_set_cover.py` in this vault and trace through one round of the `while states_needed:` loop by hand against the Venn-diagram figure above, confirming your own pick matches the printed result.
- [ ] Pick one scheduling or resource-allocation problem you've dealt with in real code (meeting room booking, test/CI job batching, cache eviction) and name whether a greedy rule you used (or could use) is likely exact or merely approximate, using this chapter's exchange-argument question.
- [ ] Read Appendix B's SAT-problem example once (even briefly) so "NP-hard" and "NP-complete" stop being interchangeable buzzwords in your own vocabulary — this chapter deliberately defers to it rather than re-explaining it.

*See also: [[Chapter 6.5 - Reductions]] and [[Chapter 6.6 - Intractability]] in the "Algorithms, 4th Edition" source — cover NP-completeness, reductions, and the P vs. NP question formally, including proof techniques this chapter only gestures at informally.*

## What the source doesn't tell you — community perspective (2024–2026)
- **The greedy set-covering algorithm has a precisely known worst-case approximation bound the book never states numerically**: the greedy algorithm's cover size is never worse than **H(n)** times the true optimal cover size, where H(n) = 1 + 1/2 + 1/3 + ... + 1/n is the n-th harmonic number (roughly ln n + 0.577). This is a classical result (Chvátal, 1979) and is essentially the best any polynomial-time algorithm can guarantee — Feige (1998) proved no polynomial algorithm can beat this bound unless P = NP. Concretely: for n = 100 candidate sets, H(100) ≈ 5.19, meaning greedy's answer is guaranteed to use at most about 5.19× as many sets as the true optimum in the worst case — usually far better in practice, but that's the provable ceiling. ([Wikipedia, Set cover problem — Greedy algorithm](https://en.wikipedia.org/wiki/Set_cover_problem))
- **Set-covering shows up constantly outside radio stations** — it's used to model airline crew scheduling, cell-tower/facility placement, database query optimization, computational biology (e.g., finding a minimal panel of genetic markers that together distinguish all samples), and "team of experts" staffing problems (choosing the fewest people who collectively cover every required skill). It's formally one of **Karp's 21 NP-complete problems**, established in 1972. ([Wikipedia, Set cover problem](https://en.wikipedia.org/wiki/Set_cover_problem); [arXiv:2405.11639, "Fair Set Cover"](https://arxiv.org/html/2405.11639v3))
- **The greedy algorithm's simplicity and complexity, stated plainly**: a widely-used reference explainer notes the greedy set-cover algorithm "runs in polynomial time, with a time complexity of O(nm)... The approximation factor of ln(n) is a proven guarantee" but also flags its practical weak spot explicitly: "The greedy algorithm relies heavily on the initial ordering of the sets, which can affect the quality of the solution" — exactly the tie-breaking sensitivity this note's own worked example (`Examples/greedy_set_cover.py`) demonstrates with the `big`/`a`/`b` constructed instance. ([GeeksforGeeks, "Greedy Approximate Algorithm for Set Cover Problem"](https://www.geeksforgeeks.org/greedy-approximate-algorithm-for-set-cover-problem/))
- **NP-complete does not mean "unsolvable" — a distinction the chapter's brief framing can make easy to blur.** As one 2026 plain-language explainer puts it: recognizing a problem is NP-complete doesn't end the engineering work, it "steers you toward reductions, verification-heavy workflows, and realistic methods like heuristics" — i.e., exactly the greedy-approximation move this chapter demonstrates is the *correct* response to NP-hardness, not a consolation prize. ([ITU Online, "What Is NP-Complete?"](https://www.ituonline.com/tech-definitions/what-is-np-complete-non-deterministic-polynomial-time-complete/))

## Deeper commentary — how this applies to your setup specifically
The most transferable habit from this chapter isn't any specific algorithm — it's the two-question diagnostic this note's First-principles breakdown makes explicit: "is this problem's greedy choice structurally safe (classroom scheduling), merely approximate (knapsack), or the only computationally feasible option at all (set-covering)?" Any time you're tempted to reach for "just pick the biggest/cheapest/soonest thing first, repeat" in your own code — whether that's a job scheduler, a resource allocator, or a cache-eviction policy — running through that question first tells you whether you're about to ship a provably correct algorithm, a known-imperfect-but-useful heuristic, or the best anyone can currently do on a genuinely hard problem. Knowing which one you're in changes whether it's worth spending more engineering time chasing "better," or whether greedy's output is already the realistic ceiling.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before trusting any greedy strategy on a new problem, explicitly check whether an exchange argument holds (classroom scheduling) or whether the problem can "trap" you into a locally-good choice that blocks a better combination later (knapsack).
- [ ] Recognize the specific shape of NP-hard problems: brute force means trying every subset/permutation/assignment (O(2ⁿ) or worse), which is only tractable for small inputs — don't reach for exact brute force on a problem you suspect is NP-hard without first estimating 2ⁿ at your real input size.
- [ ] When brute force is infeasible, reach for a greedy approximation deliberately, and know (or look up) its worst-case approximation bound rather than assuming "good enough" without evidence — set-covering's greedy bound is H(n) ≈ ln(n).
- [ ] Use Python's native set operations (`|`, `&`, `-`) for any coverage/overlap-style computation — they're exactly what this chapter's algorithm is built from and are faster and clearer than manual loops.
- [ ] Keep "NP-hard" (at least as hard as anything in NP) and "NP-complete" (NP-hard *and* itself in NP, meaning answers are at least quick to verify) distinct in your own vocabulary — the chapter uses "NP-hard" for set-covering specifically and defers the full distinction to Appendix B.

## Questions / things to decide for your own vault
- Do you want a dedicated standalone note on the harmonic-number H(n) approximation bound for greedy set-covering (with a worked numeric example at a few different n) once more approximation-algorithm chapters exist to compare it against, or is this chapter's "What the source doesn't tell you" callout sufficient for now?
- The book defers knapsack's exact solution to chapter 11 (dynamic programming) — do you want a forward stub/reminder note here to revisit this chapter's "greedy only approximates knapsack" framing once chapter 11 is built, showing the exact DP solution side by side with this chapter's greedy attempt on the same stereo/laptop/guitar numbers?

## Practice
- Exercises: [[Chapter 10 - Exercises]] · Answers: [[Chapter 10 - Exercises - Answers]]
- Quiz: [[Chapter 10 - Quiz]] · Answers: [[Chapter 10 - Quiz - Answers]]
- First-principles assignments: [[Chapter 10 - First-Principles Assignments]] · Answers: [[Chapter 10 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/grokking-algorithms/ch10` — see [[Grokking Algorithms - Flashcards]]

## Video
- [Animations from Grokking Algorithms (Manning Publications, feat. author Aditya Bhargava)](https://www.youtube.com/watch?v=oo_sb4luiPo) — the same official preview reel referenced in earlier chapters' notes; it does not specifically cover greedy algorithms, but is the book's own animation style for the visual intuition behind its algorithms.

## Sources (external, beyond the original material)
- [Set cover problem — Greedy algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Set_cover_problem) — states the H(n) ≈ ln(n) worst-case approximation bound for greedy set-covering (Chvátal, 1979) that the book itself never gives numerically, plus the Feige (1998) result that no polynomial algorithm can do better unless P = NP.
- [Greedy Approximate Algorithm for Set Cover Problem (GeeksforGeeks)](https://www.geeksforgeeks.org/greedy-approximate-algorithm-for-set-cover-problem/) — plain-language complexity/approximation-factor summary, including the explicit caveat that greedy's output quality depends on set iteration/tie-breaking order, which this note's own worked example demonstrates concretely.
- [Fair Set Cover (arXiv:2405.11639)](https://arxiv.org/html/2405.11639v3) — lists real-world set-cover applications (airline crew scheduling, facility location, computational biology, "team of experts" staffing) beyond the book's radio-station framing, and notes set-cover is one of Karp's original 21 NP-complete problems (1972).
- [What Is NP-Complete? Definition, Examples, And Why It Matters (ITU Online, 2026)](https://www.ituonline.com/tech-definitions/what-is-np-complete-non-deterministic-polynomial-time-complete/) — plain-language framing of NP-complete as "the hardest problems in NP," and the practical point that recognizing NP-hardness should redirect engineering effort toward reductions/heuristics/approximation rather than treating the problem as simply unsolvable.

## Footnotes
The book's own appendix back matter (Appendix C, "Answers to exercises," PDF p. 302 onward) holds this chapter's own exercise answers (10.1 and 10.2) rather than numbered endnotes — there is no separate "Notes" chapter of citations in this book. No numbered footnote markers appear in this chapter's own text. This note's brief cross-check of Appendix B (PDF pages 292–301) for NP/NP-hard/NP-complete terminology is noted inline in section 7 above rather than built as its own chapter note, per this unit's scope (Chapter 10 only).

## Claude's pick — what I'd flag as most important
- **The three-example spectrum (exact / approximate / only-feasible-option) is the single most important structural idea in this chapter** — far more useful long-term than memorizing any one of the three algorithms, because it's the diagnostic question that tells you which kind of problem you're facing the next time you reach for a greedy rule.
- **The knapsack counter-example (stereo vs. laptop+guitar) is worth remembering as a mental tripwire**: any time a "pick the single biggest/best thing first" instinct shows up in your own code, that specific $3,000-vs-$3,500 numeric gap is a concrete reminder that combinations of smaller things can beat one big thing, and greedy by construction can't see that.
- **The set-covering problem's deferral to Appendix B for "NP-hard" is a deliberate structural choice worth respecting rather than skipping** — this chapter is building the *motivation* for why approximation algorithms matter; Appendix B is where the formal vocabulary (P, NP, NP-hard, NP-complete, reductions) actually gets defined, and conflating the two risks learning the vocabulary without the intuition, or vice versa.

## Related
- Previous: [[Chapter 9 - Dijkstra's Algorithm]]
- Next: [[Chapter 11 - Dynamic Programming]]
- MOC: [[Grokking Algorithms - MOC]]
- Cheat Sheet: [[Grokking Algorithms - Cheat Sheet]]
- Cross-reference: *See also: [[Chapter 6.5 - Reductions]] and [[Chapter 6.6 - Intractability]] in the "Algorithms, 4th Edition" source — cover NP-completeness, reductions, and the P vs. NP question formally, including proof techniques this chapter only gestures at informally.*
