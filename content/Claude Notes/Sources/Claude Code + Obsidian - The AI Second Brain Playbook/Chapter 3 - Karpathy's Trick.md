---
title: "Chapter 3 — Karpathy's Trick"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: 3
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Chapter 3 — Karpathy's Trick

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Chapter 3: "Karpathy's Trick." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> Andrej Karpathy's `llm-wiki.md` gist names a deliberately abstract three-layer, three-operation pattern (Raw/Wiki/Schema, Ingest/Query/Lint) for AI-maintained memory — and this book exists to do the concrete instantiation work the gist intentionally left undone.

## Why this matters
Everything this book teaches you to build — the 5-folder vault, the CLAUDE.md, the hooks, the skills, the subagents — is an instantiation of someone else's idea, not an original invention of the author's. Knowing that up front matters for two reasons. First, it tells you where to point your skepticism: read the primary source (the gist) yourself rather than taking any one book's or video's word for what it says. Second, it tells you why a whole wave of near-identical YouTube tutorials appeared in the same month — and gives you a way to sort through that wave (the three "camps") instead of watching all twenty-one of them. This chapter is the credit-and-boundary chapter: it credits Karpathy explicitly, summarizes what his gist actually contains, and draws a hard line around what the gist does NOT do — which is exactly the gap the rest of this book fills, chapter by chapter.

## Direct quotes from the source

> [!quote] On what the gist leaves open
> "The exact directory structure ... will depend on your domain."

> [!quote] On how to use the pattern
> "The right way to use this is to share it with your LLM agent and work together to instantiate a version that fits your needs."

> [!quote] On the gap this book closes
> "The gist is the architecture. The instantiation is your problem."

> [!quote] On the honest scope of text formats
> "Claude Code reads markdown and most plain text formats fluently... Voice notes (a WhatsApp audio, a meeting recording) need a transcription step, which is a separate tool."

> [!quote] On the trade-off versus third-party memory tools
> "The trade you make to use Openclaw is data living somewhere else and a workflow that breaks the moment Openclaw changes its product. The trade you make to follow the gist is one weekend of setup. I picked the second trade."

## The chapter in full (so you never need to go back to the source)

### Read the Original
The gist lives at `https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f`, titled `llm-wiki.md`. It has thousands of forks and stars, and a comment thread running to **671 entries**, mostly people reporting back on their own implementations. The author, Andrej Karpathy, came out of Stanford, ran AI at Tesla, and was a founding member at OpenAI. He posted the gist publicly to share a pattern he'd been using for his own writing and research. The line at the bottom of the gist — "the right way to use this is to share it with your LLM agent and work together to instantiate a version that fits your needs" — is read by the author as implicit permission for the entire wave of derivative tutorials and books that followed: Karpathy shipped the architecture, not a turnkey playbook, and explicitly invited people to fill it in.

Six of the eleven YouTube creators tracked for this book (who each pulled 14,000+ views in the prior 30 days) cite Karpathy by name. The author compares the pattern's trajectory to "Twelve-Factor App" becoming the canonical reference for cloud apps a decade earlier — i.e., becoming the default shared vocabulary for an entire category of practice.

### Why Every Creator Is Teaching This Right Now
The author attributes the wave to three signals landing in the same month:
1. **The gist itself carries weight** because of who posted it — an OpenAI co-founder's tutorial reads differently than the same content from an unknown newsletter. Every tech-content YouTuber noticed within the same week.
2. **Claude Code shipped lifecycle hooks** earlier in the year, which gave Karpathy's abstract "Ingest / Query / Lint" operations a concrete implementation surface in the most popular agentic coding tool. `SessionStart` is the natural place to run an Ingest pass; `Stop` is the natural place to write back. The tooling and the pattern lined up as if waiting for each other.
3. **The buyer base was primed** — the Reddit threads referenced in Chapter 2 show a population of people who already pay for Claude, already hit the memory failure mode, and are publicly asking for a fix. A creator who can name the exact frustration ("Claude forgot what you decided yesterday") and ship a tutorial that fixes it gets a high click-through rate.

