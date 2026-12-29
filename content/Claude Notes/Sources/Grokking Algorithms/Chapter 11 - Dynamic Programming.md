---
title: "Chapter 11 — Dynamic Programming"
book: "[[Grokking Algorithms - MOC|Grokking Algorithms]]"
chapter: 11
tags: [book-notes, algorithms, python, dynamic-programming, knapsack-problem]
status: done
---

# Chapter 11 — Dynamic Programming

> [!cite] Source reference
> *Grokking Algorithms*, 2nd Edition — Aditya Y. Bhargava. Chapter 11, "Dynamic Programming" (PDF pages 228–253 / pypdf 0-indexed pages 228–253), covering "The knapsack problem (revisited)" (p. 228), "Knapsack problem FAQ" (p. 238), and "Longest common substring" (p. 245, which also covers longest common subsequence). Source: user's uploaded PDF (`Grokking Algorithms, Second_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> Dynamic programming solves a hard optimization problem *exactly* (unlike chapter 10's greedy approximation) by filling in a grid of subproblem solutions — each cell built from the one formula "max of (value without this item, value of this item + best value of remaining capacity)" — row by row, until the final cell (or the largest cell in the grid) holds the answer.

## Why this matters
Chapter 10 ended by admitting defeat: the knapsack problem's only *exact* brute-force solution is O(2ⁿ) — hopelessly slow — so greedy algorithms only give an *approximation*. This chapter delivers the payoff promised back then: a technique that gets the *exact* optimal answer in polynomial time, by trading "try everything at once" for "solve every smaller version of the problem first, and reuse those answers." It's also explicitly flagged by the book as one of the hardest chapters ("This is definitely one of the toughest chapters in the book"), and it directly sets up chapter 12's k-nearest neighbors and the book's closing chapter on what to learn next (dynamic programming resurfaces in real applications: diff tools, DNA comparison, spell-check).

## Direct quotes from the source
> [!quote] On what dynamic programming is
> "Dynamic programming is a technique to solve a hard problem by breaking it up into subproblems and solving those subproblems first."

> [!quote] On why smaller knapsacks matter
> "Remember how I told you that dynamic programming starts with a small problem and builds up to the big problem? You're solving subproblems here that will help you to solve the big problem."

> [!quote] On the cell formula, revealed after the walkthrough
> "Maybe you think I used a different formula to calculate the value of that last cell. That's because I skipped some unnecessary complexity when filling in the values of the earlier cells. Each cell's value gets calculated with the same formula... Remember how I talked about solving subproblems? You combined the solutions to two subproblems to solve the bigger problem."

> [!quote] On fractional items — why DP can't do it
> "You can't. With the dynamic programming solution, you either take the item or not. There's no way for it to figure out that you should take half an item."

> [!quote] On item dependencies — DP's hard limit
> "Dynamic programming is powerful because it can solve subproblems and use those answers to solve the big problem. Dynamic programming only works when each subproblem is discrete — when it doesn't depend on other subproblems."

> [!quote] On the "Feynman algorithm" joke, and the honest truth about DP formulas
> "The Feynman algorithm... 1. Write down the problem. 2. Think real hard. 3. Write down the solution... The truth is that there's no easy way to calculate the formula here. You have to experiment and try to find something that works. Sometimes algorithms aren't an exact recipe. They're a framework that you build your idea on top of."

## The chapter in full (so you never need to go back to the source)

### 1. Why dynamic programming exists: revisiting the knapsack problem
The chapter opens by re-stating chapter 10's knapsack problem exactly: a thief with a knapsack that holds 4 lb, and three items — a guitar ($1,500, 1 lb), a stereo ($3,000, 4 lb), and a laptop ($2,000, 3 lb). The simplest possible algorithm — try every subset of items, compute each subset's total value, and keep the best one that fits — works correctly but costs O(2ⁿ): 3 items means 8 subsets to check, 4 items means 16, and every additional item *doubles* the work. This is impractical for any realistic number of goods. Chapter 10 showed how a greedy algorithm gets an *approximate* answer quickly, but it's explicitly not guaranteed to be optimal. This chapter answers "how do you get the exact optimal answer, fast?" — dynamic programming.

### 2. The dynamic programming grid, built from scratch
Every dynamic programming algorithm starts with a grid. For the knapsack problem, the **rows are the items** (guitar, stereo, laptop) and the **columns are knapsack capacities from 1 lb up to 4 lb** — not just the final 4 lb capacity, because the smaller-capacity columns ("sub-knapsacks") are exactly the subproblems whose answers will be reused later. The grid starts empty, and each cell gets filled in with the best value achievable at that row/column combination.

**The guitar row.** At row 1, you're pretending only the guitar is available to steal. At column 1 lb: the guitar (1 lb) fits exactly, so that cell = $1,500 (guitar). At columns 2, 3, and 4 lb: the guitar still fits (it only weighs 1 lb), so every cell in this row stays at $1,500 — there is nothing better to put in, because only the guitar exists at this point. This first row represents your current best guess for the max value at each capacity, before you've even considered the stereo or laptop; the book flags explicitly that this guess isn't final, it's a running estimate that gets refined.

