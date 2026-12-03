Back to [[Chapter 10 - Memory at 2,000 Notes]]

# Chapter 10 - Quiz - Answers

## Medium

**M1. Answer: B — Around month nine.**
The chapter states the vault crosses ~2,000 notes "around month nine," with earlier or later possible depending on output rate or archiving habits. (A) is too early, (C) is too late and not stated, (D) wrongly makes the threshold conditional on a specific behavior rather than general usage volume.

**M2. Answer: B — Semantic search is added as a layer on top of grep, not a replacement.**
The chapter explicitly says tier two "adds semantic search. Not as a replacement for grep but as a layer on top." (A) and (C) wrongly claim grep is removed entirely; (D) introduces Dataview, which the chapter never names as a grep replacement.

**M3. Answer: B — obsidian-copilot and Ollama.**
These are the two named tier-two tools. (A) is the NotebookLM tangent, a separate non-integration topic. (C) are tier-three memory products. (D) mixes a tier-three search tool (qmd) with an unrelated conversation-log tool (brain-mcp).

**M4. Answer: B — The `OLLAMA_ORIGINS` environment variable must be set.**
The chapter calls this "the gotcha that trips most first-time setups" — the variable must be set before `ollama serve` starts. (A) reverses cause and effect (indexing happens after connection, not before). (C) is the opposite of correct — safe mode must be off. (D) is irrelevant; tier two is for vaults past tier one's range.

**M5. Answer: B — nomic-embed-text.**
The chapter recommends starting with nomic-embed-text and switching to mxbai-embed-large (A) only if results aren't precise enough. (C) and (D) are not named anywhere in the chapter.

**M6. Answer: B — About 20 minutes.**
Stated directly: "The total install time is about twenty minutes, including the embedding model download." (A) is far too short for a model download; (C) and (D) are far too long for what the chapter describes as a lightweight local setup.

**M7. Answer: B — A query that used to return a few relevant hits now returns many marginal ones.**
This is the chapter's own stated exit signal: "You've crossed it when a query that used to return three relevant hits now returns thirty marginal ones and you stop trusting the result without manual verification." (A) treats a heuristic as a hard number, which the chapter explicitly warns against. (C) and (D) describe unrelated events.

## Hard

**H1. Answer: B — Search across Claude/ChatGPT/Cursor conversation logs.**
The chapter is explicit that despite its name, brain-mcp "is a conversation-history search system," not vault retrieval. (A) is the misconception the chapter is correcting. (C) and (D) are not claimed anywhere in the text.

**H2. Answer: B — Quantization is a model tag applied when pulling by name, not a CLI flag.**
Directly stated: "Quantization is a model tag, not a CLI flag. If you want a quantized variant of a model, you pull it by name (ollama pull <model>:q4_K_M), not via a flag." (A) is false — the flag never existed, not merely deprecated. (C) and (D) are fabricated constraints not mentioned in the chapter.

**H3. Answer: B — Running a remote MCP server over HTTP/SSE through a relay, rather than local stdio.**
The chapter attributes the 10-second lag to "running a remote MCP server (HTTP or SSE transport)" whose traffic flows "through Anthropic's relay infrastructure to reach a remote server." (A) misattributes the cause to a client bug. (C) and (D) are unrelated to the quoted complaint, which is specifically about MCP transport.

**H4. Answer: A — NotebookLM only accepts uploaded sources and cannot crawl folder structures.**
Stated plainly: "NotebookLM does not read folder structures. NotebookLM accepts uploaded sources... There is no 'point NotebookLM at this folder and let it crawl' mode." (B), (C), and (D) are not claims made anywhere in the chapter.

**H5. Answer: B — mem0 and MemPalace.**
The chapter names these as "the two real long-term memory products that fit the question's shape" behind the misremembered "omegamax mem." (A) are tier-two tools, unrelated to the memory-product mixup. (C) and (D) name tools discussed elsewhere in the chapter but not as the answer to this specific confusion.

**H6. Answer: B — They are weak at exact-fact/exact-phrase retrieval and don't capture file-to-file relationships.**
Both limits are stated directly: embeddings "are not good at exact-fact retrieval," and separately, "embeddings index the contents of files, not the relationships between files." (A), (C), and (D) are not claims the chapter makes.

**H7. Answer: B — The wikilink graph / cross-linker subagent.**
The chapter says that for relationship questions, "the wikilink graph... and the cross-linker subagent (Chapter 8) are the better tools." (A) is the opposite of correct — embeddings are the thing that fails at this. (C) and (D) are unrelated tools/concepts from the chapter.

## Very Hard

**VH1. Answer: C — They are author-imposed heuristics that could be off by a factor of two depending on topic concentration.**
Stated directly: "The thresholds in this book... are author-imposed heuristics, not Claude Code or Obsidian conventions... Your numbers might be off by a factor of two in either direction." (A) and (B) wrongly attach the thresholds to tool-enforced limits. (D) invents a formal benchmarking process never described in the text.

**VH2. Answer: B — None is described as yet production-grade and ready for a typical reader.**
The chapter's own framing: "None of these is yet 'production-grade and ready' for the typical reader." (A) is false — all three are described as running or buildable locally or as real projects. (C) and (D) are not claims made in the text; MemPalace in particular is described as actively developed with tens of thousands of stars.

**VH3. Answer: B — Stdio is a local process talking directly over a pipe, with no network hop through Anthropic's relay infrastructure.**
Directly stated: "Local stdio MCP servers don't go through any relay because the server is a local process talking to Claude Code over the stdio pipe. There's no network hop." (A), (C), and (D) describe mechanisms the chapter never mentions.

**VH4. Answer: B — Embeddings capture content/meaning; the graph captures relationships between files.**
Directly stated: "Embeddings tell you about content; graphs tell you about structure." (A) reverses the correct mapping. (C) and (D) contradict the chapter's explicit point that these are different, complementary tools.

**VH5. Answer: B — Tier three, since this matches the chapter's own example of a legitimate reason to want it.**
The chapter gives this almost verbatim as a reason to consider tier three: "Maybe you want Claude Code itself to call retrieval as a tool, not just have you query the Copilot panel separately." (A) and (C) wrongly suggest abandoning working infrastructure. (D) misapplies NotebookLM, which the chapter explicitly says is not an integration/replacement for vault retrieval.

**VH6. Answer: B — Exact-match search naturally returns more candidate matches as a topically dense corpus grows, with no way to rank by meaning.**
This follows directly from the chapter's description of grep's failure mode (thirty hits, "none of them obviously the right one") as a consequence of scale on an exact-match tool, not a defect. (A), (C), and (D) invent mechanisms (implementation bugs, filename-only search, a hard-coded limit) that the chapter never states.

Back to [[Chapter 10 - Memory at 2,000 Notes]]