The numbers given: monthly views on Obsidian + Claude content jumped from the low tens of thousands to **nearly 900,000 within 30 days**. Named view counts: Nate Herk's video at **417,275** views, Cole Medin's "Full Guide: Build Your Own AI Second Brain with Claude Code" at **55,204**, KJ Rainey's "How To Build The ULTIMATE AI Second Brain (Obsidian + Claude Code)" at **45,219**. Eleven creators each cleared 14,000+ views in the trailing 30 days; across the full dataset the author tracked, **21 named creators** published tutorials in this exact niche, with **866,518 cumulative views** across the 21 tutorials.

A side effect of the wave: the noise floor rose. Roughly half the videos just restate Karpathy's idea in different words; some are demo-only walkthroughs that break the moment you extend past the demo; some genuinely cite the gist and walk through a real personal instantiation. The author positions this book as picking up where the videos stop — a working playbook with the actual artifact files included, so you copy them into your vault on Saturday morning rather than pausing/rewinding a video to screenshot a file path.

### What The Gist Actually Says
Stripped of asides, Karpathy's argument is **three layers plus three operations**.

**The three layers:**
- **Raw** — immutable source material: original PDFs, transcripts, email threads, screenshots. You never edit these.
- **Wiki** — the LLM-owned markdown layer, where the model produces summaries, decisions, and notes that it itself manages.
- **Schema** — the rules of the road, expressed in a `CLAUDE.md` or `AGENTS.md` file, telling the AI how to read and write the wiki. Karpathy treats Schema as the contract between you and the model: you write it, the model follows it.

Relationship between the three: the Wiki is where the AI does its work; the Raw is the source of truth that grounds the Wiki; the Schema governs how the AI moves between them.

**The three operations:**
- **Ingest** — pulls new material from the world (an article, email, meeting transcript) into the Wiki via the LLM, which writes a summary and links it from existing notes.
- **Query** — asks the Wiki a question (e.g., "what did I decide about pricing last quarter?"), and the LLM searches the Wiki and returns a synthesis with citations back to the relevant Wiki notes.
- **Lint** — runs over the Wiki periodically to repair dead links, normalize formatting, and surface notes the LLM thinks should be split, merged, or moved.

