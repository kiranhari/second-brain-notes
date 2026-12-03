---
title: "Chapter 10 — Memory at 2,000 Notes"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: 10
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Chapter 10 — Memory at 2,000 Notes

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Chapter 10: "Memory at 2,000 Notes." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> Vault retrieval is three different problems at three different scales — grep under 200 notes, local semantic search (obsidian-copilot + Ollama) in the 200-to-2,000+ range where most readers will live for years, and a sketched-but-not-yet-practical custom MCP server beyond that — and the fix that works at one scale becomes a liability at another.

## Why this matters

Every vault-building book eventually has to answer "what happens when this actually gets big." This chapter is the honest answer for the retrieval side of that question. It names a real threshold (around 2,000 notes, around month nine of steady use), explains precisely why the tier-one setup from earlier chapters stops working at that threshold, and gives a fully-specified, installable fix for the tier most readers will actually need. It also does something rarer in this genre: it names two real pieces of open-source software with exact identifiers (repo owner, star count, license) rather than vague gestures at "set up a vector database," and it actively corrects misinformation circulating in the wild (a nonexistent CLI flag, a misnamed product, a misunderstood MCP project) so the reader doesn't waste hours chasing dead ends.

## Direct quotes from the source

> [!quote] On the threshold itself
> "The vault crosses two thousand notes around month nine. Maybe earlier if your daily output is high, maybe later if you archive aggressively. The number isn't the point; the threshold is. Below it, grep finds anything you ask for in the time it takes you to type the question. Above it, grep starts returning thirty hits per query, none of them obviously the right one."

> [!quote] On the reframe
> "The reframe matters: the memory problem is not one problem. It's three problems at three different scales, and the answer that works at one scale becomes a liability at another."

> [!quote] On the honesty of the thresholds
> "The thresholds in this book — 200 notes for tier one, 2,000 for tier two, 2,000+ for tier three — are author-imposed heuristics, not Claude Code or Obsidian conventions. They map to my experience and to the experience of people I've watched run similar setups. Your numbers might be off by a factor of two in either direction depending on how concentrated your topics are."

> [!quote] On what embeddings can't do
> "Embeddings are good at semantic recall: finding notes that talk about a concept even when the keywords don't match. They are not good at exact-fact retrieval."

> [!quote] On the no-flag gotcha
> "A specific note about the install path: do not invent flags for ollama pull. There is no --quantize flag; the docs are clear about this. Quantization is a model tag, not a CLI flag."

## The chapter in full (so you never need to go back to the source)

**The threshold and the reframe.** The vault crosses roughly 2,000 notes around month nine of regular use (earlier with high daily output, later with aggressive archiving). Below that line, grep — Claude reading file paths and content patterns directly off the file system — is fast and precise: a query like "the Acme client decision log" returns exactly one file, and "what I decided about pricing" returns maybe four hits, three of them obviously right. Above the line, the same kind of query starts returning thirty marginal hits with none obviously correct, and the reader stops trusting results without manual verification. The chapter's central reframe: this is not one retrieval problem that gets harder with scale. It is three distinct problems that live at three distinct scales, and the tool that is correct at one scale is a liability at another (grep's "return everything that matches" becomes a liability once match volume outpaces precision).

