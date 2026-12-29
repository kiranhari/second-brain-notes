---
title: "Algorithms, 4th Edition — Flashcards"
tags: [book-notes, algorithms, flashcards]
---

# Algorithms, 4th Edition — Flashcards
Running spaced-repetition deck for this source. Uses the [Obsidian Spaced Repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition) community plugin syntax — install it via Settings → Community plugins → browse → "Spaced Repetition" to get automated scheduling; this file works as plain Markdown even without the plugin.

## Chapter 1.1 — Basic Programming Model
#flashcards/algorithms-4e/ch1-1

What are Java's four core primitive data types introduced in this section?::`int`, `double`, `boolean`, `char`

What does casting `(int) 3.7` evaluate to, and why?::`3` — casting to `int` truncates the fractional part, it does not round.

What is the value of `5 / 3` as an `int` expression in Java?::`1` (integer division truncates toward zero, discarding the remainder)

What are the six types of Java statements this section introduces?::Declarations, assignments, conditionals, loops, calls, and returns.

What is "aliasing" in the context of Java arrays?::When two variable names refer to the same underlying array object, so mutating the array through one name is visible through the other.

Why can a method mutate the contents of an array argument even though Java is "pass by value"?::Because the *value passed* is the array reference itself — a copy of the reference, which still points at the same shared array storage; the contents are never copied.

What are the three rules of thumb for a correct recursive method, per the book?::(1) It has a base case. (2) Recursive calls address subproblems that are strictly smaller, converging to the base case. (3) Subproblems addressed by different recursive calls do not overlap.

Why does `mid = lo + (hi - lo) / 2` avoid a bug that `mid = (lo + hi) / 2` has?::The latter can integer-overflow when `lo + hi` exceeds `Integer.MAX_VALUE`; the former never sums two large values since `hi - lo` is bounded by the array's size.

In binary search's `rank()` method, what does it return if `key` is not present in the array?::`-1`

What is an API, in the vocabulary this book uses?::A documented specification of a library's method signatures and behavior, serving as a contract between a client and an implementation, without describing the implementation itself.

What is the difference between a "client" and an "implementation" in this book's terminology?::A client is code that calls a method in another library; the implementation is the code that realizes the methods described in that library's API.

Why is standard input described as "consume-once"?::Once a program reads a value from standard input, it cannot reread or "rewind" to read that same value again.

What does piping (`java A | java B`) let you do that a fixed-size intermediate file does not?::Stream data directly from one program's standard output into another's standard input, incrementally, without ever needing to store the entire dataset in memory or on disk at once.

What is the "dangling else" problem in Java?::An `else` with no braces binds to the nearest preceding `if` that doesn't already have an `else`, which can differ from what the code's indentation visually suggests.

What classic bug did Joshua Bloch document in 2006 regarding binary search implementations, and how does this book's code avoid it?::Nearly all published binary search implementations used `(lo + hi) / 2`, which can integer-overflow; this book uses the overflow-safe `lo + (hi - lo) / 2` instead.

Why does Java's `StdOut.println(a)` on an array `a` print something like `@f62373` instead of the array's contents?::Because Java arrays don't override `toString()`, so printing an array directly prints its memory address rather than its elements.

What two operators are bitwise logical AND/OR (operate per bit position), as opposed to their boolean/short-circuit counterparts?::`&` (bitwise AND) and `|` (bitwise OR), as opposed to `&&` and `||`.

What three steps does creating a usable Java array require?::Declare the array name and type, create it with `new` (specifying its length), and initialize its values.

What is the whitelisting problem the book uses to motivate binary search?::Given a sorted list of valid account numbers (the whitelist), efficiently determine which incoming transaction numbers are *not* present in it, at a scale of millions of entries and lookups.

Why does brute-force linear search become infeasible for the book's whitelist example (1 million whitelist entries, 10 million transactions), while sort-then-binary-search does not?::Brute force costs `O(N)` per lookup, totaling `O(M·N)` across all lookups — far too slow at this scale — while sorting once (`O(N log N)`) plus `O(log N)` per binary search is many orders of magnitude cheaper when amortized across millions of lookups.

## Chapter 1.2 — Data Abstraction

Tag: `#flashcards/algorithms-4e/ch1-2`

What is an ADT (abstract data type)?::A data type whose representation is hidden from the client — the client can only interact through the operations defined in the API, not by directly manipulating the internal representation. #flashcards/algorithms-4e/ch1-2

What are the three essential properties every Java class providing an ADT needs?::(1) instance variables that define the state, (2) a constructor to create and initialize objects, (3) instance methods that implement operations. #flashcards/algorithms-4e/ch1-2

What is aliasing?::When two or more variables refer to the same object, so that a change made through one reference is visible through the other. #flashcards/algorithms-4e/ch1-2

Why does `a.equals(b)` differ from `a == b` for objects?::`==` compares references (are they the same object), while `.equals()` (when overridden) compares logical/value equality (do they represent the same value). #flashcards/algorithms-4e/ch1-2

What are the three properties of a valid `equals()` method?::Reflexive (x.equals(x) is true), symmetric (x.equals(y) iff y.equals(x)), transitive (if x.equals(y) and y.equals(z) then x.equals(z)), plus it must be consistent and handle null correctly. #flashcards/algorithms-4e/ch1-2

Why doesn't declaring a field `final` guarantee the object it refers to is immutable?::`final` only prevents the *reference* from being reassigned to point to a different object; if the referenced object itself is mutable (like a `Vector` or array), its contents can still be changed through that same reference. #flashcards/algorithms-4e/ch1-2

What is design by contract (in the context of assertions)?::An approach where a method's preconditions, postconditions, and invariants are made explicit (often via `assert` statements), establishing a contract between the method and its callers about what each side guarantees. #flashcards/algorithms-4e/ch1-2

## Chapter 1.3 — Bags, Queues, and Stacks

Tag: `#flashcards/algorithms-4e/ch1-3`

What is the defining removal order of a Stack vs. a Queue?::Stack is LIFO (last-in-first-out); Queue is FIFO (first-in-first-out). #flashcards/algorithms-4e/ch1-3

What is a Bag ADT, and what operations does it lack compared to Stack/Queue?::A Bag is a collection that supports adding items and iterating over them, but has no remove operation — it does not care about order. #flashcards/algorithms-4e/ch1-3

What is autoboxing?::Java's automatic conversion between a primitive type (e.g. `int`) and its corresponding wrapper class (e.g. `Integer`) when a context requires an object, such as using a primitive with a generic collection. #flashcards/algorithms-4e/ch1-3

What does implementing `Iterable<Item>` require?::An `iterator()` method that returns an object implementing `Iterator<Item>`, which itself provides `hasNext()` and `next()` — this is what makes the Java `foreach` loop work on your class. #flashcards/algorithms-4e/ch1-3

What is "loitering" in the context of array-based stacks?::Keeping an unnecessary reference to an object after it is logically removed, which prevents garbage collection from reclaiming that object's memory even though it's no longer needed. #flashcards/algorithms-4e/ch1-3

What is the resizing-array growth/shrink policy that keeps array-based stack operations O(1) amortized?::Double the array size when it becomes full on push; halve it (only) when usage drops to 1/4 of capacity on pop — the asymmetric 1/4 threshold (not 1/2) prevents thrashing on alternating push/pop sequences near the boundary. #flashcards/algorithms-4e/ch1-3

What two data structures does Dijkstra's two-stack algorithm use to evaluate a fully parenthesized arithmetic expression?::One stack for operators (`+`, `*`, `sqrt`, etc.) and one stack for operands (numbers) — closing parens trigger popping an operator and the needed operands, applying the operator, and pushing the result back. #flashcards/algorithms-4e/ch1-3

Why is `java.util.Stack` criticized in the book as having a "wide interface"?::It implements `List`, exposing many operations (like arbitrary-index access) beyond the minimal push/pop/peek/isEmpty needed for a true stack ADT, which weakens the abstraction and the guarantees the ADT is supposed to provide. #flashcards/algorithms-4e/ch1-3

## Chapter 1.4 — Analysis of Algorithms

Tag: `#flashcards/algorithms-4e/ch1-4`

What does `f(N) ~ g(N)` (tilde approximation) formally mean?::`lim(N→∞) f(N)/g(N) = 1` — i.e., f and g have the same leading-order term and coefficient, differing only in lower-order terms that vanish in relative significance as N grows. #flashcards/algorithms-4e/ch1-4

In the book's terminology, what's the difference between a "property" and a "proposition"?::A property is an empirically observed fact (from experiments); a proposition is a mathematically proven fact (a theorem). #flashcards/algorithms-4e/ch1-4

What does Proposition C say, and what is it used for?::If `T(N) ~ aN^b`, then `T(2N)/T(N) → 2^b` as N grows — this lets you estimate the exponent `b` from a doubling experiment's observed time ratio (`b = lg(ratio)`), without knowing `a` or `b` in advance. #flashcards/algorithms-4e/ch1-4

Why does the book argue Big-O notation is not useful for predicting or comparing algorithm performance?::Big-O only states an upper bound — actual performance can be much better, and two very differently-behaving functions can share the same O(g(N)) bound, so it doesn't pin down a precise growth rate the way a tilde approximation does. #flashcards/algorithms-4e/ch1-4

How does `TwoSumFast` achieve O(N log N) when `TwoSum` is O(N²)?::Sort the array first (O(N log N)), then for each element use binary search (O(log N)) to check whether its complement is present, for N searches total (O(N log N)) — replacing an O(N) linear scan per element with an O(log N) search per element. #flashcards/algorithms-4e/ch1-4

What is a worst-case performance guarantee, and give the book's example for Bag/Stack/Queue.::A bound proven to hold for every possible input of a given size, not just typical ones. Proposition D: Bag, Stack, and Queue operations all take O(1) time in the worst case. #flashcards/algorithms-4e/ch1-4