Each operation is a distinct prompt pattern; together they form the maintenance loop that keeps the Wiki from becoming "your last junk drawer" (a direct callback to Chapter 2's framing).

**Two named index files:**
- `index.md` — the catalog of the Wiki's contents, organized by topic, giving the LLM a starting point for any Query.
- `log.md` — the chronological log of every Ingest event, so both you and the LLM can trace what came in when.
These two are described as "the dashboards of the Wiki."

**One named tool:** `qmd`, described by Karpathy as a local hybrid search engine for markdown files — named as one good retrieval option among others, not sold as mandatory. The author's read: most readers of the gist don't need to install `qmd` to follow the pattern; they need to internalize the three layers and three operations.

The author's summary verdict: "That is the whole gist, compressed... The thinness is the point."

### Three Patterns Inside the Wave
Having watched multiple of the eleven tracked YouTube tutorials, the author identifies three "camps" that all share the underlying three-layer/three-operation model but diverge on instantiation specifics:

1. **Markdown-purist camp** — stays close to the gist as written: a markdown vault, Claude Code as the agent, and at most a text editor plus a CLI search tool like `qmd`. Strengths: portable, minimal dependencies, survives any tooling change. Weaknesses: demos look spartan, workflows can feel unfinished next to richer setups.
2. **Obsidian-plus camp** — layers heavy Obsidian community plugins on the bare pattern: **Dataview** (dynamic in-note queries), **Templater** (file generation from snippets), **obsidian-copilot** (in-vault chat panel). Strengths: polished demos, complete-feeling workflows, powerful combinations. Weaknesses: couples your setup to the plugin ecosystem — when a plugin breaks on an Obsidian update, parts of your setup go down with it.
3. **Tool-ensemble camp** — wires Claude Code into a broader stack: a (often local, often Ollama-embedding-based) vector database, an MCP server for retrieval, a separate transcription pipeline, sometimes a custom plugin tying it together. Strengths: impressive capability ceiling — semantic search across thousands of notes, voice ingestion, multi-modal capture. Weaknesses: setup takes **two days instead of two hours**, and most of the moving parts are optional for the first 90% of the value.

The author places this book "somewhere between the first and second camp": Obsidian stays as the human editor, the filesystem (not plugins) carries the AI-side load, so the setup keeps working even if a side-feature plugin stops being maintained. The book touches camp three specifically in **Chapter 10 (semantic search)** and **Chapter 9 (audio transcription)**, but only after the simpler version is running. The recommended sequencing: ship the markdown-purist version Saturday → add needed obsidian-plus pieces Sunday → reach for tool-ensemble pieces in week three or four, once you've "out-grown grep." Rationale given: every camp-two/camp-three piece added early is something you now have to debug, maintain, and keep current — "less is faster, until it isn't."

Practical tip for picking a supplementary YouTube video: check the description and first two minutes. Plugin or vector-store name-drops in the first 60 seconds signal camp two or three; staying in markdown with only "Claude Code" named signals camp one.

### What Karpathy Showed Versus What This Book Adds
Karpathy's gist is intentionally abstract — he says directly that the exact directory structure "will depend on your domain." He does not name a 5-folder schema (his domain may differ from yours), does not write a working CLAUDE.md (what your AI needs to know about you differs from what his needs to know about him), and does not list lifecycle hooks (a Claude Code feature that landed after the gist was first written, and not universal across LLM agents). The author's summary: "The gist is the architecture. The instantiation is your problem."

This is explicitly mapped to the rest of the book's table of contents:
- **Chapter 4** ships the 5-folder schema.
- **Chapter 5** ships a CLAUDE.md template filling in the Schema layer Karpathy named only in the abstract.
- **Chapter 6** ships five lifecycle hooks turning Ingest/Query/Lint from manual prompts into things that fire automatically on session start, prompt submit, or session close.
- **Chapter 7** ships named skills wrapping common operations as one-shot slash commands.
- **Chapter 8** ships subagents handling the Lint and Query operations at a higher level of specialization.

Framing: you could read the gist and build everything yourself (as eleven YouTubers are currently doing in public) — the book's pitch is to skip the three weeks of reverse-engineering and copy-paste the working files instead, then spend Sunday tuning them to your domain.

### The Format-Coverage Honest Read
Responding to a real r/ClaudeAI question — "Does the Karpathy-style 'LLM Wiki' actually handle visuals/PDFs/PowerPoints/etc?" — the honest answer given is **not by default**. Claude Code reads markdown and plain text fluently. PDFs are handled natively in Claude's own UI, but inside a vault workflow you generally extract to text first (e.g., `pdftotext`, or a Python script using `pypdf`), and Claude then reads the extracted markdown. Voice notes need a separate transcription step (Whisper, a managed transcription API, or Otter). Screenshots/inline images can be described by Claude when pasted directly into a prompt, but ingesting them into the Wiki requires a captioning step somewhere in the Ingest pipeline.

The book's declared scope is **text-first**: the 5-folder vault, CLAUDE.md, hooks, and skills all work natively on markdown and code; anything arriving in a different format gets a small adapter on the way in. Chapter 9 covers WhatsApp audio (answer: "Whisper writes a transcript into `_inbox/` and Claude takes it from there"); Chapter 11 covers making a pile of PDFs searchable.

Two adapter cases are named up front:
- **The PDF case** — don't ask Claude to read a PDF directly inside a long vault session (the model handles inline PDFs unevenly over long sessions). Instead run a one-line extraction at capture time or during weekly review — the example given is a shell command running `pdftotext input.pdf _inbox/2026-04-26-input.md` whenever a PDF lands in a watched folder. The PDF stays the immutable Raw layer; the extracted markdown becomes the Wiki layer — "Karpathy's three-layer model maps directly."
- **The audio case** — a meeting recording, voice memo, or WhatsApp note gets run through a transcription tool (Whisper locally, OpenAI's Whisper API, or a managed service like Otter), and the transcript (carrying date and source in its filename) drops into `_inbox/`. You don't make Claude listen to audio — the transcription tool does its one job, Claude reads the resulting text.

The chapter notes Karpathy's own gist acknowledges this gap in passing, noting that images need a separate read pass.

### The Mental Model You'll Run On
The chapter closes with a compressed one-paragraph preview of the rest of the book: your vault is a folder of markdown files on your laptop and is the source of truth; Claude reads from and writes back to it. A `CLAUDE.md` at the root tells Claude what's in the vault, where active work lives, and how to behave during a session. **Five lifecycle hooks** fire at specific moments (startup, prompt submit, tool use, compact, stop), each reading from or writing to the vault to keep Claude grounded. **Five named skills** (slash commands like `/capture` and `/daily`) wrap the most common operations into one-line invocations. **Three subagents** handle work that benefits from a specialized prompt and its own context window. "That's it. Everything else is implementation detail."

This is contrasted with third-party memory tools (the example named is "Openclaw"): such tools don't read your folder structure, don't write back to your vault, and don't fire on your session start — they handle parts of the loop, while the Karpathy pattern handles the whole loop with a vault you control. The trade-off stated explicitly: using a third-party tool means your data lives somewhere else and your workflow breaks the moment that tool changes its product; following the gist costs you one weekend of setup. The author states a clear preference: "I picked the second trade." The chapter ends by pointing to Chapter 4 as "that weekend hour," with the ordering "Vault first. The CLAUDE.md comes second."

## Core concepts (quick-scan version)

| Concept | What it is |
|---|---|
| `llm-wiki.md` gist | Karpathy's public gist naming the pattern; URL: `gist.github.com/karpathy/442a6bf555914893e9891c11519de94f` |
| Three layers | Raw (immutable sources) → Wiki (LLM-owned markdown) → Schema (CLAUDE.md/AGENTS.md rules) |
| Three operations | Ingest (pull in + summarize + link), Query (ask + synthesize + cite), Lint (repair links, normalize, suggest splits/merges) |
| `index.md` | Topic-organized catalog of the Wiki; the LLM's starting point for Query |
| `log.md` | Chronological record of every Ingest event |
| `qmd` | Named-but-optional local hybrid search engine for markdown, mentioned by Karpathy |
| Camp 1: markdown-purist | Vault + Claude Code only; minimal, portable, spartan |
| Camp 2: obsidian-plus | Adds Dataview, Templater, obsidian-copilot; polished but plugin-coupled |
| Camp 3: tool-ensemble | Adds vector DB, MCP retrieval server, transcription pipeline; powerful but 2-day setup |
| This book's position | Between camp 1 and 2; camp 3 pieces deferred to Ch.9 (audio) and Ch.10 (semantic search) |
| Gift's stated gap | No 5-folder schema, no working CLAUDE.md, no lifecycle hooks named (chapter's explicit quote) |
| Book's answer to the gap | Ch.4 folder schema, Ch.5 CLAUDE.md, Ch.6 five hooks, Ch.7 skills, Ch.8 subagents |
| Format scope | Text-first by default; PDFs need `pdftotext`/`pypdf` extraction; audio needs Whisper/Otter transcription |
| PDF adapter example | `pdftotext input.pdf _inbox/2026-04-26-input.md` |
| Mental model | Vault = source of truth; CLAUDE.md = schema; 5 hooks + 5 skills + 3 subagents = the whole loop |
| View-count data points | Nate Herk 417,275 · Cole Medin 55,204 · KJ Rainey 45,219 · 21 tracked creators, 866,518 cumulative views |
| Comment thread size | 671 entries on the gist |

## Explain it simply (the Feynman test)
Imagine a researcher (Karpathy) posts a short note online that says, roughly: "Here's a smart way to make an AI assistant that remembers things about your life/work over time — keep your original documents untouched in one place, let the AI write its own notes about them in a second place, and write down the AI's house rules in a third place. Then teach it to do three jobs: read new stuff in, answer questions about what it already knows, and tidy up its own notes once in a while." That's the whole note. It doesn't tell you what folders to use, what the house-rules file should say, or what buttons to wire up — because the researcher doesn't know your life or your tools. He just says "here's the shape, you fill in the details."

Then a huge number of YouTubers see this note from a famous AI researcher and think "I can make a video teaching people how to fill in the details" — so dozens of nearly identical videos appear within a month. Some just read the note out loud with a slightly different voice. Some build something genuinely nice but bolt on a bunch of extra plugins that can break later. Some build something very fancy and powerful but that takes two days to set up instead of two hours. This book is one more attempt to fill in the details — but instead of a 20-minute video, it hands you the actual files to copy, plus an honest map of what Karpathy's note does and doesn't cover (for example: it doesn't really tell you what to do with a PDF or a voice memo, so you need one small extra tool for each of those).

## First-principles breakdown
**Central claim:** a useful, durable AI memory system for a person's own knowledge can be built from three separable concerns — an unchanging record of source truth, a layer the model is allowed to rewrite, and a written contract governing how the model moves between them — exercised through three repeatable operations (write-in, read-out, and self-maintenance).

**Decomposing to more basic truths about LLMs:** (1) an LLM's context window is finite and every session effectively starts cold unless something outside the model carries state forward — so "memory" for an LLM-based tool must live in persistent external storage, not model weights. (2) A model can both read and write plain text reliably, so markdown files are a natural persistent-state medium it can maintain itself, cheaper than a database for a single user. (3) Without an explicit instruction layer (the Schema), a model has no consistent policy for when/how to update that storage, so behavior drifts across sessions — hence a written contract (CLAUDE.md) is not optional once more than one session is involved. (4) Retrieval over many small files degrades without an index, which is why `index.md` exists as a cheap, deterministic entry point instead of relying purely on the model's in-context judgment each time.

**Empirically grounded vs. anecdotal:** the three-layer/three-operation architecture itself is a design claim, not an experimentally validated one in the chapter — it's reported as "this works for Karpathy and for people replicating it," which is anecdotal-but-widely-replicated evidence, not a controlled study. The view-count and creator-count numbers (417,275 views, 671 comments, 21 creators, 866,518 cumulative views) are the author's own tracked data points and are reported as real counts, not estimates, but they measure attention/virality, not whether the pattern actually works better than alternatives (e.g., a vector-database memory system) for any given user.

**Rebuilt in plain language:** keep what's true alone, let the AI keep what it believes about it separately, write down the rules for how those two talk to each other, then practice three habits (add, ask, tidy) on a schedule.

**Boundary conditions:** the pattern assumes mostly-text source material (breaks down for PDFs/images/audio without an extraction adapter), assumes a single primary user maintaining one coherent wiki (unclear how it scales to multiple collaborators editing the same Wiki layer), and assumes enough discipline/automation to actually run Lint periodically — without that, the Wiki can still drift into a junk drawer, just a markdown one instead of a note-taking-app one.

## Visual representation
No real embedded figure was extracted for this chapter — only the sanitized plain-text PDF extraction was available (pages 25-35 as supplied), with no accompanying image files, so no figure was cropped to `../Images/`. The diagram below is an original recreation of the architecture described in the text, not a reproduction of a book figure.

```mermaid
flowchart TD
    subgraph Layers["Karpathy's Three Layers"]
        Raw["Raw\n(immutable sources:\nPDFs, transcripts, emails)"]
        Wiki["Wiki\n(LLM-owned markdown:\nsummaries, notes, links)"]
        Schema["Schema\n(CLAUDE.md / AGENTS.md:\nthe rules of the road)"]
    end

    subgraph Ops["Three Operations"]
        Ingest["Ingest\nnew material -> summary + links"]
        Query["Query\nquestion -> synthesis + citations"]
        Lint["Lint\nrepair links, normalize,\nsuggest split/merge"]
    end

    Raw -->|read by| Ingest
    Ingest -->|writes summaries + links| Wiki
    Schema -->|governs behavior of| Ingest
    Schema -->|governs behavior of| Query
    Schema -->|governs behavior of| Lint
    Wiki -->|searched by| Query
    Query -->|cites| Wiki
    Wiki -->|periodically scanned by| Lint
    Lint -->|repairs| Wiki

    Index["index.md\n(topic catalog)"] -.entry point for.-> Query
    Log["log.md\n(chronological ingest record)"] -.written by.-> Ingest
```

## Worked example — built directly in your vault
See `../Examples/Ch3-Karpathy-Pattern-Mapped.md` for a small concrete file that maps the three layers and three operations onto this specific vault's folders (`Sources/` as Raw, a future `Wiki/`-style note as the Wiki layer, and `CLAUDE.md` as Schema) plus a worked Ingest log entry — so the abstract gist pattern is visible as an actual file in your own vault rather than only as a diagram.

## Real-world implementation guide
1. Read the gist itself this week — `https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f` — don't rely solely on this book's or any video's paraphrase of it.
2. Identify which of the three camps (markdown-purist, obsidian-plus, tool-ensemble) matches your current tolerance for setup time and maintenance; start in camp one even if you expect to end up in camp two.
3. In your own vault, explicitly label (even just mentally, for now) which existing folder is your Raw layer and which is becoming your Wiki layer — Chapter 4 will formalize this into five folders.
4. Draft one line in your own words for what "Ingest," "Query," and "Lint" will mean in your specific domain (e.g., for a knowledge worker: Ingest = meeting notes and articles; Query = "what did we decide about X"; Lint = a weekly tidy pass).
5. Decide now, before Chapter 4, how you'll handle non-text inputs you already generate (PDFs you save, voice memos you take) — note which extraction tool (pdftotext/pypdf, Whisper/Otter) you'll wire in later, per the chapter's named adapter pattern.
6. Resist installing any camp-two or camp-three tool (Dataview, Templater, obsidian-copilot, a vector DB, an MCP retrieval server) until the camp-one version has run for at least a few real sessions.

Checklist:
- [ ] Opened and skimmed the actual Karpathy gist, not just a summary of it
- [ ] Named which camp you're starting in (markdown-purist recommended)
- [ ] Mapped your current vault folders (even loosely) to Raw / Wiki / Schema
- [ ] Wrote one sentence each defining Ingest, Query, and Lint for your own use case
- [ ] Listed any non-text sources (PDFs, audio) you'll need an adapter for later
- [ ] Held off on any plugin or vector-store install until after Chapter 4-8 are implemented

## What the source doesn't tell you — community perspective (web research, 2026)
The gist and its "LLM Wiki" name are real and independently verifiable: Karpathy's gist is titled `llm-wiki.md` and lives at the exact URL the chapter gives, and it does describe the Raw/Wiki/Schema layers and Ingest/Query/Lint operations, confirmed via a raw-gist fetch and multiple independent write-ups (e.g., Dexio's guide at `dexio.wiki/guides/llm-wiki/` and StarMorph's at `blog.starmorph.com/blog/karpathy-llm-wiki-knowledge-base-guide`). Karpathy's own framing elsewhere on X captures the philosophy compactly: "Obsidian is the IDE. The LLM is the programmer. The wiki is the codebase" (per secondary reporting of his posts) — and he separately popularized the related, earlier concept of "context engineering" in a 2025 post, which this gist can be read as a concrete application of. He also later highlighted a community example called "Farzapedia" (a personal wiki built on his pattern) as a case he liked.

Community pushback exists on the pattern's core trade-off: at least one LinkedIn commentary on the Nate Herk video explicitly notes the approach uses "no vector database or chunking pipeline — just markdown files," and critics elsewhere argue vector embeddings can surface related content across completely different wording in a way that a link-only wiki cannot — a wiki only finds what the LLM explicitly cross-linked at ingest time, which is precisely the limitation this book defers to its camp-three/Chapter 10 treatment rather than solving up front. This is a real, substantive criticism worth weighing: the markdown-purist camp trades recall robustness for simplicity and portability.

The chapter's own numbers for Nate Herk's video (417,275 views as "of this month") are consistent with what's independently reported (several outlets cite the video in the mid-hundred-thousands to high-600K range depending on when they checked, since view counts grow over time) — no contradiction found, just the expected drift of a live metric across sources.

## Deeper commentary — how this applies to your setup specifically
No specific user project context was provided for this note, so this section stays general, written for a generic "knowledge worker / builder using Claude Code day to day" persona — flagging that explicitly rather than assuming your domain. For that persona, the practical implication of this chapter is mostly about sequencing discipline: it's tempting to watch one "obsidian-plus" or "tool-ensemble" video and want all of it on day one, but the chapter's own camp breakdown is a useful filter before you spend a Saturday installing plugins you don't yet need. If your actual daily inputs are mostly text (notes, articles, chat transcripts), you can likely stay in camp one indefinitely and never need Chapter 10's semantic search. If your daily inputs are heavy on meetings or voice memos, the audio adapter named here (Whisper/Otter into `_inbox/`) is worth planning for from day one rather than retrofitting later, since it changes what your Raw layer actually contains.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Read Karpathy's actual gist at `https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f` before building anything
- [ ] Identify your starting camp (markdown-purist recommended) and resist jumping to camp two or three early
- [ ] Mentally map your current vault to Raw / Wiki / Schema before Chapter 4 formalizes the folders
- [ ] Write a one-line domain-specific definition of Ingest, Query, and Lint for yourself
- [ ] Plan (don't yet build) adapters for any PDF or audio sources you regularly generate
- [ ] Treat the gist, not any tutorial video or this book, as the primary source to cite

## Questions / things to decide for your own vault
- Do I actually generate enough non-text input (PDFs, voice memos, screenshots) to need the adapter pattern soon, or can I stay pure-text indefinitely?
- Which camp-two plugin (if any) would genuinely save me time versus just adding a maintenance burden — Dataview, Templater, or obsidian-copilot?
- At what point (note count, query failure rate) would camp three's semantic search actually pay for its two-day setup cost in my case?
- Should my personal Schema file diverge significantly from the book's CLAUDE.md template, given Karpathy's own point that "your domain" differs from his?

## Practice
- Exercises: [[Chapter 3 - Exercises]] · Answers: [[Chapter 3 - Exercises - Answers]]
- Quiz: [[Chapter 3 - Quiz]] · Answers: [[Chapter 3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 3 - First-Principles Assignments]] · Answers: [[Chapter 3 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/ch3` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Video
"Andrej Karpathy Just 10x'd Everyone's Claude Code" by Nate Herk (AI Automation) — the specific video named and cited by view count in the chapter text. Verified to exist via web search; available at `https://www.youtube.com/watch?v=sboNwYmH3AY`.

## Sources (external, beyond the original material)
- [karpathy/llm-wiki.md (the gist itself)](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — primary source for the Raw/Wiki/Schema and Ingest/Query/Lint pattern
- [Andrej Karpathy on X — "context engineering" post](https://x.com/karpathy/status/1937902205765607626) — the related, earlier concept this pattern builds on
- [Andrej Karpathy on X — "LLM Knowledge Bases" post](https://x.com/karpathy/status/2039805659525644595) — his own framing of the personal-knowledge-base use case
- [Andrej Karpathy on X — Farzapedia follow-up](https://x.com/karpathy/status/2040572272944324650) — community example he highlighted
- [Dexio — "Karpathy's LLM wiki: what it is and how we run one with four agents"](https://dexio.wiki/guides/llm-wiki/) — independent confirmation of the gist's contents
- [StarMorph — "How to Build Karpathy's LLM Wiki"](https://blog.starmorph.com/blog/karpathy-llm-wiki-knowledge-base-guide) — independent summary used to cross-check the gist's details
- [Nate Herk — "Andrej Karpathy Just 10x'd Everyone's Claude Code" (YouTube)](https://www.youtube.com/watch?v=sboNwYmH3AY) — the video named in the chapter text
- [Nate Herkelman — LinkedIn post discussing the no-vector-database trade-off](https://www.linkedin.com/posts/nateherkelman_andrej-karpathy-just-10xd-everyones-claude-activity-7446604578185428992-22dW) — community criticism re: vector search vs. link-only wikis

## Footnotes
None in the source chapter beyond the gist URL and the Reddit reference ("a direct question on r/ClaudeAI"), both already cited inline above; the specific Reddit thread itself was not named with a URL in the chapter text, so none is fabricated here.

## Claude's pick — what I'd flag as most important
- The single most load-bearing sentence in the whole chapter is "The gist is the architecture. The instantiation is your problem" — it's the thesis for the entire book's reason to exist, not just this chapter.
- The three-camp breakdown (markdown-purist / obsidian-plus / tool-ensemble) is the most immediately useful piece of practical advice here — it will save real setup time by telling you which YouTube tutorials to skip.
- The "Format-Coverage Honest Read" section is easy to skim past but is the most consequential for planning: deciding now whether you need the PDF/audio adapters changes what your Raw layer will actually contain later.

## Related
- Previous: [[Chapter 2 - Why Your Vault Becomes a Junk Drawer]]
- Next: [[Chapter 4 - Your 5-Folder Vault, In One Sitting]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
