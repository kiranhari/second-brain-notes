---
title: "5.4 - Regular Expressions"
source: "Algorithms, 4th Edition"
authors: ["Robert Sedgewick", "Kevin Wayne"]
chapter: 5
section: 4
tags: [algorithms, strings, regular-expressions, nfa, kleene]
status: complete
---

> [!cite] Citation
> Sedgewick, R., & Wayne, K. (2011). *Algorithms* (4th ed.), Section 5.4 "Regular Expressions," pp. 788–809. Addison-Wesley.

> [!summary] Summary
> A regular expression (RE) is a compact language for describing a set of strings, built from three operations: concatenation, or (`|`), and closure (`*`). Any RE can be mechanically translated into a nondeterministic finite-state automaton (NFA) — a machine that can "guess" which of several transitions leads to acceptance. Simulating an NFA on a text of length N against a pattern of length M takes time proportional to NM, by tracking the *set* of all states the NFA could be in (a multi-source reachability problem on the NFA's epsilon-transition digraph) rather than a single state.

## Why this matters

Exact substring search (5.3) requires knowing the pattern completely, character for character. Real searching problems rarely look like that: "find a line containing `StdIn`", "validate a phone number", "find a genomic sequence matching a variable-repeat pattern". Regular expressions let you describe a *family* of acceptable strings — and the algorithm that evaluates them (build an NFA, simulate it) is one of the most elegant constructions in the book, a direct generalization of the KMP DFA idea into the land of nondeterminism.

## Direct quotes from the source

> "A regular expression (RE) is either Empty; A single character; A regular expression enclosed in parentheses; Two or more concatenated regular expressions; Two or more regular expressions separated by the or operator (|); A regular expression followed by the closure operator (*)." (p. 790)

> "Kleene's Theorem, a fundamental result of theoretical computer science, asserts that there is an NFA corresponding to any given RE (and vice versa)." (p. 794)

> "An NFA recognizes a text string if and only if there is some sequence of transitions that scans all the text characters and ends in the accept state when started at the beginning of the text in state 0." (p. 796)

> "Not all languages can be specified with REs... we cannot use REs to check whether parentheses are balanced or to check whether a string has an equal number of As and Bs." (p. 793)

## The chapter in full

### Describing patterns: the three operations

Given an alphabet of characters, a **language** is a set of strings (possibly infinite). A regular expression specifies a language using three operations, by increasing precedence:

1. **Or** (`|`) — lowest precedence. `A|B` specifies `{A, B}`.
2. **Concatenation** — implicit, higher precedence than or. `AB|BCD` means `(AB)|(BCD)` = `{AB, BCD}`, not `A(B|B)CD`.
3. **Closure** (`*`) — highest precedence, repeats the preceding unit (including a parenthesized group) zero or more times, including the empty string ε. `AB*` is A followed by 0+ Bs; `A*B` is 0+ As followed by B; `(AB)*` repeats the whole pair.

Parentheses override precedence and group sub-patterns, e.g. `C(AC|B)D` = `{CACD, CBD}`.

### Shortcuts (practical, not fundamental)

These are convenient syntactic sugar — each expands to a sequence of the three basic operations:

| Shortcut | Meaning | Example |
|---|---|---|
| `.` | wildcard — any single character | `A.B` |
| `[...]` | any one character in the set | `[AEIOU]*` |
| `[A-Z]` | any one character in the range | `[A-Z]` |
| `[^...]` | complement — any character *not* in the set | `[^AEIOU]*` |
| `+` | at least 1 copy | `(AB)+` = `(AB)(AB)*` |
| `?` | 0 or 1 copy | `(AB)?` = `ε\|AB` |
| `{n}` | exactly n copies | `(AB){3}` |
| `{n-m}` | between n and m copies | `(AB){1-2}` |
| `\` | escape a metacharacter, or special char (`\t`, `\n`, `\s`) | `\\` → literal `\` |

### Applications (why REs matter in practice)

- **Substring search is a special case**: searching for `pat` in `txt` is checking whether `txt` matches `.*pat.*`.
- **Input validation** — phone numbers `\([0-9]{3}\)\ [0-9]{3}-[0-9]{4}`, Java identifiers `[$_A-Za-z][$_A-Za-z0-9]*`, email addresses.
- **grep** — the Unix tool that started it all: prints lines matching an RE.
- **Genomics** — variable-repeat sequences like `gcg(cgg|agg)*ctg`.
- **Surprising theoretical power**: `(0 | 1(01*0)*1)*` matches exactly the binary representations of multiples of 3.
- **Limitations**: REs (as defined here, without backreferences) cannot check balanced parentheses or "equal count of A and B" — these require more computational power than finite automata provide (a pumping-lemma-style limitation).

### Nondeterministic finite-state automata (NFA)

KMP's automaton is a **DFA**: deterministic — the next state is a function of the current state and the next input character, decided in advance via table lookup. REs need more power because of `|` (can't tell from one character which branch is right) and `*` (can't tell in advance how many repeats will occur).

The abstract machine for REs is an **NFA**. Key design decisions in the book's NFA:

- The NFA for an RE of length M has one state per character of the RE (states 0..M-1), plus a virtual accept state M.
- Characters sit **in the states**, not on the edges (opposite of the DFA diagrams in 5.3).
- Two kinds of transition:
  - **Match transition** (black edge): if the current state's character matches the current text character, scan past it and move to state i+1.
  - **ε-transition** (red edge, "epsilon-transition"): move to another state *without* consuming any text character — represents "matching the empty string."
- States for metacharacters `(`, `)`, `|`, `*` have ε-transitions (possibly several); states for alphabet characters have exactly one outgoing match transition, to i+1.
- The NFA **recognizes** a text string iff *some* sequence of match- and ε-transitions scans the whole string and ends in the accept state. This is the nondeterminism: at any point the machine may have several legal next moves, and it "succeeds" if any path through this maze of choices reaches acceptance.

By convention every RE is wrapped in parentheses, so state 0 is always `(` and the final character state has a transition to the accept state.

### Simulating an NFA: don't guess — track every possibility at once

The trick that makes nondeterminism tractable: instead of picking one path and guessing, track the **entire set of states the NFA could possibly be in** at each point in the input. This is exactly the multiple-source reachability problem from `DirectedDFS` (Algorithm 4.4).

Algorithm, for text of length N:
1. Compute the set of states reachable from state 0 via ε-transitions only (before reading any character). This is the initial "possible state set" `pc`.
2. For each text character `txt[i]`:
   a. For every state `v` in `pc` whose character matches `txt[i]` (or is a wildcard `.`), add `v+1` to a new set `match`.
   b. Compute the set of states reachable from `match` via ε-transitions (another multi-source DFS) — this becomes the new `pc`.
3. After consuming all N characters, the NFA recognizes the text iff the accept state M is in the final `pc`.

```java
public boolean recognizes(String txt) {
    Bag<Integer> pc = new Bag<Integer>();
    DirectedDFS dfs = new DirectedDFS(G, 0);
    for (int v = 0; v < G.V(); v++)
        if (dfs.marked(v)) pc.add(v);
    for (int i = 0; i < txt.length(); i++) {
        Bag<Integer> match = new Bag<Integer>();
        for (int v : pc)
            if (v < M)
                if (re[v] == txt.charAt(i) || re[v] == '.')
                    match.add(v+1);
        pc = new Bag<Integer>();
        dfs = new DirectedDFS(G, match);
        for (int v = 0; v < G.V(); v++)
            if (dfs.marked(v)) pc.add(v);
    }
    for (int v : pc) if (v == M) return true;
    return false;
}
```

**Proposition Q.** Determining whether an N-character text is recognized by the NFA for an M-character RE takes time proportional to NM in the worst case. *Proof:* for each of N characters, iterate a state set of size ≤ M and run a DFS over an ε-digraph with ≤ 2M edges (proven by the construction below), so each DFS costs O(M); total O(NM). This is the exact same NM worst case as brute-force substring search (5.3) — a remarkable fact, given how much more general RE matching is.

### Building the NFA from the RE (Algorithm 5.9)

Building the ε-transition digraph `G` is a single left-to-right pass over the RE, using one stack (unlike Dijkstra's two-stack arithmetic evaluation from 1.3, because REs have no explicit concatenation operator and closure is unary).

Rules, where `lp` means "the matching left parenthesis index":

1. **Concatenation**: automatic — each alphabet-character state already has an implicit match transition to i+1 (no ε-transition needed, this is "free").
2. **Parentheses**: push the index of every `(` (and every `|`) onto the stack. On `)`, pop. If the popped entry is `|` (not `(`), pop once more to find the matching `(` and the `(`/`|`/`)` positions.
3. **Closure `*`** (lookahead: check if `re[i+1] == '*'`): if `*` follows a single character at index i, or a `)` whose matching `(` is at index `lp`, add two ε-transitions: `lp → i+1` and `i+1 → lp` — this lets the NFA either skip the whole group (0 copies) or loop back for another copy.
4. **Or `A|B`**: when closing the `)`, if the popped stack entry was a `|` at index `or`, add `lp → or+1` (so the machine can jump straight to B's first character, skipping A) and `or → i` (so finishing A can jump straight past B to the `)`).
5. Every `(`, `*`, and `)` state additionally gets an ε-transition to i+1 (the "fall through to the next state" default).

```java
public NFA(String regexp) {
    Stack<Integer> ops = new Stack<Integer>();
    re = regexp.toCharArray();
    M = re.length;
    G = new Digraph(M+1);
    for (int i = 0; i < M; i++) {
        int lp = i;
        if (re[i] == '(' || re[i] == '|')
            ops.push(i);
        else if (re[i] == ')') {
            int or = ops.pop();
            if (re[or] == '|') {
                lp = ops.pop();
                G.addEdge(lp, or+1);
                G.addEdge(or, i);
            }
            else lp = or;
        }
        if (i < M-1 && re[i+1] == '*') {
            G.addEdge(lp, i+1);
            G.addEdge(i+1, lp);
        }
        if (re[i] == '(' || re[i] == '*' || re[i] == ')')
            G.addEdge(i, i+1);
    }
}
```

**Proposition R.** Building the NFA for an M-character RE takes time and space proportional to M. *Proof:* each of the M characters adds at most 3 ε-transitions and does O(1) stack work.

### GREP: the complete client

```java
String regexp = "(.*" + args[0] + ".*)";
NFA nfa = new NFA(regexp);
while (StdIn.hasNextLine()) {
    String txt = StdIn.readLine();
    if (nfa.recognizes(txt))
        StdOut.println(txt);
}
```
This wraps the user's pattern in `.*...*` (so it matches *anywhere* in the line, not just the whole line) and parentheses (required by the NFA's convention), then prints every line the NFA recognizes.

## Core concepts (quick-scan)

| Concept | One-line definition |
|---|---|
| Regular expression (RE) | A language specification built from concatenation, or (`\|`), and closure (`*`) |
| Language | A (possibly infinite) set of strings |
| Closure | Zero or more repetitions of a pattern, including ε (empty string) |
| NFA | Nondeterministic finite-state automaton — can have multiple valid next-states per input |
| Match transition | NFA edge that consumes one text character |
| ε-transition | NFA edge taken without consuming any text character |
| Accept state | Virtual state M; reaching it after consuming all text means "recognized" |
| Multi-source reachability | The technique (via `DirectedDFS`) used to track the *set* of possible NFA states at once |
| Kleene's Theorem | Every RE has an equivalent NFA, and vice versa |

## Explain it simply (Feynman test)

Imagine a maze with some doors that only open if you say the right password (the next input character) and some doors that are always unlocked (ε-transitions, free moves). A regular expression is a maze blueprint. An NFA is that maze, built from the blueprint. "Does this text match the pattern?" is: "if someone reads the text out loud one character at a time, is there *any* path through the maze — using any combination of password-doors and free-doors — that gets from the entrance to the exit, using up the whole text exactly?" You don't need magical guessing to answer this: just track *every room you could possibly be standing in* after each word is spoken, instead of betting on one room. If the exit room is ever in that "could be here" set at the very end, the text matches.

## First-principles breakdown

**Claim:** RE pattern matching can be done in time proportional to NM, same asymptotic cost as brute-force exact substring search, despite being vastly more expressive.

- **Name the assumption:** The hard part seems to be nondeterminism — multiple valid transitions mean you might have to try every possible path, which sounds exponential in the number of branch points.
- **Ground truth:** You never need to enumerate paths. Reachability in a digraph (which set of nodes can I get to) is linear-time (DFS/BFS), regardless of how many paths exist between two nodes. The NFA's "which states could I possibly be in" is exactly a reachability query on the ε-transition digraph, redone fresh after every character.
- **Rebuild:** Represent "all paths currently alive" as a *set of states*, not as a list of paths. After each character, (a) filter the set down to states whose character matches (a single pass over the current set), (b) expand the set via ε-reachability (one bounded DFS). Both steps are O(M) per character because the ε-digraph has O(M) edges (Proposition R) and the state set has size ≤ M. N characters × O(M) per character = O(NM), with no blowup from the branching factor.
- **Find the boundary:** This collapses combinatorial path explosion into linear-time set operations only because the *number of distinct states* is bounded by M (one per RE character) — the NFA never needs more than M+1 states no matter how complex the pattern "looks." If REs allowed backreferences (matching "whatever matched group 1 earlier") the state would need to remember *which specific substring* matched, not just "which RE position," and the whole polynomial-time guarantee breaks (which is exactly why RE engines with backreferences, like most "regex" libraries used in practice, can be exponential — they're no longer true regular expressions in Kleene's sense).

## Visual representation

```mermaid
stateDiagram-v2
    direction LR
    [*] --> s0: "("
    s0 --> s1: ε "("
    s1 --> s2: "A"
    s2 --> s3: "*"
    s2 --> s1: ε (loop back for another A)
    s3 --> s4: "B"
    s1 --> s6: ε (skip to AC branch)
    s4 --> s9: ε (to right paren)
    s6 --> s7: "A"
    s7 --> s8: "C"
    s8 --> s9: ε
    s9 --> s10: "D"
    s10 --> s11: ε
    s11 --> [*]: accept
```

```mermaid
flowchart TD
    A["RE string, M characters"] --> B["Build NFA: one left-to-right<br/>pass, one stack, O(M) time/space<br/>(Algorithm 5.9 / Proposition R)"]
    B --> C["epsilon-transition digraph G<br/>(≤ 2M edges)"]
    C --> D["Simulate: for each of N text chars,<br/>filter state-set by match,<br/>then DFS-expand via G (Proposition Q)"]
    D --> E{"Accept state M<br/>in final state set?"}
    E -->|yes| F["Text matches RE"]
    E -->|no| G["Text does not match RE"]
```

```mermaid
flowchart LR
    DFA["KMP DFA (5.3)<br/>one state per input<br/>deterministic"] -.generalizes to.-> NFA["NFA (5.4)<br/>multiple states possible<br/>nondeterministic"]
    NFA -->|"simulate via<br/>multi-source reachability"| Sim["Same NM worst-case<br/>cost as brute force"]
```

## Worked example — built directly in your vault

`Examples/NFA.java` implements Algorithm 5.9 exactly (constructor + `recognizes`), reusing `Digraph`, `DirectedDFS`, and `Bag` already in this vault's Examples folder from Chapter 4. Verified against the book's own worked trace: `((A*B|AC)D)` recognizes `AABD` (true) and rejects `AABC` (false) — matching the step-by-step state-set trace shown on p. 798 of the source exactly (`0 1 2 3 4 6` → `3 7` → `2 3 4 7` → ... → accept). Also verified with the book's `GREP`-style test: pattern `(A*B|AC)D` against the book's `tinyL.txt` lines (`AC, AD, AAA, ABD, ADD, ABCCBD, BABAAA, BABBAAA`) correctly selects exactly `ABD` and `ABCCBD`, matching the book's documented output.

Note on scope: this implementation supports the core three operations (concatenation, `|`, `*`) plus the wildcard `.`, exactly as Algorithm 5.9 is presented in the book. The additional shortcuts (`[...]`, `[^...]`, `+`, `?`, `{n}`, escape sequences) are explicitly left as exercises in the source (Exercises 5.4.16–5.4.21) and are not implemented here, consistent with the book's own scope.

## Real-world implementation guide

- [ ] Never hand-roll an NFA simulator for production regex needs — use `java.util.regex.Pattern`/`Matcher`, or your language's built-in engine; those support far more (backreferences, lookahead, named groups) at the cost of NFA theory's clean polynomial-time guarantee.
- [ ] When you need **guaranteed-safe** matching (e.g., validating untrusted user input against a pattern, where a malicious pattern or input could trigger "catastrophic backtracking"), prefer a true-regular-expression engine (RE2, Rust's `regex` crate) that is provably linear-time, specifically because it implements the NFA-simulation approach from this section rather than backtracking.
- [ ] Anchor patterns explicitly (`^...$`) when you mean "whole string must match," not "substring somewhere in string must match" — the distinction is exactly the GREP client's `.*pat.*` wrapping trick above.
- [ ] Remember the limitation: balanced parentheses, equal counts of two symbols — these are *not* regular languages. Don't try to force a regex to validate nested structure (e.g., JSON, HTML); use a real parser.
- [ ] For genomic/bioinformatics variable-repeat matching, REs are a legitimate, standard tool — not just a toy example.

## What the source doesn't tell you — community perspective

Production regex engines split into two families, and the practical gap between them matters a lot more than most working programmers realize:

- **Backtracking engines** (PCRE, and most mainstream languages' built-in regex: Python's `re`, Java's `java.util.regex`, JavaScript, Perl) implement something closer to "try one path, backtrack on failure" rather than the NFA-simulation approach of this section. This lets them support backreferences and other non-regular features, but it means certain patterns (e.g. `(a+)+b` against a long string of `a`s with no trailing `b`) can take exponential time — the infamous "ReDoS" (regex denial-of-service) vulnerability class, which has caused real production outages (Cloudflare's 2019 global outage was triggered by a catastrophic-backtracking regex).
- **True NFA/DFA-simulation engines** (Google's RE2, Rust's `regex` crate, Go's `regexp`) deliberately give up backreferences and some lookaround features specifically to preserve the linear/polynomial time guarantee this section proves — they are, in effect, direct production implementations of Algorithm 5.9's idea, scaled up with Thompson's NFA construction (the same construction popularized by Ken Thompson in the 1968 `ed`/`grep` lineage this section's history traces back to).
- Common community heavy-hitters for intuition: "regex golf," regex visualizers (regex101.com's railroad-diagram view is essentially the NFA diagram style used in this section), and the well-known Russ Cox article series ("Regular Expression Matching Can Be Simple And Fast") which is widely cited as the modern, practitioner-friendly explanation of exactly the NFA-simulation idea in this section, and why most "regex" implementations abandoned it.

## Deeper commentary

The chapter's framing — "RE pattern matching is a byproduct of the search for understanding nondeterminism" — connects directly to the P vs. NP question that looms over the rest of theoretical computer science: NFAs are nondeterministic finite automata, and nondeterministic Turing machines are the model class underlying NP. The deep and reassuring fact proven here is that for *finite automata specifically*, nondeterminism buys you no extra computational power (NFAs and DFAs recognize exactly the same class of languages — regular languages — by Kleene's theorem) and costs only a polynomial (not exponential) slowdown in simulation. This is a genuinely special property of finite automata; it does not hold for more powerful models like NP-complete problems' nondeterministic machines, where simulating nondeterminism (as far as we know) does cost exponential time. Keeping this distinction straight — "nondeterminism is cheap to simulate for finite automata, but presumably expensive for Turing machines" — is one of the more valuable conceptual takeaways from this entire section.

## In your own words

*(left blank intentionally — fill in your own synthesis here)*

## Practical / actionable takeaways

- An RE is the *specification*; the NFA is the *machine*; "build it, then simulate it" is the same two-step pattern as KMP (5.3) — build once, O(M) or O(M+N), then match in O(NM) or O(N) depending on the automaton's determinism.
- Multi-source reachability (DFS from a *set* of start nodes) is the single technique that makes NFA simulation tractable — recognize this pattern; it recurs whenever "track all currently-possible states" shows up.
- Treat "NM worst case" as expected for full RE matching; if you need faster, you need a more restricted pattern language or amortized/indexed preprocessing (outside this book's scope).
- When debugging a regex that "shouldn't" be slow, suspect catastrophic backtracking if your engine is a backtracking one and the pattern nests repetition operators (e.g. `(a+)+`, `(a*)*`).

## Questions / things to decide

- Do you need to support backreferences or lookaround for your use case? If yes, you're outside the "true regular expression" territory this section covers, and NM time is not guaranteed — a backtracking engine is unavoidable (mitigate with input length limits or timeouts).
- If you're validating untrusted input with user-supplied patterns, have you evaluated ReDoS risk, and would RE2/Rust-regex style engines be safer?

## Practice

- [[Chapter 5.4 - Exercises]] / [[Chapter 5.4 - Exercises - Answers]]
- [[Chapter 5.4 - Quiz]] / [[Chapter 5.4 - Quiz - Answers]]
- [[Chapter 5.4 - First-Principles Assignments]] / [[Chapter 5.4 - First-Principles Assignments - Answers]]

## Sources

- Sedgewick & Wayne, *Algorithms*, 4th Edition, Section 5.4, pp. 788–809.
- Russ Cox, "Regular Expression Matching Can Be Simple And Fast" (regex engine internals, community reference — described from general knowledge, not fetched live).
- RE2 and Rust `regex` crate documentation (linear-time regex engines — described from general knowledge).

## Footnotes

None.

## Claude's pick

The most striking single idea in this section: nondeterminism, which sounds like it requires magical guessing or exponential brute force, collapses into ordinary linear-time graph reachability the moment you stop trying to guess the *one* right path and instead track the *set* of all reachable states at once. This "track the whole frontier, not one guess" reframe is a generally reusable problem-solving trick far beyond regular expressions.

## Related

- Previous: [[Chapter 5.3 - Substring Search]]
- Next: [[Chapter 5.5 - Data Compression]]
- MOC: [[Algorithms, 4th Edition - MOC]]
