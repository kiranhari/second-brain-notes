# Ch10 Checkpoint — verifying the semantic search layer

From [[Chapter 10 - Memory at 2,000 Notes]], Tier Two build step.

Run these two tests inside the Obsidian Copilot panel after `setup.sh` and the
manual plugin steps are complete and indexing has finished (progress bar in
the plugin settings reaches 100%).

## Test 1 — positive: a concept query with no exact keyword match

Query: `what did I decide about pricing last quarter`

Pass condition: the plugin returns the relevant decision-log file even though
the phrase "pricing last quarter" does not appear verbatim anywhere in the
vault. This proves semantic (topical) similarity is doing the matching, not
keyword overlap.

Fail condition: nothing returned, or irrelevant files returned. If this
happens, check (a) the index actually finished, and (b) the embedding model
is correctly selected under Settings -> Copilot for Obsidian.

## Test 2 — negative control: a deliberately unrelated query

Query: `banana ice cream recipe`

Pass condition: the plugin returns nothing, or only marginal matches with low
confidence scores. This confirms the plugin is not hallucinating relevance
for queries that have no real semantic match in the vault.

Fail condition: the plugin confidently returns unrelated notes as if they
were relevant — a sign the embedding model or index is misconfigured.

## Deliverable

A working semantic search layer connected to your vault, with at least one
concept query (Test 1) returning the right note via similarity rather than
keyword match, and Test 2 showing it isn't just returning everything.
