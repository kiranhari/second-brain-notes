---
title: "Chapter 1.2 — Data Abstraction"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 1.2
tags: [book-notes, algorithms, java]
status: done
---

# Chapter 1.2 — Data Abstraction

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 1 "Fundamentals," Section 1.2 "Data Abstraction," pp. 64–119. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Object-oriented programming in Java means defining your own data types (abstract data types, or ADTs) as classes with private instance variables, a constructor, and instance methods — the client only ever depends on the published API, never on the hidden representation, which is what lets algorithm implementations be swapped freely without touching client code.

## Why this matters
Every data structure and algorithm in the rest of the book — stacks, queues, symbol tables, graphs — is presented first as an ADT (an API), then as one or more implementations. This section is where that entire pattern is established and justified.

## Direct quotes from the source
> [!quote] On why ADTs matter for algorithms
> "Our primary reason for studying different algorithms for the same task is that performance characteristics differ. Abstract data types are an appropriate framework for the study of algorithms because they allow us to put knowledge of algorithm performance to immediate use: we can substitute one algorithm for another to improve performance for all clients without changing any client code."

> [!quote] On aliasing with objects
> "An assignment statement with a reference type creates a copy of the reference. The assignment statement does not create a new object, just another reference to an existing object. This situation is known as aliasing... Aliasing is a common source of bugs in Java programs."

> [!quote] On API design pitfalls
> "An API may be too wide, including a large number of methods not needed by any client. This pitfall is perhaps the most common... The size of an API tends to grow over time because it is not difficult to add methods to an existing API, but it is difficult to remove methods without breaking existing clients."

> [!quote] On immutability
> "Generally, immutable types are easier to use and harder to misuse than mutable types because the scope of code that can change their values is far smaller."

> [!quote] On why this failed in the real world
> "Why bother with data abstraction? It helps us produce reliable and correct code. For example, in the 2000 presidential election, Al Gore received –16,022 votes on an electronic voting machine in Volusia County, Florida — the tally was clearly not properly encapsulated in the voting machine software!"

## The chapter in full (so you never need to go back to the source)

### 1. What an ADT is, and why it matters for algorithms
A **data type** is a set of values plus a set of operations on those values (same definition as for primitives in 1.1). An **abstract data type (ADT)** is a data type whose *representation is hidden from the client*. Implementing an ADT is like implementing a static-method library (1.1), except now data is associated with the operations, and that data's representation is hidden. When *using* an ADT you focus only on the API's operations; when *implementing* one, you focus on the data, then build operations on it.

ADTs matter specifically for studying algorithms because they let the book swap one algorithm's implementation for another — improving performance for every client — **without changing any client code at all**. This is the single organizing idea behind the whole book's structure.

### 2. Using an ADT: the `Counter` example
The running example API:
```java
public class Counter
Counter(String id)      create a counter named id
void increment()        increment the counter by one
int tally()              number of increments since creation
String toString()        string representation
```
An ADT's API resembles a static-method library's API (both are Java classes; methods take typed args and may return a value or `void`) but differs in three ways: (1) entries sharing the class's own name with no return type are **constructors**; (2) instance methods lack the `static` modifier, since they operate on data, not just compute a function; (3) some methods exist purely to satisfy Java conventions — **inherited methods** (e.g. `toString()`), shaded gray in the book's APIs.

**Inherited methods**: every Java type automatically gets a default `toString()` (used whenever a data-type value is concatenated with a `String` via `+`), plus `equals()`, `compareTo()`, `hashCode()`. The *default* `toString()` just prints a memory address — not useful — so types typically **override** it.

