---
title: "Chapter 1.1 — Basic Programming Model"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 1.1
tags: [book-notes, algorithms, java, trial-unit]
status: done
---

# Chapter 1.1 — Basic Programming Model

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 1 "Fundamentals," Section 1.1 "Basic Programming Model," pp. 8–62. Source: user's uploaded PDF (`Algorithms, Fourth Edition_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> Every algorithm in this book is described as a small, self-contained Java program built from five basic ingredients — primitive types, statements, arrays, static methods, and strings — plus a tiny set of custom I/O libraries (`StdIn`, `StdOut`, `StdDraw`, `StdRandom`, `StdStats`, `In`, `Out`), and `BinarySearch` is the running example that shows all of this working together.

## Why this matters
This section (together with 1.2 Data Abstraction) defines the exact subset of Java the entire book will use — every later chapter assumes you already know this vocabulary. Skipping it means re-deriving Java semantics by guesswork while trying to understand sorting or graph algorithms later.

## Direct quotes from the source
> [!quote] On why Java
> "Our programs are concise, elegant, and complete descriptions of algorithms. You can run the programs to study properties of the algorithms. You can put the algorithms immediately to good use in applications."

> [!quote] On pass-by-value and aliasing
> "Arguments are passed by value... The pass-by-value convention implies that array arguments are aliased — the method uses the argument variable to refer to the caller's array and can change the contents of the array (though it cannot change the array itself)."

> [!quote] On the three rules of recursion
> "The recursion has a base case... Recursive calls must address subproblems that are smaller in some sense, so that recursive calls converge to the base case... Recursive calls should not address subproblems that overlap."

> [!quote] On APIs as contracts
> "Programmers normally think of the API as a contract between the client and the implementation that is a clear specification of what each method is to do. Our goal when developing an implementation is to honor the terms of the contract."

> [!quote] On why binary search over brute force
> "Solving the whitelist problem for a large number of inputs is not feasible without efficient algorithms such as binary search and mergesort."

## The chapter in full (so you never need to go back to the source)

### 1. The five building blocks of a Java program
Every program in the book is either a **library of static methods** (a set of functions) or a **data-type definition** (covered in 1.2). To build either, the authors use five components, shared by many modern languages:
- **Primitive data types** — precisely define a set of values and operations (int, double, boolean, char).
- **Statements** — six kinds: declarations, assignments, conditionals, loops, calls, and returns. These define a computation by creating/assigning variables, controlling flow, or causing side effects.
- **Arrays** — store multiple values of the same type, accessed by index.
- **Static methods** — encapsulate and reuse code, organizing a program into independent modules.
- **Strings** — sequences of characters, with some built-in operations.
- (A sixth item, **input/output**, sets up communication with the outside world; **data abstraction**, covered in 1.2, extends this to non-primitive, object-oriented types.)

The running example is `BinarySearch.java`: two static methods, `rank()` (4 statements: 2 declarations, a loop containing 2 conditionals, and a return) and `main()` (3 statements: a declaration, a call, and a loop containing an assignment and a conditional). To run it: `javac BinarySearch.java` compiles to bytecode (`BinarySearch.class`); `java BinarySearch <args>` executes it via the JVM.

