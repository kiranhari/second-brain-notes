---
title: "Chapter 4.1 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 4.1 — Exercises — Answers
Questions: [[Chapter 4.1 - Exercises]]

1. **Max/min edges.** Max: `V(V-1)/2` (every pair connected once, the complete graph). Min with no isolated vertices: `⌈V/2⌉` (pair vertices up via disjoint single edges; if V is odd, one vertex pairs into an existing edge's endpoint, or one triangle absorbs the leftover vertex).

2. **`hasEdge`.** `for (int w : adj(v)) if (w == w_target) return true; return false;` — running time is `O(degree(v))`, since adjacency lists give no faster way to check membership without changing the representation (e.g. to adjacency sets, which would allow `O(log V)` but costs more for the operations the book's clients actually need).

3. **Union-find `Search`.** Constructor: `UF uf = new UF(G.V()); for each edge v-w in G: uf.union(v, w);`. `marked(v)` ≡ `uf.connected(s, v)`. `count()` requires a *weighted* UF extended with a method returning the size of the tree rooted at `find(v)` (the book flags this as needing the weighted variant specifically, since plain quick-find/quick-union don't track component size directly).

4. **`CC` trace on `tinyG.txt`.** Processing vertices in order 0..12: `dfs(0)` reaches `{0,1,2,3,4,5,6}` (id 0); next unmarked is 7, `dfs(7)` reaches `{7,8}` (id 1); next unmarked is 9, `dfs(9)` reaches `{9,10,11,12}` (id 2). Final: `id[] = [0,0,0,0,0,0,0,1,1,2,2,2,2]`, `count() = 3` — matching the book's own printed output (`3 components`).

5. **Why track the parent.** Every undirected edge `v-w` is stored and walked twice (once from each endpoint). When `dfs` at `v` walks the edge back to its own parent `u` (the vertex that called into `v`), that's the *same* edge being re-examined from the other side, not a genuine second connection — naively flagging "neighbor already marked" would falsely report a cycle on every single edge of a simple tree. Excluding exactly the parent edge (but still flagging any *other* already-marked neighbor) correctly distinguishes a real back-edge (cycle) from this harmless double-traversal artifact.

6. **Two-colorability ⟺ no odd cycle.** *If two-colorable*: color alternates strictly along any cycle; returning to the start after an odd number of steps would force the start vertex to equal its own opposite color — a contradiction — so any cycle must have even length. *If no odd cycle*: a DFS tree's non-tree edges only ever connect vertices at the same BFS/DFS-tree parity distance from the root in a graph without odd cycles (an odd cycle would be exactly what creates two same-colored adjacent vertices), so the alternating-color DFS assignment never encounters a coloring conflict. This is exactly why `TwoColor`'s DFS check — flip color on every recursive descent, fail only when a same-colored neighbor is found — correctly decides bipartiteness: a coloring conflict can only arise from an odd cycle.