What is amortized analysis, and what does Proposition E conclude for ResizingArrayStack?::Bounding the *total* cost of a long sequence of operations rather than any single operation — Proposition E concludes that any sequence of M push/pop operations on a ResizingArrayStack costs O(M) total, i.e., O(1) amortized per operation, even though any single resizing push costs O(N) in isolation. #flashcards/algorithms-4e/ch1-4

Under the book's 64-bit memory rules, how many bytes does an `Integer` object use, and why?::24 bytes: 16 bytes of object overhead, 4 bytes for its one `int` instance variable, and 4 bytes of padding to round up to a multiple of 8. #flashcards/algorithms-4e/ch1-4

Why does `substring()` take constant time and constant extra memory regardless of string length?::Because `String` is immutable, a substring can safely share the *same* backing `char[]` array as the original string — the new `String` object just stores a different `offset` and `count`, with no characters copied. #flashcards/algorithms-4e/ch1-4

Name three of the book's "caveats" for why empirical experiments can mislead you about an algorithm's true order of growth.::Any three of: large hidden constants, a nondominant inner loop, instruction-time/caching effects, system/OS noise, growth rates too close to call experimentally, strong dependence on specific inputs, or dependence on multiple problem parameters. #flashcards/algorithms-4e/ch1-4

## Chapter 1.5 — Case Study: Union-Find

Tag: `#flashcards/algorithms-4e/ch1-5`

What invariant does quick-find maintain in its id[] array?::id[p] == id[q] if and only if p and q are in the same component — every site in a component shares the same id[] value. #flashcards/algorithms-4e/ch1-5

Why is quick-find's union() operation expensive?::Because it must scan (and potentially relabel) every entry in the id[] array to rename one component's identifier to the other's, making it O(N) per union. #flashcards/algorithms-4e/ch1-5

How does quick-union represent components differently from quick-find?::As a parent-link forest: id[i] is the name of another site in the same tree (possibly itself if i is a root), rather than a flat shared component identifier. #flashcards/algorithms-4e/ch1-5

What is the worst-case order of growth of quick-union, and what kind of input produces it?::O(N²) total, caused by a pathological input order (e.g. connecting 0-1, 0-2, 0-3, ... in sequence) that builds a single tall chain of height N-1. #flashcards/algorithms-4e/ch1-5

What is the key rule that defines weighted quick-union?::Always attach the root of the smaller tree under the root of the larger tree (tracked via a size array), rather than arbitrarily choosing which root becomes the child. #flashcards/algorithms-4e/ch1-5

What does Proposition H guarantee for weighted quick-union, and what is the core idea of its proof?::The depth of any node is at most lg N. Proof idea: whenever a node's depth increases by 1 (because its tree was the smaller one in a merge), the tree it now belongs to is at least double the size of its old tree, so depth can increase at most lg N times before reaching size N. #flashcards/algorithms-4e/ch1-5

What is path compression, and what does it do to future find() calls?::An optimization added to find() that relinks every node visited during the walk to the root directly to the root, flattening the tree so future find() calls on those nodes become much cheaper (near O(1)). #flashcards/algorithms-4e/ch1-5

What is the theoretical limit on union-find performance, even with weighted quick-union plus path compression?::Amortized cost per operation is bounded by the inverse Ackermann function (effectively under 5 for any practical N) but is proven, under the general cell-probe model of computation, to never be truly constant-time in the worst case — no algorithm can guarantee amortized constant time for this problem. #flashcards/algorithms-4e/ch1-5

What are the three algorithms covered in the union-find case study, in order of development, and their worst-case union/find cost?::Quick-find (O(1) find, O(N) union), quick-union (O(tree height) for both, which can be O(N)), and weighted quick-union (O(log N) for both, guaranteed). #flashcards/algorithms-4e/ch1-5

## Chapter 2.1 — Elementary Sorts

Tag: `#flashcards/algorithms-4e/ch2-1`

How many compares and exchanges does selection sort use on an array of length N, and how sensitive is this to input order?::~N²/2 compares and exactly N exchanges, always — completely insensitive to the initial order of the array. #flashcards/algorithms-4e/ch2-1

What is insertion sort's best case, and what input triggers it?::N-1 compares and 0 exchanges, triggered by an already-sorted array. #flashcards/algorithms-4e/ch2-1

What is an inversion, and what exact quantity does it equal for insertion sort?::A pair of entries out of order relative to each other; insertion sort's exchange count equals the array's inversion count exactly (Proposition C). #flashcards/algorithms-4e/ch2-1

What does it mean for an array to be "h-sorted"?::Every h-th entry, taken as its own subsequence, is internally sorted — i.e., h interleaved sorted subsequences. #flashcards/algorithms-4e/ch2-1

What increment sequence does the book's Shell.sort() implementation use?::1, 4, 13, 40, 121, 364, ... (h = 3h+1), starting below N/3 and decreasing to 1. #flashcards/algorithms-4e/ch2-1

What is the proven worst-case compare count for shellsort with the 3h+1 increment sequence?::O(N^3/2). #flashcards/algorithms-4e/ch2-1

Why is shellsort's code essentially identical to insertion sort's?::Because h-sorting a subsequence with stride h is mechanically the same operation as insertion sort, just decrementing by h instead of 1 when scanning backward. #flashcards/algorithms-4e/ch2-1

What is the difference between a "Property" and a "Proposition" in this book's vocabulary (as applied to sorting)?::A Property (e.g. Property D, E) is an empirically observed, hypothesis-level claim; a Proposition (e.g. A, B, C) is a mathematically proven fact. #flashcards/algorithms-4e/ch2-1

What three axioms must a valid `compareTo()` implementation satisfy to define a total order?::Reflexive, antisymmetric, and transitive. #flashcards/algorithms-4e/ch2-1

What are the two signature properties of selection sort highlighted in the text?::Its running time is insensitive to input order, and its data movement (exchanges) is minimal — exactly N, linear in array size. #flashcards/algorithms-4e/ch2-1

## Chapter 2.2 — Mergesort

Tag: `#flashcards/algorithms-4e/ch2-2`

What are mergesort's two defining tradeoffs?::Guaranteed N log N time, but O(N) extra space (not in-place). #flashcards/algorithms-4e/ch2-2

What recurrence does Proposition F use to derive top-down mergesort's compare count?::C(N) = C(⌊N/2⌋) + C(⌈N/2⌉) + N, which solves to ~N lg N. #flashcards/algorithms-4e/ch2-2

What is the key structural difference between top-down and bottom-up mergesort?::Top-down recursively splits the array first then merges on the way back up; bottom-up iteratively merges adjacent subarrays of doubling size, starting from size 1, with no recursion. #flashcards/algorithms-4e/ch2-2

What makes a sorting algorithm "compare-based"?::It can only learn about items by comparing keys pairwise — it cannot extract any other information about a key's value. #flashcards/algorithms-4e/ch2-2

What does Proposition I prove, and how (in one sentence)?::No compare-based sort can guarantee fewer than ~N lg N (exactly lg(N!)) compares, proved via a binary "compare tree" that must have at least N! leaves (one per possible permutation) and thus height ≥ lg(N!). #flashcards/algorithms-4e/ch2-2

What does Proposition J ("mergesort is asymptotically optimal") actually claim, precisely?::That mergesort's worst-case compare count (~N lg N, Proposition H) matches the proven lower bound for any compare-based algorithm (~N lg N, Proposition I) — optimal specifically in compare count, within the compare-based model. #flashcards/algorithms-4e/ch2-2

Name two limitations of mergesort's "optimality" that the book explicitly flags.::It is not optimal in space usage; the proven worst case may not reflect typical practical inputs; other costs (like array accesses) may matter; and some data can be sorted without compares at all (any two of these). #flashcards/algorithms-4e/ch2-2

Why is bottom-up mergesort specifically well-suited to sorting linked lists?::It can rearrange links in place via sequential traversal (no random-access "jump to the middle" needed), without allocating any new list nodes. #flashcards/algorithms-4e/ch2-2

Why does an array alternating between exactly two distinct values (one per odd position, one per even position) still sort in linearithmic, not linear, time under mergesort's "skip if already sorted" optimization?::Because that specific arrangement does not generally satisfy a[mid] <= a[mid+1] at merge boundaries, so the optimization rarely triggers and the full N log N recurrence still applies. #flashcards/algorithms-4e/ch2-2

What improvement to mergesort gives roughly a 10-15% speedup in practice, per the text?::Using insertion sort instead of mergesort for small subarrays (cutoff length ~15). #flashcards/algorithms-4e/ch2-2

## Chapter 2.3 — Quicksort

Tag: `#flashcards/algorithms-4e/ch2-3`

What two properties does quicksort combine that neither mergesort nor the elementary sorts do?::It is in-place AND averages N log N time (mergesort needs O(N) extra space; elementary sorts are in-place but quadratic). #flashcards/algorithms-4e/ch2-3

Why does Quick.sort() shuffle the array before partitioning?::To eliminate dependence on the input's initial order and protect against the ~N²/2 worst case (Proposition L). #flashcards/algorithms-4e/ch2-3

What is quicksort's average compare count for N distinct keys (Proposition K)?::~2N ln N, about 39% more than the best case's ~N lg N. #flashcards/algorithms-4e/ch2-3

What is quicksort's worst-case compare count, and what input triggers it (absent shuffling)?::~N²/2, triggered when every partition is maximally unbalanced (e.g. an already-sorted array with a naive, unshuffled implementation). #flashcards/algorithms-4e/ch2-3

Why must partition()'s scans stop at keys EQUAL to the pivot, rather than scanning past them?::Scanning past equal keys causes quadratic time on arrays with many duplicate/equal keys, since neither scan pointer would ever stop until hitting the array boundary. #flashcards/algorithms-4e/ch2-3

What problem does 3-way (Dutch National Flag) partitioning solve?::It splits the array into "less than," "equal to," and "greater than" the pivot in one pass, so equal-keyed items need no further recursive sorting — far more efficient for arrays with many duplicate keys. #flashcards/algorithms-4e/ch2-3

What is Shannon entropy H used for in Propositions M and N?::It generalizes the N!-based lower bound to account for the actual frequency distribution of (possibly duplicate) key values, giving a tighter lower/upper bound than assuming all-distinct keys. #flashcards/algorithms-4e/ch2-3

