---
title: "Chapter 1.4 — Analysis of Algorithms"
source: "Algorithms, 4th Edition"
authors: ["Robert Sedgewick", "Kevin Wayne"]
tags: ["algorithms", "java", "computer-science", "performance-analysis", "big-o"]
---

> [!cite] Source
> Sedgewick, R. and Wayne, K. *Algorithms, 4th Edition*. Addison-Wesley, 2011. Section 1.4, "Analysis of Algorithms," pages 172–215.

> [!summary] In one paragraph
> This section teaches a disciplined, repeatable way to predict how an algorithm's running time and memory usage grow as the input size N grows, without needing to run the program on every possible input. The method has three legs: a **mathematical model** (count how many times each statement runs, using tilde approximations to keep only the dominant term), **empirical measurement** (`Stopwatch`, `DoublingTest`, `DoublingRatio`), and **order-of-growth classification** (constant, logarithmic, linear, linearithmic, quadratic, cubic, exponential). The running example is `ThreeSum`, whose brute-force ~N³/6 cost is improved to ~N² (`ThreeSumFast`) and even ~N lg N (via a different formulation). The section ends with memory-usage accounting rules for Java's primitive types, objects, arrays, and strings.

## Why this matters

Writing correct code is step one. The second most common mistake in programming (after premature optimization) is **ignoring performance entirely** — shipping a quadratic algorithm where a linearithmic one was available, and only discovering the problem when the input grows past what anyone tested. This section gives a vocabulary and method for noticing that problem *before* it happens: by predicting cost from code structure (not just guessing from benchmarks on toy inputs), you can tell in advance whether an algorithm will finish in a second, a minute, or never, for the input size you actually care about.

## Direct quotes

> "An impossibly slow program is almost as useless as an incorrect one." (p. 205)

> "Premature optimization is the root of all evil... (or at least most of it) in programming." — C.A.R. Hoare, qualified by Donald Knuth (p. 205)

> "We say 'ThreeSum uses ~N³/2 array accesses' and 'the number of times cnt++ is executed in ThreeSum is ~N³/6 in the worst case,' which is a bit more verbose but much more informative than the statement 'the running time of ThreeSum is O(N³).'" (p. 207)

## The chapter in full

### The scientific method, applied to algorithms

The book insists on treating performance analysis like an experimental science:
1. Observe a characteristic of the program's behavior.
2. Hypothesize a model consistent with the observation.
3. Predict what the model implies for other cases.
4. Verify the prediction with new experiments.
5. Repeat until hypothesis and observations agree.

Two ground rules make this work: experiments must be **reproducible** (someone else can rerun them and get consistent results), and hypotheses must be **falsifiable** (there has to be some experiment that could disprove them). This is why the book avoids vague claims like "the program is fast" in favor of precise, testable ones like "T(N) ~ aN³".

### Running example: `ThreeSum`

```java
public class ThreeSum
{
    public static int count(int[] a)
    {
        int N = a.length;
        int cnt = 0;
        for (int i = 0; i < N; i++)
            for (int j = i+1; j < N; j++)
                for (int k = j+1; k < N; k++)
                    if (a[i] + a[j] + a[k] == 0)
                        cnt++;
        return cnt;
    }
}
```

Brute-force triple-nested loop: for every unordered triple `i < j < k`, test whether the three numbers sum to zero. Used throughout the section as the subject of every analysis technique.

### Measuring running time: `Stopwatch`

A tiny ADT wrapping `System.currentTimeMillis()`:

```java
public class Stopwatch
{
    private final long start;
    public Stopwatch() { start = System.currentTimeMillis(); }
    public double elapsedTime()
    { return (System.currentTimeMillis() - start) / 1000.0; }
}
```

`DoublingTest` uses it to time `ThreeSum.count()` on random arrays of size N = 250, 500, 1000, 2000, ..., doubling N each time, and prints the ratio of consecutive times. If that ratio approaches 8 as N grows, it is experimental evidence that running time is proportional to N³ (because doubling N in an N³ formula multiplies the time by 2³ = 8).