**Objects**: an object is "an entity that can take on a data-type value," characterized by three properties: **state** (its current value), **identity** (what distinguishes it from other objects — conceptually, where its value lives in memory), and **behavior** (the effect of the type's operations on it). A **reference** is the mechanism for accessing an object — conceptually a memory address. This is why non-primitive types are called **reference types**.

**Creating objects**: `new ClassName(args)` (1) allocates memory, (2) invokes the constructor to initialize the value, (3) returns a reference to the new object. `Counter heads = new Counter("heads");` creates one object; a second `new Counter(...)` call creates a genuinely distinct object, even with the same apparent initial state.

**Invoking instance methods**: `object.method(args)` — syntactically this is how you tell instance method calls apart from static ones: a static call starts with a (conventionally uppercase) class name, an instance call starts with a (conventionally lowercase) object/variable name.

**Aliasing** (the critical gotcha): `Counter c2 = c1;` does **not** create a new `Counter` — it copies the *reference*, so `c1` and `c2` now both point at the same object. Incrementing through either name affects what both see. This generalizes the 1.1 array-aliasing idea to *every* reference type.

**Objects as arguments**: pass-by-value still applies — the method gets a copy of the reference, so it can't redirect the caller's variable to a different object, but it *can* mutate the referenced object's state (e.g. call `increment()` on it), and the caller will see that mutation.

**Objects as return values**: since Java methods have exactly one return value, returning an object (which bundles multiple pieces of state) is the book's way of effectively "returning multiple values." Example: `Counter max(Counter x, Counter y)` picks and returns one of its own object arguments based on `tally()`.

**Arrays are objects, including arrays of objects**: creating an array of `Counter` objects is a *two-step* process — create the array (`new Counter[N]`, which allocates N *reference slots*, not N objects), then separately `new Counter(...)` for each slot. An array of objects is really an array of references.

### 3. The five categories of ADT the book catalogs
The book's reference table of ADTs used across the whole book groups them as: (1) standard Java system types (`Integer`, `Double`, `String`, `StringBuilder`, plus `java.awt.Color`/`Font`, `java.net.URL`, `java.io.File`); (2) the book's own I/O types (`In`, `Out`, `Draw` — multi-stream versions of `StdIn`/`StdOut`/`StdDraw`); (3) data-oriented types for client examples (`Point2D`, `Interval1D`, `Interval2D`, `Date`, `Transaction`); (4) collection types (`Stack`, `Queue`, `Bag`, `MinPQ`/`MaxPQ`, `IndexMinPQ`, `ST`, `SET`); (5) types for analyzing algorithms (`Counter`, `Accumulator`, `Stopwatch`) and, later, graph-processing ADTs. A typical application only ever needs five to ten of these.

### 4. Geometric objects: `Point2D`, `Interval1D`, `Interval2D`
Example APIs for computational-geometry types: `Point2D` (x, y, polar r/theta, `distTo`, `draw`); `Interval1D` (length, `contains(x)`, `intersects`, `draw`); `Interval2D` (built from two `Interval1D`s, `area`, `contains(Point)`, `intersects`, `draw`). The worked client estimates a rectangle's area via Monte Carlo sampling: generate random points, count the fraction landing inside the `Interval2D`. This demonstrates the general pattern of reducing an area/volume computation to a point-containment test.

### 5. Information processing: `Date` and `Transaction`
Modeling real-world entities as ADTs: a `Date` is a day/month/year; a `Transaction` is a customer/date/amount. Each gets two constructors — one taking typed fields directly, one a **parse constructor** taking a single formatted `String` (e.g. `new Date("5/22/1939")`). Both implement `Comparable<T>` and override `toString()`, `equals()`, `hashCode()` — these inherited-method overrides are what let generic algorithms (sorting, searching) work on *any* such type later in the book.

### 6. Strings as an ADT
`String` is "an indexed sequence of char values" but technically an ADT, not a primitive — it has dozens of instance methods (`length()`, `charAt()`, `indexOf()`, `concat()`, `substring()`, `split()`, `compareTo()`, `equals()`, `hashCode()`) plus special language support (literals, `+` concatenation). Several of these (notably `split()`, which can take a regular expression, e.g. `"\\s+"` for "one or more whitespace characters") are the entry point into the deep string-algorithms material of Chapter 5.

### 7. Multi-stream I/O: `In`, `Out`, `Draw`
`StdIn`/`StdOut`/`StdDraw` (1.1) are each limited to *one* input/output/drawing per program. The ADT versions `In`, `Out`, `Draw` support **multiple simultaneous streams**: `new In("name")` or `new Out("name")` tries the local filesystem first, then treats the argument as a URL if no local file is found. The `Cat` client demonstrates concatenating multiple named input files into one named output file using several `In`/`Out` objects at once — something `StdIn`/`StdOut` alone cannot do.

### 8. Implementing an ADT: anatomy of `Counter`
```java
public class Counter {
    private final String name;
    private int count;
    public Counter(String id) { name = id; }
    public void increment() { count++; }
    public int tally() { return count; }
    public String toString() { return count + " " + name; }
}
```
**Instance variables** are declared like locals but exist *per object* (not once per program) — always `private` in this book's style, to enforce hidden representation, and `final` whenever a value never changes after construction. **Constructors** share the class's name, have no return type (they implicitly return a reference to the new object), and may be overloaded; if you define none, Java supplies a no-arg default that zero/false/null-initializes everything. **Instance methods** look exactly like 1.1's static methods except they can read/write instance variables of *the object used to invoke them* — `heads.increment()` operates on `heads`'s own `count`.

**Variable scope inside instance methods**: three kinds — parameter variables (scope: whole method), local variables (scope: rest of their block), and instance variables (scope: the *whole class*; `this.var` disambiguates from a same-named local/parameter).

**The three-step ADT design process** the book recommends for every data type you build: (1) specify an API (write some client code *first*, to validate the operations are actually the ones clients need, before finalizing); (2) implement a class meeting that API (choose instance variables, then write constructors/methods); (3) develop multiple test clients to validate the design.

### 9. More worked ADTs: `Date`, `Accumulator`, `VisualAccumulator`
**`Date`**, shown with **two different implementations of the identical API**: one storing `month`/`day`/`year` directly (simple, fast access), one packing all three into a single `int` via a mixed-radix encoding `512y + 32m + d` (less memory, a bit more compute per access). This is the book's first concrete demonstration that *the same API can have multiple, genuinely different-tradeoff implementations*, and that clients can't tell the difference except by performance or by violating the hidden assumptions (e.g. the packed version silently breaks if `day` exceeds 31). Naming convention for multiple implementations of the same API: descriptive prefixes (`BasicDate`, `SmallDate`), with an unprefixed name reserved as the default "reference implementation" most clients should use.

**`Accumulator`**: maintains a running mean (`total`, `N`) without storing all data values — a performance property (bounded memory regardless of how much data streams through) that's subtle enough it arguably belongs in the API itself.

**`VisualAccumulator`**: adds a drawing side effect (plots each data point in gray, running average in red) via one new constructor parameter — the book notes this isn't *technically* conforming to the plain `Accumulator` API (different constructor signature, extra side effect), but is a defensible API extension since swapping it in only requires changing one client line.

### 10. Binary search recast as an ADT: `StaticSETofInts`
```java
public class StaticSETofInts
StaticSETofInts(int[] a)     create a set from the values in a[]
boolean contains(int key)    is key in the set?
```
This reframes the Section 1.1 whitelist example: the client (`Whitelist`) no longer needs to know to pre-sort the array before searching — the *ADT's constructor* makes a **defensive copy** of the input array and sorts it internally, then exposes only `contains()`/private `rank()` (binary search) to the client. This is presented as a special case of the general **symbol table** ADT (the whole subject of Chapter 3) — and the chapter explicitly connects "data abstraction enables algorithms to (1) precisely specify what they provide clients, (2) separate implementation from client code, (3) build layered abstractions where well-understood algorithms support other algorithms."

### 11. Interface and implementation inheritance
**Interface inheritance** (`implements SomeInterface`): a formal Java mechanism letting unrelated classes share a common method contract, checked by the compiler — used sparingly in this book, specifically for `Comparable` (compareTo, used for Chapter 2 sorting), `Comparator` (compare, Section 2.5), and `Iterable`/`Iterator` (Section 1.3), to avoid unnecessary language-mechanism "baggage" elsewhere.

**Implementation inheritance / subclassing**: lets a subclass inherit and override a superclass's methods/variables. The book deliberately **avoids** this (calls it "controversial," cites the **fragile base class problem**: a subclass is fully dependent on its superclass's internals, so changes to the superclass can silently break subclasses that rely on them) — except for the one unavoidable vestige: every Java class is implicitly a subclass of `Object`, inheriting `getClass()`, `toString()`, `equals()`, `hashCode()`, which the book routinely overrides.