### 2. Primitive data types and expressions
Four core primitive types: `int` (32-bit two's complement, range ±2³¹), `double` (64-bit IEEE 754), `boolean` (`true`/`false`), `char` (16-bit). A **data type** = a set of values + a set of operations on those values. Expressions combine **identifiers** (variable names), **operators** (`+ - * /` etc.), and **literals** (`1`, `3.14`, `true`, `'a'`) into infix expressions like `(x + 2.236)/2`.

Key arithmetic facts: `+ - * /` are **overloaded** across types. An operation on a given type always returns a value of that type — so `5/3` is `1` (integer division, truncated) and `5.0/3.0` ≈ `1.6666...` (never exactly 5/3 due to floating-point approximation). Boolean operators: `&&` (and), `||` (or), `!` (not), `^` (xor).

**Precedence**: `*`, `/`, `%` bind tighter than `+`, `-`; among logical operators `!` > `&&` > `||`; same-precedence operators associate left to right. The book deliberately uses parentheses rather than relying on precedence, since rules vary slightly across languages.

**Type conversion**: numbers auto-promote to a more inclusive type when no information is lost (`1 + 2.5` → `1` promoted to `1.0`, result `3.5`). A **cast**, e.g. `(int) 3.7`, forces conversion — casting to `int` **truncates**, it does not round. Best practice: keep expressions to a single type where possible.

**Comparison operators** (`== != < <= > >=`) are "mixed-type": they take two values of the same type and always produce a `boolean`. Such an expression is called a **boolean expression**.

Five additional, less-used primitive types exist for flexibility: `long` (64-bit int), `short` (16-bit int), `byte` (8-bit int), `float` (32-bit real). The book mostly sticks to `int` and `double`.

### 3. Statements
A program is a sequence of statements, often **nested** (e.g., an `if` inside a `while`, as in `rank()`).
- **Declarations** bind a name to a type at compile time; Java is **strongly typed** — the compiler rejects type-inconsistent operations (e.g., multiplying a `boolean` by a `double`). The **scope** of a variable is, generally, the statements that follow its declaration within the same block.
- **Assignments** (`c = a + b;`) are an *action* (set c's value), not a mathematical equality statement. Left side must be a single variable; right side any expression of matching type.
- **Conditionals**: `if (<boolean expr>) { <statements> }` and `if (...) {...} else {...}`. The book introduces **template notation** (`< >` around an already-defined construct) used throughout to specify syntax formally without going into full grammar detail.
- **Loops**: `while (<boolean expr>) { <statements> }` — repeats the block as long as the condition holds, re-testing after each pass. The block inside is the loop's **body**.
- **break** exits a loop immediately; **continue** skips to the next iteration. Rarely used in this book's code, but can simplify certain logic.

### 4. Shortcut notations
- **Initializing declarations**: combine declare + assign, e.g. `int i = 1;` — best practice is to declare close to first use (limits scope).
- **Implicit assignments**: `i++` ≡ `i = i + 1` (value used in an expression is *before* the increment); `++i` takes the value *after*. Compound assignment: `i /= 2;` ≡ `i = i/2;`.
- **Single-statement blocks**: braces may be omitted if the block body is one statement.
- **for notation**: `for (<init>; <boolean expr>; <increment>) { <body> }` is equivalent to `<init>; while (<boolean expr>) { <body> <increment>; }`. Used for the common "initialize an index, test it, increment it" idiom.

### 5. Arrays
An **array** stores N values of one type, indexed `0` to `N-1` via `a[i]`. Creating one is three distinct steps: **declare** (`double[] a;`), **create** (`a = new double[N];` — needed because the compiler can't know array size at compile time), and **initialize** (loop, or rely on Java's defaults: `0.0`/`0` for numeric types, `false` for boolean). The **short form** collapses all three: `double[] a = new double[N];`, or with literal values: `int[] a = {1, 1, 2, 3, 5, 8};`.

`a.length` gives the array's size; `a[a.length-1]` is the last element. Java does automatic **bounds checking** — an out-of-range index throws `ArrayIndexOutOfBoundsException` at runtime.

**Aliasing**: an array name refers to the *whole array object*. `int[] b = a;` makes `b` and `a` refer to the same underlying array — mutating through `b` mutates what `a` sees too. This is a common source of subtle bugs; to truly copy, you must declare a new array and copy each entry.

**Two-dimensional arrays**: an array of arrays. `double[][] a = new double[M][N]` creates an M-by-N array (M rows, each of length N — "N columns" by convention). 2D arrays can be **ragged** (rows of differing lengths). Default initialization (zero/false) applies the same way, masking more code than for 1D arrays.

Typical array-processing idioms shown: find max, compute average, copy to another array, reverse in place (swap `a[i]` and `a[N-1-i]` for `i < N/2`), and square matrix-matrix multiplication (triple nested loop computing dot products of rows and columns).

### 6. Static methods
A **static method** (called a "function" in many other languages) is a named, reusable block of statements. It has a **signature** (`public static <return-type> <name>(<args>)`) and a **body** (statement block in braces). It either computes a **return value** (like a mathematical function — e.g., `rank()`) or produces a **side effect** (like `main()`, which has `void` return type and exists to produce output/consume input).

Key properties:
- **Arguments are passed by value** — the method gets a copy of the value, so reassigning an argument variable inside the method doesn't affect the caller. But because arrays are passed by reference-value (the array *reference* is copied, not the array contents), a method **can** mutate the contents of an array argument (e.g., `Arrays.sort()` really does reorder the caller's array), even though it can't make the caller's variable point to a different array.
- **Method names can be overloaded** — same name, different parameter types (e.g., `Math.abs()` for `int`, `double`, etc.).
- **A method has one return value but may have multiple return statements** — execution returns to the caller at the *first* return statement reached, whichever one that is.
- **A method can have side effects** via `void` return type, with no explicit `return` required (control returns after the last statement).

**Recursion**: a method calling itself. Three rules of thumb for correct recursive code (quoted above): (1) a base case that always has a return, (2) each recursive call must shrink the subproblem so it converges to the base case, (3) subproblems addressed by different recursive calls should not overlap. Violating these risks incorrect results or (far more often) catastrophic inefficiency. The book shows a recursive reformulation of `rank()` that calls itself on narrowing `[lo, hi]` ranges — and notes recursion also gives a cleaner basis for later *mathematical* analysis of algorithm performance (previewed for binary search in Section 3.2).

**Modular programming**: libraries of static methods let you (1) work with manageable-size modules even in large programs, (2) share/reuse code, (3) substitute improved implementations, (4) build appropriate abstractions, (5) localize debugging. `BinarySearch` itself depends on three independently developed libraries: `In`, `StdIn`, and Java's `Arrays`.

**Unit testing**: best practice is to give every library of static methods its own `main()` that exercises the library's own code — some languages disallow multiple `main()`s per project, but Java's per-class `main()` supports this directly.

### 7. External libraries and APIs
Four kinds of libraries the book draws on: (1) Java's own standard libraries (`java.lang.*` — `Math`, `Integer`, `Double`, `String`, `StringBuilder`, `System` — no import needed); (2) imported system libraries (e.g. `java.util.Arrays` — needs an `import` statement); (3) other programs in the book itself (download the source, e.g. to reuse `rank()` from `BinarySearch`); (4) the authors' own **Std*** libraries (`StdIn`, `StdOut`, `StdDraw`, `StdRandom`, `StdStats`, plus `In`/`Out`), downloaded from the booksite.

An **API** (application programming interface) documents a library's method signatures and short descriptions, without describing the implementation. The vocabulary: a **client** calls a method in another library; an **implementation** is the code realizing that API. The API is described as a **contract** between client and implementation — the client should know nothing beyond the API, and the implementation should serve any conforming client. This separation is what lets algorithms be swapped out later for improved versions without touching client code — central to the book's whole teaching approach (e.g., different sort implementations are drop-in replacements because they share an API).

Example APIs walked through in detail: `Math` (abs, max, min, sin/cos/tan in radians, exp, log, pow, random, sqrt, constants `E`/`PI`); `Arrays.sort(int[])` (which the book later reimplements itself via mergesort/quicksort in Chapter 2); `StdRandom` (seeded random generation: uniform ints/doubles in a range, Bernoulli, Gaussian, discrete distribution by probability-array, array shuffle); `StdStats` (max, min, mean, sample variance, sample stddev, median over a `double[]`).

The **`StdRandom.shuffle()`** implementation is given explicitly: for each index `i` from `0` to `N-1`, swap `a[i]` with a uniformly random element in `a[i..N-1]` — this is the Fisher–Yates / Knuth shuffle, and the book flags (Exercise 1.1.37) that picking the random index from the *whole* array `[0, N)` instead of the remaining suffix `[i, N)` breaks uniformity (a classic, easy-to-make shuffle bug).

### 8. Strings
A `String` is a sequence of `char` values; literals use double quotes (`"Hello, World"`). It is a Java data type but *not* primitive — introduced here because nearly every program uses it. The `+` operator **concatenates** two strings (or auto-converts a non-String operand to String when mixed with one, e.g. `"The square root of 2.0 is " + Math.sqrt(2.0)`).

Conversion APIs: `Integer.parseInt(String)` / `Integer.toString(int)`, `Double.parseDouble(String)` / `Double.toString(double)`. Primary string use case in this chapter: converting **command-line arguments** (always received as `String[] args` in `main()`) into numeric types.

### 9. Input and output
The model: a Java program takes input from **command-line arguments** or **standard input** (a character stream) and writes to **standard output** (another character stream), plus optional **file I/O** and **standard drawing**. This traces back to the classic Unix terminal model.

- **Commands**: `javac <file>.java` compiles; `java <ClassName> <args>` runs, passing `args` as `String[] args` to `main()`.
- **`StdOut`**: `print(s)`, `println(s)`, `println()`, `printf(format, ...)` — a thin wrapper over `System.out` for consistency with `StdIn`. `printf` format codes used most: `%d` (int), `%f` (floating point), `%s` (String); a numeric field width pads with spaces (left by default, right if the width is prefixed with `-`); a `.N` precision controls decimal digits (double) or character count (String).
- **`StdIn`**: `isEmpty()`, `readInt()/readDouble()/readFloat()/readLong()/readBoolean()/readChar()/readByte()/readString()`, `hasNextLine()`, `readLine()`, `readAll()`. Crucially, **standard input is consume-once** — you cannot reread a value once read, and attempting to read past exhaustion is an error (guard with `isEmpty()`).
- **Redirection and piping**: `java RandomSeq 1000 100.0 200.0 > data.txt` sends stdout to a file instead of the terminal; `java Average < data.txt` makes stdin read from a file instead of the keyboard; `java RandomSeq 1000 100.0 200.0 | java Average` **pipes** one program's stdout directly into another's stdin — the two abstractions (`StdOut`/`StdIn`) mean neither program needs to know or care which is happening, and this removes any practical size limit on the data stream since it's never all materialized in memory at once (the OS schedules which program runs when, transparently to both).
- **`In`/`Out` libraries**: read/write whole arrays of a primitive type (or String) to a file or even a URL in one call — `In.readInts(name)`, `Out.write(int[] a, name)`, etc.
- **`StdDraw`**: a minimal 2D drawing abstraction over a unit-square canvas (coordinates default to `[0,1]×[0,1]`) with methods for points, lines, text, circles/filled circles, ellipses, squares, rectangles, polygons (and filled variants), plus control methods: `setXscale`/`setYscale`, `setPenRadius`, `setPenColor` (predefined constants like `StdDraw.RED`), `setFont`, `setCanvasSize`, `clear`, `show(dt)` (used for animation). The book uses it throughout for visualizing algorithm behavior and for plotting data (e.g., function-value scatterplots, or filled-rectangle "bar charts" of sorted vs. unsorted random arrays).

### 10. Binary search, worked end to end
`BinarySearch.rank(key, a)` (array `a` must be pre-sorted) maintains `lo`/`hi` bounding the region that could still contain `key`. Each iteration computes `mid = lo + (hi - lo) / 2` (note: *not* `(lo+hi)/2`, which can integer-overflow for huge arrays — though the book doesn't flag this explicitly here), compares `key` to `a[mid]`, and either returns `mid` (found), narrows to the left half (`hi = mid - 1`), or narrows to the right half (`lo = mid + 1`). Terminates when found or when `lo > hi` (interval empty, key absent → return `-1`).

The worked application is **whitelisting**: given a sorted array of "allowed" account numbers (`args[0]`, loaded via `In.readInts`), read transaction keys from standard input and print only those **not** on the whitelist (candidates to flag/reject). The book contrasts this against a **brute-force `rank()`** that linearly scans every entry (no sorting required, but far slower) — on realistic scale (1 million whitelist entries, 10 million transactions, per Exercise 1.1.38), brute force is simply too slow to finish in practical time, while binary search (plus the `O(N log N)` cost of sorting via `Arrays.sort()`, covered properly in Chapter 2) comfortably handles it. This is the book's first concrete demonstration of *why algorithmic efficiency matters*, a theme formalized starting in Section 1.4.

### 11. Perspective — looking ahead to data abstraction
The chapter closes by previewing Section 1.2: this "basic programming model" (primitive types + static methods) is complete and has served programmers for decades, but modern programming adds **data abstraction** (= object-oriented programming): letting a program define its *own* data types (new sets of values + new operations), not just operate on built-in ones. The book commits to data abstraction for three reasons: (1) it extends modular programming — algorithms like sorting and binary search can then work generically over *any* client-defined data type, not just `int`; (2) it enables **linked data structures**, more flexible than arrays, underlying many efficient algorithms; (3) it lets the book precisely define the *data structures* an algorithmic challenge requires (e.g., union-find in 1.5, priority queues in 2.4, symbol tables in Chapter 3) as abstractions with a defined set of operations to implement efficiently.

### 12. Q&A highlights (selected, non-obvious ones)
- `Math.abs(-2147483648)` returns **`-2147483648`** — a famous integer-overflow edge case (the most negative `int` has no positive counterpart in two's-complement range).
- Division/remainder for negative integers: quotient rounds toward 0; remainder is defined so `(a/b)*b + a%b == a` always — so `-14/3 == 14/-3 == -4`, but `-14 % 3 == -2` while `14 % -3 == 2`.
- `&`, `|`, `^` are **bitwise** (operate per-bit on integer types); `&&`/`||` are boolean-only and **short-circuit** (stop evaluating as soon as the result is determined) — that's the real reason both forms exist.
- Nested `if`/`else` without braces binds the `else` to the *nearest* unmatched `if` ("dangling else") — not necessarily what visual indentation suggests. Always use explicit braces to avoid this.
- Array indices start at 0 for historical reasons: an index-0 convention lets the element address be computed as `base + index` directly, with no wasted space or subtraction.
- `StdOut.println(a)` on an array `a` prints its **memory address** (e.g. `@f62373`), not its contents — a classic beginner gotcha, since Java arrays don't override `toString()`.
- Standard input is **one-shot**: you cannot reread or "rewind" it.
- A static method **cannot** take another static method as an argument in Java (unlike some other languages) — this is relevant context for why the book's design doesn't pass "comparator" functions directly in this basic model (object-based comparator interfaces solve this later, covered when sorting generic types in Chapter 2).

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Primitive types | `int`, `double`, `boolean`, `char` (+ `long`, `short`, `byte`, `float`) |
| Statements | declaration, assignment, conditional, loop, call, return |
| Precedence | `* / %` > `+ -`; `!` > `&&` > `\|\|` |
| Casting | `(int) 3.7` → `3` (truncates, not rounds) |
| Array creation | declare → create (`new`) → initialize, or all 3 in one short-form line |
| Aliasing | array variables reference the same array; `b = a` means both see the same mutations |
| Static method | signature (return type, name, args) + body; args passed by value |
| Array arg passing | the reference is passed by value, so contents *can* be mutated by the callee |
| Recursion rules | base case; subproblems shrink toward it; subproblems don't overlap |
| API | a contract — client knows only the API, implementation can be swapped freely |
| `StdIn`/`StdOut` | character-stream abstraction over the terminal, files, or another program (piping) |
| Binary search | `O(log N)` on a sorted array via repeatedly halving `[lo, hi]` |
| Why not brute force | linear scan (`O(N)` per lookup) is infeasible at millions-of-entries scale |

## Explain it simply (the Feynman test)
A computer program is like a recipe written in an extremely picky language. A **variable** is a labeled box that can hold one kind of thing (numbers, true/false, letters) — you have to say what kind of box it is before you can use it (that's a **declaration**). An **array** is a row of numbered boxes, all the same kind, like lockers in a hallway — you grab locker number 7 by writing `a[7]`.

**Aliasing** is like giving two people the same house key: if your roommate rearranges the furniture, you walk in and see the new arrangement too — because you both have the same house, not two copies of it. That's why handing an array to a function is risky and powerful at the same time: the function can "rearrange your furniture" (sort your array) even though it can't swap your house for a different one.

**Recursion** is like Russian nesting dolls: to open the big doll, you open a slightly smaller doll inside it, and so on, until you reach the tiniest doll that doesn't open further (the base case). If the dolls never got smaller, or if the doll-opening process looped back to a doll you already opened, you'd never finish.

**Binary search** is how you find a name in a paper phone book. You don't start at page 1 — you open to the middle, see whether your name comes before or after, and throw away the half you don't need. Repeat on the remaining half. Each flip cuts the search in half, which is why it's blazingly fast even for a million names — about 20 flips covers a million entries, because 2^20 ≈ 1 million.

**An API** is like a restaurant menu: you (the client) only need to know the dish's name and what arrives on the plate, not how the kitchen (the implementation) cooks it. The restaurant can change chefs or recipes entirely, and as long as the dish on the menu stays the same, you never notice.

## First-principles breakdown
**Claim 1: binary search beats linear/brute-force search at scale.**
1. *Plain statement*: to find one item among N sorted items, you need far fewer comparisons if you can discard half the remaining candidates per step, versus checking candidates one at a time.
2. *Fundamentals it depends on*: the data must already be **sorted** (so "is the key bigger or smaller than the midpoint" is a meaningful, decision-halving question); comparison must be `O(1)` per step; and the halving must actually discard a *contiguous* half, not just "some" elements — this requires random-access indexing (true of arrays, not of e.g. a linked list, where you can't jump to the middle in `O(1)`).
3. *Empirical vs. asserted*: the claim that this matters "at scale" is not just a story — it follows mathematically: linear search costs `O(N)` comparisons worst case, binary search costs `O(log N)`. For N = 10,000,000, `log₂N ≈ 24` vs. 10,000,000 — this is not a marginal win, it's many orders of magnitude, and it is provable, not merely observed in one benchmark (the book formalizes this rigorously in Section 3.2).
4. *Rebuild*: if you can always cut your remaining search space roughly in half with one cheap comparison, the number of cuts needed to get down to 1 candidate grows only logarithmically with N — that's the whole mechanism, independent of Java or the book's specific code.
5. *Hidden assumption / boundary*: binary search's advantage completely evaporates (or goes negative) if the array isn't sorted — you'd first have to sort it, which the book notes costs `O(N log N)` via mergesort. So binary search only wins over brute force when you'll reuse the sorted array for **many** lookups (the whitelist scenario does exactly millions of lookups against one sorted list) — if you only ever do a single lookup, sorting first plus one binary search can lose to a single linear scan.

**Claim 2: pass-by-value for arguments, but array contents remain mutable.**
1. *Plain statement*: changing a method's own copy of an argument never affects the caller — except when the argument is an array, the callee can still change what's *inside* it.
2. *Fundamentals*: Java passes the **value of the reference** (the array's memory handle), not the array's contents, and not a deep copy of the array. The reference itself is a plain value like any other — copying it is cheap and doesn't touch the array's actual storage.
3. *This is a mechanical fact about Java's memory model*, not an opinion or stylistic choice — it follows directly from "arrays are objects, objects are referenced, references are passed by value."
4. *Rebuild*: there are really two separate things being copied — the small reference value (copied, so reassigning it inside the method is invisible outside), and the large array storage it points to (not copied, so writes through the reference are visible outside). Conflating these two is the single most common source of confusion for newcomers to this programming model.
5. *Boundary*: this is why `Arrays.sort(a)` inside a method genuinely reorders the caller's array — if Java instead passed a true deep copy, sort utilities as commonly used (in-place mutation) simply couldn't exist in this form.

## Visual representation

```mermaid
flowchart TD
    A["Declare array name + type<br/>double[] a;"] --> B["Create array<br/>a = new double[N];"]
    B --> C["Initialize values<br/>(loop, or Java default: 0.0 / false)"]
    C --> D["Use via index<br/>a[i], 0 \u2264 i \u2264 a.length-1"]
```

```mermaid
flowchart TD
    Start(["rank(key, a): lo=0, hi=a.length-1"]) --> Check{"lo <= hi?"}
    Check -- No --> NotFound(["return -1"])
    Check -- Yes --> Mid["mid = lo + (hi-lo)/2"]
    Mid --> Cmp{"key vs a[mid]"}
    Cmp -- "key < a[mid]" --> Left["hi = mid - 1"]
    Cmp -- "key > a[mid]" --> Right["lo = mid + 1"]
    Cmp -- "key == a[mid]" --> Found(["return mid"])
    Left --> Check
    Right --> Check
```

```mermaid
flowchart LR
    RS["RandomSeq<br/>(writes to stdout)"] -- "piped (|)" --> AVG["Average<br/>(reads from stdin)"]
    RS -. "or redirected (>)" .-> FILE[("data.txt")]
    FILE -. "or redirected (<)" .-> AVG
```

## Worked example — built directly in your vault
Reproduced the book's running example as a real, runnable program at [`BinarySearch.java`](../Algorithms,%204th%20Edition/Examples/BinarySearch.java), plus the two custom `Std*` helper classes it depends on, and small whitelist/transaction test files, all under `Examples/` in this source's folder:
- `Examples/BinarySearch.java` — the exact `rank()`/`main()` program from the book (iterative version), reading a whitelist file and filtering standard input against it.
- `Examples/StdIn.java`, `Examples/StdOut.java` — minimal reimplementations of just the methods this program needs (real `wrapper` over `System.in`/`System.out`/`Scanner`), since the book's own `StdIn.java`/`StdOut.java` are downloaded separately from the booksite rather than included in the PDF.
- `Examples/tinyW.txt` — the whitelist, using the same 15 sorted values the book traces through its successful/unsuccessful search diagrams on page 46 (`10 11 12 16 18 23 29 33 48 54 57 68 77 84 98`). `Examples/tinyT.txt` — a small reconstructed transaction file (the book's own page-49 figure extracted with garbled table columns, so this is a minimal file built to reproduce the book's documented output exactly, not a byte-exact copy of the original) that yields the book's own stated result when filtered: `50`, `99`, `13`.

To run it locally: `cd` into `Examples/`, then:
```bash
javac BinarySearch.java StdIn.java StdOut.java
java BinarySearch tinyW.txt < tinyT.txt
```
Expected output: `50`, `99`, `13` (the three transaction values not present in the whitelist) — matching the book's own worked trace exactly.

## Real-world implementation guide
The whitelisting pattern here — "is this value already in some known, pre-sorted reference set?" — recurs constantly in real systems (fraud/allowlist checks, deduplication against a large reference table, feature-flag membership checks). Concrete steps to apply this idea outside the book:
1. Identify the lookup you're doing repeatedly against the *same* reference collection (not a one-off check).
2. Confirm your language/library's sort is efficient (`O(N log N)`) — in Java, `Arrays.sort()`; don't hand-roll this.
3. Sort the reference collection once, then binary-search (or, in practice, reach for a `HashSet`/`TreeSet` — see the note below) per incoming value.
4. If you need this *repeatedly across program runs*, persist the sorted structure rather than re-sorting every time.
5. Only reach for a hand-written binary search like this book's when you specifically need array semantics (e.g., counting how many elements are less than a key, or finding a *range* of matches) — for plain "is it a member?" checks, `HashSet.contains()` is both simpler and typically faster in real Java code; the book's own point (made explicitly in Section 3.1) is that binary search is the right tool when you need *order-based* queries, not just membership.

Checklist for this week:
- [ ] Find one place in your own code (or a project you're building) doing repeated linear "is X in this list?" checks against a list that doesn't change often.
- [ ] Confirm whether you need order-based queries (rank, range) or just membership — pick binary search vs. a hash set accordingly.
- [ ] If you do want to practice the raw algorithm, run the `Examples/BinarySearch.java` program above on the book's `tinyW.txt`/`tinyT.txt` and verify your own trace of `lo`/`mid`/`hi` matches the book's page-46 diagram.

## What the source doesn't tell you — community perspective (2024–2025)
- **In real Java code, prefer `java.util.Collections.binarySearch()` or `Arrays.binarySearch()` over hand-rolling `rank()`** — both are in the standard library, well-tested, and handle generics/comparators; this book's version is pedagogical, not meant for production use. (Common advice across Java community forums and Stack Overflow discussions of binary search in interviews vs. production.)
- **The `mid = lo + (hi - lo) / 2` formula the book uses is itself a known fix for a real-world bug**: the "obvious" `mid = (lo + hi) / 2` can integer-overflow when `lo + hi` exceeds `Integer.MAX_VALUE`, which actually shipped as a bug in Java's own `Arrays.binarySearch` and `Collections.binarySearch` for years before being fixed (famously documented in Joshua Bloch's 2006 Google Research blog post "Extra, Extra – Read All About It: Nearly All Binary Searches and Mergesorts are Broken"). The book already uses the safe form without necessarily flagging why.
- **Modern JVMs and most production code don't manually manage `javac`/`java` invocation** the way this section describes — build tools (Maven, Gradle) and IDEs hide this, but understanding the raw compile-then-run model is still the right mental model underneath any of them.
- **The "standard input is consume-once" constraint** the book describes is specific to the `StdIn`/`Scanner`-style streaming model; it's worth knowing that this is a deliberate simplification for teaching, not a universal truth about all I/O — e.g., reading a file via a `RandomAccessFile` or re-opening a stream lets you "reread."
- **On Hacker News and r/programming**, *Algorithms, 4th Edition* itself is frequently cited as a strong but Java-specific choice for a first algorithms book — common pushback is that readers who don't already know Java basics find this chapter's density (even though it's explicitly meant to be a primer) harder going than a "language-agnostic" algorithms book would be.

## Deeper commentary — how this applies to your setup specifically
This chapter is foundational rather than advanced, so its direct relevance depends on your current Java familiarity — if you're already comfortable with Java syntax, the highest-value parts to actually internalize are the **aliasing/pass-by-value** distinction (a classic source of real bugs in any Java codebase, not just algorithm code) and the **API-as-contract** framing, which is good general software-design hygiene worth carrying into any language. The binary search correctness/overflow nuance (`mid` formula) is a good "gotcha" to remember if you ever implement search logic by hand in production code rather than reaching for a library function.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Recognize the five building blocks (primitive types, statements, arrays, static methods, strings) as the "alphabet" every later algorithm in this book is written in.
- [ ] Internalize that array arguments are pass-by-value-of-reference: contents are mutable through the callee, but reassigning the parameter variable itself is not visible to the caller.
- [ ] Apply the three recursion rules (base case; shrinking subproblems; non-overlapping subproblems) as a checklist whenever writing or reviewing recursive code.
- [ ] Use `mid = lo + (hi - lo) / 2`, not `(lo + hi) / 2`, in any binary search you write by hand, to avoid the classic overflow bug.
- [ ] Treat an API as a contract: depend only on documented behavior, never on a specific implementation's internals, so implementations can be swapped later.

## Questions / things to decide for your own vault
- Do you want a running "Java gotchas" note across this whole book (overflow bugs, aliasing bugs, dangling-else, etc.) separate from the per-chapter notes, given how many of this chapter's Q&A items are exactly this kind of gotcha?
- Do you want the `Examples/` Java files kept minimal (just enough to run this chapter's demo) or built out into a small reusable mini-library you carry forward into later chapters' examples?

## Practice
- Exercises: [[Chapter 1.1 - Exercises]] · Answers: [[Chapter 1.1 - Exercises - Answers]]
- Quiz: [[Chapter 1.1 - Quiz]] · Answers: [[Chapter 1.1 - Quiz - Answers]]
- First-principles assignments: [[Chapter 1.1 - First-Principles Assignments]] · Answers: [[Chapter 1.1 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithms-4e/ch1-1` — see [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
- [Extra, Extra – Read All About It: Nearly All Binary Searches and Mergesorts are Broken (Joshua Bloch, 2006)](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/) — the integer-overflow bug in the naive `mid` calculation, and why the book's `lo + (hi - lo) / 2` form matters.

## Footnotes
No numbered endnotes in the book's own "Notes" back matter correspond to this section specifically — Chapter 1's citations in the book largely concern union-find (Section 1.5) and algorithm analysis (1.4), not this introductory programming-model section.

## Claude's pick — what I'd flag as most important
- The **array aliasing / pass-by-reference-value** distinction is the single idea most likely to cause real bugs later if misunderstood — it resurfaces constantly once the book starts building linked data structures.
- The **API-as-contract** framing is the organizing principle behind the entire book's teaching method: every data structure from here on is presented as an API first, implementation second, specifically so algorithms can be swapped without touching client code.
- The **binary-search-vs-brute-force** comparison here is the book's first concrete argument for *why algorithms matter at all* — worth remembering as the motivating example once things get abstract in Chapter 2 onward.

## Related
- Previous: — (first section of the book)
- Next: [[Chapter 1.2 - Data Abstraction]] (not yet built — this is the trial unit)
- MOC: [[Algorithms, 4th Edition - MOC]] (not yet built — pending full-book go-ahead)
- Cross-reference: [[Chapter 1 - Introduction to Algorithms]] (Grokking Algorithms) — covers the same binary search algorithm in Python, with a more beginner-facing walkthrough of Big O notation and the running-time intuition behind it.