### Knuth's mathematical-model approach

Count, for every statement in the program, the **cost** (time per execution) times the **frequency** (number of times it executes), and sum over all statements. For `ThreeSum`, the frequency of the innermost comparison `a[i]+a[j]+a[k]==0` is exactly the number of triples `i<j<k` in a set of N elements: `C(N,3) = N(N-1)(N-2)/6`.

**Tilde approximation**: write `f(N) ~ g(N)` when `lim(N→∞) f(N)/g(N) = 1`. This lets you drop all but the leading term and its coefficient, discarding lower-order terms that vanish in relative importance as N grows. For example `N(N-1)(N-2)/6 ~ N³/6`. The formal definition only talks about the limit — it says nothing about small N, where a `~N³/6` formula can be a poor estimate.

**Property A**: the order of growth of the running time of `ThreeSum` (p. 177) is N³, derived by counting array accesses: each triple requires 6 array accesses (3 reads for the sum's three terms, and... — the book counts the total array-access frequency as ~N³/2, and shows the `cnt++` frequency as ~N³/6, giving two different but both-correct precise statements depending on the cost model chosen).

### Cost models

A **cost model** specifies which operations in the program are counted (e.g., "array accesses" vs. "comparisons" vs. "instructions"). Different cost models yield different precise formulas for the same algorithm, but they generally agree on the **order of growth** — which is why order-of-growth classification is the most portable, most commonly quoted fact about an algorithm.

**Property vs. Proposition** (terminology used throughout the book): a **property** is a fact demonstrated by experiment (empirically observed, potentially open to revision); a **proposition** is a fact proven mathematically (a theorem, not subject to experimental refutation). The book consistently labels claims one way or the other so the reader knows the epistemic status of each one.

### Order-of-growth classifications

| Order of growth | Name | Typical code example | `ThreeSum`-scale description |
|---|---|---|---|
| 1 | constant | `a = b + c` | an operation whose cost does not depend on N |
| log N | logarithmic | binary search | halving the problem each step |
| N | linear | find the maximum of N items | one pass over the input |
| N log N | linearithmic | mergesort, or sort-then-binary-search | divide-and-conquer, or sort + log-time lookup |
| N² | quadratic | check all pairs (`TwoSum`, nested double loop) | the improved `ThreeSumFast` |
| N³ | cubic | check all triples (`ThreeSum` itself) | the brute-force baseline |
| 2^N | exponential | check all subsets | enumerate all combinations |

Each order-of-growth class corresponds to a different shape on a standard plot (running time vs. N) and a different slope on a **log-log plot** (log of running time vs. log of N) — on a log-log plot a power law `aN^b` appears as a straight line with slope `b`, which is exactly what makes the doubling-ratio test work: the ratio of consecutive running times converges to `2^b`.

### Developing a mathematical model — the book's 4-step method

1. Decide on a set of operations to count (the cost model).
2. Determine the number of times the operations are performed for a specific input (exact or tilde-approximate count).
3. Find the worst case (or average case, or best case) by reasoning about the input that produces the maximum (or typical, or minimum) count.
4. Express the result as a tilde-approximation in terms of the input size N.

Applied to `BinarySearch.rank()` (the `Whitelist` client of Section 1.1): Property — "binary search uses at most 1 + lg N compares to search in a sorted array of size N." This is a **worst-case performance guarantee** — it is proven to hold for *every* possible input of size N, not just typical ones.

### Designing faster algorithms: the 2-sum/3-sum case study

- `TwoSum` (brute force, O(N²)): check every pair.
- `TwoSumFast` (O(N log N)): sort the array first (N log N), then for each `a[i]` use **binary search** to check whether `-a[i]` is present (N × log N). Net: ~N log N, dramatically better than N² for large N.
- `ThreeSum` (brute force, O(N³)): check every triple.
- `ThreeSumFast` (O(N² log N), described as "~N² in practice" after the dominant quadratic term from pair enumeration): sort first, then for each pair `(i,j)` binary-search for `-(a[i]+a[j])`. This drops a full order of magnitude in the exponent, from cubic to quadratic.

This is the chapter's central lesson in miniature: the *same problem*, solved two different ways, has wildly different costs at scale — and a mathematical model lets you predict which to use before ever running either one on a huge input.

A **lower bound** on a problem (distinct from an algorithm's running time) states the best any algorithm could possibly do for that problem; the book notes establishing tight lower bounds is often much harder than designing a good algorithm, and that gap between the best known algorithm and the best known lower bound remains open for many problems.

### `DoublingRatio` and predicting running time

**Proposition C**: if `T(N) ~ aN^b`, then `T(2N)/T(N) → 2^b` as N grows. So: run the doubling experiment, compute the ratio of consecutive times, and if it converges to a constant `r`, estimate `b = lg(r)`. Once `a` and `b` are known from a few data points, `T(N) = a·N^b` predicts running time for *any* N, including N values far too large to actually test — critical for judging feasibility against hardware limits (and historically, Moore's Law: hardware roughly doubling in power every two years, versus an algorithm whose cost grows faster than input size, which can outrun any amount of hardware improvement).

### Caveats (reasons empirical results can mislead)

- **Large constants**: a lower-order-growth algorithm with a huge hidden constant can lose to a higher-order one for all "reasonable" N.
- **Nondominant inner loop**: the "obviously expensive" operation you counted might not actually dominate the real running time.
- **Instruction time**: not all instructions take the same number of machine cycles; caching and memory-hierarchy effects can swamp the analysis.
- **System considerations**: multiprogramming, garbage collection, JIT warm-up, and other processes sharing the machine add noise.
- **Too close to call**: distinguishing, say, linear from linearithmic experimentally requires care, because for a wide practical range of N their plots nearly coincide (14N and N lg N are close for N between 16,000 and 32,000).
- **Strong dependence on inputs**: running time can vary wildly across different inputs of the *same* size (see below).
- **Multiple problem parameters**: many real algorithms' cost depends on more than one input characteristic (not just "N" but, e.g., N and the number of distinct values).

### Coping with dependence on inputs

- **Input models**: explicitly state the assumed statistical distribution of inputs (e.g., "N numbers drawn uniformly at random from [−M, M]"), so that "average case" is well-defined and reproducible.
- **Worst-case performance guarantees**: prove a bound that holds for *every* input of size N, no matter how adversarial. **Proposition D**: the `Bag`, `Stack`, and `Queue` operations (from Section 1.3) all take O(1) time in the worst case (no dependence on how many items are in the collection).
- **Randomized algorithms**: deliberately randomize part of the algorithm so that no adversary can construct a permanently bad input — the worst case becomes vanishingly unlikely rather than impossible.
- **Sequences of operations / amortized analysis**: some individual operations are worst-case expensive, but no *long sequence* of operations can be expensive on average. **Proposition E**: starting from an empty data structure, any sequence of M push/pop operations on a `ResizingArrayStack` takes O(M) time total — even though any single `push()` that triggers a resize costs O(N), the *rare* expensive operations are "paid for" by many cheap ones, so the amortized (averaged-over-the-sequence) cost per operation is O(1).

### Memory usage

Rules of thumb for a 64-bit JVM (the book's defaults: 8-byte references, 16-byte object overhead, padding to a multiple of 8 bytes):

| Type | Bytes |
|---|---|
| `boolean`, `byte` | 1 |
| `char`, `short` | 2 |
| `int`, `float` | 4 |
| `long`, `double` | 8 |
| object reference | 8 |
| object overhead (class pointer + GC/sync info) | 16 |
| padding | to a multiple of 8 |

**Objects**: total = 16 (overhead) + sum of instance-variable sizes + padding. Example: `Integer` wraps one `int` → 16 + 4 + 4 (padding) = 24 bytes. `Date` (three `int`s: day, month, year) → 16 + 4+4+4 + 4 (padding) = 32 bytes.

**Inner (non-static nested) classes** pay an *extra* 8 bytes for the hidden reference to their enclosing instance. A linked-list `Node` holding an `Item` reference and a `Node` reference: 16 (overhead) + 8 (item ref) + 8 (next ref) + 8 (enclosing-instance ref) = 40 bytes. Combined with a 24-byte `Integer` payload, a linked-list `Stack<Integer>` holding N integers costs ~32 + 64N bytes total (32 for the Stack object itself; 64 = 40 for each Node + 24 for each boxed Integer).

**Arrays**: 24 bytes of header (16 overhead + 4 length + 4 padding) plus the raw data. `int[N]` → 24 + 4N bytes. `double[N]` → 24 + 8N bytes. An array of objects is an array of *references*: `Date[N]` → 24 (array overhead) + 8N (references) + 32N (the Date objects themselves) = 24 + 40N bytes. A 2-D `double[M][N]` is an array of M row-arrays: ~8MN bytes dominates for large M, N.

**Strings**: a `String` object itself is 40 bytes (16 overhead + 3 ints for offset/count/hash + 8 for the char-array reference + padding), *plus* the shared backing `char[]` array, which costs 24 + 2N bytes for N characters. Critically, **`substring()` does not copy characters** — the new `String` object just stores a different `offset`/`count` into the *same* backing array, so creating a substring takes constant time and constant extra space, no matter how long the original string or the substring is. This aliasing is only safe because `String` is immutable.

### Perspective

Two opposite mistakes dominate: over-optimizing code that didn't need it (producing complicated, hard-to-maintain code for no real benefit, especially when the "slow" program already finishes in an instant or when debugging time would exceed the time saved), and under-optimizing by reflexively reaching for brute force when a well-known faster algorithm (often not much more complicated) is available and the problem size is large. The book's implicit methodology throughout — model the cost, hypothesize an order of growth, verify experimentally — is meant to be applied habitually, not as a one-off exercise.

## Core concepts

| Concept | Definition | Example from chapter |
|---|---|---|
| Tilde approximation | `f(N) ~ g(N)` iff `f(N)/g(N) → 1` as N → ∞ | `N(N-1)(N-2)/6 ~ N³/6` |
| Order of growth | The dominant term's shape, ignoring constants and lower-order terms | N³ for `ThreeSum` |
| Cost model | The specific operation(s) counted | array accesses, or `cnt++` executions |
| Property | An empirically observed fact | doubling ratio approaches 8 |
| Proposition | A mathematically proven fact | Proposition A–E |
| Worst-case guarantee | A bound proven to hold for every input of size N | O(1) worst case for Bag/Stack/Queue ops |
| Amortized analysis | Bounding the *total* cost of a long sequence of operations | O(M) total for M stack ops |
| Big-O | Asymptotic *upper* bound: `f(N)` is O(g(N)) if `∃c,N₀: |f(N)| ≤ c·g(N)` for `N>N₀` | used for worst-case theory, less useful for prediction |

## Explain it simply

Imagine you are told "this errand takes about an hour." That is like Big-O — an upper bound, useful for planning your day, but it does not tell you if the errand usually takes 55 minutes or 5 minutes. The book prefers to say "this errand takes about 50 minutes, give or take," which is more useful for deciding whether to run three errands back-to-back. Tilde approximations and precise cost-model counts are the "50 minutes" version; Big-O is the "about an hour, I promise no more" version. Both are true and useful, but only one helps you make a confident prediction about exactly how long things will take as the workload grows.

## First-principles breakdown

- **Ground truth 1**: a computer executes a bounded number of instructions per second. Running time is therefore, fundamentally, a count of instructions multiplied by time-per-instruction.
- **Ground truth 2**: for most algorithms the *number* of instructions executed is a function of the input size N, determined entirely by the code's control-flow structure (loop bounds, nesting).
- **Derived idea**: if you can count, as a function of N, how many times each line executes (frequency), and you know the relative cost of each line, you can predict total running time *without running the program* — this is the entire justification for static, pre-execution cost analysis.
- **Derived idea**: because only the fastest-growing term matters as N gets large, you are free to discard everything except the leading term and its coefficient (tilde approximation) — this is why algorithms with the same order of growth are considered "the same" for large-N purposes, even if their exact formulas differ.
- **Assumption being made**: that the input distribution is either adversarial (worst case) or has some known statistical shape (average case under a stated input model) — "performance" is otherwise not even a well-defined question, since running time can vary arbitrarily across inputs of the same size.

## Visual representation

```mermaid
flowchart TD
    A["Write/observe code"] --> B["Choose cost model<br/>(what to count)"]
    B --> C["Count frequency of<br/>each operation as f(N)"]
    C --> D["Tilde-approximate:<br/>keep leading term"]
    D --> E["Classify order of growth<br/>(1, log N, N, N log N, N², N³, 2^N)"]
    E --> F["Predict running time<br/>for large N"]
    F --> G{"Verify with<br/>DoublingTest / DoublingRatio"}
    G -->|"ratio matches<br/>predicted 2^b"| H["Model confirmed"]
    G -->|"ratio doesn't match"| B
```

```mermaid
graph LR
    subgraph "2-sum / 3-sum improvement"
    TS["TwoSum<br/>O(N²)"] -->|"sort + binary search"| TSF["TwoSumFast<br/>O(N log N)"]
    THS["ThreeSum<br/>O(N³)"] -->|"sort + binary search per pair"| THSF["ThreeSumFast<br/>O(N² log N)"]
    end
```

## Worked example

See `Examples/ThreeSum.java`, `Examples/ThreeSumFast.java`, `Examples/Stopwatch.java`, and `Examples/DoublingRatio.java` — a minimal but real reimplementation of the chapter's core demonstration: brute-force vs. improved triple-sum counting, timed and compared via doubling ratios.

## Real-world implementation guide

- Before optimizing anything, write the brute-force version first, verify it is correct, and only then ask whether its order of growth is acceptable for your real input sizes.
- When comparing two implementations of the same problem, always sort/preprocess *outside* the timed region unless preprocessing cost is part of the question you are answering — conflating the two is a common source of misleading benchmark numbers.
- Treat "the doubling ratio is close to 8" as a hypothesis to report with a confidence level, not a certainty — rerun with more trials (as Exercise 1.4.39 suggests) before trusting a noisy single run, especially on a shared or throttled machine.
- When estimating memory, remember that `substring()`-style aliasing means the apparent "many small strings" footprint is often dominated by one shared backing array — profile actual heap usage before assuming a naive per-object calculation is right.
- Use amortized-analysis thinking whenever you see "occasionally expensive, usually cheap" operations (resizing arrays, hash table rehashing, garbage collection cycles) — a single expensive operation does not mean the data structure is slow overall.

## What the source doesn't tell you — community perspective

Modern JIT compilers (HotSpot) make Java's actual constant-time behavior much harder to predict from source code alone than the book's byte-accounting tables suggest: escape analysis can stack-allocate short-lived objects (avoiding heap overhead entirely), and JIT inlining can eliminate much of the method-call overhead the book's cost models implicitly include. The book's memory formulas (16-byte overhead, padding to 8 bytes) are accurate defaults for HotSpot on 64-bit JVMs *without* compressed OOPs disabled, but newer JVMs increasingly use compressed object pointers by default, which changes some of these numbers (e.g., references can be 4 bytes instead of 8 for heaps under ~32GB) — worth checking `-XX:+PrintFlagsFinal | grep UseCompressedOops` on your actual JVM rather than trusting the book's numbers verbatim for serious capacity planning. On the algorithmic side, the book's "big-Oh is not useful for prediction" argument (favoring tilde approximations) is itself debated in the broader CS community — competitive-programming and systems-engineering practitioners often *do* rely on Big-O/Big-Theta as the primary vocabulary, precisely because in practice measuring the exact constant is rarely worth the effort and ecosystem tooling (profilers, complexity analyzers) is built around asymptotic classes, not tilde formulas.

## Deeper commentary

The 2-sum/3-sum case study is a deliberately simplified stand-in for one of the most important ideas in all of algorithm design: that the "obvious" brute-force algorithm is frequently *not* close to optimal, and that sorting — an O(N log N) preprocessing step — is one of the cheapest, most general-purpose tools for unlocking a faster algorithm (via binary search, two-pointer scans, or other sorted-order tricks) for an enormous class of problems. The chapter's insistence on "lower bounds are hard" is also a quiet introduction to computational complexity theory: for `ThreeSum` specifically, whether an O(N²⁻ᵋ) algorithm exists for any ε > 0 was an open problem in the field for decades (the "3SUM conjecture"), used as a hardness assumption for proving many other problems hard — a fact the book does not mention here but that gives this toy example surprising research weight.

## In your own words

>

## Practical takeaways

- Choose a cost model (what to count) before trying to analyze or compare algorithms — "how fast is it" is not a well-formed question without one.
- Order of growth, not exact formula, is usually what matters for deciding between algorithms at scale.
- Doubling experiments (`DoublingRatio`) are the fastest practical way to *estimate* an unknown algorithm's order of growth empirically, via `T(2N)/T(N) → 2^b`.
- Worst-case guarantees, randomization, and amortized analysis are three different tools for taming "performance depends heavily on which input you got" — know which one applies to your situation.
- Memory accounting in Java follows simple, mechanical rules (16-byte object overhead, 8-byte references, padding to 8) that are worth memorizing for back-of-envelope capacity estimates.

## Questions to decide

- For your current project, do you actually know the order of growth of your hot-path code, or have you only ever observed it on small test inputs?
- Is there a sorting-based or binary-search-based speedup available for a brute-force all-pairs or all-triples check you currently have in production?
- Where in your codebase would amortized-cost reasoning (rather than worst-case-per-call reasoning) change whether a data structure choice looks acceptable?

## Practice

- [[Chapter 1.4 - Exercises]] / [[Chapter 1.4 - Answers|Answers]]
- [[Chapter 1.4 - Quiz]] / [[Chapter 1.4 - Quiz - Answers|Answers]]
- [[Chapter 1.4 - First-Principles Assignments]] / [[Chapter 1.4 - First-Principles Assignments - Answers|Answers]]

## Sources

- Sedgewick, R. and Wayne, K. *Algorithms, 4th Edition*, Section 1.4, pp. 172–215.
- [3SUM problem — Wikipedia](https://en.wikipedia.org/wiki/3SUM) (background on the 3SUM conjecture referenced in Deeper commentary)
- [HotSpot Compressed Oops — OpenJDK Wiki](https://wiki.openjdk.org/display/HotSpot/CompressedOops) (background on modern JVM memory layout referenced in community perspective)

## Footnotes

- Page references in this note are to the printed 4th edition (2011).

## Claude's pick

The 2-sum → 3-sum case study is the single most valuable idea in this section: watching the *exact same problem* drop from cubic to quadratic (and from quadratic to linearithmic, for 2-sum) just by sorting first is the clearest, smallest possible demonstration of why "know your order of growth" is not academic — it is the difference between an algorithm that finishes and one that doesn't, on the same hardware, for the same problem.

## Related

- [[Chapter 1.1 - Basic Programming Model]]
- [[Chapter 1.3 - Bags, Queues, and Stacks]] (Proposition E's amortized analysis applies directly to `ResizingArrayStack` from this section)
- [[Chapter 1.5 - Case Study — Union-Find]]
