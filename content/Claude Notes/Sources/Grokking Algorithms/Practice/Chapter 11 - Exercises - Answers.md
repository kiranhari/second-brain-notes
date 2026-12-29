---
title: "Chapter 11 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 11 — Exercises — Answers

Full worked answers for [[Chapter 11 - Exercises]].

### 1. The mechanical keyboard (book's exercise 11.1)
At 1 lb capacity, the current best (from the guitar row) is $1,500 (guitar). The keyboard is also 1 lb and worth $1,000 — strictly worse than the guitar at the same weight, so `max($1,500, $1,000) = $1,500` — **don't take it**, the guitar still wins at every capacity the keyboard could occupy. Adding its row to the grid doesn't change any cell's value (including the final 4 lb answer, which stays $3,500 guitar+laptop), because the keyboard is never better than something already in the grid at the same or smaller weight.

### 2. The camping knapsack (book's exercise 11.2)
Items: Water (3 lb, 10), Book (1 lb, 3), Food (2 lb, 9), Jacket (2 lb, 5), Camera (1 lb, 6); capacity 6 lb.

Filling the grid row by row (rows = items in the order given; columns = capacity 0–6):

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| **Water (3,10)** | 0 | 0 | 0 | 10 | 10 | 10 | 10 |
| **+Book (1,3)** | 0 | 3 | 3 | 10 | 13 | 13 | 13 |
| **+Food (2,9)** | 0 | 3 | 9 | 12 | 13 | 19 | 22 |
| **+Jacket (2,5)** | 0 | 3 | 9 | 12 | 14 | 19 | 22 |
| **+Camera (1,6)** | 0 | 6 | 9 | 15 | 18 | 20 | **25** |

Final answer: **$25**, achieved by taking **Water + Food + Camera** (3 lb + 2 lb + 1 lb = 6 lb exactly, 10 + 9 + 6 = 25). Tracing backward from the bottom-right cell: the Camera row's 6 lb cell (25) differs from the Jacket row's 6 lb cell (22), so Camera was taken, leaving 5 lb; the Jacket row's 5 lb cell (19) equals the Food row's 5 lb cell (19), so Jacket was *not* taken; the Food row's 5 lb cell (19) differs from the Book row's 5 lb cell (13), so Food was taken, leaving 3 lb; the Book row's 3 lb cell (10) equals the Water row's 3 lb cell (10), so Book was *not* taken; the Water row's 3 lb cell (10) differs from the empty-grid's 3 lb cell (0), so Water was taken. This matches `Examples/dynamic_programming.py`'s own `knapsack()` output exactly.

### 3. Longest common substring: `blue` vs. `clues` (book's exercise 11.3)
Grid (rows = `blue`, columns = `clues`), using the substring formula (match → diagonal+1, mismatch → 0):

| | (empty) | C | L | U | E | S |
|---|---|---|---|---|---|---|
| **(empty)** | 0 | 0 | 0 | 0 | 0 | 0 |
| **B** | 0 | 0 | 0 | 0 | 0 | 0 |
| **L** | 0 | 0 | 1 | 0 | 0 | 0 |
| **U** | 0 | 0 | 0 | 2 | 0 | 0 |
| **E** | 0 | 0 | 0 | 0 | 3 | 0 |

The largest value in the grid is **3**, at the (E, E) cell — the longest common substring is **`lue`** (3 letters, contiguous, matching the tail of `blue` and the middle of `c-LUE-s`).

### 4. Longest common subsequence: `blue` vs. `clues`
Grid using the subsequence formula (match → diagonal+1, mismatch → max(top, left) rather than 0):

| | (empty) | C | L | U | E | S |
|---|---|---|---|---|---|---|
| **(empty)** | 0 | 0 | 0 | 0 | 0 | 0 |
| **B** | 0 | 0 | 0 | 0 | 0 | 0 |
| **L** | 0 | 0 | 1 | 1 | 1 | 1 |
| **U** | 0 | 0 | 1 | 2 | 2 | 2 |
| **E** | 0 | 0 | 1 | 2 | 3 | 3 |