**The stereo row.** Now the guitar *and* the stereo are available (never the laptop yet — at row *i* you may choose from row *i*'s item or any item in the rows above it, never below). The stereo weighs 4 lb. At 1, 2, and 3 lb capacity, the stereo doesn't fit, so those cells stay unchanged at $1,500 (carried down from the guitar row). At 4 lb, the stereo *does* fit, and it's worth $3,000 — more than the old guess of $1,500 — so the 4 lb cell updates to $3,000 (stereo).

**The laptop row.** The laptop weighs 3 lb and is worth $2,000. At 1 and 2 lb, it doesn't fit — cells stay at $1,500. At 3 lb, the old estimate was $1,500, but the laptop alone is worth $2,000 — better — so the cell updates to $2,000. At 4 lb, this is the pivotal moment in the whole chapter: the current estimate (carried from the stereo row) is $3,000, and the laptop alone is only worth $2,000 — worse on its own. But the laptop only weighs 3 lb, leaving 1 lb of free space in the 4 lb knapsack. What's the max value that fits in that leftover 1 lb? That's exactly the subproblem already solved two rows up — the guitar row's 1 lb cell, worth $1,500. So the real comparison at this cell is: take the stereo alone ($3,000) vs. take the laptop ($2,000) plus the best value for the leftover 1 lb ($1,500 — the guitar) = $3,500. **$3,500 wins.** This is the entire point of building the smaller-capacity columns: they let a later row "reach back" into an already-solved subproblem to fill leftover space, rather than needing to reconsider every item combination from scratch.

The final grid's bottom-right cell says **$3,500** — guitar + laptop is the optimal set of items to steal in a 4 lb knapsack, matching but *proving* (rather than approximating) the same answer chapter 10 reached only approximately with greedy.

### 3. The universal cell formula
Having walked through the grid by hand, the book reveals that every cell — including the earlier "simple" ones — was secretly computed with one formula:

> **cell[value] = max( value without the current row's item, value of the current row's item + value of the best solution that fits in the remaining capacity )**

Concretely, for item *i* at capacity *c*: `cell[i][c] = max(cell[i-1][c], value[i] + cell[i-1][c - weight[i]])` (when the item fits; if it doesn't fit, the cell is just `cell[i-1][c]`). This is why the guitar/stereo cells "looked" simpler — the "value of best solution for remaining capacity" term happened to equal zero or an unused value in those earlier cells, so the formula's second branch rarely changed anything until the laptop row's 4 lb cell exposed it clearly.

### 4. Knapsack problem FAQ
This section systematically answers the natural follow-up questions a reader would have after seeing the grid in action:

- **What if you add an item after building the grid?** (e.g., discovering you can also steal an iPhone, $2,000, 1 lb). You do **not** have to recalculate everything from scratch — dynamic programming's grid already holds every intermediate max, so you only need to add **one new row** for the iPhone, built the same way as every other row (comparing "skip the iPhone" vs. "take the iPhone + best value of leftover capacity"). Walking the new row: at 1 lb, the iPhone ($2,000) beats the old guitar-only guess ($1,500), so take it. At 2–3 lb, iPhone + guitar in leftover space stays best (no new improvement beyond the earlier best). At 4 lb, the old max was $3,500 (guitar+laptop); taking the iPhone instead leaves 3 lb free, and the best value for 3 lb (from the laptop row) is $2,000 — so iPhone ($2,000) + that leftover value ($2,000) = **$4,000**, a new max. The chapter poses a direct question here — "would the value of a column ever go down?" — and answers: **no**, because every cell always stores the current best estimate, which by construction can only stay the same or improve as more rows get added; it can never get worse.
- **What if you change the order of the rows?** (e.g., stereo, then laptop, then guitar, instead of guitar/stereo/laptop). The book states plainly that the final answer **does not change** — row order doesn't matter for this problem (though it notes this isn't universally guaranteed across *every* DP problem — just this one).
- **Can you fill in the grid column-wise instead of row-wise?** For this particular problem, it makes no difference; the book notes this could matter for other problems, without elaborating further in this chapter.
- **What if you add a smaller (fractional-weight) item, like a 0.5 lb necklace?** This breaks the grid's integer-column assumption — you'd now need a 3.5 lb sub-knapsack column, which the existing grid (built only at 1 lb increments) doesn't have. The grid's granularity has to match the smallest weight increment you need to represent.
- **Can you steal fractions of an item** (e.g., bags of lentils/rice where a partial bag is usable)? **No — this is specifically the 0/1 knapsack problem**, where each item is taken whole or not at all. Dynamic programming's grid formula has no way to represent "half of this item." That different problem — the *fractional* knapsack problem — is instead solved exactly and efficiently by a **greedy algorithm**: take as much as possible of the single most valuable item per pound, then the next most valuable, and so on, until the knapsack is full. (This is a deliberate callback to chapter 10: greedy is provably optimal for the *fractional* knapsack problem, even though it's only approximate for the *0/1* knapsack problem — the two variants have genuinely different optimal algorithms.)
- **The London-itinerary analogy.** The book reframes the exact same structure with a time-budgeted sightseeing trip (a 2-day London visit, each attraction costing time and having a "want to see it" rating) — a limited resource (time) and discrete either/or choices (visit or skip), solved with the identical grid technique. This reinforces that "knapsack" is really a *template*, not a literal weight-and-value problem.
- **Handling items that depend on each other (the Paris extension).** Adding attractions in Paris (reachable only after a half-day of travel from London) breaks DP's core assumption: visiting the Eiffel Tower makes the Louvre "cheaper" (no second half-day travel cost needed once you're already in Paris) — i.e., the cost of one item changes depending on whether another item was already chosen. **Dynamic programming cannot model this.** The book is explicit: "Dynamic programming only works when each subproblem is discrete — when it doesn't depend on other subproblems," so there's no way to represent Paris's conditional discount inside the standard grid formula.
- **Can the optimal solution ever require more than two sub-knapsacks combined?** The grid formula itself only ever directly combines **two** subproblems at any one cell (skip-item vs. take-item-plus-leftover-capacity) — but those two sub-knapsacks can themselves recursively be built from their own two sub-knapsacks, so indirectly, deeper combinations are possible through the chain of cells.
- **Does the optimal solution always fill the knapsack completely?** **No.** The book's counter-example: a 3.5 lb diamond worth $1,000,000 — vastly more valuable than anything else — makes stealing it correct even though it leaves 0.5 lb of empty, unusable space in a 4 lb knapsack. Optimal value and "fully packed" are not the same goal.
- **Embedded exercises** in this section (11.1: a 1 lb, $1,000 mechanical keyboard — should you steal it instead of the guitar at 1 lb? Answer: no, the guitar at $1,500 is still better; 11.2: a full 6 lb camping-knapsack problem with five items to grid out by hand) ask the reader to actually build grids themselves before the book moves on.