What does it mean for 3-way quicksort to be "entropy-optimal"?::Its average compare count (~(2 ln 2)NH) is within a constant factor of the proven lower bound (NH - N) for ANY distribution of key values, not just distinct keys. #flashcards/algorithms-4e/ch2-3

Why doesn't 3-way quicksort's entropy-optimality contradict mergesort's proven optimality (Proposition J)?::Proposition J bounds worst-case performance over all possible inputs with no assumed structure; Propositions M/N bound performance relative to a specific input's known key-value distribution — different, compatible questions. #flashcards/algorithms-4e/ch2-3

Who invented quicksort, and in what year?::C. A. R. Hoare, in 1960. #flashcards/algorithms-4e/ch2-3

## Chapter 2.4 — Priority Queues

Tag: `#flashcards/algorithms-4e/ch2-4`

What two operations does a priority queue's core API support?::`insert()` and `delMax()` (or `delMin()` for a min-oriented PQ). #flashcards/algorithms-4e/ch2-4

Why do all elementary priority-queue implementations (ordered/unordered array or linked list) fail to be fully efficient?::Each one has at least one O(N) operation — either insert is O(N) (ordered) or delMax is O(N) (unordered) — unlike stacks/queues, where every operation is O(1). #flashcards/algorithms-4e/ch2-4

What is heap order?::A binary tree is heap-ordered if every node's key is >= the keys of both its children (if any). #flashcards/algorithms-4e/ch2-4

Proposition O::In a heap-ordered binary tree, the largest key is always found at the root. #flashcards/algorithms-4e/ch2-4

How is a binary heap stored in an array, and what are the parent/child index formulas?::Level order, 1-indexed (index 0 unused); parent of k is k/2, children of k are 2k and 2k+1 — no pointers needed. #flashcards/algorithms-4e/ch2-4

Proposition P::A complete binary tree of size N has height ⌊lg N⌋. #flashcards/algorithms-4e/ch2-4

What does swim(k) do, and when is it used?::Moves the item at k upward, exchanging with its parent while it's larger, until the parent is >= or the root is reached; used after insert() appends a new item at the end. #flashcards/algorithms-4e/ch2-4

What does sink(k) do, and when is it used?::Moves the item at k downward, exchanging with its larger child while that child is bigger, until both children are smaller or the bottom is reached; used after delMax() moves the last item to the root. #flashcards/algorithms-4e/ch2-4

Proposition Q::insert() uses at most 1 + lg N compares; delMax() uses at most 2 lg N compares, in a heap of size N. #flashcards/algorithms-4e/ch2-4

What is an index priority queue, and what operation does it add over a plain PQ?::A PQ where items are associated with unique integer indices, adding change(k, item), contains(k), and delete(k) — letting clients update or remove an already-queued item's priority, essential for decrease-key operations like in Dijkstra's algorithm. #flashcards/algorithms-4e/ch2-4

What are the two phases of heapsort?::Heap construction (sink() from N/2 down to 1, rearranging the array into a max-heap) followed by sortdown (repeatedly swap the root with the last heap element, shrink, and sink the new root). #flashcards/algorithms-4e/ch2-4

Proposition R::Bottom-up heap construction uses fewer than 2N compares and fewer than N exchanges. #flashcards/algorithms-4e/ch2-4

Proposition S::Heapsort uses fewer than 2N lg N + 2N compares in total (construction plus sortdown). #flashcards/algorithms-4e/ch2-4

In what unique sense is heapsort "optimal"?::It is the only sort covered that is simultaneously optimal (within a constant factor) in BOTH time (compare count) and space (O(1) extra memory). #flashcards/algorithms-4e/ch2-4

Why is heapsort rarely used in practice despite its optimality?::It has poor cache performance — heap operations compare/swap array entries that are often far apart in index, unlike quicksort/mergesort/shellsort, which mostly compare nearby entries. #flashcards/algorithms-4e/ch2-4

What does Floyd's "sink to the bottom, then swim" optimization do, and why does it help?::Skips the early-termination check during sink's descent (always promotes the larger child to the bottom), then swims the displaced item back up — this roughly halves the asymptotic compare count for heapsort's sortdown phase. #flashcards/algorithms-4e/ch2-4

What does the TopM client do, and which heap variant does it use?::Finds the M largest items in a huge/unbounded stream without sorting everything, using a MinPQ of capacity M+1 (evicting the current minimum once the queue exceeds M). #flashcards/algorithms-4e/ch2-4

## Chapter 2.5 — Applications

Tag: `#flashcards/algorithms-4e/ch2-5`

What is pointer sorting, and why does it make exchanges cheap in Java?::Sorting rearranges references to objects, not the objects themselves — exchanges cost roughly the same as a compare regardless of object size, since Java array elements are references by default. #flashcards/algorithms-4e/ch2-5

What is the difference between Comparable and Comparator?::Comparable gives a type one fixed natural order via its own compareTo(); Comparator is a separate object letting client code define multiple independent orderings for the same type without modifying it. #flashcards/algorithms-4e/ch2-5

Define stability in a sorting algorithm.::A sort is stable if it preserves the original relative order of items whose keys compare equal. #flashcards/algorithms-4e/ch2-5

Which sorts covered in this chapter are stable, and which are not?::Stable: insertion sort, mergesort. Not stable: selection sort, shellsort, quicksort, heapsort. #flashcards/algorithms-4e/ch2-5

Property T::Quicksort is the fastest general-purpose sort — an empirical hypothesis (not a proof), due to its small inner loop and good cache behavior from sequential memory access. #flashcards/algorithms-4e/ch2-5

Why does Java's Arrays.sort() use quicksort for primitives but mergesort for reference types?::Primitives have no stability concern and benefit from quicksort's speed/space; reference types often need stability preserved, which mergesort provides at the cost of O(N) extra space. #flashcards/algorithms-4e/ch2-5

What is a reduction in algorithm design?::Using an algorithm developed for one problem (B) to solve a different problem (A) — e.g., sorting first to make duplicate-counting or Kendall tau distance computation linearithmic instead of quadratic. #flashcards/algorithms-4e/ch2-5

How does select() find the k-th smallest element without a full sort?::It uses quicksort-style partitioning, but recurses into only the half of the array containing index k, discarding the other half entirely, rather than recursing into both halves like quicksort. #flashcards/algorithms-4e/ch2-5

Proposition U::Partitioning-based selection runs in linear time on average; finding the median specifically costs ~(2 + 2 ln 2)N compares on average. #flashcards/algorithms-4e/ch2-5

Why is select() linear while quicksort is linearithmic, given they share the same partition() routine?::Quicksort recurses into both halves each level (total work O(N) per level, summed over O(log N) levels = O(N log N)); select() recurses into only one half each level, so total work shrinks geometrically (N + N/2 + N/4 + ... = O(N)). #flashcards/algorithms-4e/ch2-5

How does the A* algorithm use a priority queue?::It repeatedly removes the highest-priority configuration from the queue and inserts every configuration reachable from it in one move, continuing until the goal configuration is reached; the priority function's quality determines its effectiveness. #flashcards/algorithms-4e/ch2-5

Name three later-chapter algorithms that depend directly on sorting or priority queues from this chapter.::Prim's and Dijkstra's algorithms (priority queues for graph search), Kruskal's algorithm (dominated by sorting edge weights), and Huffman compression (priority queue to repeatedly combine the two smallest weights). #flashcards/algorithms-4e/ch2-5

## Chapter 3.1 — Symbol Tables
#flashcards/algorithms-4e/ch3-1

What two core operations does a symbol table support?::`put` (insert a key-value pair) and `get` (retrieve the value for a key).

What does the "associative array" convention mean for symbol tables?::Only one value is associated with each key; a later `put()` on an existing key replaces its value, just like reassigning `array[index]`.

What is the default (lazy) way to implement `delete(key)`?::`put(key, null)` — associating the key with the null value, relying on the convention that `get()` returns null for absent keys.

Why must keys never be null in this book's symbol-table convention?::Because calling `equals()` or `compareTo()` on a null key would throw a `NullPointerException`; banning null up front avoids defensive null-checks everywhere downstream.

What does `rank(key)` return in an ordered symbol table?::The number of keys in the table strictly less than `key`.

What two relationships hold between `rank()` and `select()` in a correctly implemented ordered symbol table?::`rank(select(i)) == i` for all valid i, and `select(rank(key)) == key` for any key actually in the table.

What is Proposition A's worst-case compare count for building an N-key `SequentialSearchST` from empty?::~N²/2 compares, since every insertion requires a full miss-search through everything already inserted (to enforce no duplicate keys).

What is Proposition B's worst-case compare bound for binary search (and hence `BinarySearchST.get()`) on N keys?::No more than ⌊lg N⌋ + 1 compares.

Why does `BinarySearchST` have fast search but slow insert?::Search benefits from `O(1)` random access to jump to the array's middle (binary search), but insert requires shifting all larger keys right to maintain sorted order, costing O(N) array accesses.

Why can't a singly linked list support true binary search even if its contents are sorted?::Reaching the "middle" of a linked list requires walking O(N) links from the head, since there's no O(1) random access to an arbitrary index.

What characteristics does the book's `FrequencyCounter` client have that are shared by most real symbol-table clients?::Search and insert are intermixed, the number of distinct keys is not small, searches substantially outnumber inserts, and the access pattern (while unpredictable) is not random.

What is the "performance trap" the book warns about regarding convenience methods?::Adding a slow method (like insert) "for convenience" to a data structure designed for a different strength (like fast search) can silently cause quadratic performance for a client that intermixes operations without realizing the hidden cost.

## Chapter 3.2 — Binary Search Trees
#flashcards/algorithms-4e/ch3-2

What is the defining ordering invariant of a BST?::For every node, all keys in its left subtree are smaller, and all keys in its right subtree are larger, than the node's own key.

Where does a new key get attached when inserted into a BST?::At the null link reached by following the search path for that key — new nodes are always attached at the bottom of the tree.

