---
title: "Chapter 9 — Dijkstra's Algorithm"
book: "[[Grokking Algorithms - MOC|Grokking Algorithms]]"
chapter: 9
tags: [book-notes, algorithms, python, graphs, dijkstra, shortest-path, weighted-graphs]
status: done
---

# Chapter 9 — Dijkstra's Algorithm

> [!cite] Source reference
> *Grokking Algorithms*, 2nd Edition — Aditya Y. Bhargava. Chapter 9, "Dijkstra's algorithm" (pp. 165–190 of the chapter / PDF pages 190–215), covering "Working with Dijkstra's algorithm," "Terminology," "Trading for a piano," "Negative-weight edges," and "Implementation." Source: user's uploaded PDF (`Grokking Algorithms, Second_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> Dijkstra's algorithm finds the shortest (lowest-total-weight) path through a weighted graph by greedily locking in the cheapest unvisited node and relaxing its neighbors' costs — but that greedy lock-in is exactly why it breaks the moment any edge has a negative weight.

## Why this matters
Chapter 6 gave you breadth-first search for "fewest hops" shortest paths on unweighted graphs. Real problems almost never have uniform costs — a highway segment and a dirt road aren't the same "distance" in travel time, and a trade for a guitar doesn't cost the same as a trade for a poster. This chapter is the book's answer to "shortest path, but some edges cost more than others," and it sets up the chapter's own explicit boundary case (negative weights) that motivates Bellman–Ford, a second shortest-path algorithm the book deliberately leaves as a named pointer rather than implementing.

## Direct quotes from the source
> [!quote] On what Dijkstra's algorithm answers that BFS can't
> "You used breadth-first search in chapter 6. Breadth-first search will find the path with the fewest segments... What if you want the fastest path instead?... You can do that fastest with a different algorithm called Dijkstra's algorithm."

> [!quote] On the four steps
> "There are four steps to Dijkstra's algorithm: 1. Find the 'cheapest' node... 2. Update the costs of the out-neighbors of this node... 3. Repeat until you've done this for every node in the graph. 4. Calculate the final path."

> [!quote] On the key idea behind the greedy step
> "This is the key idea behind Dijkstra's algorithm: look at the cheapest node on your graph. There is no cheaper way to get to this node!"

> [!quote] On the negative-weight failure
> "If you run Dijkstra's algorithm on this graph, Rama will take the wrong path. He'll take the longer path. You can't use Dijkstra's algorithm if you have negative-weight edges. Negative-weight edges break the algorithm."

> [!quote] On the constraint that makes the greedy step valid
> "Dijkstra's algorithm only works on graphs with no cycles, where all the edges are nonnegative... But Dijkstra's algorithm won't work [with negative weights] — in that case, you'll need an algorithm called Bellman–Ford."

## The chapter in full (so you never need to go back to the source)

### 1. From "fewest segments" to "lowest total cost"
The chapter opens by reusing chapter 6's own motivating picture: breadth-first search finds the path from A to B with the fewest *segments* (edges), but if you attach a travel time to every segment, the fewest-segments path isn't necessarily the fastest one. BFS has no concept of "this edge costs more than that edge" — every edge is implicitly worth exactly 1 hop. Dijkstra's algorithm is introduced as the tool for exactly this gap: given a graph where each edge carries a **weight** (a number, here "minutes"), find the path from a start node to every other node that minimizes the **total weight summed along the path**, not the number of edges.

### 2. The four steps, walked through on the book's Start/A/B/Finish graph
The book's running example throughout this section is a four-node graph: **Start** has edges to **A** (6 minutes) and **B** (2 minutes); **B** has edges to **A** (3 minutes) and **Finish** (5 minutes); **A** has an edge to **Finish** (1 minute). Running breadth-first search on this graph would report Start→A→Finish as "shortest" purely because it has the fewest segments (2 hops) — but it actually costs 6 + 1 = 7 minutes.

Dijkstra's algorithm's four steps, applied to this graph:
1. **Find the cheapest node.** From Start, the only two nodes with known costs are A (6 min) and B (2 min); Finish is unknown, so its cost is set to **infinity** as a placeholder meaning "no path found yet." B is cheapest at 2 minutes, so it's processed first.
2. **Update the costs of B's out-neighbors.** Going Start→B→A costs 2 + 3 = 5 minutes — cheaper than the previously known Start→A cost of 6 minutes, so A's cost is **updated down to 5**, and B becomes A's new *parent* (the node you'd back-track through to rebuild the path later). Going Start→B→Finish costs 2 + 5 = 7 minutes — cheaper than infinity, so Finish's cost becomes 7, with B as its parent.
3. **Repeat for every remaining unprocessed node.** B is now processed (done); the next-cheapest unprocessed node is A, at cost 5. Updating A's only out-neighbor, Finish: going through A costs 5 + 1 = 6 minutes, which beats the current Finish cost of 7 — so Finish's cost updates to **6**, and A becomes Finish's new parent. Every node has now been processed (Finish itself never needs to be "processed," because by definition nothing can have Finish as an *out*-neighbor in this example).
4. **Calculate the final path** by walking the parent pointers backward from the destination: Finish's parent is A, A's parent is B, B's parent is Start. Reversed, that's **Start → B → A → Finish**, costing 2 + 3 + 1 = **6 minutes** — one minute faster than the BFS-style fewest-segments path (7 minutes), despite having *more* segments (3 hops instead of 2).