### 5. Longest common substring
The book pivots to a second, structurally different DP problem to generalize the pattern: **dictionary.com**'s "did you mean...?" spell-check feature. A user types `hish` (a typo); the dictionary has to decide whether the user meant `fish` or `vista`. The chapter's own meta-lesson here is explicit: the knapsack problem taught that (a) DP is useful for optimizing something under a constraint, and (b) it requires the problem to break into **discrete subproblems that don't depend on each other** — but coming up with a DP grid for a *new* problem from scratch is hard, and there's no universal recipe. The book's own three generic tips for inventing a DP grid: picture the problem as a grid; the cell values are usually whatever you're trying to optimize; and each cell represents one subproblem, which tells you what the grid's axes should be.

**Setting up the grid.** For longest common substring, you're trying to maximize the length of the longest *contiguous* run of matching letters two strings share. The two words being compared become the grid's two axes (e.g., `hish` along one axis, `fish` along the other), and each cell's value is the length of the longest common substring **ending at that exact pair of letters** (comparing prefixes, e.g., `his` vs. `fis`, builds toward comparing the full words).

**The cell formula (discovered, not derived from first principles).** The book is candid that there's no slick derivation here — you experiment ("the Feynman algorithm" joke: write down the problem, think hard, write down the solution). The formula that works:
```
if word_a[i] == word_b[j]:
    cell[i][j] = cell[i-1][j-1] + 1      # letters match: extend the diagonal run
else:
    cell[i][j] = 0                        # letters don't match: substring breaks, reset to zero
```
Reconstructed grid for `hish` (rows) vs. `fish` (columns), each axis prefixed with an empty row/column of zeros (so index 0 means "zero letters considered yet"):

| | (empty) | F | I | S | H |
|---|---|---|---|---|---|
| **(empty)** | 0 | 0 | 0 | 0 | 0 |
| **H** | 0 | 0 | 0 | 0 | 1 |
| **I** | 0 | 0 | 1 | 0 | 0 |
| **S** | 0 | 0 | 0 | 2 | 0 |
| **H** | 0 | 0 | 0 | 0 | 3 |

The largest value in the grid is **3**, at cell (H-row 4, H-column 4) — because `hish` and `fish` share the contiguous substring `ish` (3 letters). This is the chapter's other key structural insight: **unlike the knapsack problem, where the final answer always sits in the last cell, the longest-common-substring answer is the *largest number anywhere in the grid*, which may not be the last cell at all.** Comparing `hish` to `vista` the same way yields a maximum cell value of only 2 (the substring `is`), so the book concludes Alex most likely meant to type `fish` (common substring length 3) rather than `vista` (length 2).