What does the node-count field N enable, per the book's Q&A?::rank() and select() in time proportional to tree height, rather than requiring a fresh O(subtree size) count on each call.

What is Proposition C's average search-hit cost for a BST built from N random keys?::~2 ln N, about 1.39 lg N, compares.

Why are BSTs described as "dual to quicksort"?::The BST root plays the same role as quicksort's first partitioning item (nothing smaller to the right, nothing larger to the left), with subtrees built recursively just like quicksort's subarray sorts.

What is the average height of a BST built from N random keys, per Robson/Devroye?::Approaches ~2.99 lg N for large N.

What causes a BST's worst-case O(N) performance?::An insertion order that produces an unbalanced tree (e.g., inserting already-sorted keys produces a single chain), since nothing in put() actively rebalances the tree.

In Hibbard deletion, what replaces a node x that has two children?::x's successor — the minimum key in x's right subtree — which takes over x's position, keeping x's right subtree minus that minimum, and all of x's original left subtree.

What known flaw does naive Hibbard deletion (always using the successor) have?::Repeated delete/insert cycles provably push the average path length toward being proportional to √N rather than staying logarithmic, due to the asymmetric, one-sided choice of successor over predecessor.

What fixes the Hibbard-deletion asymmetry problem in practice?::Randomly choosing between the predecessor and the successor each time a two-child node is deleted.

What is Proposition E for BSTs?::All BST operations take time proportional to the height of the tree, in the worst case.

Why does a plain BST risk O(N) performance even though its average case is ~1.39 lg N?::The algorithm never actively rebalances — tree shape (and hence height) is purely a byproduct of insertion order, so an adversarial or sorted insertion order produces the worst case with no warning.

## Chapter 3.3 — Balanced Search Trees
#flashcards/algorithms-4e/ch3-3

What two node types does a 2-3 tree allow?::2-nodes (one key, two links) and 3-nodes (two keys, three links).

What is Proposition F's height guarantee for a 2-3 tree with N keys?::Height is between ⌊log₃N⌋ (all 3-nodes) and ⌊lg N⌋ (all 2-nodes) — search and insert visit at most lg N nodes.

How does a 2-3 tree stay perfectly balanced during insertion?::It only ever grows in height at the root (via splitting a temporary 4-node into three 2-nodes when the root itself overflows); all other splits pass a key up without changing height.

How does a red-black BST encode a 2-3 tree's 3-node?::As two ordinary 2-nodes connected by a single left-leaning red link; all other links are black.

What are the three defining structural properties of a red-black BST?::Red links lean left; no node has two red links connected to it; the tree has perfect black balance (every root-to-null-link path has the same number of black links).

What does rotateLeft(h) do, and when is it used in put()?::Fixes a right-leaning red link by making h's right child the new local root; used when the right child is red and the left child is black.

What does flipColors(h) correspond to in the 2-3 tree view?::Splitting a temporary 4-node, turning its two red children black and the node itself red — passing a red link up to the parent.

What are the three rules applied, in order, on the way up the search path in red-black put()?::(1) If right child red and left black, rotateLeft. (2) If left child and its left child are both red, rotateRight. (3) If both children are red, flipColors.

Why is the root always recolored black after every insertion in a red-black BST?::A red root would imply it's part of a 3-node, which is meaningless for a root with no parent; recoloring it costs nothing since the root's own color isn't counted in any black-height measurement.

What is Proposition G's worst-case height bound for a red-black BST with N nodes?::No more than 2 lg N, achieved by a 2-3 tree that is all 2-nodes except a single leftmost path of all 3-nodes.

What is Property H's empirical average path length for a red-black BST?::~1.00 lg N — close to the theoretical minimum, not just bounded by the 2 lg N worst case.

Why is red-black BST put() code almost identical to plain BST put()?::It's the same recursive search-and-insert code, plus three additional if-statements (checking local link colors) run after the recursive calls on the way back up the tree.

What real-world data structure in Java actually uses this red-black tree algorithm?::java.util.TreeMap and java.util.TreeSet.

## Chapter 3.4 — Hash Tables
#flashcards/algorithms-4e/ch3-4

What are the two parts of any hashing-based search algorithm?::Computing a hash function (key -> array index) and collision resolution (handling two keys mapping to the same index).

What is modular hashing, and why should M be prime?::Computing k % M for integer key k; a prime M avoids structural patterns in the key's bits (e.g. in IP addresses or area codes) from causing poor dispersion, since non-prime (especially power-of-2) M can ignore some key bits entirely.

What must be true about hashCode() when a.equals(b) is true?::a.hashCode() must equal b.hashCode() (the converse is not required — unequal objects may share a hash code).

What is Assumption J?::The idealized (and never fully verified) assumption that hash functions uniformly and independently distribute keys among the integer values between 0 and M-1.

What is the average bucket length in separate chaining, regardless of key distribution?::N/M, where N is the number of keys and M is the number of buckets.

What does Proposition K say about list lengths in separate chaining?::Under Assumption J, the probability that any given list's length is within a small constant factor of N/M is extremely close to 1.

In linear probing, what are the three possible outcomes when probing a table entry?::Key equals search key (search hit), position is empty/null (search miss), or key differs (try the next entry).

Why can't you simply set a deleted key's slot to null in linear probing?::It could prematurely terminate the probe sequence for a different key inserted later into the same cluster, making that key unfindable; the fix is to re-insert every subsequent key in the cluster.

What does "load factor" mean differently for separate chaining vs linear probing?::For chaining, it's the average keys per list (can exceed 1). For linear probing, it's the fraction of occupied table slots (must stay below 1, kept at or below 1/2 in practice).

What does Proposition M (Knuth, 1962) say about linear probing at load factor 1/2?::Average probes for a search hit is about 1.5, and for a search miss/insert is about 2.5.

Why is array resizing required (not just optional) for linear probing, unlike separate chaining?::An unresized, overfull linear-probing table risks load factor reaching 1, causing a search miss to loop forever; chaining degrades gracefully (just longer lists) without resizing.

Why can't hash tables efficiently support floor(), ceiling(), or range queries?::Hashing deliberately scrambles keys to disperse them uniformly across the table, destroying any relative-order information; answering an order-based query requires scanning the entire table.

What real-world security concern follows directly from Assumption J being unverifiable?::Hash-flooding denial-of-service attacks, where an attacker who can predict or engineer hash collisions forces many keys into one bucket/cluster, degrading performance toward O(N) per operation.

## Chapter 3.5 — Applications
#flashcards/algorithms-4e/ch3-5

What is the SET API, and how is it typically implemented?::A symbol table with the values dropped — just `add`, `delete`, `contains`, `size`, and iteration. Implemented as a thin wrapper that stores a dummy value in an existing symbol table (red-black BST for ordered `SET`, hashing for `HashSET`).

What is the one-line difference between `WhiteFilter` and `BlackFilter`?::`BlackFilter` negates `WhiteFilter`'s test: `if (!set.contains(word))` instead of `if (set.contains(word))` — pass through everything NOT in the list instead of everything that IS.

What distinguishes a "dictionary client" from an "indexing client"?::A dictionary client maps one value per key (`LookupCSV`); an indexing client maps many values per key, typically by storing a Queue or SET as the value (`LookupIndex`, `FileIndex`).

How does `LookupIndex` build both an index and its inverted index in a single pass?::It maintains two symbol tables, `st` (key → queue of values) and `ts` (value → queue of keys), and updates both inside the same loop over each line's key and values.

What is an "inverted index," using `FileIndex` as the example?::A symbol table mapping each word to a SET of the files containing it — "values" (files) become keys, and the original keys (words) become the associated data, letting you query "which files contain this word?"

Why does `SparseVector.dot()` run in O(nonzeros) time instead of O(N)?::It iterates only over `st.keys()`, which holds exactly the stored (nonzero) entries — entries with value 0 contribute nothing to a dot product, so they're never stored and never visited.

What historical computation does `SparseVector` directly enable, per the book?::PageRank's core matrix-vector multiplication on the web's link matrix — turning an infeasible O(N²) computation (N in the billions) into a feasible O(N + nonzeros) one.

When does representing a vector as a `SparseVector` stop being a win over a plain array?::Once the fraction of nonzero entries grows large enough that the hash table's per-entry overhead (boxing, hashing) exceeds the savings from skipping zeros — sparsity is a property of the data's density, not a free optimization that always helps.

For typical applications, what does the choice between a symbol-table implementation really come down to?::Hash table vs. red-black BST — hashing for simpler code and optimal average-case speed on simple key types; red-black BST when you need `rank`, `select`, range queries, sorted iteration, or guaranteed worst-case performance.

What do `java.util.HashMap` and `java.util.TreeMap` correspond to in this book's terminology?::`HashMap` ≈ `HashST` (hashing with resizing to keep load factor near 0.75, with Java 8+ treeification of long bucket chains); `TreeMap` ≈ `ST` (red-black BST).

## Chapter 4.1 — Undirected Graphs
#flashcards/algorithms-4e/ch4-1

What two components define a graph, per the book's definition?::A set of vertices and a collection of edges, each connecting a pair of vertices.

What is the difference between a self-loop and parallel edges?::A self-loop connects a vertex to itself; parallel edges are two (or more) edges connecting the same pair of vertices.

Why does the book use adjacency lists instead of an adjacency matrix for its graph representation?::Typical applications involve huge sparse graphs; an adjacency matrix costs O(V²) space regardless of how few edges exist, while adjacency lists cost O(V+E).

How many times does a single undirected edge v-w appear in the adjacency-list data structure?::Twice — once in v's list (as w) and once in w's list (as v).

What is the core recursive rule of depth-first search (DFS)?::To visit a vertex: mark it visited, then recursively visit every adjacent vertex that is not yet marked.

What is Proposition A, regarding DFS?::DFS marks all vertices connected to a given source in time proportional to the sum of their degrees (O(V+E)).

What data structure does BFS use in place of DFS's (implicit, recursive) stack, and why?::A FIFO queue — processing vertices in the order they were discovered ensures vertices are explored in non-decreasing order of distance from the source, which is what guarantees shortest paths.