This is the chapter's central point made concrete: "shortest" in a weighted graph means lowest total weight, which can require *more* hops than the fewest-segments path.

### 3. Terminology
A graph where edges carry a number is a **weighted graph**; one where they don't (every edge implicitly costs the same) is an **unweighted graph**. The rule of thumb the book gives: use breadth-first search for unweighted-graph shortest paths, and Dijkstra's algorithm for weighted-graph shortest paths.

**Cycles**: a graph has a **cycle** when you can start at a node, follow edges, and return to that same node. The book shows that if a cycle exists on the way to a target, you can either take the path that avoids the cycle, or loop through the cycle (even multiple times) — but since every trip around a cycle only *adds* weight (as long as the cycle's own total weight is non-negative), looping the cycle can never produce a shorter path than skipping it. This is why Dijkstra's algorithm can tolerate cycles in the graph's structure, *as long as every edge weight is non-negative* — a cycle made of only non-negative edges is harmless; it's simply never worth traversing more than necessary.

**Directed vs. undirected**: this callback to chapter 6 matters here specifically because an **undirected graph** — where an edge implicitly goes both ways — is functionally a graph made entirely of 2-node cycles (A→B and B→A). The book's precise statement of Dijkstra's precondition: *"Dijkstra's algorithm only works on graphs... where all the edges are nonnegative."* (The "no cycles" phrasing in the book's recap is really shorthand for "no negative-weight cycles can exist," since non-negative cycles are provably harmless, as shown above.)

### 4. "Trading for a piano" — the full worked example
Rama wants to trade a music book for a piano, through a chain of intermediate trades, each costing some amount of money (the edge weight). The offered trades form a graph: Book → Poster ($0) and Book → LP ($5); Poster → Guitar ($30) and Poster → Drums ($35); LP → Guitar ($15) and LP → Drums ($20); Guitar → Piano ($20); Drums → Piano ($10). (The actual PDF figure's numbers for the Poster/LP → Guitar/Drums edges show 15, 20, 30, 35 crossing between the two middle tiers — the book deliberately crosses the LP and Poster's cheaper edges so that the "obviously closest" node isn't necessarily on the eventual cheapest path.)

Setup: build a **costs table** (cost to reach each node from Book) and a **parents table** (which node you'd trade from to get the current best cost). Initially, Poster costs $0 and LP costs $5 (both direct from Book); everything else is infinity.

Walking the four steps:
- **Step 1 (find cheapest): Poster, at $0.** The book poses and answers a deliberately reflective question here: *could* there be a cheaper way to reach Poster than $0? No — because Poster is already the single cheapest node in the entire table, nothing else (reached through a node that costs ≥ $0) could possibly produce a path to Poster cheaper than $0 itself. This is the chapter's **key invariant**: once a node is confirmed as the cheapest *remaining* unprocessed node, there is no way to find a cheaper route to it later, because every other path would have to go through some other node whose cost is *already known to be ≥ this node's cost* — adding any further (non-negative) edge weight on top of that can only make it more expensive, never less. (The book's own analogy: walking from home, the path toward "school" takes 2 minutes and the path toward "park" takes 6 minutes — there is no way to reach school in under 2 minutes by first detouring through park, because park itself already costs more than school to reach.)
- **Step 2 (update Poster's out-neighbors):** Guitar's cost updates to $30 (via Poster) and Drums' cost updates to $35 (via Poster); Poster becomes the parent for both.
- **Step 1 again: LP, at $5** (next cheapest unprocessed node).
- **Step 2 again (update LP's out-neighbors):** Going through LP, Guitar would cost $5 + $15 = $20 — cheaper than the current $30, so Guitar's cost updates to **$20** with LP as its new parent. Drums would cost $5 + $20 = $25 — cheaper than the current $35, so Drums' cost updates to **$25** with LP as its new parent.
- **Step 1 again: Guitar, at $20** (next cheapest). **Step 2:** Guitar → Piano costs $20 + $20 = $40. Piano's cost (previously infinity) updates to $40, parent = Guitar.
- **Step 1 again: Drums, at $25** (next cheapest). **Step 2:** Drums → Piano costs $25 + $10 = $35 — cheaper than the current $40 — so Piano's cost updates to **$35**, parent = Drums.
- All nodes processed. **Final cost to Piano: $35.**
- **Step 4 (reconstruct the path):** Walk parents backward from Piano: Piano's parent is Drums; Drums' parent is LP; LP's parent is Book. Reversed: **Book → LP → Drums → Piano**, totaling $5 + $20 + $10 = **$35**. Note this *skips* Poster and Guitar entirely, even though Poster was the very first (cheapest-looking) node processed — a clean illustration that "processed first / looks cheapest early" does not mean "ends up on the final path."

The book's own framing of the takeaway: "shortest path" doesn't have to mean physical distance — it can mean minimizing *any* additive cost (money, time, risk), which is why the same four-step algorithm solves both the travel-time graph and the trading-cost graph unchanged.

### 5. Negative-weight edges — the book's counter-example, walked through
Suppose Sarah offers to trade the LP for the Poster *and* give Rama $7 back — represented as an edge from LP to Poster with weight **−7**. Now there are two paths from Book to Poster: the direct edge (Book→Poster, $0) and the detour through LP (Book→LP $5, then LP→Poster −$7, net **−$2**) — the detour is actually $2 *cheaper* than the "direct" edge, because the negative-weight edge gives money back.

Running Dijkstra's algorithm mechanically on this graph exposes the bug:
1. **Step 1:** Poster is (still) the lowest-cost node in the table at $0, so it's processed first and marked done.
2. **Step 2:** Poster's out-neighbor (Drums, say) updates its cost based on Poster = $0.
3. Later, when LP gets processed, the algorithm discovers LP→Poster costs −$7, meaning the *true* cost to Poster is $5 + (−$7) = **−$2** — cheaper than the $0 already recorded. But Poster was **already marked "processed"** in step 1, and Dijkstra's algorithm's logic never revisits a processed node's cost. The algorithm silently keeps the stale, wrong $0 value for Poster, and any path computed through Poster downstream (e.g., to Drums) ends up using the wrong, too-expensive total — the book's own final numbers show the algorithm settling on a $35 total path to Drums when a genuinely cheaper $33 path exists via the negative edge, and Dijkstra's algorithm never finds it.

**Why this happens, mechanically:** the entire correctness argument in step 4 above ("once a node is the cheapest unprocessed node, no cheaper path to it can ever be found later") depends on every further edge weight being **non-negative** — only then does "going through any other, currently-more-expensive node" guarantee a total cost that's at least as large. A negative edge breaks that guarantee outright: a path that *looks* more expensive partway through can become cheaper than an already-"finalized" node by picking up a negative edge later. Once a node is marked processed, Dijkstra's algorithm has permanently closed the door on ever reconsidering it — which is precisely the assumption negative weights violate.

**The fix the book names but doesn't implement:** the **Bellman–Ford algorithm** handles negative-weight edges correctly (at the cost of being slower than Dijkstra's algorithm, since it can't take the same shortcut of "never revisit a processed node"). The book explicitly calls Bellman–Ford "out of scope" for this chapter and points the reader elsewhere for it.

### 6. Implementation
The book builds the Start/A/B/Finish graph example in Python using **three hash tables**, directly extending chapter 6's own adjacency-list pattern:

**The graph itself** — instead of `graph["you"] = ["alice", "bob", "claire"]` (chapter 6's unweighted list-of-neighbors), each node now maps to *another hash table* of neighbor → weight:
```python
graph = {}
graph["start"] = {}
graph["start"]["a"] = 6
graph["start"]["b"] = 2
graph["a"] = {}
graph["a"]["fin"] = 1
graph["b"] = {}
graph["b"]["a"] = 3
graph["b"]["fin"] = 5
graph["fin"] = {}   # Finish has no out-neighbors
```
So `graph["start"]["a"]` directly gives the edge weight (6), and `list(graph["start"].keys())` gives `["a", "b"]`, the out-neighbors.

**The costs table** — one entry per node, holding the current best-known cost from Start. Unknown costs are represented with Python's `math.inf`:
```python
import math
infinity = math.inf
costs = {}
costs["a"] = 6
costs["b"] = 2
costs["fin"] = infinity
```

**The parents table** — tracks which node you'd back-track through to rebuild the path later:
```python
parents = {}
parents["a"] = "start"
parents["b"] = "start"
parents["fin"] = None
```

**The processed set** — nodes already finalized, so the algorithm never redoes work on them:
```python
processed = set()
```

**The main loop**, as given in the book:
```python
node = find_lowest_cost_node(costs)
while node is not None:
    cost = costs[node]
    neighbors = graph[node]
    for n in neighbors.keys():
        new_cost = cost + neighbors[n]
        if costs[n] > new_cost:
            costs[n] = new_cost
            parents[n] = node
    processed.add(node)
    node = find_lowest_cost_node(costs)
```
Each pass: grab the cheapest unprocessed node, walk its out-neighbors, and for each one, check whether routing through the current node beats its currently recorded cost (**edge relaxation** — the standard shortest-path-algorithm term for "update a neighbor's cost if a cheaper route through the current node exists," though the book itself doesn't use that word). Mark the current node processed, then loop.

**`find_lowest_cost_node`**, the book's own helper:
```python
def find_lowest_cost_node(costs):
    lowest_cost = math.inf
    lowest_cost_node = None
    for node in costs:
        cost = costs[node]
        if cost < lowest_cost and node not in processed:
            lowest_cost = cost
            lowest_cost_node = node
    return lowest_cost_node
```
This scans **every** node in the `costs` table on every call, skipping any already in `processed`, to find the cheapest remaining one.

**Running time.** This `find_lowest_cost_node` scan is O(V) per call (V = number of vertices), and it's called once per node processed, so finding all the cheapest nodes across the whole algorithm costs **O(V²)**. On top of that, every edge gets examined exactly once (when its source node is processed), adding O(E). The book's own stated running time for this implementation is **O(V²)** — dominated by the repeated linear scans, since V² generally dominates E for reasonably dense graphs. The book explicitly flags the faster alternative in its closing paragraph: replacing the linear scan with a **priority queue** built on a **heap** data structure reduces the "find cheapest unprocessed node" step to O(log V), giving an overall running time of **O((V + E) log V)** — the book defers the mechanics of heaps and priority queues to its final chapter, rather than implementing the heap-based version here.

### 7. Walking the Start/A/B/Finish example through the actual code
The book re-runs the exact graph from section 2 through the code to connect the abstract pseudocode to concrete hash-table state: starting with `costs = {"a": 6, "b": 2, "fin": inf}` and `processed = {}`, the first `find_lowest_cost_node` call returns `"b"` (cost 2, the minimum). Processing B's neighbors: A's cost 5 (2+3) beats 6, so `costs["a"] = 5` and `parents["a"] = "b"`; Finish's cost 7 (2+5) beats infinity, so `costs["fin"] = 7` and `parents["fin"] = "b"`. B gets added to `processed`. Next call to `find_lowest_cost_node` returns `"a"` (cost 5, now the minimum among B done, A=5, Fin=7). Processing A's only neighbor, Finish: 5+1=6 beats the current 7, so `costs["fin"] = 6` and `parents["fin"] = "a"`. A gets processed. The next `find_lowest_cost_node` call returns `None` — every node except Finish itself has been processed, and Finish has no out-neighbors to process — so the loop ends with `costs = {"a": 5, "b": 2, "fin": 6}`, matching section 2's walkthrough exactly.

### 8. Recap
The book closes with four bullets: breadth-first search computes shortest paths for *unweighted* graphs; Dijkstra's algorithm computes shortest paths for *weighted* graphs; Dijkstra's algorithm requires all weights to be **nonnegative**; and if negative weights are present, use the **Bellman–Ford algorithm** instead.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Weighted graph | A graph where each edge carries a number (the weight/cost) |
| Unweighted graph | A graph where every edge is implicitly worth the same (chapter 6's BFS territory) |
| Dijkstra's algorithm — purpose | Finds the lowest-**total-weight** path from a source to every other node |
| Dijkstra's four steps | (1) find cheapest unprocessed node, (2) relax its out-neighbors' costs, (3) repeat, (4) reconstruct path from parents |
| Costs table | Current best-known cost from the start node to each node; unknown = `math.inf` |
| Parents table | Which node to back-track through to rebuild the shortest path |
| Processed set | Nodes already finalized — never revisited |
| Key invariant | Once a node is the cheapest *unprocessed* node, no cheaper path to it will ever be found later — **only true if all weights ≥ 0** |
| Cycles | Harmless for Dijkstra's algorithm *if* every edge in the cycle is non-negative — looping only adds cost |
| Negative-weight edges | Break the key invariant — Dijkstra's algorithm can "finalize" a node, then find a cheaper path to it later and ignore it |
| Bellman–Ford algorithm | The algorithm that correctly handles negative weights (book calls it out of scope, names it only) |
| Running time (book's array-scan version) | O(V²) — repeated full linear scans to find the cheapest unprocessed node |
| Running time (heap/priority-queue version) | O((V + E) log V) — not implemented in this chapter, deferred to the book's heaps chapter |

## Explain it simply (the Feynman test)
Imagine a road trip where every road segment has a **toll**, not a fixed "1 mile = 1 unit" cost — a short highway stretch might cost $8 in tolls, while a longer back road is free. Breadth-first search would tell you the route with the fewest turns; Dijkstra's algorithm tells you the route that costs the **least total toll money**, even if it means taking more turns.

Here's how Dijkstra's algorithm actually plans that trip: at every point, it asks "of all the places I know how to reach, which one was *cheapest* to get to?" — and it commits to that place being final, because nothing cheaper could possibly reach it later (every other route goes through somewhere that's already pricier). Then it checks: "from this cheap place, can I get to any of its neighboring tollbooths for less than what I'd already budgeted for them?" If yes, it writes down the new, cheaper price and remembers which booth it came from (that's the "parent"). It repeats this — always picking the next-cheapest unvisited place — until every tollbooth has a final price. Then it just follows the breadcrumbs (parents) backward from the destination to reconstruct the actual route.

The one thing that breaks this entire plan: a toll **refund**. If some road segment actually *pays you* money (a negative weight), then a place you already "finalized" as cheap might secretly become even cheaper later — but the algorithm has already locked in its answer and moved on, so it never finds out. That's exactly why GPS-style routing algorithms built on Dijkstra's algorithm assume tolls (and travel times) are never negative — because a coupon that pays you to drive would break the whole "never revisit" shortcut the algorithm relies on.

## First-principles breakdown

**Claim: Dijkstra's algorithm's correctness rests entirely on one invariant — "the cheapest unprocessed node's cost can never improve" — and that invariant is only true when every edge weight is non-negative.**

1. **Plain statement:** the algorithm never revisits a node once it's processed, which is only safe if nothing *discovered later* could ever make an already-finalized node cheaper.
2. **Decomposition into fundamentals:** the invariant holds because of a simple inequality — if node X is the cheapest *unprocessed* node right now, then every other unprocessed node Y has cost(Y) ≥ cost(X). Any future path to X would have to pass through some node, and that node's cost is either already ≥ cost(X) (if it's unprocessed) or was finalized earlier at a cost ≤ cost(X) (if it's processed, since processing happens in increasing-cost order). Adding a further edge weight *w* ≥ 0 on top of that intermediate node's cost can only produce a total ≥ cost(X) — never less. This chain of reasoning is the entire proof; it needs *no* additional assumption about the graph's shape, only that every edge weight is ≥ 0.
3. **Empirically grounded vs. merely asserted:** the book doesn't just assert this — it *demonstrates the break* mechanically with the negative-weight trading example (step 5 above), showing the exact moment ($0 recorded for Poster, then a cheaper −$2 route discovered too late) where the inequality in point 2 fails because a negative edge weight violates "adding a further edge weight can only produce a total ≥ cost(X)."
4. **Rebuild in plain language, independent of the book's framing:** any greedy algorithm that locks in a decision because "nothing later can beat it" is implicitly relying on some monotonicity property — costs can only go up as you add more steps. The instant you introduce a step that can *decrease* an accumulated total (a refund, a shortcut that gives something back, a discount), greedy lock-in becomes unsafe, and you need an algorithm (like Bellman–Ford) willing to revisit and re-relax every edge repeatedly until nothing more can improve.
5. **Hidden assumption / boundary this reveals:** the book's recap statement "Dijkstra's algorithm works when all the weights are nonnegative" is really a proxy for a sharper, underlying requirement — *no negative-weight **cycle*** needs to exist for shortest paths to even be well-defined (an actual negative cycle could be looped forever to make the "shortest path" infinitely cheap, which is nonsensical), and *no negative edge* can exist for the greedy, never-revisit strategy specifically (Dijkstra's) to stay correct, even in graphs that have no negative cycle at all. Bellman–Ford relaxes the second requirement by giving up the greedy shortcut (it repeats the relaxation pass V−1 times unconditionally) — but it still needs the first requirement (no reachable negative cycle) for the problem to have any well-defined answer, and it can even *detect* when that requirement is violated.

## Visual representation

The book's own original figures for this chapter, extracted directly from the PDF:

![The weighted Start/A/B/Finish graph: Start→A costs 6, Start→B costs 2, B→A costs 3 (via W), A→Finish costs 1, B→Finish costs 5.](../Grokking%20Algorithms/Images/Ch9-Fig-start-a-b-finish-weighted-graph.png)
*Figure (book, p. 166) — the chapter's running example graph, used for both the four-steps walkthrough and the full Python implementation.*

![Rama's trading graph: Book to Poster ($0) and LP ($5); Poster/LP to Bass Guitar and Drum Set (15/20/30/35); Guitar/Drums to Piano (20/10).](../Grokking%20Algorithms/Images/Ch9-Fig-trading-for-piano-graph.png)
*Figure (book, p. 172) — the full "trading for a piano" graph, including the crossed Poster/LP → Guitar/Drums edges that make the cheapest-looking early node not end up on the final path.*

![The home/school/park/work analogy graph used to justify why the cheapest node, once found, can't get any cheaper.](../Grokking%20Algorithms/Images/Ch9-Fig-home-school-park-work-analogy.png)
*Figure (book, p. 174) — the book's own non-graph-theory analogy for the key invariant: a path toward "park" (6 min) can't beat the already-shorter 2-minute path to "school," no matter how the rest of the route is chosen.*

```mermaid
flowchart LR
    Start((Start)) -- "6" --> A((A))
    Start -- "2" --> B((B))
    B -- "3" --> A
    A -- "1" --> Fin((Finish))
    B -- "5" --> Fin
    style Start fill:#cdeccd
    style Fin fill:#f3cda0
```

```mermaid
flowchart TD
    Init(["costs = {a:6, b:2, fin:inf}<br/>parents = {a:start, b:start, fin:None}<br/>processed = {}"]) --> Find1{"find_lowest_cost_node"}
    Find1 -- "returns b (cost 2)" --> RelaxB["relax B's neighbors:<br/>a: 2+3=5 < 6 -> update<br/>fin: 2+5=7 < inf -> update"]
    RelaxB --> MarkB["processed = {b}"]
    MarkB --> Find2{"find_lowest_cost_node"}
    Find2 -- "returns a (cost 5)" --> RelaxA["relax A's neighbors:<br/>fin: 5+1=6 < 7 -> update"]
    RelaxA --> MarkA["processed = {b, a}"]
    MarkA --> Find3{"find_lowest_cost_node"}
    Find3 -- "returns None<br/>(fin has no out-neighbors to process)" --> Done(["final costs = {a:5, b:2, fin:6}<br/>path: start -> b -> a -> fin"])
```

```mermaid
flowchart LR
    subgraph Trading["Trading-for-a-piano cost table, step by step"]
    direction TB
    S0["Book: $0 (start)<br/>Poster: $0, LP: $5<br/>Guitar: inf, Drums: inf, Piano: inf"]
    S1["Process Poster ($0)<br/>Guitar -> $30, Drums -> $35"]
    S2["Process LP ($5)<br/>Guitar -> $20 (beats $30)<br/>Drums -> $25 (beats $35)"]
    S3["Process Guitar ($20)<br/>Piano -> $40"]
    S4["Process Drums ($25)<br/>Piano -> $35 (beats $40)"]
    S0 --> S1 --> S2 --> S3 --> S4
    end
```

## Worked example — built directly in your vault
Built a small, runnable Python demo at `Examples/dijkstra.py` reproducing the book's `find_lowest_cost_node` + main-loop structure, generalized into a reusable `dijkstra(graph, start)` function plus a `shortest_path(parents, start, target)` helper, with a correctness self-check against the book's own hand-computed numbers and a boundary case (an unreachable node):

```python
# Examples/dijkstra.py (excerpt — see the full file for the complete implementation)

def dijkstra(graph, start):
    costs = {start: 0}
    parents = {}
    for node in graph:
        if node != start:
            costs[node] = math.inf
            parents[node] = None

    processed = set()
    node = find_lowest_cost_node(costs, processed)
    while node is not None:
        cost = costs[node]
        neighbors = graph[node]
        for n in neighbors.keys():
            new_cost = cost + neighbors[n]
            if costs[n] > new_cost:
                costs[n] = new_cost
                parents[n] = node
        processed.add(node)
        node = find_lowest_cost_node(costs, processed)
    return costs, parents
```

Running `python3 Examples/dijkstra.py` prints `All dijkstra() checks passed.` after verifying:
- `costs["b"] == 2`, `costs["a"] == 5`, `costs["fin"] == 6` — matching the book's own Start/A/B/Finish walkthrough exactly.
- `shortest_path(parents, "start", "fin") == ["start", "b", "a", "fin"]` — the reconstructed path.
- **Boundary case:** adding an isolated `"island"` node with no edges in or out leaves its cost at `math.inf` and its parent at `None`, and `shortest_path` correctly returns `None` (no path exists) rather than crashing or looping forever.

## Real-world implementation guide
1. Before reaching for Dijkstra's algorithm, confirm every edge weight in your real problem is genuinely non-negative — currency with refunds, discounts, or rebates (as in the book's own counter-example), or any "cost" that can be reduced by a later step, is an instant red flag that rules it out.
2. If you only need the shortest path between **one specific source and one specific target** (not distances to every node), consider **A\*** instead of plain Dijkstra — A* adds a heuristic estimate of remaining distance to the goal, so it explores far fewer nodes in practice while still guaranteeing the optimal path (as long as the heuristic never overestimates the true remaining cost).
3. For production Python code, don't hand-roll the O(V²) array-scan version from this chapter if your graph is large — use `heapq` (Python's binary-heap module) to get the O((V + E) log V) priority-queue version the book names but doesn't implement; the core relax loop stays identical, only `find_lowest_cost_node` changes.
4. If negative weights genuinely can occur in your data (arbitrage-style currency exchange graphs are the classic real example), you need **Bellman–Ford**, not Dijkstra — and if you additionally need to detect whether a negative cycle exists at all (meaning "shortest path" isn't even well-defined), Bellman–Ford's extra verification pass handles that too.
5. Real-world routing engines (GPS navigation) run variants of Dijkstra/A* at a massive scale, with road-network-specific speedups (contraction hierarchies, landmark-based heuristics) layered on top — the core "find cheapest, relax neighbors, repeat" logic from this chapter is still the foundation underneath those systems.

Checklist for this week:
- [ ] Run `Examples/dijkstra.py` in this vault and step through the trace with print statements on `costs`/`parents`/`processed` each iteration, matching it against this note's section 7 walkthrough.
- [ ] Identify one real shortest-path-shaped problem in your own work (deployment pipeline stage costs, a dependency graph with weighted build times, a currency-conversion chain) and classify whether its weights could ever be negative — if so, flag that Dijkstra is the wrong tool before you reach for it.
- [ ] Read one explanation of the A* heuristic function `f(n) = g(n) + h(n)` and identify what "admissible" means for a heuristic, since it's the condition that keeps A*'s shortcut safe.

*See also: [[Chapter 4.4 - Shortest Paths]] in the "Algorithms, 4th Edition" source — covers Dijkstra's algorithm formally in Java with a priority-queue-based O((E+V) log V) implementation (vs. this chapter's simpler O(V²) array-scan version), plus Bellman-Ford for negative weights.*

## What the source doesn't tell you — community perspective (2024–2026)
- **The negative-edge failure mode is widely documented with a cleaner minimal counter-example than the book's trading graph**: Wikipedia's own "Negative edge issues" section uses a 3-node graph (s→a weight 2, s→b weight 5, b→a weight −10) where Dijkstra finalizes `a` at cost 2 before ever discovering the true shortest path s→b→a costing 5 + (−10) = −5. It's worth knowing this minimal case exists, since the book's richer 6-node trading example can make the *mechanism* of the bug harder to isolate than it needs to be. ([en.wikipedia.org/wiki/Dijkstra's_algorithm](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm))
- **Dijkstra's algorithm *can* be extended to tolerate negative edges (without switching to Bellman–Ford), but the cost is severe**: per the same Wikipedia section, such an extension has a known worst-case exponential running time, Θ(2^V) on certain constructed graphs — far worse than Bellman–Ford's guaranteed polynomial O(VE). This is a useful boundary case the book doesn't mention: "can it be made to work at all" and "should you ever actually do that" are different questions. ([en.wikipedia.org/wiki/Dijkstra's_algorithm](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm))
- **The standard framing for *why* the greedy step breaks** (echoed across multiple community explanations, e.g. GeeksforGeeks): "Dijkstra finalizes a vertex's shortest distance when it is popped/processed. A negative-weight edge processed later could create a shorter path to an already-finalized vertex, invalidating the earlier assumption." This is the same mechanism this note's First-principles breakdown derives independently — useful confirmation that the book's trading example isn't an idiosyncratic special case. ([geeksforgeeks.org/why-does-dijkstras-algorithm-fail-on-negative-weights](https://www.geeksforgeeks.org/why-does-dijkstras-algorithm-fail-on-negative-weights/))
- **A\* is the practical next step the book never mentions by name**, and the community consensus on when to prefer it over plain Dijkstra is consistent: use Dijkstra when you need distances to *every* node from one source (a full shortest-path tree) or when no good heuristic exists; use A* when you have one specific source *and* one specific target *and* a reasonable estimate of remaining distance (e.g., straight-line distance on a map) — in which case A* explores dramatically fewer nodes while still guaranteeing optimality, provided the heuristic never overestimates ("admissible"). Real turn-by-turn GPS navigation systems run A* or a descendant of it over the road graph, typically using straight-line distance divided by maximum road speed as the heuristic. ([bliztek.com/blog/post/a-star-search-heuristics](https://bliztek.com/blog/post/a-star-search-heuristics))

## Deeper commentary — how this applies to your setup specifically
The single most transferable idea in this chapter isn't the Python code — it's recognizing the shape of "greedy algorithm that locks in decisions based on an invariant that can be violated by a specific kind of input." Any time you're tempted to write "process things in order of cheapest/best-so-far and never revisit," ask explicitly: can a later discovery ever make an earlier, already-finalized decision wrong? If costs/scores can only move in one direction (never-decreasing, in Dijkstra's case), the greedy shortcut is safe; if they can move backward (a refund, a rebate, a retroactive discount), you need the more expensive "keep re-checking everything" approach instead (Bellman–Ford's role here). This pattern recurs well beyond shortest-path algorithms — anywhere you're building a priority-based worklist that marks items "done."

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Classify any shortest-path-shaped problem by whether its "costs" can only increase (Dijkstra-safe) or can decrease (needs Bellman–Ford) before picking an algorithm.
- [ ] Remember the key invariant in one sentence: "once the cheapest unprocessed node is found, nothing discovered later can make it cheaper — unless an edge weight is negative."
- [ ] Reach for a priority-queue/heap-based implementation (`heapq`) instead of this chapter's O(V²) array scan whenever the graph is large enough that V² visibly dominates.
- [ ] If you need one source → one target (not a full shortest-path tree to every node), consider A* over plain Dijkstra for the heuristic speedup.
- [ ] Treat "Dijkstra's algorithm only works with nonnegative weights" as shorthand for the sharper underlying fact: the greedy never-revisit shortcut specifically requires it, even though the problem itself only requires no negative *cycle* to be well-defined at all.

## Questions / things to decide for your own vault
- Do you want a dedicated note on Bellman–Ford (not covered by this book at all, "out of scope" per its own text) added as a cross-reference stub now, given how central the negative-weight boundary case is to this chapter — or deferred until a source that actually implements it is added to the vault?
- The book defers heaps/priority queues to its final chapter — do you want a forward-pointing stub here flagging "revisit this chapter's O(V²) vs O((V+E) log V) claim once that chapter is built," similar to chapter 1's forward-reference pattern for average-case analysis?

## Practice
- Exercises: [[Chapter 9 - Exercises]] · Answers: [[Chapter 9 - Exercises - Answers]]
- Quiz: [[Chapter 9 - Quiz]] · Answers: [[Chapter 9 - Quiz - Answers]]
- First-principles assignments: [[Chapter 9 - First-Principles Assignments]] · Answers: [[Chapter 9 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/grokking-algorithms/ch9` — see [[Grokking Algorithms - Flashcards]]

## Video
- [Animations from Grokking Algorithms (Manning Publications, feat. author Aditya Bhargava)](https://www.youtube.com/watch?v=oo_sb4luiPo) — the same official preview reel cited in chapter 1, covering the book's illustrated animation style generally (no chapter-9-specific official animation was found as a standalone video).

## Sources (external, beyond the original material)
- [Dijkstra's algorithm — Negative edge issues (Wikipedia)](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm) — the minimal 3-node counter-example for the negative-weight failure, plus the Θ(2^V) worst-case cost of extending Dijkstra to tolerate negative edges instead of switching to Bellman–Ford.
- [Why does Dijkstra's Algorithm fail on negative weights? (GeeksforGeeks)](https://www.geeksforgeeks.org/why-does-dijkstras-algorithm-fail-on-negative-weights/) — community-standard framing of the "finalized vertex can't be revisited" failure mechanism, confirming this note's first-principles derivation.
- [A* Search: Dijkstra With a Sense of Direction (bliztek.com)](https://bliztek.com/blog/post/a-star-search-heuristics) — explains A*'s heuristic-guided search as Dijkstra's natural real-world optimization, including the "use Dijkstra when you need distances to every node, use A* for one source/one target" guidance and the straight-line-distance heuristic used by real turn-by-turn GPS navigation.

## Footnotes
The book's own appendix back matter (Appendix C, "Answers to exercises," PDF p. 302) holds this chapter's exercise 9.1 answer rather than numbered endnotes — there is no separate "Notes" chapter of citations in this book the way some more academic texts have. No numbered footnote markers appear in this chapter's own text.

## Claude's pick — what I'd flag as most important
- **The key invariant (section/point 2 of the first-principles breakdown) is the single most important idea in this chapter** — not the Python syntax. Once you can state precisely *why* "cheapest unprocessed node can never get cheaper later" is true, you automatically understand both why the algorithm works *and* exactly where it breaks (negative weights), without needing to memorize the negative-weight case as a separate fact.
- **The "trading for a piano" example's crossed edges are a deliberately good teaching choice** — Poster looks cheapest at $0 and gets processed first, but the final path skips it entirely in favor of LP → Drums → Piano. This is worth internalizing as a general caution: a greedy algorithm's *first* decision isn't necessarily part of its *final* answer, even when that first decision is provably correct in isolation.
- **A\* is the natural next step this book doesn't cover**, and it's worth learning immediately after this chapter while the "costs table + relax neighbors" mental model is fresh — A* is almost literally "Dijkstra's algorithm, plus one extra number per node (the heuristic estimate) added into the priority calculation."

## Related
- Previous: [[Chapter 8 - Balanced Trees]]
- Next: [[Chapter 10 - Greedy Algorithms]]
- MOC: [[Grokking Algorithms - MOC]]
- Cheat Sheet: [[Grokking Algorithms - Cheat Sheet]]
- Cross-reference: *See also: [[Chapter 4.4 - Shortest Paths]] in the "Algorithms, 4th Edition" source — covers Dijkstra's algorithm formally in Java with a priority-queue-based O((E+V) log V) implementation (vs. this chapter's simpler O(V²) array-scan version), plus Bellman-Ford for negative weights.*
