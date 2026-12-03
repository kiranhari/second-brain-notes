---
title: "Appendix C — Reading List"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: "Appendix C"
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Appendix C — Reading List

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Appendix C: "Reading List." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> The book's whole method rests on one external idea (Karpathy's LLM-wiki pattern); this appendix points to that source, five repos worth studying, three YouTube walkthroughs, two subreddits, and the "frustration quotes" that opened the book — read as a loop, not a one-time list.

## Why this matters
A single book can't carry an entire ecosystem. The author built this system on top of a pattern that originated elsewhere (Karpathy's gist) and that other people have since forked, implemented, and argued about in public. Reading the primary source and watching a few independent implementations is how you confirm the book's claims aren't idiosyncratic — and it's how you find variations (heavier memory systems, lighter plugins, alternative retrieval tiers) that might fit your own setup better than the book's default.

## Direct quotes from the source
> [!quote]
> "If you only read one source on this besides the chapter you've been reading, read his gist."

> [!quote]
> "Reading those quotes back after you've shipped the vault is the moment the framing flips. You're not the one with the unsolved problem anymore. You're the one with the working system."

## The chapter in full (so you never need to go back to the source)

**C1. Karpathy's LLM Wiki Gist**
The canonical reference for the pattern this book builds on. "llm-wiki.md" by Andrej Karpathy — https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f. The gist has thousands of forks and stars; the comment thread runs 671 entries long with people implementing variations for their own work. The book says: if you only read one source besides this book, read this gist.

**C2. Five GitHub Repositories Worth Studying**
Each one is open-source, MIT or AGPL-licensed, and worth a half-hour read.
- **breferrari/obsidian-mind** (around 2,000 stars, MIT) — The published Obsidian + Claude Code vault. Source of the brag-spotter, slack-archaeologist, and cross-linker subagents in this book.
- **logancyang/obsidian-copilot** (around 6,800 stars, AGPL-3.0) — The Obsidian plugin that wraps local Ollama embeddings and exposes a Copilot panel. Tier-two of the retrieval architecture in Chapter 10.
- **YishenTu/claudian** (around 9,200 stars, MIT) — The Obsidian plugin that embeds Claude Code as a panel in the editor. Tool-choice answer for readers who live in Obsidian rather than the terminal.
- **mordechaipotash/brain-mcp** (43 stars, MIT) — A conversation-history search system across Claude/ChatGPT/Cursor. Useful for "what did I tell ChatGPT three months ago" — not a vault-retrieval tool, despite the name.
- **MemPalace/mempalace** (around 49,700 stars, MIT) — A broader open-source memory system. Heavyweight; worth evaluating if you've outgrown obsidian-copilot.

**C3. YouTube Channels, Subreddits, and the Quote List**
Three YouTube channels worth subscribing to:
- **Nate Herk | AI Automation** — the "Andrej Karpathy Just 10x'd Everyone's Claude Code" video pulled around 417,000 views; broader Claude tooling coverage on the channel.
- **KJ Rainey** — the "Build The ULTIMATE AI Second Brain" video pulled around 45,000 views.
- **Cole Medin** — the "Build Your Own AI Second Brain with Claude Code" video pulled around 55,000 views.
All three cite Karpathy by name and ship working setups in their videos.

Two subreddits worth lurking in:
- **r/ClaudeAI** — the most active room for Claude Code discussion.
- **r/ObsidianMD** — the Obsidian community, where vault structure debates happen.
Both have search functions; reading them weekly for an hour is the cheapest way to stay current.

**The frustration-quote list** — When the vault feels like more work than it's worth, return to the question-bank that opened this book: real people on Reddit, X, and YouTube saying out loud what you've been feeling — paying twenty bucks a month for an AI with the memory of a goldfish; spending two months and six hundred dollars on a DIY system; being told CLAUDE.md is a soft suggestion that gets ignored; the vault becoming an organized junk drawer. Reading those quotes back after you've shipped the vault is the moment the framing flips — you're the one with the working system now.

All items above were verified via web search (see Core concepts table and Sources below) — none required flagging as unverifiable.

## Core concepts (quick-scan version)

| Title | Author | Category / why recommended | Verified? |
|---|---|---|---|
| llm-wiki.md (gist) | Andrej Karpathy | Primary source — the pattern the whole book builds on | Yes |
| obsidian-mind | breferrari | GitHub repo — source of book's subagents | Yes |
| obsidian-copilot | logancyang | GitHub repo — local-embedding retrieval tier | Yes |
| claudian | YishenTu | GitHub repo — Claude Code as an Obsidian panel | Yes |
| brain-mcp | mordechaipotash | GitHub repo — cross-tool conversation search | Yes |
| mempalace | MemPalace | GitHub repo — heavyweight memory system | Yes |
| "Andrej Karpathy Just 10x'd Everyone's Claude Code" | Nate Herk \| AI Automation (YouTube) | Video — Karpathy pattern walkthrough | Yes |
| "How To Build The ULTIMATE AI Second Brain (Obsidian + Claude Code)" | KJ Rainey (YouTube) | Video — second-brain build | Yes |
| "Full Guide - Build Your Own AI Second Brain with Claude Code" | Cole Medin (YouTube) | Video — second-brain build | Yes |
| r/ClaudeAI | (community) | Subreddit — Claude Code discussion | Yes |
| r/ObsidianMD | (community) | Subreddit — Obsidian vault-structure discussion | Yes |
| Frustration-quote list | (various, Reddit/X/YouTube) | Motivational callback, not an external link | N/A — internal to the book |