What is Proposition B, regarding BFS?::For any vertex v reachable from source s, BFS computes a shortest path from s to v (fewest edges); BFS takes O(V+E) time in the worst case.

What does the `edgeTo[]` array represent in both `DepthFirstPaths` and `BreadthFirstPaths`?::A parent-link representation of a tree rooted at the source s — `edgeTo[w] = v` means v-w was the edge that first reached w.

What does `CC`'s `id(v)` method return, and what preprocessing makes its queries O(1)?::The connected-component number of v (0 to count()-1); one DFS per unmarked vertex during construction (O(V+E) total) makes connected()/id()/count() all O(1) afterward.

Why is union-find called "online" while DFS-based `CC` is not?::Union-find can answer connectivity queries correctly in near-constant time even while edges are still being added; CC needs the entire graph before its id[] array is valid.

How does `Cycle`'s DFS avoid falsely flagging a cycle on every edge of an acyclic graph?::It tracks the parent vertex u passed into each recursive call and only flags a cycle when it finds an already-marked neighbor that is NOT the immediate parent (since every edge is walked twice, once from each endpoint).

What does `TwoColor` determine, and what is it equivalent to?::Whether a graph is two-colorable (can assign 2 colors so no edge connects same-colored vertices) — equivalent to the graph being bipartite, which is equivalent to the graph having no odd-length cycle.

What three internal data structures does `SymbolGraph` maintain?::A symbol table st (name → index), an inverted array keys[] (index → name), and the underlying integer-indexed Graph G.

Why does `SymbolGraph`'s constructor require two passes over the input file?::The first pass builds the name-to-index symbol table (needed to know V before Graph can be constructed); the second pass actually adds the edges using those now-known indices.

What makes the movies.txt graph bipartite, and what "free" capability does that unlock?::Edges only ever connect movies to performers, never movie-to-movie or performer-to-performer; this makes the single data structure function as both a forward index and an inverted index.

What algorithm does `DegreesOfSeparation` use to compute a performer's Kevin Bacon number, and why that one specifically?::BreadthFirstPaths — because the Kevin Bacon number is defined as the length of the SHORTEST connecting chain, and only BFS (Proposition B) guarantees shortest paths in an unweighted graph.

What is a realistic practical risk of the book's plain recursive DFS on a very long path-shaped graph (e.g. a million vertices in a line)?::A StackOverflowError, since recursion depth equals the path length and each call consumes a stack frame.

Why doesn't `TwoColor`'s efficient DFS-based approach generalize to deciding k-colorability for k ≥ 3?::General graph k-colorability for k ≥ 3 is NP-complete; no efficient polynomial-time algorithm analogous to the simple 2-coloring check is known to exist.

What is a "wide interface," and why does the book avoid putting all graph algorithms directly into the `Graph` class?::An API with too many unrelated operations crammed in; avoiding it keeps simple tasks from having to carry the complexity of advanced ones and preserves encapsulation between unrelated algorithms.

## Chapter 4.2 — Directed Graphs
#flashcards/algorithms-4e/ch4-2

What is the single structural difference between `Digraph` and `Graph`'s adjacency-list representation?::Each edge v->w appears only once, in v's list — not symmetrically in both v's and w's lists as it does for undirected graphs.

What does `Digraph.reverse()` return, and what is it used for?::A new digraph with every edge's direction flipped; `KosarajuSCC` uses it to compute the reverse postorder of the reverse graph as its first pass.

What real-world problem does `DirectedDFS` solve for a garbage collector, and how does it map onto digraph terms?::Mark-sweep garbage collection — objects are vertices, references are directed edges, and "reachable from a set of roots" (the GC roots) is exactly multi-source directed reachability; anything not marked is garbage.

How does `DirectedCycle` avoid falsely flagging a cycle on a digraph edge that revisits an already-finished vertex?::It tracks an `onStack[]` array in addition to `marked[]`; a cycle is only real if the revisited neighbor is still on the current recursive call stack (onStack[w] == true), not merely marked from a finished, unrelated branch.

What three orderings does `DepthFirstOrder` compute, and how are they stored?::Preorder (order vertices are first visited, in a queue), postorder (order DFS calls finish, in a queue), and reverse postorder (postorder pushed onto a stack, so popping gives reverse order).

What is Proposition F, and what does it make possible?::The reverse postorder of a DAG is a valid topological sort; this makes `Topological` just two linear-time DFS passes (one to rule out cycles, one to compute reverse postorder).

Why must `DirectedCycle` run before `DepthFirstOrder` inside `Topological`'s constructor?::Reverse postorder is only a valid topological order when the digraph is acyclic; if a cycle exists there is no valid topological order to compute, so the cycle check must gate whether `order` gets set at all.

What three practical steps does the book recommend for job-scheduling with precedence constraints?::(1) model jobs and constraints as a digraph, (2) use `DirectedCycle` as a debugging tool to catch unsatisfiable constraint cycles, (3) once acyclic, use `Topological` to produce the actual schedule.

What is a strongly connected component (SCC), and how does it relate to simple connectivity in directed graphs?::A maximal set of vertices that are all mutually reachable from each other (v can reach w AND w can reach v, for every pair); it is the directed analogue of a connected component, but requires mutual, not just one-way, reachability.

What are Kosaraju's algorithm's two passes, in order, and what does each produce?::(1) DFS on the REVERSE digraph to compute its reverse postorder; (2) DFS on the ORIGINAL digraph, processing vertices in that reverse-postorder order — each DFS call in pass 2 discovers exactly one strong component.

Why does Kosaraju's algorithm need the reverse digraph's reverse postorder at all, rather than just running DFS directly on the original digraph?::Running DFS directly on the original digraph can merge multiple distinct strong components into one tree if any one-way edge connects them; visiting in the reverse graph's reverse-postorder order guarantees each pass-2 DFS call stays confined to exactly one SCC.

What is transitive closure, and why is it considered an unsolved problem in the book's terms?::A digraph answering "is w reachable from v?" for every pair in O(1); no algorithm is known that preprocesses in better than roughly O(V³) time while using sub-quadratic (less than O(V²)) space — the all-pairs reachability problem lacks a solution that is simultaneously fast to build and compact to store.

## Chapter 4.3 — Minimum Spanning Trees
#flashcards/algorithms-4e/ch4-3

What is a cut of a graph, and what is a crossing edge?::A cut is a partition of the vertices into two nonempty disjoint sets; a crossing edge connects a vertex in one set to a vertex in the other.

State the cut property (Proposition J) in one sentence.::Given any cut, the crossing edge of minimum weight is guaranteed to be in the MST.

Why does the cut-property proof need the assumption that edge weights are all distinct?::So that there is exactly one unambiguous minimum-weight crossing edge, and so the swapped-in replacement edge is guaranteed to cost strictly more (not just tied) — without distinct weights, multiple equally-cheap MSTs can exist.

What is the greedy MST algorithm (Proposition K), in one sentence?::Starting with all edges gray, repeatedly find a cut with no black edges, color its minimum-weight crossing edge black, and stop once V-1 edges are black.

What do Edge's either() and other(v) methods let client code do?::Walk an edge's two vertices without needing to know in advance which one was stored as "v" and which as "w" — the idiom is `int v = e.either(), w = e.other(v);`.

What is the one key implementation difference between lazy and eager Prim's algorithm?::Lazy Prim keeps every edge ever seen from a tree vertex on a plain MinPQ (including many that later become ineligible); eager Prim keeps only the single cheapest known edge per non-tree vertex, on an IndexMinPQ, updating it in place as better edges are found.

What are the space/time bounds of lazy Prim, eager Prim, and Kruskal's algorithms (V vertices, E edges)?::Lazy Prim: O(E) space, O(E log E) time. Eager Prim: O(V) space, O(E log V) time. Kruskal's: O(E) space, O(E log E) time.

Why is Kruskal's algorithm generally slower in practice than Prim's, despite having the same asymptotic bound as lazy Prim?::Kruskal's must perform a union-find connected() query for every edge examined, in addition to the priority-queue work both algorithms share — real per-edge overhead lazy Prim doesn't pay.

Why does Kruskal's algorithm need a union-find data structure specifically, rather than the DFS-based CC from Section 4.1?::Kruskal's must answer "would this edge create a cycle" incrementally, after every single edge decision, against a graph still being built up; CC is a one-shot batch algorithm requiring the complete, fixed graph before its O(1) queries become valid, with no efficient way to update after adding one edge.

What are the three data structures (from three earlier book sections) that come together in Kruskal's algorithm?::A priority queue (Section 2.4) to process edges by weight, union-find (Section 1.5) to detect cycle-forming edges, and a queue (Section 1.3) to collect the accepted MST edges.

What is Borůvka's algorithm's core distinguishing idea, and why does it matter today?::At each stage it finds the minimum-weight edge connecting EACH current tree in the forest to a different tree and adds all such edges simultaneously, in parallel, rather than growing one tree or merging one edge at a time; this parallel structure makes it the basis for most modern parallel/distributed MST implementations.

As of the book's writing, is it known whether a worst-case linear-time MST algorithm exists for all graphs?::No — it remains an open question; no one has proven such an algorithm is impossible, but none is known, despite very close approaches (Chazelle's 1997 algorithm, provably nonlinear but practically indistinguishable from linear) and a known randomized linear-time algorithm (a different, weaker kind of guarantee than deterministic worst-case).

Do Prim's and Kruskal's algorithms work on directed graphs?::No — the directed analogue is a different, harder problem called the minimum cost arborescence problem.

## Chapter 4.4 — Shortest Paths
#flashcards/algorithms-4e/ch4-4

What does it mean to relax an edge v->w?::To check whether going from the source to v, then taking v->w, gives a shorter path to w than currently known (distTo[v] + weight < distTo[w]), and update distTo[w]/edgeTo[w] if so.

What is a shortest-paths tree (SPT)?::A directed tree rooted at the source, containing every vertex reachable from it, where every tree path is an actual shortest path in the digraph.

