Back to [[Chapter 10 - Memory at 2,000 Notes]]

# Chapter 10 - Exercises - Answers

**1. Counting your vault and placing it on the tiers.**
Run `find . -name "*.md" | wc -l` from your vault root, or check Obsidian's file count in the vault statistics. If the count is under ~200, the chapter says tier one (grep, already built in Chapters 4-8) is sufficient and you can stop there. If it's near or past ~2,000, or if you're already experiencing the chapter's exit signal (queries returning dozens of marginal hits instead of a few obvious ones), it's time to run the tier-two build. There is no wrong answer here except skipping the measurement step — the chapter's whole point is that the decision should be based on an observed symptom (grep degrading), not a round number.

**2. One grep-better question, one embeddings-better question.**
Grep-better example: "find the note where I wrote the exact phrase 'net 30 terms'" — this is an exact-phrase lookup, and grep (or Claude reading file content directly) will find it precisely, while embeddings might surface topically similar contract notes without that exact phrase.
Embeddings-better example: "what did I conclude about whether to use Postgres or Mongo" when you never used those exact words together in one note, but discussed the tradeoff across three different daily notes using different phrasing each time — semantic similarity finds the conceptual cluster; grep on any single keyword would miss two of the three notes.

**3. The five-step build, explained simply, with the one step that trips people up.**
(1) Install Ollama — a program that runs AI models locally on your machine. (2) Tell Ollama to download a small "embedding" model (`nomic-embed-text`), which is the piece that turns your notes into comparable numeric representations of their meaning. (3) Before starting Ollama's server, tell your computer to allow Obsidian to talk to it — this is the `OLLAMA_ORIGINS` environment variable step, and it is the one step most setups get wrong, because the variable has to be set *before* the server starts, not after. If you start the server first, Obsidian's plugin gets silently rejected (a CORS error) and you have to quit Ollama, set the variable, and restart — a non-obvious debugging path for a first-timer. (4) Install the "Copilot for Obsidian" plugin from inside Obsidian's community plugin browser. (5) Tell the plugin which local model to use and let it index your vault.

**4. The cost of chasing bad secondhand advice (pick one).**
`--quantize` flag: a reader following a blog post that mentions `ollama pull <model> --quantize q4` would get a CLI error, because no such flag exists on `ollama pull`. They would eventually discover (via `ollama pull --help` or the official docs) that quantization is specified as part of the model tag itself (`ollama pull <model>:q4_K_M`), not as a flag — costing perhaps 15-30 minutes of confused troubleshooting and doc-reading, small but avoidable.
"omegamax mem": a reader trying to find this "product" based on a vague Reddit mention would search GitHub, npm, and general web search and find nothing concrete — because it doesn't exist. They would likely burn an hour or more before concluding it was a misremembering, unless they knew (as the chapter tells you directly) that the real candidates matching that description are mem0 and MemPalace.

**5. The counter-case for needing tier three.**
A realistic scenario: a founder or consultant running Claude Code as an active coding/ops agent across a vault of 6,000+ notes who wants Claude itself — mid-session, without the human switching to a separate Copilot panel — to autonomously decide when to search the vault and pull in a specific decision log while reasoning about a new problem. In that workflow, retrieval needs to be a callable tool inside the same agent loop, not a human-operated side panel; the chapter acknowledges this exact use case is a real reason to want tier three ("maybe you want Claude Code itself to call retrieval as a tool, not just have you query the Copilot panel separately"), even though it says most readers won't need it.

**6. A query embeddings alone would fail, and the right tool instead.**
Query: "Which of my project notes link back to the Acme decision log?" This is a structural / relationship question, not a content-similarity question — two notes can discuss completely different topics in completely different vocabulary while one explicitly links to the other via a wikilink. Embeddings index content meaning, not link structure, so they would likely miss or misrank the correct answer. The right tool is Obsidian's own wikilink graph (or the cross-linker subagent from Chapter 8), which directly tracks which notes link to which — exactly the structural information embeddings don't capture.

Back to [[Chapter 10 - Memory at 2,000 Notes]]