## Explain it simply (the Feynman test)
One book is one person's take, finished on one day. A reading list is insurance against that: it points you at the original idea (so you can judge it yourself), at other people's working code (so you can steal better parts), and at live communities (so you know if something in the book is already outdated). Think of it like a recipe that also tells you which farm the ingredients came from and where the other cooks hang out.

## Real-world implementation guide
Suggested reading order depends on what you care about most:
- **Want to understand the mechanics deeply?** Read Karpathy's gist first (C1) — everything else is downstream of it.
- **Want working code to copy from?** Go straight to the five repos (C2), in this order: obsidian-mind (closest to the book), claudian (if you want a GUI panel), obsidian-copilot (if you want local embeddings), then brain-mcp and mempalace only if you need cross-tool search or a heavier memory system.
- **Want to see it built live, start to finish?** Watch the three videos (C3) in release order: Nate Herk's Karpathy breakdown, then KJ Rainey's and Cole Medin's full builds.
- **Want to stay current after shipping?** Subscribe to r/ClaudeAI and r/ObsidianMD and check in weekly.

## What the source doesn't tell you — community perspective (web research, 2026)
- **Karpathy's llm-wiki gist** has grown past 5,000 stars and 5,000 forks, with an active comment thread of forked implementations (projects like obsidian-mind itself, plus others). The core debate in the comments is wiki-vs-RAG: critics argue the real insight is pre-compiling knowledge upfront rather than chunking, and that most production systems should combine both approaches rather than pick one. [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- **obsidian-mind** has grown to roughly 5,600 stars per a third-party skills catalog (up from the book's "around 2,000" at time of writing) and has shipped a Claude Code plugin/mod and a local semantic-search tool (QMD) that runs small models on-device with no API key needed. [GitHub](https://github.com/breferrari/obsidian-mind)
- **MemPalace** markets itself as "the best-benchmarked open-source AI memory system," but its own GitHub repo flags active controversy over benchmark methodology (see issue "#29 Benchmark methodology questions"), and warns of impostor sites claiming to be official MemPalace domains — only the GitHub repo, PyPI package, and mempalaceofficial.com are legitimate. [GitHub](https://github.com/MemPalace/mempalace)

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Read Karpathy's llm-wiki gist end-to-end, including a sample of the comment-thread forks
- [ ] Pick one of the five repos (obsidian-mind is the closest match to this book) and skim its README/architecture for a half hour
- [ ] Subscribe to r/ClaudeAI and r/ObsidianMD and check both weekly
- [ ] Bookmark the frustration-quote list (or your own version of it) to reread the first time the vault feels like more trouble than it's worth

## Practice
- Exercises: [[Appendix C - Exercises]] · Answers: [[Appendix C - Exercises - Answers]]
- Quiz: [[Appendix C - Quiz]] · Answers: [[Appendix C - Quiz - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/appc` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Sources (external, beyond the original material)
- [Karpathy's llm-wiki gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — primary source
- [breferrari/obsidian-mind](https://github.com/breferrari/obsidian-mind)
- [logancyang/obsidian-copilot](https://github.com/logancyang/obsidian-copilot)
- [YishenTu/claudian](https://github.com/YishenTu/claudian)
- [mordechaipotash/brain-mcp](https://github.com/mordechaipotash/brain-mcp)
- [MemPalace/mempalace](https://github.com/MemPalace/mempalace)
- [Nate Herk | AI Automation — YouTube channel](https://www.youtube.com/@nateherk)
- [KJ Rainey — "How To Build The ULTIMATE AI Second Brain" video](https://www.youtube.com/watch?v=4l8MXYUqGaA)
- [Cole Medin — "Full Guide - Build Your Own AI Second Brain with Claude Code" video](https://www.youtube.com/watch?v=1FiER-40zng)
- r/ClaudeAI and r/ObsidianMD (subreddits, verified active via community discussion search)

## Claude's pick — what I'd flag as most important
- Read Karpathy's gist first — everything else on this list, including the book itself, is a derivative of it.
- Of the five repos, obsidian-mind is the highest-leverage read since it's the book's own stated source for several subagents — start there before the heavier systems (mempalace, brain-mcp).

## Related
- Previous: [[Appendix B - The 20-Minute Vault Diagnostic]]
- Next: (none — this is the last processed unit of the book)
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