State the shortest-paths optimality conditions (Proposition P) in one sentence.::distTo[] values are correct shortest-path lengths if and only if no edge is eligible for relaxation (distTo[w] <= distTo[v] + e.weight() for every edge v->w).

What does the generic shortest-paths algorithm (Proposition Q) say, and why does it matter?::Relaxing edges in ANY order, repeated until none is eligible, is correct — this means proving any specific algorithm correct just requires showing it relaxes every edge to exhaustion, regardless of what order it uses.

Under what condition does Dijkstra's algorithm correctly compute shortest paths, and why does that condition matter?::All edge weights must be nonnegative — the proof relies on "once a vertex is dequeued, its distTo[] can never improve," which holds only because nonnegative weights prevent a longer path from later becoming shorter.

Why is Dijkstra's algorithm essentially eager Prim's algorithm with one change?::Prim's asks "is this edge shorter than the current best EDGE to w"; Dijkstra's asks "is this edge, plus the distance already traveled to reach v, shorter than the current best PATH to w" — distTo[v] is added into the comparison.

Why does the topological-sort-based shortest-paths algorithm for DAGs tolerate negative weights while Dijkstra's does not?::Its correctness proof relies purely on edge-direction structure (no edge into v is processed after v in topological order), never on the sign or magnitude of any weight — unlike Dijkstra's proof, which depends on nonnegative weights specifically.

How do you solve the longest-paths problem in an edge-weighted DAG?::Negate every edge weight, run a shortest-paths algorithm on the negated DAG, then negate the resulting distances back — this works in O(E+V) time (Proposition T).

What is the critical path method, and why does it use LONGEST paths?::It models job scheduling with precedence constraints as an edge-weighted DAG (jobs as duration-weighted edges, constraints as zero-weight edges) and finds each job's earliest start time as the LONGEST path from the source to it — because a job can't start until ALL prerequisite chains finish, and the slowest (longest) chain is the actual bottleneck.

What is a negative cycle, and why does it make "shortest path" meaningless for vertices it can reach?::A directed cycle whose total edge weight is negative; looping it repeatedly generates paths of unboundedly low weight, so no single shortest-path length can exist for anything reachable through it.

State the Bellman-Ford algorithm (Proposition X) in one sentence.::Initialize distTo[s]=0 and everything else to infinity, then relax all edges, in any order, for a total of V passes — this correctly computes shortest paths whenever no negative cycle is reachable from the source.

How does the queue-based Bellman-Ford implementation detect a negative cycle?::It periodically (every V-th relaxation call) checks whether the edgeTo[] array itself contains a cycle; if so, that cycle must be negative, since a non-negative cycle could not survive that many relaxation passes without being broken.

How does the arbitrage problem reduce to negative-cycle detection (Proposition Z)?::Replace each currency conversion rate x with edge weight -ln(x); multiplying rates along a path becomes summing weights (logs convert multiplication to addition), and a profitable arbitrage loop (rate product > 1) becomes exactly a negative-weight cycle.

What are the three shortest-paths algorithms' time/space bounds and restrictions, matching them to the right use case?::Dijkstra's (eager): nonnegative weights, O(E log V) time, O(V) space — worst-case guarantee. Topological-sort-based: edge-weighted DAG (negative weights OK), O(E+V) — optimal for acyclic digraphs. Bellman-Ford (queue-based): no negative cycles reachable from s, O(VE) worst case — widely applicable.

## Chapter 5.1 — String Sorts
#flashcards/algorithms-4e/ch5-1

What are the two fundamentally different approaches to string sorting introduced in this section?::LSD (least-significant-digit-first, right to left) and MSD (most-significant-digit-first, left to right).

What is key-indexed counting, and what kind of keys does it require?::A stable sort for items whose keys are small integers in a known range [0,R); it works by counting frequencies, transforming counts into indices, then distributing items directly by index — no comparisons needed.

Why does key-indexed counting break the N log N lower bound for sorting?::Because that lower bound applies only to comparison-based algorithms; key-indexed counting accesses data only through key() as a direct array index, never via compareTo().

What constraint does LSD string sort place on its input strings?::All strings must be the same fixed length W, since LSD sorts by running key-indexed counting once per character position, right to left.

Why must LSD string sort's underlying key-indexed counting be stable?::Because correctness depends on ties at the current character position preserving whatever order previous (less significant) passes already established — an unstable sort would scramble that order.

What convention does MSD string sort use to handle strings of different lengths?::A charAt(s, d) helper returns -1 past the end of a string; shifted by +1, this gives index 0 meaning "string ended here," ensuring finished strings sort first and are never recursed into further.

What is the single most dangerous performance pitfall of MSD string sort, per the book?::Tiny (often size-1) subarrays each still pay the full cost of allocating and zeroing a count[] array proportional to R — this can make running times "explode from minutes to hours" switching from ASCII to Unicode.

What fix does the book apply to MSD string sort to address the small-subarray pitfall?::Switch to a specialized insertion sort (that skips already-known-equal leading characters) for subarrays below a cutoff size.

What is MSD string sort's worst case, and why?::All keys equal (or long common prefixes) — forces deep recursion through every character position, with full count[] allocation cost at every level, behaving like LSD string sort.

How many subarrays does 3-way string quicksort create at each partition step, and why is that significant?::Always exactly 3 (less than / equal to / greater than the pivot character), regardless of alphabet size R — giving it no R-dependence, unlike MSD's up-to-R-way partition.

At which depth do the three subarrays of 3-way string quicksort recurse?::The "less than" and "greater than" subarrays recurse at the same character depth d; only the "equal" subarray advances to depth d+1.

Why does 3-way string quicksort outperform plain quicksort on strings with long shared prefixes?::Plain quicksort's compareTo() re-scans shared leading characters on every comparison; 3-way string quicksort permanently isolates a subarray once a prefix position is resolved, so shared characters are examined once, not repeatedly.

What is the approximate average-case number of character compares for 3-way string quicksort sorting N random strings (Proposition E)?::~2N ln N character compares.

What extra space does 3-way string quicksort require, compared to MSD string sort?::None beyond the implicit recursion stack — unlike MSD, which needs an aux[] array of size N plus a count[] array of size R+2 allocated at every recursive call.

What does the book recommend for sorting String keys in ordinary Java application code?::Just use the system sort (Arrays.sort / Collections.sort) — its built-in fast String.compareTo() makes it competitive with these specialized methods; only switch to char-array-based radix sorts for huge volumes or exceptional speed needs.

## Chapter 5.3 — Substring Search
#flashcards/algorithms-4e/ch5-3

What is the worst-case running time of brute-force substring search, and what input triggers it?::~NM character compares, triggered by highly self-repetitive pattern and text (e.g., all As followed by a B).