**The reconstruction tax (why this isn't just about vault size).** Two real Reddit quotes anchor the human cost. u/kyletraz, on the "gawein" thread, wrote: "Every new session, I'd spend the first few exchanges reconstructing what I was building, what decisions I'd made, and what was still broken." A different user on r/ClaudeAI wrote: "Starting a new session and having to re-explain everything. What I'm working on, what I decided last week, why I chose Postgres over Mongo, the architectural tradeoffs I'd already reasoned through. Every single time." Both describe paying a "reconstruction tax" at the start of every session. Chapter 6 (hooks) solved the small-vault version: a SessionStart hook reads CLAUDE.md plus the active project file, and that's enough context as long as it fits in one or two files. Past 2,000 notes, the relevant context for a question like "what was I deciding last quarter about pricing" is spread across decision logs, daily notes, and meeting transcripts that no single hook-loaded file can enumerate. CLAUDE.md cannot list every decision file across two years of vault history. Something has to retrieve the right slice on demand — this is the architectural gap tiers two and three exist to close.

**Tier One: Grep (under ~200 notes).** No embedding layer, no vector database, no MCP server. The SessionStart hook loads CLAUDE.md and the active project file; Claude reads vault file paths as primary context, greps by filename and content pattern, and reads matching files into the conversation. This is exactly the setup built in Chapters 4 through 8 (the vault, CLAUDE.md, five hooks, five skills, three subagents) — nothing additional to install. It works because a 200-note vault has small enough surface area that exact match is usually what you want. If a vault will stay small indefinitely (single-project use, naturally low volume), the chapter says explicitly: skip the rest of the chapter and revisit it if the threshold is crossed. The tier-one exit signal: a query that used to return three relevant hits now returns thirty marginal ones and the reader stops trusting the result without manually checking.

**Tier Two: Local embeddings via obsidian-copilot + Ollama (the chapter's main build).** This adds semantic search as a layer on top of grep, not a replacement — for when the keyword you remember isn't actually the word you wrote. The stack is two pieces of open-source software, both running entirely on the local machine (no data leaves it): obsidian-copilot (plugin by logancyang, github.com/logancyang/obsidian-copilot, 6,786 GitHub stars at time of writing, AGPL-3.0 license) and Ollama (local model runtime). Total install time is about twenty minutes including the embedding model download. The five build steps:

1. **Install Ollama.** macOS/Windows: download the installer from ollama.com. Linux: `curl -fsSL https://ollama.com/install.sh | sh`.
2. **Pull an embedding model.** `ollama pull nomic-embed-text` — small, fast, handles markdown well. Alternative: `ollama pull mxbai-embed-large` — slower, but produces better vector-search embeddings per the obsidian-copilot docs. Recommendation: start with nomic-embed-text, switch to mxbai-embed-large only if results aren't precise enough.
3. **Set the CORS origin before starting the server** — the most common first-time trip-up. `export OLLAMA_ORIGINS="app://obsidian.md*"` must run BEFORE `ollama serve`, or Obsidian's plugin cannot connect. If `ollama serve` was already started, it must be quit, the variable set, then restarted — setting the variable after the server is already running has no effect.
4. **Install the plugin.** In Obsidian: Settings → Community plugins → Browse → search "Copilot for Obsidian" → Install → Enable. Safe mode must be off (Obsidian shows a generic third-party warning regardless of quality).
5. **Configure the embedding provider.** Settings → Copilot for Obsidian → Add Custom Model → enter the model name (nomic-embed-text or mxbai-embed-large) → select "ollama" as provider → Save. The plugin then connects to the local Ollama server and begins indexing.

Indexing time: roughly ten minutes for a 1,000-note vault, roughly twenty minutes for a 2,000-note vault. After indexing completes, semantic search is real-time — type a concept query into the Copilot panel and get the most relevant notes by similarity.

**A documented flag error to avoid.** `ollama pull` has no `--quantize` flag. Quantization is a model tag, not a CLI flag — a quantized variant is pulled by name, e.g. `ollama pull <model>:q4_K_M`. The chapter flags this explicitly because blog posts citing a `--quantize` flag exist (the authors guessed wrong), and following them produces an error.

**The chapter's BUILD STEP, CHECKPOINT, and DELIVERABLE** (verbatim structure): the build is the five steps above. The checkpoint is two tests run in the Copilot panel: (1) a concept query with no exact keyword match in the vault (the book's example: "what did I decide about pricing last quarter" against decision logs where that phrase doesn't appear verbatim) — pass condition is the plugin returning the correct file via similarity; (2) a deliberately nonsensical query ("banana ice cream recipe") that should return nothing or only low-confidence marginal matches, confirming the plugin isn't hallucinating relevance. The deliverable is a working semantic layer with at least one concept query proven to work via similarity rather than keyword match.

**Tier Three: a custom MCP server (sketched, not built).** For vaults that outgrow even the Copilot panel — the chapter's example is five thousand notes, or wanting Claude Code itself to call retrieval as a tool rather than the human querying a separate panel. The answer at this tier is a custom MCP (Model Context Protocol) server exposing vault retrieval as a callable tool. The chapter is explicit that this tier is a frontier, not a finished recipe, and corrects a specific point of confusion first: there is a real GitHub project called brain-mcp (mordechaipotash/brain-mcp, 43 stars, MIT) whose name suggests vault retrieval, but it is actually a conversation-history search system for Claude/ChatGPT/Cursor logs — a different and unrelated problem. For actual vault retrieval as an MCP server, the realistic options as of the chapter's writing are: (1) MemPalace (github.com/MemPalace/mempalace, 49,660 stars, MIT) — a broader memory system that can be configured for vault retrieval, but heavyweight; (2) a small custom MCP server built around Karpathy's recommended `qmd` tool — a local hybrid BM25/vector search tool for markdown files, mentioned in his LLM Wiki gist — wrapped with a `vault_search` tool; (3) waiting for obsidian-copilot v3, whose roadmap mentions MCP support. None is "production-grade and ready" for the typical reader today; most readers will never need to leave tier two. The sketch of what tier three looks like: a stdio MCP server exposing one tool, `vault_search`, taking a natural-language query and returning ranked file paths plus snippet excerpts, using hybrid ranking (BM25 for keyword precision, vector similarity for semantic recall) with an optional LLM re-ranker on top — which is what `qmd` already does at the CLI level, wrapping it as MCP being "a small additional step." Configuration command given: `claude mcp add --transport stdio vault-search -- /path/to/server`.

**The MCP relay performance question.** A real Reddit post titled "10s slowdown on MCP calls through Anthropic relay" described a user running a remote MCP server (HTTP or SSE transport) seeing ten-second tool-call latency — a known failure shape when MCP traffic routes through Anthropic's relay infrastructure to reach a remote server. The fix: run local stdio servers. A local stdio MCP server is a local process talking to Claude Code over the stdio pipe directly — no network hop, so latency is only whatever the server itself takes. Canonical command: `claude mcp add --transport stdio <name> -- <command> [args...]`. For vault retrieval specifically, local stdio is unambiguously correct — the vault lives on the laptop, so running the retrieval server elsewhere is architecturally pointless. The chapter is careful to frame this as a property of a specific setup choice (remote server + relay), not a flaw in MCP or Claude Code generally: pick the transport that matches where the data lives, and the latency problem disappears.

**NotebookLM is not an integration.** A real r/ObsidianMD post ("Obsidian to NotebookLM: Clean Integration Without Destroying Vault Structure?") asked how to feed an Obsidian vault into Google's NotebookLM (a separate, Gemini-powered product built around uploaded sources) without breaking vault organization. The honest answer: there is no such integration. NotebookLM does not read folder structures — it only accepts uploaded sources (PDFs, websites, YouTube videos, audio files, Google Docs) into a notebook; there is no "point it at a folder and crawl" mode. The real option: copy or export specific markdown files into a NotebookLM notebook as a parallel reader, not a replacement for the vault's own retrieval layer. Some readers script a periodic copy from `projects/<topic>/` into a NotebookLM-watched directory, then upload manually via the web interface — manual file-shuffling, not integration magic.

**"omegamax mem" is not a real product.** A r/ClaudeAI post asked about "Claude with omegamax mem with obsidian integration" and sat unanswered for seven days — because no product by that name exists. The chapter identifies the two real long-term-memory products that plausibly match what the poster was trying to recall: mem0 (mem0ai/mem0 on GitHub) and MemPalace (MemPalace/mempalace, 49.7K stars, MIT). Both are real and actively developed; neither is yet production-grade for vault-scale Obsidian retrieval specifically (they are stronger at conversation memory than file-tree memory). The chapter's point: knowing the real names avoids wasting hours chasing a name that was mis-typed or mis-remembered.

**What embeddings won't solve.** Two explicit limits. First: embeddings are strong at semantic recall (finding notes about a concept even without keyword overlap) but weak at exact-fact or exact-phrase retrieval — "what was the dollar amount in the Acme contract" will be found by embeddings, but "what was the exact phrase Priya used about the deadline" might be missed in favor of a topically-similar but wrong note. Grep remains the right tool for exact-phrase retrieval; the Copilot panel exposes both modes, and the recommended practice is running both depending on the question shape. Second: embeddings index file contents, not the relationships between files — if the reasoning depends on which two notes link to each other, the wikilink graph (rendered natively by Obsidian) and the cross-linker subagent (Chapter 8) are the correct tools instead. The chapter's framing: embeddings tell you about content, graphs tell you about structure, and the full vault setup across these chapters gives the reader all three tools, used for the question each is suited to.

**Where the book goes next.** Chapter 11 pivots from the retrieval/architecture question to the maintenance question: what happens when the vault is two years old, has four thousand notes, and starts breaking in ordinary, unglamorous ways — a discipline problem rather than an architecture problem.

## Core concepts (quick-scan version)

| Tier | Scale (author heuristic) | Mechanism | Setup cost | Status in chapter |
|---|---|---|---|---|
| One | Under ~200 notes | Grep via Claude reading file paths/content directly | Zero — already built in Ch. 4-8 | Fully working, nothing to add |
| Two | ~200 to 2,000+ notes | Local semantic embeddings: obsidian-copilot plugin + Ollama | ~20 minutes, 5 steps | Fully built in this chapter |
| Three | Past tier two (chapter's example: ~5,000 notes) | Custom MCP server exposing a `vault_search` tool (hybrid BM25 + vector, e.g. via `qmd`) | Frontier — no production-ready off-the-shelf option yet | Sketched only, explicitly not built |

| Number / fact | Value |
|---|---|
| Vault size at threshold crossing | ~2,000 notes, ~month 9 of regular use |
| Tier-one ceiling (author heuristic) | ~200 notes |
| Indexing time, 1,000-note vault | ~10 minutes |
| Indexing time, 2,000-note vault | ~20 minutes |
| obsidian-copilot GitHub stats | 6,786 stars, AGPL-3.0, by logancyang |
| brain-mcp GitHub stats | 43 stars, MIT (conversation-log search, NOT vault retrieval) |
| MemPalace GitHub stats | 49,660 stars, MIT |
| Total tier-two install time | ~20 minutes including model download |
| Embedding models named | nomic-embed-text (fast default), mxbai-embed-large (slower, more precise) |
| CORS env var | `OLLAMA_ORIGINS="app://obsidian.md*"` (must be set before `ollama serve`) |
| Nonexistent flag to avoid | `--quantize` on `ollama pull` (quantization is a model tag, e.g. `:q4_K_M`) |
| MCP transport recommendation for local data | stdio (`claude mcp add --transport stdio <name> -- <command>`) |
| Real Reddit pain point | "10s slowdown on MCP calls through Anthropic relay" — remote/relay transport issue, not an MCP/Claude Code flaw |
| Misnamed/nonexistent product | "omegamax mem" — real alternatives are mem0 and MemPalace |
| NotebookLM vault integration | Does not exist; NotebookLM only ingests uploaded sources, no folder crawling |
| What embeddings are weak at | Exact-fact/exact-phrase retrieval, and file-to-file relationships (use grep and the wikilink graph/cross-linker subagent instead) |

## Explain it simply (the Feynman test)

Picture a home bookshelf with thirty books. You know every book by sight and by spine color — "the blue one, third shelf" finds it instantly. That's a small vault: you (or Claude, grepping) can just look.

Now picture a library with two thousand books. Walking the shelves looking for "the blue one" stops working — there are a hundred blue books, and none of them jump out as the right one. That's crossing the threshold. The library's answer isn't to hire someone to walk faster; it's to build a catalog system — a card catalog, organized not by what a book looks like but by what it's about, so "books about 19th-century trade routes" returns the right handful even if you can't remember a single title.

That catalog system is tier two: local embeddings. Instead of matching the exact words you typed, it matches the meaning. You ask "what did I decide about pricing," and even if you never typed those exact words into any note, it finds the note where you actually discussed raising prices — because it's indexed by topic, not by spelling.

But a catalog has a blind spot too: if you need the exact sentence on page 212 where a specific number was written, the catalog can point you to the right book, but it can't quote the sentence for you — you (or a direct keyword search) still have to go look. That's why the chapter keeps both tools: the catalog (embeddings) for "find me the right book," and direct lookup (grep) for "find me the exact line."

Tier three — a dedicated MCP server — is the library eventually hiring a reference librarian who can fetch things on command without you leaving your desk. The chapter's honest point is that this librarian doesn't fully exist yet, off the shelf, for a personal vault. Most readers will be perfectly served by the catalog system for years.

## First-principles breakdown

**Central claim:** retrieval is not one problem that scales smoothly; it is three qualitatively different problems, each requiring a different tool, and a tool correct at one scale becomes actively misleading at another.

**Ground truths underneath that claim:**
1. *Context windows are finite.* No matter how large, a model's working context cannot hold every file in an arbitrarily large vault plus the conversation itself — something must decide which slice of the vault enters context for a given question. (This is empirically grounded: it's a hard architectural constraint of transformer context windows, not a design opinion.)
2. *Exact match and semantic match are different operations.* Grep matches literal substrings; embeddings match proximity in a learned vector space representing meaning. Neither subsumes the other — a vault can contain the right *fact* without the right *keyword*, and can contain the right *keyword* in the wrong file. (Empirically grounded — this is how both technologies work by construction.)
3. *Precision degrades as corpus size grows, for any fixed matching strategy, once the corpus contains enough near-duplicate or topically-overlapping matches.* Grep's thirty-marginal-hits failure mode at scale is a direct, predictable consequence of exact-match search over a large, topically dense corpus — this is why the "same tool, more scale" strategy breaks. (Empirically grounded in information retrieval generally, and specifically reported in the chapter as an observed experience.)
4. *The specific thresholds (200, 2,000, 2,000+) are anecdotal, not derived.* The chapter says this outright: these are the author's own heuristics based on personal and observed experience, explicitly not a Claude Code or Obsidian convention, and could be off by 2x depending on topic concentration. Treat them as a mental model for *when to reassess*, not a trigger to act on a specific day.

**Rebuilt in plain language:** as a personal knowledge base grows, the method you use to find things has to change — not because the old method got worse, but because the nature of the problem changed underneath it. Small collections favor exact lookup. Larger collections favor topical/semantic lookup layered on top of exact lookup. Very large or agent-driven use cases favor retrieval exposed as a callable tool rather than a human-operated search panel — but that layer is still maturing and isn't a turnkey product yet for personal vaults.

**Boundary conditions — where each technique starts/stops mattering:**
- Grep alone stops being sufficient once a representative query starts returning many plausible-looking hits with no clear winner (the chapter's own exit signal, independent of a literal note count).
- Local embeddings (tier two) become worth the ~20-minute setup cost once that grep failure starts happening regularly — it is additive, not a replacement, so there is little downside to adding it earlier than strictly necessary.
- Tier three (custom MCP server) is explicitly *not* yet a boundary most readers should plan to cross — the chapter frames it as unready infrastructure, a frontier for a small population, not a next rung on a normal ladder.
- Embeddings stop being useful the moment the question is about an exact phrase/number or about file-to-file structural relationships — these are hard boundaries of the technique, not tuning problems, and grep/the wikilink graph are the correct tools regardless of vault size.

## Visual representation

No genuine embedded figure exists for this chapter: the source material available for this note is extracted plain text from the chapter's pages (127-138), not the original PDF, so there was no image layer to inspect with `pypdf`/`pdfplumber`. This section is the Mermaid recreation only.

```mermaid
flowchart TD
    A["Vault size: under ~200 notes"] -->|"grep is fast + exact"| B["Tier One: Grep\n(already built, Ch. 4-8)"]
    B -->|"Exit signal: 3 good hits\nbecomes 30 marginal hits"| C["Vault size: ~200 to 2,000+ notes\n(threshold ~month 9)"]
    C -->|"Add semantic layer\n(doesn't replace grep)"| D["Tier Two: obsidian-copilot + Ollama\nlocal embeddings, ~20 min setup"]
    D -->|"Still exact-fact blind,\nstill structure-blind"| E["Use grep for exact phrases\nUse wikilink graph / cross-linker\nfor file relationships"]
    D -->|"Vault keeps growing\n(chapter's example: ~5,000 notes)\nor want Claude to call retrieval itself"| F["Tier Three: Custom MCP server\n'vault_search' tool, hybrid BM25+vector"]
    F -->|"Status: sketched only"| G["No production-ready option yet\n(MemPalace = heavyweight,\nqmd = DIY wrap,\ncopilot v3 = roadmap only)"]
```

## Worked example — built directly in your vault

The chapter's concrete, buildable technique is the Tier Two install (obsidian-copilot + Ollama). It has been built for real at `../Examples/Ch10-Semantic-Search-Setup/`:

- `setup.sh` — automates the scriptable parts of the five build steps: checks for an Ollama install, pulls the embedding model (`nomic-embed-text` by default, or pass `mxbai-embed-large` as an argument), and prints the exact `OLLAMA_ORIGINS` + `ollama serve` sequence plus the manual Obsidian plugin steps (plugin install and model configuration are UI-only — Obsidian has no CLI for plugin install, so those steps are printed as instructions, not automated).
- `CHECKPOINT.md` — the chapter's two verification queries (the positive concept-query test and the "banana ice cream recipe" negative control) written up as a runnable checklist against the Copilot panel, plus the pass/fail conditions for each.

Tier three (the custom MCP server) is explicitly a sketch in the source chapter, not a built recipe — the chapter names the pieces (`qmd`, a `vault_search` tool, `claude mcp add --transport stdio`) but does not give install steps, and says outright that no option is yet production-ready for a typical reader. Building a working tier-three server was therefore out of scope here, matching the chapter's own stated scope.

## Real-world implementation guide

1. **Measure where you actually are.** Count your vault's notes (Obsidian's file count is visible in the vault's status bar, or run `find . -name "*.md" | wc -l` from the vault root). Compare against the chapter's heuristics (~200 = tier one is fine, ~2,000 = reassess, well past 2,000 = consider tier three only if tier two is visibly failing).
2. **Run the chapter's own exit test.** Ask Claude Code (or grep manually) a question you'd normally ask about your vault. If you get a small number of obviously-correct hits, you're still fine at tier one. If you get a wall of marginal hits you have to manually sort through, you've crossed the threshold.
3. **If you've crossed it, install Tier Two using the build in this vault.** Run `../Examples/Ch10-Semantic-Search-Setup/setup.sh` (or its manual equivalent) exactly as specified: install Ollama, pull `nomic-embed-text`, set `OLLAMA_ORIGINS` before `ollama serve`, install and configure the Copilot for Obsidian plugin.
4. **Verify it actually works before trusting it.** Run both checkpoint tests from `CHECKPOINT.md` — a real concept query with no keyword overlap, and a nonsense query that should return nothing. Don't skip the negative control; a tool that "finds something" for every query, including nonsense, is unreliable even when it looks confident.
5. **Keep grep in your toolkit even after adding embeddings.** For exact phrases, dollar amounts, or specific wording, keep using direct search — the chapter is explicit that embeddings are not a replacement for exact-match retrieval, only a complement to it.
6. **Don't chase Tier Three prematurely.** Unless you are well beyond 2,000 notes and have already confirmed tier two is failing you specifically (not just "it would be cool to have Claude call search directly"), the chapter's own assessment is that no current tier-three option is production-ready for a typical personal vault. Revisit this periodically rather than building bespoke infrastructure now.

**Checklist:**
- [ ] Counted actual vault note count and compared to the ~200 / ~2,000 heuristics
- [ ] Ran the "3 good hits vs. 30 marginal hits" exit test on a real recent question
- [ ] If past the threshold: installed Ollama, pulled an embedding model, set `OLLAMA_ORIGINS` before `ollama serve`
- [ ] Installed and configured the Copilot for Obsidian plugin, let indexing finish
- [ ] Ran both checkpoint queries (positive concept match, negative "banana ice cream" control) and confirmed pass conditions
- [ ] Confirmed you're still using grep/exact search for exact phrases and the wikilink graph for structural questions, not relying on embeddings alone

## What the source doesn't tell you — community perspective (web research, 2026)

Three areas of 2026 community/current data worth layering on top of the chapter's 2026-era numbers:

- **Claude Code's actual context window in 2026 is larger than the chapter's framing assumes by default.** Current-generation models (Sonnet 5 and later, Haiku 5.5, Opus 4.6 and later, Sonnet 4.6 — per Fastio's Claude Code context-window guide) support a 1,000,000-token context window, not the older 200K baseline; older models like Sonnet 4.5/4 remain at 200K, and Anthropic is retiring the 1M beta for those older models on April 30, 2026. Anthropic also removed the long-context pricing premium in March 2026, per the same source. This doesn't eliminate the chapter's core argument (a vault's *total* content still vastly exceeds even a 1M-token window once it reaches thousands of notes with full history), but it does mean the practical threshold where "just read everything" stops working is higher than it would have been on a 200K-token model. Claude Code also enforces per-call guards regardless of total window size: a single Read call returns at most 25,000 tokens by default, and whole-file reads over 256KB are refused unless `allow_large` is explicitly set — reinforcing the chapter's point that *something* has to pre-select the relevant slice rather than relying on dumping files into context. (Source: [Claude Code Context Window Limit: Memory and Compaction Guide — Fastio](https://fast.io/resources/claude-code-context-window-limit/))
- **Obsidian community reports in 2026 nuance the "2,000 notes" framing: it's less about note count than about file count and attachments.** Multiple Obsidian Forum threads converge on the same finding — plain markdown notes alone rarely cause slowdown (one user reports ~4,000 notes and ~600 images with no slowdown), but Obsidian loads metadata for every file into an in-memory index at startup, so vaults with very large file counts (one documented case: 120,000+ files) or large binary attachments (images, PDFs, audio) are the actual performance culprits, not note count per se. Community-suggested fixes: move large binary attachments outside the vault folder, audit/disable unnecessary community plugins (one case study found plugin loading alone added ~4.2 of a ~10.3 second startup time), and avoid Dataview queries that render very large result sets. (Sources: [Performance on large vaults — Obsidian Forum](https://forum.obsidian.md/t/performance-on-large-vaults/114864); [The real reason why "Obsidian is slow" was the number of files — note.com](https://note.com/biomatter/n/n1bd56290a730?hl=en))
- **For vector/RAG search over large personal markdown collections, the ecosystem in 2026 has converged around a small set of named tools that match what the chapter sketches for tier three.** obsidian-copilot itself (logancyang/obsidian-copilot) now documents local embeddings via Ollama (v0.1.26+) directly, including `nomic-embed-text`, confirming the chapter's setup is the currently-supported path, not a workaround. Separately, Andrej Karpathy's "LLM Wiki" gist — the same `qmd` tool the chapter cites for tier three — describes `qmd` as a local hybrid BM25 + vector search engine for markdown with an LLM re-ranker, runnable fully on-device with no cloud calls, and notes it ships with both a CLI and an MCP server already, built by Tobi Lütke (Shopify's CEO). This suggests tier three is closer to buildable than the chapter's "frontier" framing implies as of late 2026 — worth revisiting if a reader is seriously past tier two. (Sources: [logancyang/obsidian-copilot — local_copilot.md](https://github.com/logancyang/obsidian-copilot/blob/master/local_copilot.md); [karpathy/llm-wiki.md gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f))

## Deeper commentary — how this applies to your setup specifically

No specific user project or vault context was provided for this note, so this section stays deliberately general — written for the generic persona of a knowledge worker or builder using Claude Code day to day, rather than tailored to a named project.

For that persona, the most actionable part of this chapter is the explicit permission to *not* build tier three. A natural instinct for a technically-inclined reader is to treat "custom MCP server" as the sophisticated, inevitable endpoint and to start building toward it early. The chapter pushes back on that instinct directly: most readers will never need to leave tier two, and the honest state of tier-three tooling in the chapter's own account is "not yet production-grade." The practical move for a day-to-day Claude Code user is to treat the ~2,000-note threshold as a trigger to run the five-step tier-two install once, verify it with the two checkpoint queries, and then stop thinking about retrieval architecture until a specific, felt failure (not a vague itch for more sophistication) justifies revisiting it. The chapter's broader discipline — naming real GitHub projects with exact stars/license rather than vague category names, and explicitly debunking a misnamed product and a nonexistent CLI flag — is itself a transferable habit: for any tool category in a fast-moving AI tooling landscape, verify exact names and current specifics before acting on secondhand recommendations (Reddit threads, blog posts), because the cost of chasing a misremembered name or an invented flag is hours, not minutes.

## In your own words (fill this in yourself)

Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways

- [ ] Count your vault's current note total and compare it to the ~200 / ~2,000 heuristics
- [ ] Run a real recent query through your current setup and check whether you're still getting a small number of obviously-correct hits
- [ ] If you've crossed the threshold, install Ollama + an embedding model + the Copilot for Obsidian plugin using the five-step build in this chapter
- [ ] Set `OLLAMA_ORIGINS` BEFORE starting `ollama serve`, not after
- [ ] Verify the install with both checkpoint queries (a real concept match and the "banana ice cream recipe" negative control) before trusting it
- [ ] Keep using grep/exact search for exact phrases and amounts, and the wikilink graph/cross-linker subagent for structural questions — embeddings don't replace either
- [ ] Don't invent a `--quantize` flag for `ollama pull`; pull quantized variants by tag instead
- [ ] Resist building a custom MCP retrieval server unless you've already confirmed tier two is failing you specifically

## Questions / things to decide for your own vault

- At what note count does *your* grep experience actually start degrading — does the chapter's ~2,000 heuristic hold, or is your topic concentration different enough to shift it?
- Is nomic-embed-text's speed/precision tradeoff right for your vault, or would mxbai-embed-large's slower, more precise embeddings be worth it given your query patterns?
- Do you have a workflow (like the Reddit example) where exporting specific files to a tool like NotebookLM would be useful as a genuinely separate, parallel reader — and if so, is manual file-shuffling an acceptable cost, or worth scripting?
- Given the 2026 web research above (obsidian-copilot's native Ollama support, qmd shipping with its own MCP server already), is tier three actually closer to practical for your vault than the chapter assumed — worth a trial even if you're "most readers"?
- If you do eventually need tier three, which of the three named paths (MemPalace, a DIY qmd wrap, waiting for copilot v3) fits your risk tolerance for depending on less mature tooling?

## Practice

- Exercises: [[Chapter 10 - Exercises]] · Answers: [[Chapter 10 - Exercises - Answers]]
- Quiz: [[Chapter 10 - Quiz]] · Answers: [[Chapter 10 - Quiz - Answers]]
- First-principles assignments: [[Chapter 10 - First-Principles Assignments]] · Answers: [[Chapter 10 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/ch10` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Video

["AI in Obsidian: Local LLM Setup Guide in CoPilot"](https://www.youtube.com/watch?v=hOaSO_e7MYs) — a video tutorial walking through local LLM/embedding setup inside the Copilot for Obsidian plugin, directly matching the Tier Two install this chapter covers. Found via web search; not independently viewed end-to-end, so verify setup details against the chapter's own steps and the official plugin docs before following it.

## Sources (external, beyond the original material)

- [Claude Code Context Window Limit: Memory and Compaction Guide — Fastio](https://fast.io/resources/claude-code-context-window-limit/)
- [Performance on large vaults — Obsidian Forum](https://forum.obsidian.md/t/performance-on-large-vaults/114864)
- [The real reason why "Obsidian is slow" was the number of files — note.com](https://note.com/biomatter/n/n1bd56290a730?hl=en)
- [logancyang/obsidian-copilot — local_copilot.md](https://github.com/logancyang/obsidian-copilot/blob/master/local_copilot.md)
- [karpathy/llm-wiki.md gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- ["AI in Obsidian: Local LLM Setup Guide in CoPilot" — YouTube](https://www.youtube.com/watch?v=hOaSO_e7MYs)

## Footnotes

None — the chapter itself cites Reddit threads and GitHub projects by name/handle rather than footnoted references; those citations are reproduced inline above and in the quotes section rather than as separate footnotes.

## Claude's pick — what I'd flag as most important

- The reframe that retrieval is three separate problems, not one problem that scales, is the single idea worth remembering even if every specific number in the chapter turns out to be off by 2x for your own vault.
- The explicit permission to stop at tier two is more valuable than the tier-three sketch itself — most of the chapter's "frontier" caveats on tier three still look accurate even checked against 2026 sources, so resist the urge to over-build.
- The "what embeddings won't solve" section is the most durable, technology-independent part of the chapter: exact-fact retrieval and structural (file-to-file) relationships are permanent blind spots for any embedding-based system, not a temporary limitation of this specific stack.

## Related

- Previous: [[Chapter 9 - Your Role, Your Vault (PMs, Founders, Freelancers, Knowledge Workers)]]
- Next: [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