The bottom-right (and grid-max) value is also **3** — same length as the substring answer, because `lue` happens to already be contiguous in both words, so allowing gaps doesn't find anything longer here. This is a useful edge case to notice: **longest common subsequence's length is always ≥ longest common substring's length for the same two strings** (any valid substring is automatically also a valid subsequence), but they're only *equal* when the best contiguous match also happens to be the best gapped match — which won't be true for every pair of strings (e.g., `hish`/`vista` in the chapter body has substring length 2, but a subsequence-allowing comparison can sometimes do at least as well or better by stitching together non-adjacent matches).

### 5. Would greedy reach the same $3,500 knapsack answer?
Value-per-pound ratios: guitar $1,500/1 lb = 1,500/lb; stereo $3,000/4 lb = 750/lb; laptop $2,000/3 lb ≈ 667/lb. Greedy's rule ("take the best ratio first, then the next, as space allows") would take the **guitar** first (1,500/lb, 1 lb used, 3 lb left), then compare the remaining options: stereo doesn't fit in 3 lb, so take the **laptop** next (3 lb, fits exactly) — guitar + laptop = $3,500. In this *specific* instance, greedy-by-ratio actually lands on the same answer as DP, because the ratio-ranking happens to align with the true optimal combination. This is **not guaranteed** in general — chapter 10's own stereo-vs-(guitar+laptop) framing shows a different greedy rule ("take the single highest-value item that fits") would have grabbed the stereo ($3,000) and stopped, missing the better $3,500 combination entirely. The lesson: greedy's correctness depends entirely on *which* greedy rule you pick and whether that rule happens to align with the problem's actual optimal substructure — DP's $3,500 is guaranteed optimal regardless of which items happen to rank well by any single heuristic; greedy's answer is only ever a lucky (or unlucky) approximation unless the problem has been proven to have the matroid-like structure where greedy is provably optimal (true for the *fractional* knapsack problem, not guaranteed for 0/1).

### 6. Why linked/conditional items break the standard knapsack grid
This is a direct restatement of the chapter's own Paris-dependency FAQ answer, applied to a new pair of items. The knapsack grid's cell formula assumes each item's weight and value are **fixed constants**, independent of which other items get chosen — `with_item = values[i-1] + grid[i-1][c - weights[i-1]]` only works because `weights[i-1]` is a single number that doesn't change depending on the row above. If item A's presence changes item B's *effective weight* (not just its value), then `grid[i-1][c - weights[i-1]]` is no longer looking up the correct subproblem — the lookup's capacity offset would need to be different depending on whether A was already taken, but the grid has no mechanism to track "was A taken" as part of its state; it only tracks "which row, which capacity." Mechanically, if you force the unmodified formula to run anyway, it will silently compute the wrong answer: it will use B's full (un-discounted) weight even in branches where A was taken, understating how much capacity is actually left over, and potentially rejecting a combination that's actually optimal once the discount is accounted for. The textbook fix (not covered in this chapter) is to expand the grid's *state* itself — e.g., add a dimension or a conditional branch tracking "was A taken" — which the book explicitly says this chapter's simple 2D grid cannot express.

### 7. Designing a DP grid for a course-selection-under-budget problem
This problem is structurally the **closest possible analogue to the 0/1 knapsack grid**, not the longest-common-X grids — it has the same shape: a hard capacity constraint (dollars, playing the role of weight-capacity), a set of discrete, all-or-nothing choices (each course taken or skipped, no partial enrollment), and a value you're maximizing (total skill value) that's independent across items (no course's skill value changes depending on which other courses you took — unless, per question 6, courses share prerequisites, which would break this). Proposed grid: **rows = courses, columns = budget amounts from $0 up to the total budget**; cell value = max total skill value achievable using the first *i* courses within budget *c*; formula = `max(grid[i-1][c], skill[i] + grid[i-1][c - cost[i]])` whenever `cost[i] <= c`, else `grid[i-1][c]` — identical in shape to the knapsack formula, just with "dollars" substituted for "pounds" and "skill value" for "stolen-goods value." The answer would live in the grid's last cell (bottom-right), exactly like knapsack, not as the grid's maximum (that pattern is specific to the longest-common-X problems, where a run can "break" partway through).