What is the core insight behind the Knuth-Morris-Pratt (KMP) algorithm?::On a mismatch, the characters already matched tell you enough (purely from the pattern's own self-overlap structure) to know exactly where to resume — so the text pointer never needs to move backward.

What does KMP's dfa[c][j] array represent?::Being in pattern-position j and reading character c next, which pattern position to transition to.

What is the practical advantage of KMP's "never backs up in the text" property?::It makes KMP well-suited to streaming input (like standard input) that cannot be rewound, unlike algorithms that require buffering to back up.

What is Proposition N's guarantee for KMP substring search?::Accesses no more than M + N characters total to search for a pattern of length M in text of length N.

In what direction does Boyer-Moore scan the pattern against the text, and why?::Right to left — this lets a single mismatch sometimes rule out the entire current alignment window at once via the mismatched-character heuristic.

What does Boyer-Moore's right[] array store?::For each possible character, the index of its rightmost occurrence in the pattern, or -1 if the character does not appear in the pattern at all.

Why is it always safe to skip the entire pattern length when the mismatching text character doesn't appear in the pattern?::Because that character cannot possibly align with any position in the pattern, so no alignment within the next M text positions could ever produce a match.

What is Boyer-Moore's typical-case performance, per Property O, and why is it notable?::~N/M character compares — notable because it is sublinear in the text length N, unlike the other three algorithms in this section.

What is the core idea behind Rabin-Karp substring search?::Compute a hash ("fingerprint") of the pattern and of each M-character substring of the text; only closely compare substrings whose hash matches the pattern's hash.

How does Rabin-Karp compute each new substring's hash in O(1) given the previous one?::A rolling hash update: subtract off the contribution of the departing leading digit, multiply by the radix R, add the new trailing digit — all done using only remainders mod a large prime Q.

What mathematical property allows Rabin-Karp's hash computation to use only remainders, never the actual (huge) numbers?::Taking the remainder mod Q after each arithmetic step gives the same final result as taking one remainder at the very end.

What is the difference between the Monte Carlo and Las Vegas versions of Rabin-Karp?::Monte Carlo skips character-by-character verification on a hash match (guaranteed linear time, tiny chance of a wrong answer); Las Vegas verifies the match (guaranteed correct, tiny chance of degrading toward brute-force time).

Why does the book call Rabin-Karp a "fingerprint search"?::Because it represents a potentially large pattern with a small hash value (its fingerprint) and searches for that fingerprint in the text rather than comparing full strings directly.

What does Java's own String.indexOf() method use internally for substring search, per the book?::Brute-force search.

Which of the four substring search algorithms uniquely generalizes well to two-dimensional pattern matching (e.g., image search)?::Rabin-Karp, because its hashing approach extends naturally to 2D patterns and text.

## Chapter 5.2 — Tries
#flashcards/algorithms-4e/ch5-2

What is a trie, and what does each node contain?::A search tree built from string-key characters; each node has R links (one per possible character) and a value, which is non-null only if some key ends at that node.

What is the difference between a node's null value and a null link in a trie?::A null value means no stored key ends exactly at this node (it may still route deeper searches); a null link means no key continues down that path at all.

What does Proposition F say about a trie's shape, and why is this unusual among search trees?::The shape of a trie is independent of key insertion/deletion order — unique for any given key set — unlike BSTs or TSTs, whose shape depends on insertion order.

What is the maximum number of array accesses to search for or insert a key of length L in a trie (Proposition G)?::At most L + 1.

Why are tries considered optimal for search hits?::You cannot verify a key is present without examining all of its characters, under any algorithm — and a trie examines at most key-length+1 nodes, matching this theoretical floor.

What does Proposition H say about the average search-miss cost in a trie built from N random keys over an R-character alphabet?::About logᵣN nodes examined on average — notably independent of the actual key length.

What is the main danger of R-way tries for long keys from large alphabets?::Space usage is proportional to R times the total number of key characters (Proposition I) — this can require billions of links for long Unicode keys.

What is a ternary search trie (TST), and how does each node differ from an R-way trie node?::A compact trie representation where each node has a character plus exactly 3 links (left/mid/right) instead of R links — left/right compare the same character position against a different node; mid advances to the next character on a match.

Why does Property F (order-independent shape) not hold for TSTs?::Each TST node is a BST node keyed on a character, so — like any BST — its shape depends on the order keys were inserted.

What is the TST's approximate space usage, per Proposition J?::Between 3N and 3Nw links, where N is the number of keys and w is the average key length — much less than an R-way trie's RN to RNw.

What is the average search-miss cost in a TST built from N random keys (Proposition K)?::About ln N character compares; search hits/insertions cost one character compare per key character.

What correspondence does the book draw between tries/TSTs and the string sorts from 5.1?::Tries correspond to MSD string sort; TSTs correspond to 3-way string quicksort — in the same way BSTs correspond to quicksort.

What is a hybrid TST, and what real-world search process does it resemble?::A TST with an explicit multiway (R-way or R²-way) array at the root for the first character(s), then plain TSTs below — resembling how a person searches a phone book: multiway jump to a letter, then narrowing, then sequential matching.

What three string-specific operations does the extended string symbol-table API add beyond ordinary put/get/delete?::longestPrefixOf(s), keysWithPrefix(s), and keysThatMatch(s) (wildcard matching with '.').

When does the book recommend an R-way trie over a TST, and vice versa?::R-way trie when space is available and keys/alphabet are small (fastest search, essentially constant compares); TST when the alphabet is large or keys are non-random, since it adapts gracefully without space blowing up.

## Chapter 5.4 — Regular Expressions
#flashcards/algorithms-4e/ch5-4

What are the three fundamental operations used to build all regular expressions?::Concatenation, or (|), and closure (*).

What does closure (*) mean for a regular expression pattern?::Zero or more repetitions of the pattern, concatenated with itself, including the empty string.

Which has higher precedence: concatenation or the or operator (|)?::Concatenation — so AB|BCD means (AB)|(BCD), not A(B|B)CD.

What is the key structural difference between a DFA (used for KMP) and an NFA (used for REs)?::A DFA's next state is a deterministic function of the current state and input character; an NFA may have multiple valid next states, and "recognizes" means some sequence of transitions reaches the accept state.

In the NFA diagrams used in this section, where do pattern characters appear — on the states or on the edges?::On the states (the opposite convention from the KMP DFA diagrams in 5.3, where characters label the edges).

What is a match transition in an NFA?::An edge taken by scanning past (consuming) a text character that matches the current state's character.

What is an epsilon-transition (ε-transition) in an NFA?::An edge taken without consuming any text character — it represents "matching" the empty string.

How does the NFA simulation algorithm avoid the apparent need to try every possible path (which could be exponential)?::It tracks the entire SET of states the NFA could possibly be in at once, updating that set via multi-source reachability (DFS) after each character, rather than committing to one guessed path.

What Chapter 4 algorithm/data structure does NFA simulation reuse directly?::DirectedDFS with multiple source vertices (multiple-source reachability), from Algorithm 4.4.

What is Proposition Q's running-time bound for NFA simulation, and how does it compare to brute-force substring search?::O(NM) in the worst case — the same asymptotic bound as brute-force exact substring search, despite REs being far more expressive.

What is Proposition R's bound on the cost of building the NFA for an M-character RE?::Time and space proportional to M.

What data structure does Algorithm 5.9's NFA constructor use, and why only one (unlike Dijkstra's two-stack arithmetic evaluator)?::A single stack, tracking indices of left parentheses and or-operators — only one is needed because REs have no explicit concatenation operator and only one binary operator (|).

What does Kleene's Theorem state?::Every regular expression has a corresponding NFA that recognizes the same language, and vice versa (every NFA's language can be described by some RE).

Name two kinds of languages that cannot be described by any regular expression, per this section.::Checking balanced parentheses, and checking whether a string has an equal number of As and Bs.

How does the GREP client turn an arbitrary pattern into a substring search instead of a full-string match?::It wraps the pattern as (.*pattern.*), so the leading and trailing .* can consume any characters before/after the actual match.

Why can backtracking-based regex engines (like Java's java.util.regex or Perl's) suffer "catastrophic backtracking" / ReDoS, while this section's NFA-simulation approach cannot?::Backtracking engines try one path and backtrack on failure, which can take exponential time on patterns with nested repetition; NFA simulation tracks a bounded set of states (size ≤ M) and updates it via linear-time reachability, guaranteeing O(NM) regardless of the pattern's branching structure.

## Chapter 5.5 — Data Compression
#flashcards/algorithms-4e/ch5-5

What are the two primary reasons to compress data, per the source?::To save storage space, and to save time when communicating/transmitting information.

What does "lossless" mean in the context of this section's compression model?::Compressing then expanding a bitstream must reproduce the original bitstream exactly, bit for bit — no information may be lost.

What does Proposition S state, and what is the basic counting-argument proof?::No algorithm can compress every bitstream. Proof: for 1000-bit streams, there are 2^1000 distinct such streams but only 2^1000-1 total bitstreams shorter than 1000 bits, so by pigeonhole, not every 1000-bit stream can map to a unique shorter one.

Why is close() essential (not just polite) for BinaryStdOut?::Standard output is ultimately byte-aligned; close() pads the final partial byte with 0 bits so it is correctly flushed and written.

What structural property does genomic 2-bit coding exploit?::A small, fixed alphabet (only 4 characters: A, C, T, G), so each character needs only 2 bits (log2(4)) instead of the standard 8.

What structural property does run-length encoding exploit, and what is a weak case for it?::Long runs of identical bits/characters; it performs poorly (can even expand data) on inputs like ordinary English text that have few or no long runs.

What happens to run-length encoding's compression ratio when you double a bitmap's resolution in both dimensions?::The ratio is halved (improves) — total bits grow by 4x but the RLE-compressed size only grows by about 2x, since run lengths roughly double.

What is a prefix-free code, and why does that property matter?::A code where no character's codeword is a prefix of another's; this allows unique, delimiter-free decoding, since a complete match can never be the start of a longer valid codeword.

What is the "weighted external path length" of a trie, and what does Proposition T say about it?::The sum over all leaves of (frequency times depth); Proposition T states this sum exactly equals the length of the corresponding prefix-free encoded bitstring.

Describe Huffman's trie-construction algorithm in one sentence.::Repeatedly remove the two lowest-frequency nodes from a priority queue, merge them into a new parent node whose frequency is their sum, and reinsert, until one node (the root) remains.

What does Proposition U state about Huffman's algorithm?::Given a set of symbols and frequencies, Huffman's algorithm builds the optimal (minimum-length) prefix-free code.

Why is Huffman compression necessarily a two-pass algorithm?::The trie's structure depends on frequency counts from the entire input, which can only be known after a first full pass; only then can a second pass actually encode the data.

What traversal order does Huffman use to write and read back the trie as a bitstream, and what is the one-bit convention?::Preorder traversal; a 0 bit marks an internal node (recurse left then right), a 1 bit marks a leaf (followed by its 8-bit character code).

What is the core difference in approach between Huffman coding and LZW?::Huffman uses variable-length codewords for fixed-length (single-character) patterns based on frequency; LZW uses fixed-length codewords for variable-length (growing substring) patterns.

Why doesn't LZW need to transmit its dictionary separately, unlike Huffman's trie?::The decoder rebuilds an identical dictionary incrementally, in lockstep with the encoder, purely from the codewords already decoded — both sides apply the same deterministic table-building rule.

What is the "lookahead character" in LZW compression?::The next input character read just past the current longest-prefix match, used to form the new dictionary entry (match + lookahead character).

Describe the "tricky situation" in LZW coding.::It occurs on input of the form cScSc (character c, string S), where cS is already in the dictionary but cSc is not yet — the decoder needs the very codeword it is currently trying to complete, which doesn't exist yet.

How does the LZW implementation detect and fix the tricky situation during expansion?::It detects that the requested codeword equals the next-available (not-yet-assigned) table index, and in that case constructs the missing string as (current value + its own first character) instead of a table lookup.

Why does the book use a TST (not a hash table) for LZW's compression-time dictionary?::LZW's core operation is longestPrefixOf() — finding the longest dictionary key that prefixes the remaining input — which a TST supports directly and efficiently, unlike a hash table.

On the full text of Tale of Two Cities, which of Huffman or LZW (12-bit) achieved a better compression ratio in the book's results, and roughly why?::LZW (46% vs Huffman's 52%), because the book has many repeated multi-character substrings (words/phrases) that LZW's dictionary captures but Huffman's single-character-frequency model cannot.

What does the source say about the decidability of finding the optimal (shortest-program) compression for a given string?::It is undecidable — not only is there no algorithm that compresses every bitstream, there is no general strategy for finding the best possible compression algorithm/program for a given string either.

## Chapter 6.1 — Event-Driven Simulation
#flashcards/algorithms-4e/ch6-1

What is the main cost problem with time-driven simulation using a fixed `dt`?::It costs `O(N²/dt)` to simulate 1 second, forcing a tradeoff: too-small `dt` wastes computation, too-large `dt` risks missing fast collisions.

What does an event-driven simulation maintain to avoid checking all particle pairs at every time step?::A priority queue of predicted future collision events, ordered by predicted time.

What do `timeToHit*()` methods return when there's no collision course?::`Double.POSITIVE_INFINITY`