### 6. Longest common subsequence
The book then complicates the example: suppose the typo is `fosh` — is the intended word `fish` or `fort`? Computing *longest common substring* for both pairs gives a tie (2 letters each), which fails to distinguish them — even though `fosh` is intuitively much closer to `fish`. The fix is a related but distinct problem: **longest common subsequence (LCS)** — the longest sequence of letters common to both words **in the same relative order, but not required to be contiguous** (gaps are allowed). This is the chapter's key substring-vs-subsequence contrast: substring demands adjacency; subsequence only demands order.

**The LCS cell formula** is almost the same as longest common substring's, with one critical difference — mismatches don't reset to zero, they instead carry forward the *best* of what's already been found to the left or above:
```
if word_a[i] == word_b[j]:
    cell[i][j] = cell[i-1][j-1] + 1                 # letters match: extend the diagonal run (same as substring)
else:
    cell[i][j] = max(cell[i-1][j], cell[i][j-1])    # letters don't match: keep the better of top/left neighbor, don't reset to 0
```
Reconstructed grid for `fish` (rows) vs. `fosh` (columns):

| | (empty) | F | O | S | H |
|---|---|---|---|---|---|
| **(empty)** | 0 | 0 | 0 | 0 | 0 |
| **F** | 0 | 1 | 1 | 1 | 1 |
| **I** | 0 | 1 | 1 | 1 | 1 |
| **S** | 0 | 1 | 1 | 2 | 2 |
| **H** | 0 | 1 | 1 | 2 | 3 |