### 12. `equals()`: the contract and a worked implementation
`==` on reference types compares *identity* (same object), not state. `equals()` must satisfy: reflexive, symmetric, transitive, consistent, and `x.equals(null)` is always `false`. The book's canonical `Date.equals()` pattern: (1) if same reference, `true`; (2) if argument is `null`, `false`; (3) if classes differ (`getClass()` check), `false`; (4) cast and compare every relevant instance variable.

### 13. Memory management, orphaned objects, and garbage collection
Reassigning a reference can **orphan** the object it used to point to (no remaining reference to it anywhere). Java's garbage collector reclaims orphaned objects' memory automatically — unlike C/C++, where the programmer must. This is enabled specifically by Java's policy that **references themselves cannot be directly manipulated** (only created via `new`, or copied via assignment) — i.e., no raw pointer arithmetic, which is what makes it tractable for the runtime to track what's still reachable.

### 14. Immutability
An **immutable** type's object value never changes after construction (`Date`); a **mutable** type's is meant to change (`Counter`, `Accumulator`, Java arrays). `final` on a primitive instance variable guarantees immutability of that field; a type is immutable (by this book's convention, without using implementation inheritance) if *all* its instance variables are primitive and `final`. Immutable types are "easier to use and harder to misuse" — smaller scope of code that could ever change their value, easier to reason about and debug. Downside: a new object must be allocated for every distinct value (usually fine — Java GC is tuned for this).

**Subtle trap**: `final` on a *reference-type* instance variable only guarantees the reference itself never gets reassigned — it does **not** stop the referenced object's own contents from changing. The book's `Vector` example: a `private final double[] coords` field is still mutable overall, because a client holding the original array (`double[] a`) that was passed into the constructor can mutate `a`'s contents after the fact, bypassing the public API entirely. True immutability for a type holding a mutable field requires a **defensive copy** at construction (and never handing out a mutable reference to internal state afterward).

### 15. Design by contract: exceptions and assertions
Two Java mechanisms for verifying runtime assumptions: **exceptions** (for unforeseen error conditions — `throw new RuntimeException("message")`; the book favors **fail-fast programming**, throwing as soon as an error is detected rather than deferring it); **assertions** (`assert condition;` or `assert condition : "message";`, for *documenting and checking the programmer's own assumptions* — disabled by default, enabled via the `-ea`/`-enableassertions` JVM flag; never rely on assertions for required program behavior, since they can be switched off). **Design by contract** names the general discipline: a method's **precondition** (what the caller must guarantee), **postcondition** (what the method guarantees on return), and **side effects** (any other state change) — testable during development via assertions.

### 16. Summary table: kinds of Java classes used in this book
| Kind | Examples | Characteristics |
|---|---|---|
| Static-method library | `Math`, `StdIn`, `StdOut` | No instance variables |
| Immutable ADT | `Date`, `Transaction` | All instance variables private and final |
| Mutable ADT | `Counter`, `Accumulator` | All instance variables private, not all final |
| ADT with I/O side effects | `In`, `Out`, `Draw`, `VisualAccumulator` | Instance methods do I/O |

### 17. Q&A highlights (selected)
- Forgetting `new` before a constructor call produces a "cannot find symbol" compile error (Java reads it as an attempted static-method call).
- Forgetting `new` for an *array* of objects (only creating the array, not the objects inside) produces a `NullPointerException` the moment you invoke a method on an uninitialized slot.
- A Java "reference" is deliberately a **safe pointer**: the only operations available are creating one (`new`) and copying one (assignment) — no pointer arithmetic — which is precisely what makes automatic garbage collection tractable.
- `static` variables (declared outside any method, with the `static` keyword) are shared across all objects of a class (closer to "global" variables in older languages) — the book deliberately minimizes their use to keep scope tight.
- A **deprecated** method/class is one kept for backward compatibility but superseded (e.g. `Character.isSpace()` deprecated in favor of `Character.isWhitespace()` when Unicode whitespace handling needed to expand without breaking old client code).

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| ADT | Data type whose representation is hidden from the client |
| Object | State + identity + behavior |
| Reference | Mechanism for accessing an object (conceptually, a memory address) |
| Aliasing | Assigning a reference-type variable copies the reference, not the object |
| Constructor | Same name as class, no return type, invoked via `new` |
| Instance variable | One value per object; always `private` (and `final` if immutable) in this book's style |
| Interface inheritance | `implements` — a compiler-checked method contract across unrelated classes |
| Implementation inheritance | Subclassing — avoided in this book (fragile base class problem) |
| `equals()` contract | Reflexive, symmetric, transitive, consistent, `null`-safe |
| Immutable type | All instance variables primitive and `final` — no defensive-copy leaks |
| Design by contract | Precondition / postcondition / side effects, checkable via assertions |

## Explain it simply (the Feynman test)
A **class** is a blueprint; an **object** is one physical thing built from that blueprint. Two houses built from the same blueprint are still two separate houses — that's **identity**. A **reference** is like a house's street address written on a piece of paper: if you hand someone a copy of the address, they can go visit (and even repaint) the *same* house, but they can't make your piece of paper point somewhere else by repainting anything. That's why mutating through a reference is visible to everyone holding a copy of that address, but reassigning your own copy of the address isn't.

**Encapsulation** is like a vending machine: you press buttons (the API) and get a snack; you never need to know how the machine's gears and motors (the implementation) work inside, and the company can completely redesign the internals next year without you noticing anything except maybe the snack arrives faster.

**Immutability** is like a sealed, notarized document versus a whiteboard: once a document is sealed, you can make as many photocopies as you like and hand them around — nobody's copy can secretly change. A whiteboard, by contrast, might get erased and rewritten by anyone holding a marker, so everyone looking at "the same whiteboard" has to worry about what it currently says.

## First-principles breakdown
**Claim: hiding a data type's representation behind an API lets implementations improve without touching client code.**
1. *Plain statement*: if the only thing a piece of code is allowed to depend on is a published list of operations (not how they're built), then changing how those operations are built can't break that code — because nothing it relies on changed.
2. *Assumption*: this only holds if the client genuinely never peeks at or depends on anything beyond the documented API (no reading private fields, no depending on undocumented timing/ordering). If a client violates this — e.g. bypassing `Vector`'s API by holding onto the original mutable array passed to its constructor — the guarantee silently breaks.
3. *Ground truth*: this is fundamentally the same "stable interface, swappable implementation" principle underlying interchangeable manufactured parts, electrical plug standards, or any API in any engineering discipline — not something specific to Java or even software.
4. *Rebuild*: the contract works because both sides (client and implementation) are independently checked against the *same* fixed document (the API) rather than against each other directly — removing the need for them to coordinate changes with each other at all.
5. *Boundary*: the book's own `Date` example shows the limit concretely — the packed-`int` implementation depends on days staying within `0..31` and months within `0..15`; nothing in the API *documents* that constraint, so it's an implicit assumption the implementation silently relies on, which is exactly the kind of thing good API design is supposed to make explicit but often doesn't (the book admits this directly: "we rarely fully specify implementation requirements in an API").

## Visual representation

```mermaid
flowchart TD
    subgraph Client code
        A["Counter heads = new Counter('heads');"]
        B["heads.increment();"]
    end
    subgraph "Counter object (identity: one memory location)"
        S["state: name='heads', count=1"]
    end
    A -->|"new() allocates + initializes"| S
    B -->|"instance method mutates this object's state"| S
```

```mermaid
flowchart LR
    C1["Counter c1 = new Counter('ones');"] --> OBJ(("one Counter object"))
    C2["Counter c2 = c1;"] -.->|"copies the reference, not the object"| OBJ
    OBJ -->|"c2.increment() mutates the shared object"| OBJ
```

```mermaid
flowchart TD
    API["API (the contract)"] --> ClientCode["Client code<br/>(depends only on API)"]
    API --> Impl1["Implementation A<br/>(e.g. BasicDate)"]
    API -.->|"swap freely, client unaffected"| Impl2["Implementation B<br/>(e.g. SmallDate)"]
```

## Worked example — built directly in your vault
Implemented the book's `Counter` ADT and its `Flips` client, plus the `Date` ADT with its `equals()` override, as real runnable files in `Examples/`:
- `Examples/Counter.java` — the exact ADT from the note (name, count, increment, tally, toString).
- `Examples/Flips.java` — the coin-flip client demonstrating object creation, instance-method calls, and the delta calculation.
- `Examples/Date.java` — the straightforward (unpacked) implementation, with the book's `equals()` pattern (identity check → null check → class check → field-by-field comparison).
- `Examples/DateDemo.java` — small test client exercising the constructor, `toString()`, and `equals()` (including the aliasing case: two separately-constructed `Date` objects with identical fields are `equals()` but not `==`).

Run:
```bash
javac Counter.java Flips.java StdRandom.java StdOut.java && java Flips 1000000
javac Date.java DateDemo.java && java DateDemo
```

## Real-world implementation guide
1. When you catch yourself passing around three or four related primitive values together as separate method arguments (a day/month/year, or a name/amount/date), that's a signal to define an ADT bundling them — exactly the `Date`/`Transaction` pattern.
2. Default every instance variable to `private`, and add `final` wherever a value is set once and never reassigned — this makes a type's mutability (or immutability) legible to anyone reading the class, not just to you right now.
3. Before writing an implementation, sketch client code that would use the API you're imagining — if the client code is awkward, the API is wrong, fix the API before writing the implementation.
4. If a type wraps a mutable field (an array, a `List`, another mutable object) and you want true immutability, defensively copy it in the constructor and never return a direct reference to the internal copy from any method.
5. Watch specifically for the `==` vs `.equals()` distinction on any reference type you didn't write yourself — a surprising number of real bugs (including the book's own cited "Al Gore vote tally" framing device for *why this matters*) trace back to comparing identity when state-equality was intended, or vice versa.

Checklist:
- [ ] Find one place in your own code passing 3+ related primitives as separate arguments; consider bundling them into a small immutable ADT.
- [ ] Audit one existing mutable class you've written: are all its instance variables actually meant to change, or could some be `final`?
- [ ] If you hold a reference-type field inside an otherwise-immutable class, check whether you're defensively copying it on the way in and out.

## What the source doesn't tell you — community perspective (2024–2025)
- **Modern Java (16+) offers `record` types specifically for the immutable-data-bundle pattern** this section builds `Date`/`Transaction` by hand for — `record Date(int month, int day, int year) {}` auto-generates the constructor, accessors, `equals()`, `hashCode()`, and `toString()` the book has you write manually, while still being immutable by default. Worth knowing this section's hand-rolled pattern is largely what `record` now automates.
- **The "fragile base class problem" the book raises against subclassing is still an active, well-documented concern** in modern Java style guides — Joshua Bloch's *Effective Java* famously codifies this as "favor composition over inheritance," directly echoing this section's reasoning decades later.
- **Defensive copying has a well-known performance cost in hot paths**, which is why some real-world codebases deliberately choose shallow/unsafe constructors for performance-critical types and document the tradeoff explicitly rather than copying — the book's own `Vector` counter-example is the textbook "what goes wrong if you skip this," but the "always defensively copy" advice isn't free in practice.
- **The `-ea` assertions flag the book describes is frequently disabled by default in production deployments** (and was never on by default for compiled/packaged Java apps), which is exactly why the book stresses that assertions must never be relied on for actual required behavior — only input validation via exceptions is safe for that.

## Deeper commentary — how this applies to your setup specifically
If you're carrying this pattern into your own Java (or Java-adjacent) code, the two highest-leverage habits from this section are: default to `private final` unless you have a specific reason not to, and sketch client-side usage before finalizing any API you intend to reuse. Both are cheap to adopt and catch a large fraction of the representation-leak and over-wide-API problems the book spends most of this section warning about.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Default every new instance variable to `private`, and `final` wherever possible.
- [ ] Before finalizing any API, write a sample client against it first.
- [ ] Remember the `==` (identity) vs `.equals()` (state) distinction for every reference type you didn't write yourself.
- [ ] If a class wraps a mutable field, defensively copy it on the way in, and never leak a direct reference to internal mutable state.
- [ ] Prefer interface inheritance (`implements`) over implementation inheritance (subclassing) to avoid the fragile base class problem.

## Questions / things to decide for your own vault
- Do you want a dedicated note contrasting this section's hand-rolled `equals()`/immutability pattern against modern Java `record` types, given how much of this section `record` now automates?
- Should the Date/Transaction/Counter example ADTs built here be extended later (e.g. into a small shared "classic ADTs" mini-library in `Examples/`) as later chapters (Bag, Stack, Queue, generics) build on the same style?

## Practice
- Exercises: [[Chapter 1.2 - Exercises]] · Answers: [[Chapter 1.2 - Exercises - Answers]]
- Quiz: [[Chapter 1.2 - Quiz]] · Answers: [[Chapter 1.2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 1.2 - First-Principles Assignments]] · Answers: [[Chapter 1.2 - First-Principles Assignments - Answers]]
- Flashcards: tagged `#flashcards/algorithms-4e/ch1-2` in [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
- [JEP 395: Records](https://openjdk.org/jeps/395) — the modern Java feature that automates much of this section's hand-written immutable-ADT pattern.
- *Effective Java*, 3rd ed., Joshua Bloch, Item 18: "Favor composition over inheritance" — the standard modern reference for the fragile base class concern this section raises.

## Footnotes
No numbered endnotes in the book's own back-matter "Notes" section correspond specifically to 1.2's data-abstraction material.

## Claude's pick — what I'd flag as most important
- The **aliasing** generalization from arrays (1.1) to *every* reference type is the single idea most likely to cause real confusion/bugs if not internalized — basically every object in Java behaves this way.
- The **three-step ADT design process** (sketch client code → implement → validate with multiple test clients) is a genuinely good, transferable software design habit independent of this book's algorithmic content.
- The **`final` reference ≠ immutable object** trap (the `Vector` example) is a subtle, commonly-missed Java gotcha worth remembering any time you build a "defensively immutable" type.

## Related
- Previous: [[Chapter 1.1 - Basic Programming Model]]
- Next: [[Chapter 1.3 - Bags, Queues, and Stacks]]
- MOC: [[Algorithms, 4th Edition - MOC]]
