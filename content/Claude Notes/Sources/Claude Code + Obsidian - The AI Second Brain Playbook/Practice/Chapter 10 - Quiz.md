Back to [[Chapter 10 - Memory at 2,000 Notes]]

# Chapter 10 - Quiz

No answers in this file. See [[Chapter 10 - Quiz - Answers]].

## Medium

**M1.** According to the chapter, roughly when does a vault cross the ~2,000-note threshold under typical regular use?
A. Around month three
B. Around month nine
C. Around month eighteen
D. Only once a reader manually archives old notes

**M2.** What does the chapter say replaces grep at tier two?
A. Grep is fully replaced by semantic search
B. Semantic search is added as a layer on top of grep, not a replacement
C. Grep is replaced by a custom MCP server
D. Grep is replaced by Dataview queries

**M3.** What two pieces of software make up the tier-two stack?
A. NotebookLM and Gemini
B. obsidian-copilot and Ollama
C. mem0 and MemPalace
D. qmd and brain-mcp

**M4.** What must happen before running `ollama serve` for the Obsidian plugin to connect successfully?
A. The Copilot plugin must already be indexing
B. The `OLLAMA_ORIGINS` environment variable must be set
C. Safe mode must be enabled in Obsidian
D. The vault must be under 200 notes

**M5.** Which embedding model does the chapter recommend starting with?
A. mxbai-embed-large
B. nomic-embed-text
C. text-embedding-3
D. all-MiniLM-L6

**M6.** Approximately how long does the full tier-two install take, including the model download?
A. About 2 minutes
B. About 20 minutes
C. About 2 hours
D. About a full day

**M7.** What is the chapter's stated exit signal for leaving tier one?
A. Reaching exactly 200 notes
B. A query that used to return a few relevant hits now returns many marginal ones
C. Installing Claude Code for the first time
D. The SessionStart hook failing to load CLAUDE.md

## Hard

**H1.** What is brain-mcp actually built to do, according to the chapter?
A. Vault-wide semantic retrieval over markdown notes
B. Search across Claude/ChatGPT/Cursor conversation logs
C. Serve as the official obsidian-copilot backend
D. Replace Ollama as a local model runtime

**H2.** Why does the chapter say a `--quantize` flag on `ollama pull` is a mistake to follow?
A. The flag exists but is deprecated
B. Quantization is a model tag applied when pulling by name, not a CLI flag
C. Quantized models can't be used with obsidian-copilot
D. The flag only works on Linux

**H3.** What does the chapter identify as the real cause of the "10s slowdown on MCP calls through Anthropic relay" complaint?
A. A bug in Claude Code's MCP client
B. Running a remote MCP server over HTTP/SSE through a relay, rather than local stdio
C. An overloaded Ollama embedding model
D. The vault exceeding 2,000 notes

**H4.** What does the chapter say is the actual limitation preventing a clean Obsidian-to-NotebookLM integration?
A. NotebookLM only accepts uploaded sources and cannot crawl folder structures
B. NotebookLM requires a paid Google Workspace plan
C. Obsidian blocks third-party uploads for security reasons
D. NotebookLM only supports PDF files, not markdown

**H5.** What two real products does the chapter name as the likely intended references behind the misremembered "omegamax mem"?
A. obsidian-copilot and Ollama
B. mem0 and MemPalace
C. brain-mcp and qmd
D. NotebookLM and Gemini

**H6.** Per the chapter, what is a documented limitation of embeddings even after a correct tier-two install?
A. They cannot index markdown files larger than 10KB
B. They are weak at exact-fact/exact-phrase retrieval and don't capture file-to-file relationships
C. They require a paid Ollama subscription
D. They only work with the mxbai-embed-large model

**H7.** What does the chapter recommend as the correct tool for finding which two notes link to each other?
A. Semantic embeddings
B. The wikilink graph / cross-linker subagent
C. A brain-mcp query
D. The `--quantize` flag

## Very Hard

**VH1.** The chapter frames the 200/2,000/2,000+ note thresholds in a specific way. Which statement best matches that framing?
A. They are hard limits enforced by Obsidian's file index
B. They are Claude Code configuration defaults
C. They are author-imposed heuristics that could be off by a factor of two depending on topic concentration
D. They are derived from a formal benchmark the author ran across many vaults

**VH2.** Why does the chapter consider tier three a "frontier" rather than a finished recipe, even though it names three concrete options (MemPalace, a qmd-based build, obsidian-copilot v3)?
A. None of the three options can run locally
B. None is described as yet production-grade and ready for a typical reader
C. All three require a paid API key
D. All three are abandoned projects with no active development

**VH3.** What is the precise architectural reason local stdio MCP transport avoids the relay latency problem that HTTP/SSE transport can hit?
A. Stdio compresses data before sending it
B. Stdio is a local process talking directly over a pipe, with no network hop through Anthropic's relay infrastructure
C. Stdio servers run on a different, faster model
D. Stdio automatically caches all previous responses

**VH4.** The chapter distinguishes what embeddings capture from what the wikilink graph captures. Which statement best represents that distinction?
A. Embeddings capture structure; the graph captures content
B. Embeddings capture content/meaning; the graph captures relationships between files
C. Both capture exactly the same information, just with different UIs
D. Neither captures anything useful past 2,000 notes

**VH5.** A reader is at 6,500 notes, has tier two installed and working, and wants Claude Code itself (not a human operator) to decide when to search the vault mid-session. Based on the chapter's own stated exception, what does this scenario justify considering?
A. Staying at tier one and ignoring tier two entirely
B. Tier three, since this matches the chapter's own example of a legitimate reason to want it
C. Disabling embeddings and relying solely on grep
D. Switching to NotebookLM as a drop-in replacement

**VH6.** What is the chapter's stated reasoning for why grep's failure mode at scale (many marginal hits) is predictable rather than a tooling bug?
A. Grep is poorly implemented in Claude Code
B. Exact-match search naturally returns more candidate matches as a topically dense corpus grows, with no way to rank by meaning
C. Grep only searches filenames, never content
D. Grep has a hard-coded 30-result limit that triggers the complaint

Back to [[Chapter 10 - Memory at 2,000 Notes]]