The bottom-right cell (and, for this particular pair, also the grid's maximum) is **3** — `fish` and `fosh` share the subsequence `f-s-h` (length 3, with the mismatched `i`/`o` simply skipped over), correctly identifying `fish` as the much closer match than `fort` would be.

### 7. Real-world uses of dynamic programming (the chapter's closing payoff)
Having built two toy examples, the book grounds the whole chapter with three concrete, real applications it explicitly names:
- **Biologists use longest common subsequence to find similarities in DNA strands** — comparing how similar two animals or two diseases are; the book specifically mentions this technique being used in multiple sclerosis research.
- **`diff` (as in `git diff`)** uses dynamic programming to compute the differences between two files — the "unchanged" lines form a longest common subsequence, and everything else shows as an insertion/deletion around it.
- **Levenshtein distance**, which measures how similar two strings are, also uses dynamic programming — used for spell-check and for detecting whether a user is uploading copyrighted data.

### 8. Recap
The chapter closes with six bullet takeaways, which double as the book's own heuristics for *recognizing* when a new problem calls for dynamic programming: (1) DP is useful when you're optimizing something subject to a constraint; (2) DP applies when the problem can be broken into **discrete subproblems** that don't depend on each other; (3) every DP solution involves a grid; (4) the values in the cells are usually the thing you're trying to optimize; (5) each cell is a subproblem, so figuring out how to divide the problem into subproblems tells you what the grid's axes should be; (6) **there's no single universal formula for every DP problem** — you have to work out the cell formula for each new problem individually (the "Feynman algorithm" joke is only half a joke).

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Dynamic programming | Breaks a hard problem into subproblems, solves each exactly once, and builds a table (grid) of their solutions |
| Why DP over greedy here | DP gives the **exact** optimal answer; chapter 10's greedy knapsack only gives an **approximation** |
| 0/1 knapsack problem | Each item taken whole or not at all — the specific variant DP solves exactly |
| Fractional knapsack problem | Items can be split; solved optimally and efficiently by a **greedy** algorithm instead, not DP |
| Knapsack grid axes | Rows = items; columns = knapsack capacities from 1 up to the max |
| Knapsack cell formula | `max(value without this row's item, value of this item + best value of remaining capacity)` |
| Knapsack answer location | Always in the **last cell** (bottom-right) of the grid |
| Adding an item later | Add one new row using the same formula — no need to rebuild the whole grid |
| Reordering rows | Doesn't change the final answer for this problem |
| Column values over iterations | Can only stay the same or improve — never get worse |
| Item dependency (e.g. Paris travel) | DP can't model it — subproblems must be **discrete** (independent of each other) |
| Longest common substring | Longest **contiguous** run of matching letters between two strings |
| LC-substring cell formula | Match: `cell[i-1][j-1] + 1`; mismatch: `0` (hard reset) |
| LC-substring answer location | The **largest value anywhere in the grid** — not necessarily the last cell |
| Longest common subsequence | Longest **in-order but non-contiguous (gaps allowed)** run of matching letters |
| LC-subsequence cell formula | Match: `cell[i-1][j-1] + 1`; mismatch: `max(cell[i-1][j], cell[i][j-1])` (no reset to 0) |
| General DP recognition heuristics | Optimizing something under a constraint + problem breaks into discrete subproblems + a grid where sub-grid solutions build toward the full solution |
| No universal DP formula | Each new DP problem needs its own cell formula, discovered by experimentation |

## Explain it simply (the Feynman test)
Imagine filling in a crossword puzzle where some answers depend on letters from earlier answers. You don't try to guess the whole puzzle in one shot — you solve the easy, short answers first, then use those locked-in letters to figure out the harder, longer answers that cross them. Dynamic programming is exactly that, turned into a grid: you solve the tiniest possible version of the problem first (a 1 lb knapsack, a 1-letter string comparison), write that answer into a cell, and then every bigger cell gets to "cheat" by looking up the answer to a smaller version of itself instead of recomputing everything from scratch. The knapsack's big "aha" moment — stereo alone ($3,000) vs. laptop plus whatever already-solved answer fits in the leftover space ($2,000 + $1,500 = $3,500) — is just this crossword trick in numeric form: you already know what fits in 1 lb, so why recompute it?

The substring-vs-subsequence distinction is the difference between finding three consecutive puzzle pieces that snap together (substring) versus finding three pieces that are in the right left-to-right order somewhere on the table, even with other pieces scattered between them (subsequence) — "hish"→"ish" is three adjacent letters; "fosh"→"fsh" is three letters in order with "i"/"o" simply skipped.

## First-principles breakdown
**Claim: dynamic programming gives the exact optimal answer to 0/1 knapsack, where greedy can only approximate, because it keeps every candidate "best so far" rather than committing early to one choice.**
1. **Plain statement**: greedy commits irreversibly to a choice at each step (take the most valuable-per-pound item now) and never reconsiders it; DP instead keeps *all* the sub-answers (every capacity, for every prefix of items considered) and only picks the final winner once every relevant combination has actually been computed.
2. **Decomposition into fundamentals**: this works only if (a) the problem has **optimal substructure** — the best answer to the big problem really can be built out of the best answers to smaller versions of it (the book's own guitar+laptop-in-leftover-space moment depends entirely on this); and (b) the subproblems **overlap** — the same smaller sub-knapsack answer (e.g., "best value for 1 lb") gets reused by multiple larger rows, which is precisely why *storing* it in a grid cell (rather than recomputing it from scratch each time) pays off.
3. **Empirically grounded vs. merely asserted**: the book doesn't just assert the $3,500 answer — it derives it mechanically from the same formula applied uniformly to every cell, and it includes a built-in sanity check (adding the iPhone row later and confirming the column can only improve, never regress) that is testable rather than merely narrated.
4. **Rebuild in plain language, independent of the book's framing**: any optimization problem where (a) you must make a sequence of binary/discrete choices, (b) each choice interacts with a shared, finite resource, and (c) the "best value achievable with X amount of that resource remaining" is a well-defined, reusable number — can be solved exactly by this same grid-and-formula pattern, regardless of whether the domain is knapsacks, scheduling, or string comparison.
5. **Hidden assumption / boundary this reveals**: the entire technique collapses the moment subproblems **stop being discrete** — the chapter's own Paris example (item cost changes depending on which other items were already chosen) is not a minor edge case, it's the exact boundary where DP's core assumption (independent subproblems) fails. Any real-world "knapsack-shaped" problem with conditional/discounted costs between chosen items needs a fundamentally different technique (e.g., problem-specific heuristics, integer programming, or a redefinition of what a "subproblem" even is).

## Visual representation

The book's own original figures for this chapter, extracted directly from the PDF:

![The knapsack grid mid-fill: guitar row complete at $1,500 across all four columns, with the stereo row about to be filled in.](../Grokking%20Algorithms/Images/Ch11-Fig-knapsack-grid-fill-guitar-row.png)
*Figure (book, p. 208) — the guitar row filled in across all four capacity columns ($1,500 everywhere, since the 1 lb guitar fits in every capacity from 1–4 lb), with the "current max" / "new max" annotations showing how later rows will overwrite these cells.*

![The final answer: a 1 lb pocket (guitar) plus a 3 lb pocket (laptop) combine to exactly fill a 4 lb knapsack.](../Grokking%20Algorithms/Images/Ch11-Fig-knapsack-laptop-plus-guitar-4lb.png)
*Figure (book, p. 212) — the book's own illustration of the winning combination: guitar (1 lb) + laptop (3 lb) = 4 lb, worth $3,500, the answer the completed grid converges on.*

![The longest-common-substring cell formula, hand-annotated on the hish/fish grid: mismatches become 0, matches become the top-left diagonal neighbor plus 1.](../Grokking%20Algorithms/Images/Ch11-Fig-longest-common-substring-grid-formula.png)
*Figure (book, p. 224) — the formula that fills every cell of a longest-common-substring grid, annotated directly on the `hish` vs. `fish` grid.*

![The longest-common-subsequence cell formula, explicitly marked as different from longest common substring: mismatches take the larger of the top/left neighbor instead of resetting to 0.](../Grokking%20Algorithms/Images/Ch11-Fig-longest-common-subsequence-grid-formula.png)
*Figure (book, p. 227) — the longest-common-subsequence formula on the `fish` vs. `fosh` grid, with the book's own callout flagging exactly how it differs from the substring formula (no reset to zero on a mismatch).*

```mermaid
flowchart TD
    subgraph Grid["Knapsack DP grid — build order"]
    direction TB
    R1["Row 1: Guitar<br/>(guitar vs. nothing, for each capacity 1-4 lb)"] --> R2["Row 2: Stereo<br/>(stereo vs. best-so-far, for each capacity)"]
    R2 --> R3["Row 3: Laptop<br/>(laptop + leftover-capacity lookup vs. best-so-far)"]
    R3 --> Answer(["Bottom-right cell = $3,500<br/>(guitar + laptop)"])
    end
```

```mermaid
flowchart LR
    subgraph Cell["Filling one knapsack cell: formula in action"]
    direction LR
    A["Option A:<br/>skip this row's item<br/>= value from row above, same column"] --> Max{"take max()"}
    B["Option B:<br/>take this row's item<br/>+ best value for leftover capacity<br/>(lookup: row above, earlier column)"] --> Max
    Max --> C["cell value = the larger of A, B"]
    end
```

## Worked example — built directly in your vault
Built a runnable Python demo at `Examples/dynamic_programming.py` reproducing both of this chapter's DP grids from scratch: the 0/1 knapsack grid-fill (guitar/stereo/laptop, 4 lb capacity) returning the full grid plus the $3,500 optimal value, and a longest-common-subsequence grid builder (also usable for longest common substring by swapping the mismatch rule), with correctness `assert` checks against the book's own hand-computed answers.

```python
# Examples/dynamic_programming.py (excerpt — see file for the full runnable script)
def knapsack(weights, values, capacity):
    n = len(weights)
    # grid[i][c] = best value using the first i items, capacity c
    grid = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(1, capacity + 1):
            without_item = grid[i - 1][c]
            if w <= c:
                with_item = v + grid[i - 1][c - w]
                grid[i][c] = max(without_item, with_item)
            else:
                grid[i][c] = without_item
    return grid[n][capacity], grid


if __name__ == "__main__":
    # guitar $1500/1lb, stereo $3000/4lb, laptop $2000/3lb — book's own numbers
    best_value, _ = knapsack(weights=[1, 4, 3], values=[1500, 3000, 2000], capacity=4)
    assert best_value == 3500, f"expected 3500, got {best_value}"
    print("All dynamic_programming.py checks passed.")
```

Running `python3 Examples/dynamic_programming.py` prints `All dynamic_programming.py checks passed.` — this verifies the book's own worked answer ($3,500 for guitar+laptop) plus the `hish`/`fish` longest-common-substring trace (length 3) and the `fish`/`fosh` longest-common-subsequence trace (length 3), all reproduced exactly from the chapter's hand-drawn grids.

## Real-world implementation guide
The pattern underneath this chapter — "optimize something under a hard constraint by filling a grid of reusable subproblem answers" — shows up far more often in real engineering than a literal knapsack ever will. Concrete steps to apply the *thinking*:
1. Before reaching for DP, check the two preconditions explicitly: does the problem have **optimal substructure** (can the best full answer be assembled from best sub-answers)? Do the subproblems **overlap** (would a naive recursive solution recompute the same smaller answer many times)? If either is "no," DP either doesn't apply or won't pay for itself over plain recursion.
2. Identify your grid's axes *before* writing any code — the book's own method: ask what you're optimizing (that becomes the cell's value) and what varies independently across the problem (those become the axes). For knapsack: items × capacities. For LCS: one string's characters × the other string's characters.
3. Work out the cell formula on paper with a tiny hand-worked example first (exactly as the book does with the 4-cell `hish`/`fish` grid) before generalizing it into code — the formula is discovered by experimentation, not derived abstractly.
4. Decide whether the answer lives in the **last cell** (knapsack-style: the whole problem solved exactly at full capacity/full input) or is the **largest value anywhere in the grid** (longest-common-substring-style: the optimum might be reached partway through, not at a boundary).
5. In real Python code, prefer the standard library / well-tested implementations over hand-rolling for common cases: `difflib.SequenceMatcher` (stdlib) implements LCS-style matching for diffing; `python-Levenshtein` or `rapidfuzz` implement edit distance efficiently in C; reserve a hand-written DP grid for problems that don't map onto an existing library function.
6. Watch memory: a naive 2D grid costs O(rows × columns) space. For knapsack and LCS, if you only need the final answer (not the actual item/alignment reconstruction), you can usually keep only the **previous row** in memory (rolling array), cutting space from O(n·m) to O(m).

Checklist for this week:
- [ ] Hand-trace the knapsack grid for exercise 11.2 (the 6 lb camping knapsack) on paper before checking the Answers file — this is the single best way to internalize the formula.
- [ ] Run `Examples/dynamic_programming.py` and step through the knapsack grid printout to confirm it matches the book's own $3,500 answer and grid shape.
- [ ] Identify one repeated-subproblem pattern in your own codebase (caching, memoized recursive calls, a rolling best-so-far value) and name whether it has the two DP preconditions (optimal substructure + overlapping subproblems) or whether it's actually closer to a greedy/divide-and-conquer pattern instead.

*Note: neither "Algorithms, 4th Edition" nor "The Algorithm Design Manual" (also in this vault) has a built dynamic-programming chapter yet, so no cross-reference to those sources is included here — this will be added once either of those chapters exists.*

## What the source doesn't tell you — community perspective (2024–2026)
- **"Dynamic programming" and "memoization" are often used loosely as synonyms online, but they describe different implementation directions of the same idea.** This chapter builds its grid **bottom-up** (tabulation: solve the smallest subproblems first, iterate up to the full answer) without ever naming that term. The community-standard contrast: **memoization** is top-down — write the natural recursive solution, then cache (`memo`) each subproblem's answer the first time it's computed so repeat calls return instantly — while **tabulation** is what this chapter actually does, filling an explicit table iteratively from base cases upward. Both achieve the same asymptotic time complexity when they visit the same subproblems; they differ mainly in whether you write recursion-with-a-cache or an iterative loop, and tabulation avoids Python's recursion-depth limits and function-call overhead. ([Stack Overflow: memoization vs. dynamic programming](https://stackoverflow.com/questions/6184869/what-is-the-difference-between-memoization-and-dynamic-programming/6185005); [Wikipedia: Dynamic programming — top-down vs. bottom-up](https://en.wikipedia.org/wiki/Dynamic_programming))
- **The 0/1 knapsack problem is NP-hard but solvable in "pseudo-polynomial" time — a nuance this chapter never mentions.** The DP solution's O(n·W) running time (items × capacity) looks polynomial, but W (the capacity) is a *number*, not the *size of the input* in bits — so for a knapsack with an astronomically large capacity, this "efficient" DP algorithm actually becomes impractically slow, which is why knapsack remains classified as NP-hard overall despite having this fast DP solution for reasonably-sized capacities. ([Wikipedia: Knapsack problem](https://en.wikipedia.org/wiki/Knapsack_problem))
- **0/1 knapsack shows up constantly in real engineering under different names** — capital budgeting and investment/portfolio selection, cargo/container loading, cutting raw materials with minimal waste, selecting which ad creatives fit a payload-size budget, and resource allocation under compute/bandwidth/storage caps on edge devices or serverless workers. The common structural fingerprint practitioners look for: a hard capacity limit, a per-item cost (weight) and benefit (value), and a strictly binary take-or-skip decision per item. ([Wikipedia: Knapsack problem — Applications](https://en.wikipedia.org/wiki/Knapsack_problem); [TheLinuxCode — 0/1 Knapsack in practice](https://thelinuxcode.com/01-knapsack-in-practice-a-deep-guide-for-0-1-knapsack-problem0945/))
- **Longest common subsequence is the real algorithm behind `git diff` and most version-control diffing**, and it generalizes directly into bioinformatics sequence alignment: the Needleman–Wunsch and Smith–Waterman algorithms used for DNA/protein alignment extend this exact chapter's prefix-pair recurrence, adding weighted scoring for matches, mismatches, and gaps rather than just counting length. Community sources also flag a genuine theoretical limit the book doesn't mention: under the Strong Exponential Time Hypothesis, beating the O(m·n) running time for general LCS (the same complexity this chapter's grid achieves) is believed to be impossible — the book's grid approach isn't just "a way to do it," it's close to the best known general approach. ([Fermi wiki — Longest Common Subsequence](https://fermi.ai/wiki/cs-algo-longest-common-subsequence); [Wikipedia: Longest common subsequence](https://en.wikipedia.org/wiki/Longest_common_subsequence))

## Deeper commentary — how this applies to your setup specifically
The chapter's single most transferable habit is the **two-question DP litmus test** buried in its own recap: "can this be broken into discrete, independent subproblems?" and "am I about to recompute the same smaller answer repeatedly?" Any time you catch yourself writing a recursive function in your own code that feels slow for no obvious reason, those two questions are worth asking before reaching for a bigger machine or a different algorithm entirely — the fix is very often "cache the subproblem answers," whether via an explicit grid (this chapter's style) or Python's `functools.lru_cache` (the memoized, top-down equivalent the book never names). The Paris-dependency FAQ answer is equally worth internalizing as a *diagnostic*, not just a caveat: if you notice that choosing item A changes the cost or value of item B, that's your signal that a textbook DP grid won't model your real problem correctly, and you need either a restructured state (sometimes folding the dependency into the state itself fixes it) or a fundamentally different technique.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before solving a new optimization problem, explicitly check both DP preconditions: optimal substructure (can the full answer be built from sub-answers?) and overlapping subproblems (would naive recursion repeat work?).
- [ ] Remember the three allowed grid axes are whatever two things vary independently in your problem — identify them before writing a cell formula, not after.
- [ ] Recognize the 0/1 knapsack vs. fractional knapsack split as diagnostic: if items can be split/partial, reach for greedy (provably optimal there); if items are all-or-nothing, reach for DP.
- [ ] Treat "does choosing item A change item B's cost/value?" as a hard stop sign for standard DP — that's exactly the Paris-dependency failure mode this chapter flags.
- [ ] Know where your problem's answer lives in the grid before you start: the final cell (knapsack-style) or the grid's maximum value anywhere (longest-common-substring-style) — this changes what your code needs to track while filling the grid.

## Questions / things to decide for your own vault
- Do you want a running "DP problem-recognition checklist" note (optimal substructure? overlapping subproblems? discrete/independent subproblems?) built now as its own reference note, or should it wait until more DP-adjacent chapters exist in other sources to pull from?
- The book explicitly defers naming "memoization" and "tabulation" as formal terms — do you want a short cross-reference stub here to a future node (e.g., from a different source) that covers memoization explicitly, once one exists in this vault?

## Practice
- Exercises: [[Chapter 11 - Exercises]] · Answers: [[Chapter 11 - Exercises - Answers]]
- Quiz: [[Chapter 11 - Quiz]] · Answers: [[Chapter 11 - Quiz - Answers]]
- First-principles assignments: [[Chapter 11 - First-Principles Assignments]] · Answers: [[Chapter 11 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/grokking-algorithms/ch11` — see [[Grokking Algorithms - Flashcards]]

## Video
- [Animations from Grokking Algorithms (Manning Publications, feat. author Aditya Bhargava)](https://www.youtube.com/watch?v=oo_sb4luiPo) — the same official preview reel referenced in earlier chapters' notes; it does not specifically demonstrate the dynamic-programming grids, but is the book's own animation style for the visual intuition behind its algorithms.

## Sources (external, beyond the original material)
- [What is the difference between memoization and dynamic programming? (Stack Overflow)](https://stackoverflow.com/questions/6184869/what-is-the-difference-between-memoization-and-dynamic-programming/6185005) — community-standard distinction between memoization (top-down, recursive + cache) and tabulation (bottom-up, iterative grid-fill, which is what this chapter actually builds without naming it).
- [Dynamic programming — Top-down vs. bottom-up approach (Wikipedia)](https://en.wikipedia.org/wiki/Dynamic_programming) — formal definition of the two DP preconditions (optimal substructure, overlapping subproblems) that this chapter's recap gestures at informally.
- [Knapsack problem (Wikipedia)](https://en.wikipedia.org/wiki/Knapsack_problem) — real-world applications (capital budgeting, cargo loading, cryptography) and the NP-hard-but-pseudo-polynomial nuance this chapter doesn't mention.
- [0/1 Knapsack in practice — a deep guide (TheLinuxCode)](https://thelinuxcode.com/01-knapsack-in-practice-a-deep-guide-for-0-1-knapsack-problem0945/) — practitioner framing of where 0/1 knapsack shows up in modern systems (ad budgets, edge-device telemetry, serverless job bundling).
- [Longest Common Subsequence (Fermi wiki)](https://fermi.ai/wiki/cs-algo-longest-common-subsequence) — connects this chapter's LCS grid directly to `diff`/version control and to Needleman–Wunsch/Smith–Waterman bioinformatics sequence alignment, plus the Strong Exponential Time Hypothesis lower bound on beating O(mn) time.
- [Longest common subsequence (Wikipedia)](https://en.wikipedia.org/wiki/Longest_common_subsequence) — formal definition and the note that LCS is not necessarily unique, with potentially exponentially many longest common subsequences.

## Footnotes
The book's own appendix back matter (Appendix C, "Answers to exercises," PDF p. 302 onward) holds this chapter's own exercise answers (11.1, 11.2, 11.3) rather than numbered endnotes — there is no separate "Notes" chapter of citations in this book. No numbered footnote markers appear in this chapter's own text.

## Claude's pick — what I'd flag as most important
- **The laptop-row 4 lb cell ($2,000 + $1,500 leftover-space lookup = $3,500) is the single moment the entire chapter is built around** — every other explanation in the FAQ section is really just elaborating on, or stress-testing the boundaries of, this one "reach back into an already-solved smaller subproblem" move.
- **The discrete-subproblems requirement (the Paris FAQ) is the most practically dangerous thing to forget**, because it's easy to *think* you're using dynamic programming correctly on a real problem (a scheduling or allocation problem with real-world interdependencies between choices) when the dependency between items silently breaks the technique's core assumption.
- **The substring-vs-subsequence contrast (hard reset to 0 vs. carry-forward max) is worth memorizing as a template**, because the two formulas are a direct, concrete illustration of how a tiny tweak to a DP recurrence encodes a completely different real-world rule (contiguity required vs. order-only), which is exactly the kind of "discovered, not derived" formula design the book admits DP requires.

## Related
- Previous: [[Chapter 10 - Greedy Algorithms]]
- Next: [[Chapter 12 - K-Nearest Neighbors]]
- MOC: [[Grokking Algorithms - MOC]]
- Cheat Sheet: [[Grokking Algorithms - Cheat Sheet]]
