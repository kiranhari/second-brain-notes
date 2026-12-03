Back to [[Chapter 10 - Memory at 2,000 Notes]]

# Chapter 10 - First-Principles Assignments - Answers

## Assignment 1 — The three-tier claim

1. **Plain sentence:** Finding things in a growing pile of notes needs a different method depending on how big the pile has gotten, not just a bigger version of the same method.
2. **Assumption and its failure:** Assumes the reader's vault grows roughly monotonically in both size and topical density. If a reader has 3,000 very narrowly-scoped notes (e.g., a single ongoing research log with almost no topic overlap), grep might still work fine well past the chapter's threshold — the assumption of "topically dense" growth would be false.
3. **Ground truths required:** Context windows are finite (something must pre-select a slice of the vault); exact-match and semantic-match are different operations that fail differently; precision from exact-match degrades as topically similar candidates accumulate.
4. **Rebuilt in plain language:** A search method that works when you have thirty things to search through isn't automatically a worse version of the same method at three thousand things — it can become a genuinely wrong tool, because the kind of question "which of these many similar things is the one I mean" is a different question than "is this one specific thing present."
5. **Boundary case where it breaks:** A vault that is large by note count but has almost no topical overlap between notes (e.g., one note per distinct client, each client's content internally unique) may never experience grep's failure mode no matter how large it grows — the chapter's own caveat that topic concentration moves the threshold by up to 2x acknowledges this, but a sufficiently low-overlap vault could stay in tier one indefinitely regardless of note count.

**Which assumptions/boundaries this surfaces, cross-referenced with the chapter note's First-principles breakdown:** this matches ground truth #3 in the chapter note (precision degradation requires topical density) and the boundary condition noting thresholds are heuristics, not hard cutoffs.

## Assignment 2 — The grep degradation claim

1. **Plain sentence:** Once a note collection has enough overlapping topics, simple keyword matching returns too many "close enough" results to be useful, through no fault of the tool itself.
2. **Assumption and its failure:** Assumes queries are typically topical/conceptual rather than referencing unique, rare keywords. If a reader's queries are mostly about unique proper nouns (client names, specific error codes), grep could remain precise at any scale, because the "30 marginal hits" failure mode specifically requires common, overlapping vocabulary across many notes.
3. **Ground truths required:** Grep performs exact substring matching with no concept of relevance ranking; a topically dense corpus has many files containing the same common terms; without ranking, every match is presented with equal weight, so the useful signal-to-noise ratio drops as the denominator (total matches) grows.
4. **Rebuilt in plain language:** Grep doesn't get worse at its job as a vault grows — its job (find every instance of this exact text) stays the same. What changes is that "every instance" becomes a much longer, much less useful list once many notes happen to share vocabulary, which is a property of the vault's content, not a defect introduced by scale.
5. **Boundary case where it breaks:** A vault using highly specific, non-overlapping vocabulary per note (e.g., each note tagged and titled with a unique project codename that's always used verbatim in queries) would not experience this degradation even at tens of thousands of notes, because the premise of "many candidate matches" never materializes.

**Cross-reference:** matches ground truth #3 and the chapter note's statement that this is "empirically grounded in information retrieval generally."

## Assignment 3 — The "embeddings are additive, not a replacement" claim

1. **Plain sentence:** Adding a "search by meaning" tool to your vault should sit next to your "search by exact words" tool, not replace it, because they're good at different things.
2. **Assumption and its failure:** Assumes the reader will sometimes need exact-phrase or exact-fact retrieval (contract numbers, exact quotes). If a reader's entire use case is purely conceptual recall (e.g., "what have I generally thought about X") and they never need an exact number or phrase, the downside of dropping grep might be smaller than the chapter assumes — though the chapter never claims this use case doesn't exist, only that most readers need both.
3. **Ground truths required:** Semantic embeddings represent meaning as proximity in a vector space, which is inherently approximate and lossy for exact details; exact-match tools preserve literal text fidelity; a single tool optimized for one does not out-perform a dedicated tool for the other.
4. **Rebuilt in plain language:** A tool that's great at understanding roughly what you mean is, by the same design that makes it good at that, not great at reproducing an exact fact or sentence — so you keep both tools around and use whichever matches the shape of your question.
5. **Boundary case where it breaks:** For a vault consisting almost entirely of structured, fact-dense data (e.g., a price list or inventory log rather than prose notes), embeddings may add little value over grep/structured queries, making the "always add tier two" recommendation less valuable for that specific kind of vault content, even past 2,000 notes.

**Cross-reference:** matches the "what embeddings won't solve" section and ground truth #2 (exact match and semantic match are different operations).

## Assignment 4 — The "most readers will never need tier three" claim

1. **Plain sentence:** Building a custom AI-callable search server for your notes is more complexity than almost anyone actually needs, even at a large vault size.
2. **Assumption and its failure:** Assumes the reader operates Claude Code primarily through direct human-driven conversation rather than long, autonomous, multi-step agent sessions. If a reader runs Claude Code in a more autonomous, tool-calling-heavy mode where manual panel-switching is a genuine workflow interruption, the "most readers" framing may not apply to them specifically — which the chapter itself acknowledges as a real exception.
3. **Ground truths required:** Current off-the-shelf tier-three options (per the chapter) are not yet production-grade for personal vault use; most personal-vault usage patterns involve a human initiating retrieval, not an autonomous agent; the cost of building/maintaining bespoke infrastructure is nontrivial relative to its benefit for that majority use case.
4. **Rebuilt in plain language:** Unless you're already hitting a specific, concrete wall with the simpler setup, building the more sophisticated thing is solving a problem you don't have yet, at a cost (time, maintenance, dependency on less mature tools) you'd be paying for certain.
5. **Boundary case where it breaks:** A reader running Claude Code as a semi-autonomous daily operations agent across a very large (6,000+) vault, as discussed in the quiz's VH5, genuinely matches the chapter's own stated exception — for that reader, "most readers won't need this" is explicitly not the applicable guidance.

**Cross-reference:** matches the chapter note's boundary condition that tier three is "not yet a boundary most readers should plan to cross" and explicitly flags the agent-driven exception.

## Assignment 5 — The "local stdio avoids relay latency" claim

1. **Plain sentence:** If your note-search tool and your AI assistant are both running on the same laptop, there's no reason for a message between them to travel over the internet and back, so keeping that connection local removes a possible source of serious lag.
2. **Assumption and its failure:** Assumes the sole cause of the observed ten-second latency was the network hop through the relay, not something else (e.g., a slow remote server implementation). If the remote server itself were simply slow to compute its response regardless of transport, switching to local stdio wouldn't fix that — it would only remove the specific relay/network-hop cost, which the chapter attributes as the cause in this specific reported case.
3. **Ground truths required:** A local stdio process communicating over a pipe has no network round-trip; a remote server reached via HTTP/SSE through a relay does have at least one round-trip, often more; network round-trips are a common and well-documented source of multi-second latency when relays or multiple hops are involved.
4. **Rebuilt in plain language:** Put the search server where the data already lives (your own machine), and the extra travel time just disappears, because there's no travel left to do.
5. **Boundary case where it breaks:** If a reader's actual bottleneck is the retrieval computation itself (e.g., a very slow re-ranking model) rather than network transport, switching to local stdio would remove the network cost but not fix the underlying slow computation — the fix only addresses the specific relay-transport failure mode the chapter describes, not every possible source of MCP latency.

**Cross-reference:** matches the chapter note's explicit framing that the relay complaint "is a property of running a remote MCP server with a relay in the path. It's not a property of MCP itself or of Claude Code."

Back to [[Chapter 10 - Memory at 2,000 Notes]]