What is the "lazy" approach to handling invalidated collision events?::Leave stale events on the priority queue and check (via a per-particle collision counter stored on the Event) whether they're still valid only when they're dequeued, rather than actively removing them when they become stale.

What is the "eager" alternative to lazy invalidation, and what extra capability does it need?::Actively remove all events involving a just-collided particle from the priority queue immediately — requires a priority queue that supports arbitrary-element removal (e.g., an index priority queue).

How does the book's `Event` class encode four different event types using just two particle fields `a` and `b`?::Both non-null = particle-particle collision; only `a` non-null = hits a vertical wall; only `b` non-null = hits a horizontal wall; both null = redraw event.

Per Proposition A, what is the total priority-queue operation cost for an N-particle event-driven simulation?::At most N² operations for initialization, and at most N operations per actual collision (plus one per invalidated event).

Why is the binary heap specifically (not just "a" priority queue) essential to Proposition A's performance claim?::Because it guarantees O(log N) per operation; combined with O(N) operations per collision, this gives linearithmic cost per collision — a naive O(N)-per-operation PQ would make each collision cost quadratic, defeating the purpose.

Why can't the event-driven approach from this section be applied unmodified to a continuous-force system like N-body gravity?::Trajectories under continuous forces are curved and not predictable in closed form, so there is no "next event" time that can be computed analytically in advance — numerical integration (effectively time-driven) is needed instead.

## Chapter 6.2 — B-Trees
#flashcards/algorithms-4e/ch6-2

In the B-tree cost model, what is a "probe"?::The first access to a page (a contiguous block of external data, e.g. a disk block or web page) — the cost metric for external searching algorithms.

What is a B-tree of order M, in terms of key-link pairs per node?::A multiway balanced search tree where every node has at most M-1 key-link pairs and at least M/2 key-link pairs (except possibly the root, which needs at least 2).

What distinguishes internal nodes from external nodes in a B-tree?::Internal nodes hold copies of keys paired with links to subtrees (used to guide search); external nodes hold the actual client data.

What is the purpose of the sentinel key in a B-tree?::A special key defined to be less than all other keys, used as the root's first key so every real search path has a well-defined starting comparison.

What does Proposition B say about B-tree search/insert cost?::A search or insertion in a B-tree of order M with N items requires between log_M(N) and log_(M/2)(N) probes — a small constant for practical M and N (e.g., height < 4 for N < 62.5 billion when M = 1000).

Why can B-trees guarantee search costs as low as 4-5 probes even for huge data sets?::Because the logarithm base M is very large (M might be 1000+), so even enormous N produces a very small exponent/height.

What is the key difference between a B-tree and the 2-3 trees of Section 3.3 that it generalizes?::B-trees allow up to M-1 (not just 2-3) key-link pairs per node, are tuned to fit a page/block size, and separate the index (internal nodes, key copies) from the actual data (external nodes).

## Chapter 6.3 — Suffix Arrays
#flashcards/algorithms-4e/ch6-3

What is the longest repeated substring problem?::Given a string, find the longest substring that appears at least twice within it.

Why is the brute-force solution to longest repeated substring infeasible for long strings?::It compares every pair of starting positions, costing roughly N²/2 calls to a prefix-matching routine — infeasible for strings with millions of characters.

What is the key insight behind the suffix-sort solution to longest repeated substring?::Every substring of a string appears as a prefix of one of its suffixes; after sorting all suffixes, the longest repeated substrings appear as the longest common prefixes between adjacent sorted suffixes.

What does `SuffixArray.index(i)` return, and how is it computed in the elementary implementation?::The starting position in the original string of the suffix ranked i in sorted order; computed as `N - suffixes[i].length()`, since suffix length uniquely determines its starting position.

What does `SuffixArray.lcp(i)` mean?::The length of the longest common prefix between the suffix ranked i and the suffix ranked i-1 in the sorted suffix array.

Why is Java's substring extraction (used in the elementary SuffixArray) efficient despite suffixes totaling ~N²/2 characters?::Java substrings are backed by a pointer + length into the original string (constant extra space per substring), not a full copy, so storage is linear in N even though the total represented character count is quadratic.

What is the worst-case weakness of the elementary (sorting-based) SuffixArray implementation?::On strings with long runs of identical characters (e.g., genomic data), sorting can take quadratic time because many characters must be compared per pair.

What did P. Weiner (1973) and later Manber-Myers (1990s) contribute to suffix array research?::Weiner showed the longest-repeated-substring problem is solvable in guaranteed linear time via suffix trees; Manber-Myers gave a linearithmic algorithm to build suffix arrays directly, with constant-time lcp() queries after preprocessing.

## Chapter 6.4 — Network-Flow Algorithms
#flashcards/algorithms-4e/ch6-4

What is a flow network, formally?::An edge-weighted digraph with positive edge weights called capacities, with two identified vertices: a source s and a sink t.

What two conditions make an st-flow "feasible"?::No edge's flow exceeds its capacity, and every vertex except s and t has zero netflow (inflow equals outflow, local equilibrium).

What is the maxflow problem?::Given an st-flow network, find an st-flow such that no other flow from s to t has a larger value.

What is an augmenting path in the Ford-Fulkerson algorithm?::A path from source to sink (in the underlying undirected graph) with no full forward edges and no empty backward edges, along which flow can still be increased.

What does the Ford-Fulkerson algorithm do, at the highest level?::Starting from zero flow, repeatedly find an augmenting path and increase flow along it by the bottleneck (minimum residual capacity on the path), until no augmenting path remains.

What is the maxflow-mincut theorem (Proposition F)?::For an st-flow f, these are equivalent: (i) some st-cut's capacity equals f's value, (ii) f is a maxflow, (iii) there is no augmenting path with respect to f.

What is the residual network, and why is it needed?::A derived network where each original edge contributes a forward edge (remaining capacity) and/or backward edge (current flow) — augmenting paths are found by graph search (BFS) directly in this residual network.

What specific Ford-Fulkerson variant does the book implement, and who proposed it?::The shortest-augmenting-path method (using BFS to find the augmenting path with fewest edges), proposed by Edmonds and Karp in 1972.

Per Proposition G, what is the worst-case number of augmenting paths needed by the shortest-augmenting-path method?::At most EV/2, where E is the number of edges and V the number of vertices.

What does the Integrality property corollary say?::When capacities are integers, there exists an integer-valued maxflow, and the Ford-Fulkerson algorithm finds it (since each augmenting path increases flow by a positive integer amount).

## Chapter 6.5 — Reductions
#flashcards/algorithms-4e/ch6-5

What does it mean for problem A to "reduce to" problem B?::An algorithm that solves B can be used to develop an algorithm that solves A, by transforming A's instance into B's, solving it, and transforming the solution back.

What three properties make a problem a "problem-solving model," per the book?::It is useful in its own right, efficient algorithms exist for it, and many other problems reduce to it.

What is "Maslow's hammer," as used in this section?::The risk of over-applying one familiar problem-solving model to every new problem, potentially missing a better-fitting algorithm or model (if all you have is a hammer, everything looks like a nail).

In the bipartite-matching-to-maxflow reduction, why does every edge get capacity exactly 1?::To force each vertex (student or company) to carry at most one unit of flow, directly encoding the "matched at most once" constraint of a valid matching.

Why does the integrality property matter for interpreting a maxflow solution as a bipartite matching?::It guarantees the maxflow found is integer-valued (0 or 1 per edge, since capacities are all integers), so it translates directly into a real all-or-nothing matching with no fractional "half-matches" to interpret.

What is linear programming (LP), as a problem-solving model?::Given a set of linear inequalities/equations over N variables and a linear objective function, find variable values that maximize the objective (or report infeasibility) — the book's "parent" problem-solving model, since shortest paths and maxflow both reduce to it.

Name two classic algorithms for solving linear programming.::Simplex (Dantzig, 1940s) and the ellipsoid algorithm (Khachian, 1979), which led to modern interior-point methods.

What example does the book give of a problem that does NOT reduce to linear programming?::Load balancing — scheduling jobs on two identical processors to minimize total completion time.

## Chapter 6.6 — Intractability
#flashcards/algorithms-4e/ch6-6

What does the extended Church-Turing thesis claim?::The order of growth of a program's running time on any computing device is within a polynomial factor of its running time on a Turing machine — making "which computer" irrelevant to classifying a problem as polynomial or not.

What is the defining property of a search problem, per the book's formal definition?::Any proposed solution can be certified correct in time polynomial in the size of the input — regardless of how hard finding that solution might be.

What does NP stand for, and what is it the set of?::"N" stands for nondeterminism (not "not polynomial," a common misconception); NP is the set of all search problems.

What is P, as a complexity class?::The set of all search problems that can be solved in worst-case polynomial time by a real (deterministic) algorithm.

Why is P a subset of NP?::Any problem solvable in polynomial time can trivially also have a proposed solution certified in polynomial time (e.g., by solving it yourself and comparing) — solving is at least as hard as checking.

What is the central open question posed by this section, and who first posed it?::Does P = NP? First posed by Kurt Gödel in a 1950 letter to John von Neumann; still unresolved.

What does it mean for a poly-time reduction to be used to prove "hardness" rather than "efficiency"?::If problem A is already known to be hard, and A poly-time reduces to B, then B must be hard too — otherwise an efficient algorithm for B would give (via the reduction) an efficient algorithm for A, a contradiction.

What is the definition of NP-complete?::A search problem A is NP-complete if every problem in NP poly-time reduces to A — meaning an efficient algorithm for A would imply P = NP.

What does the Cook-Levin theorem establish, and why was it necessary?::That boolean satisfiability is NP-complete, proven directly (not by reduction) by encoding a nondeterministic Turing machine's computation as a boolean formula — necessary because reduction alone could never establish the very first NP-complete problem (there would be nothing earlier to reduce from).

Name the four general strategies the book surveys for coping with NP-completeness in practice.::Approximation algorithms (provably near-optimal); algorithms efficient on virtually all real-world instances despite worst-case exponential behavior; backtracking (efficient exponential search with pruning); and exploring the middle ground between polynomial and exponential time.
