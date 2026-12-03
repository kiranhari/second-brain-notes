---
title: "Claude Code + Obsidian - The AI Second Brain Playbook - Links"
tags: [links, book-notes, claude-code, obsidian, ai-memory]
---

# Claude Code + Obsidian — Links

Every external link used across all unit notes, organized by chapter, deduplicated.

## Chapter 1 — The Memory of a Goldfish

- [How Claude remembers your project (Claude Code Docs)](https://code.claude.com/docs/en/memory) — official docs on Auto Memory and Subagent Memory, context for how 2026 Claude Code memory features relate to this chapter's premise.
- [Claude Code & Agent Memory: Best Practices for 2026 (orchestrator.dev)](https://orchestrator.dev/blog/2026-04-06--claude-code-agent-memory-2026/) — 2026 roundup of Claude Code's native memory features and their limits.
- [Claude Code persistent memory between sessions (supermemory)](https://supermemory.ai/blog/claude-code-memory-rehab/) — third-party memory layer, evidence the goldfish-memory gap drives real tooling.
- [GitHub: thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) — open-source persistent-context tool for Claude Code and other agents.
- [DevMeme: LLM Context Window Limits Meme Explained](https://devme.me/deepdive/llm-or-human-the-context-window-struggle) — background on the wider "goldfish memory" / context-window discourse.
- [The $10,000 Goldfish: Why LLM Memory is Broken and Costing a Fortune (Towards Dev)](https://medium.com/towardsdev/the-10-000-goldfish-why-llm-memory-is-broken-and-costing-a-fortune-1381c354f2e0) — independent commentary tying the goldfish metaphor to real compute/time costs.
- [Obsidian + Claude Code: The Second Brain Setup That Actually Works (YouTube)](https://www.youtube.com/watch?v=Y2rpFa43jTo) — video closely matching this chapter's exact premise, used for the Video section.

## Chapter 2 — Why Your Vault Becomes a Junk Drawer

- [In defense of nested folders, not tags — Obsidian Forum](https://forum.obsidian.md/t/in-defense-of-nested-folders-not-tags/115657) — independent community argument for folders over tags, for human navigation reasons.
- [Why Zettelkasten Fails in Obsidian — dEssence](https://dessence.ai/blog/why-zettelkasten-fails-most-people) — argues extra capture-time decisions raise friction until people stop capturing.
- [Against Zettelkasten — Obsidian Forum](https://forum.obsidian.md/t/against-zettelkasten/115309) — cites historian Alan Macfarlane on paper-based systems collapsing under their own volume.
- [The Second Brain Audit: Why Your Note-Taking App Is Just a Digital Junk Drawer](https://techtools.info-verse.org/2026/07/28/second-brain-audit-note-taking-app-junk-drawer/) — PARA-focused piece using the same "junk drawer" phrase independently.
- [Second Brain Builders: Here Are the 3 Reasons Why PARA Doesn't Work — Medium](https://medium.com/curious/second-brain-para-doesnt-work-4bfc76e4028f) — flags Projects-vs-Areas boundary confusion in PARA.
- [What Is a Second Brain? The Complete 2026 Guide — usecarly.com](https://www.usecarly.com/blog/what-is-a-second-brain/) — argues AI semantic search is shifting the folders-vs-tags calculus.
- [I Tried 3 Obsidian Vault Structures - Here's the Best for AI Agents — YouTube](https://www.youtube.com/watch?v=YI8t2LBm1bA) — video covering vault structure choices for AI-agent retrieval.

## Chapter 3 — Karpathy's Trick

- [karpathy/llm-wiki.md (the gist itself)](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — primary source for the Raw/Wiki/Schema and Ingest/Query/Lint pattern
- [Andrej Karpathy on X — "context engineering" post](https://x.com/karpathy/status/1937902205765607626) — the related, earlier concept this pattern builds on
- [Andrej Karpathy on X — "LLM Knowledge Bases" post](https://x.com/karpathy/status/2039805659525644595) — his own framing of the personal-knowledge-base use case
- [Andrej Karpathy on X — Farzapedia follow-up](https://x.com/karpathy/status/2040572272944324650) — community example he highlighted
- [Dexio — "Karpathy's LLM wiki: what it is and how we run one with four agents"](https://dexio.wiki/guides/llm-wiki/) — independent confirmation of the gist's contents
- [StarMorph — "How to Build Karpathy's LLM Wiki"](https://blog.starmorph.com/blog/karpathy-llm-wiki-knowledge-base-guide) — independent summary used to cross-check the gist's details
- [Nate Herk — "Andrej Karpathy Just 10x'd Everyone's Claude Code" (YouTube)](https://www.youtube.com/watch?v=sboNwYmH3AY) — the video named in the chapter text
- [Nate Herkelman — LinkedIn post discussing the no-vector-database trade-off](https://www.linkedin.com/posts/nateherkelman_andrej-karpathy-just-10xd-everyones-claude-activity-7446604578185428992-22dW) — community criticism re: vector search vs. link-only wikis

## Chapter 4 - Your 5-Folder Vault, In One Sitting
- [PARA Method Review: Does Everyone Really Love the Organizing Method?](https://medium.com/design-bootcamp/para-method-review-does-everyone-really-love-the-organizing-method-c7d1b1bb5ed7) - argues PARA's Projects/Areas boundary is fuzzy in practice.
- [Hacker News discussion of the PARA Method](https://news.ycombinator.com/item?id=30916260) - community debate on whether PARA overclaims as a universal system.
- [How to Set Up the PARA Method in Obsidian](https://www.obsibrain.com/blog/obsidian-para-method-setup/) - describes the tidy-vault-to-orphaned-notes failure arc and the need for weekly review.
- [My Obsidian vault was a mess until I stopped using folders](https://www.makeuseof.com/obsidian-vault-organization-without-folders/) - first-person account of abandoning folders for tags and search.
- [Folders vs. linking vs. tags - the definitive guide](https://forum.obsidian.md/t/folders-vs-linking-vs-tags-the-definitive-guide-extremely-short-read-this/78468) - frames folders as single-location filing versus tags/MOCs as multi-location.

## Chapter 5 — The CLAUDE.md That Doesn't Get Ignored

- [How Claude remembers your project](https://code.claude.com/docs/en/memory) — Anthropic's official docs on CLAUDE.md, the 200-line target, and the auto-memory MEMORY.md distinction.
- [Why Claude Code ignores your CLAUDE.md (and how to fix it)](https://dev.to/naman_here/why-claude-code-ignores-your-claudemd-and-how-to-fix-it-4pk0) — community seven-cause diagnostic for ignored instructions, and the `/doctor prompt-audit` command.
- [GitHub issue #19635 — Claude Code ignores CLAUDE.md rules repeatedly](https://github.com/anthropics/claude-code/issues/19635) — real bug report corroborating the "soft suggestion" problem the chapter opens with.
- [CLAUDE.md Best Practices: What Actually Works in 2026](https://www.reinventing.ai/blog/claude-md-best-practices) — cites the contested length-study and the ETH Zurich repository-context findings.
- ["Claude Code x Obsidian Second Brain (Andrej Kaparthy)" — YouTube](https://www.youtube.com/watch?v=d5-eFi4YWmQ) — NextWork-style video on the same Karpathy-derived framing the chapter cites.

## Chapter 6 — Five Hooks That Make CLAUDE.md Stick

- [Claude Code hooks documentation](https://code.claude.com/docs/en/hooks) — Anthropic's official docs; confirms the five hook event names and the `settings.json` config shape used in this chapter
- [breferrari/obsidian-mind](https://github.com/breferrari/obsidian-mind) — the book's cited example vault repo (MIT-licensed); star count has grown past the book's cited figure as of this build
- [disler/claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery) — community repo documenting the full Claude Code hook lifecycle with its own diagrams and worked examples
- [Claude Code Hooks explained in 5 minutes](https://www.youtube.com/watch?v=6_y3AtkgjqA) — short video overview of the hooks mechanism, verified by title/description during research for this chapter

## Chapter 7 — Skills That Pay Rent (/capture, /daily, /plan, /process-inbox)

- [Extend agents with skills — Claude Code Docs](https://code.claude.com/docs/en/agent-sdk/slash-commands) — official docs confirming the legacy `.claude/commands/` and `.claude/skills/<name>/SKILL.md` formats, and that skills take precedence on name collision
- [Skills vs Slash Commands: One Works, One's a Prayer — Medium](https://medium.com/@lakshminp/skills-vs-slash-commands-one-works-ones-a-prayer-fa6b065e78e6) — community explainer on explicit (slash command) vs. auto-invoked (Skills) triggering, and lazy-loading context cost
- [Claude Code Skills vs Slash Commands: Complete 2026 Guide — The Prompt Shelf](https://thepromptshelf.dev/blog/claude-code-skills-vs-slash-commands-complete-guide-2026/) — corroborating guide on format differences and when to pick each
- [obsidian-claude-pkm — GitHub](https://github.com/ballred/obsidian-claude-pkm) — real open-source starter kit applying this chapter's skill pattern to an Obsidian vault
- [obsidian-claude-code — GitHub](https://github.com/ashish141199/obsidian-claude-code) — real open-source repo with its own `/day`, `/new`, `/research`, `/brainstorm`, `/answer` skill set
- ["How to Create Custom Slash Commands in Claude Code" — YouTube](https://www.youtube.com/watch?v=_s1-u_IyUxU) — tutorial video on building custom slash commands in Claude Code

## Chapter 8 — Three Subagents That Pay Rent

- [Create custom subagents - Claude Code Docs](https://code.claude.com/docs/en/sub-agents) — Anthropic's own subagent documentation, confirms frontmatter format and required/optional fields.
- [GitHub - breferrari/obsidian-mind](https://github.com/breferrari/obsidian-mind) — the real repo the chapter's three subagents are drawn from.
- [Claude Code Subagents: How the Task Tool Actually Distributes Work (Medium)](https://medium.com/@neonmaxima/claude-code-subagents-how-the-task-tool-actually-distributes-work-e5fe19f48584) — community explanation of Task tool delegation and context isolation.
- [Claude Code Parallel Agents & Workflows — MCP.Directory](https://mcp.directory/blog/claude-code-parallel-subagents-workflows-2026) — community source on parallel subagent token-cost trade-offs.
- [Claude Code Subagents Deep Dive: Parallel Research, Restricted Tools, Nested Tasks (2026) — claudemap.org](https://www.claudemap.org/en/guides/claude-code-subagents-deep-dive) — covers nesting depth and concurrency limits not in the book.
- [Claude Code Sub-Agents: Step-by-Step Beginner Tutorial (YouTube)](https://www.youtube.com/watch?v=MbKUeufUZIY) — verified beginner tutorial video on creating `.claude/agents/` subagents.

## Chapter 9 — Your Role, Your Vault (PMs, Founders, Freelancers, Knowledge Workers)
- [Claude Code for product managers — Lenny's Newsletter / Teresa Torres](https://www.lennysnewsletter.com/p/claude-code-for-product-managers) — PM-specific Claude Code workflow piece, cited for 2026 community-perspective research.
- [Claude Second Brain: Build a Memory That Can Prove What It Knows — Towards AI](https://pub.towardsai.net/claude-second-brain-build-a-memory-that-can-prove-what-it-knows-2a3f9d2d203a) — decision-log framing cited for founder community perspective.
- [Three scripts that kill freelance scope creep without losing the client — DEV Community](https://dev.to/agentedeia/three-scripts-that-kill-freelance-scope-creep-without-losing-the-client-bpe) — freelancer scope-creep tooling cited for community perspective.
- [AI Chief of Staff for Founders — Second Brain 2.0](https://www.iwoszapar.com/second-brain-for/founders) — founder-targeted product claims cited for community perspective.
- [Claude Code + Obsidian = Your Business Brain (YouTube)](https://www.youtube.com/watch?v=ez8HzdjGZTQ) — video matching the chapter's own cited title, used in the Video section.

## Chapter 10 — Memory at 2,000 Notes
- [Claude Code Context Window Limit: Memory and Compaction Guide — Fastio](https://fast.io/resources/claude-code-context-window-limit/) — 2026 context-window sizes (200K vs 1M), per-call Read limits, and the `allow_large` option.
- [Performance on large vaults — Obsidian Forum](https://forum.obsidian.md/t/performance-on-large-vaults/114864) — community discussion showing note count alone rarely causes slowdown; file count and attachments do.
- [The real reason why "Obsidian is slow" was the number of files — note.com](https://note.com/biomatter/n/n1bd56290a730?hl=en) — case study of a 120,000+ file vault tracing slowdown to Obsidian's startup metadata indexing.
- [logancyang/obsidian-copilot — local_copilot.md](https://github.com/logancyang/obsidian-copilot/blob/master/local_copilot.md) — official docs for the plugin's local Ollama embedding setup this chapter's build is based on.
- [karpathy/llm-wiki.md gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — source of the `qmd` tool recommendation the chapter cites for a sketched tier-three MCP server.
- ["AI in Obsidian: Local LLM Setup Guide in CoPilot" — YouTube](https://www.youtube.com/watch?v=hOaSO_e7MYs) — video tutorial on the local LLM/embedding setup inside the Copilot for Obsidian plugin.

## Chapter 11 — When It Breaks, And the 20-Minute Diagnostic

- [Why Claude Code ignores your CLAUDE.md (and how to fix it)](https://dev.to/naman_here/why-claude-code-ignores-your-claudemd-and-how-to-fix-it-4pk0) — community troubleshooting guide on CLAUDE.md loading and adherence failures.
- [Claude Code Ignoring CLAUDE.md? Check What Loaded and Fix Missing Instructions](https://sekin.in/claude-code-ignoring-claude-md-check-what-loaded-and-fix-missing-instructions/) — debugging steps for confirming whether CLAUDE.md actually loaded.
- [Debug your configuration — Claude Code Docs](https://code.claude.com/docs/en/debug-your-config) — official docs on diagnosing hooks that don't fire.
- [Claude Code Skill Not Triggering? 8 Causes and Their Fixes](https://lazyskills.sh/troubleshooting/skills-not-triggering) — community guide on why installed skills fail to activate.
- [Troubleshooting — Claude Code Docs](https://code.claude.com/docs/en/troubleshooting) — official Anthropic entry point for Claude Code troubleshooting.

## Chapter 12 — Ship the Next 30 Days

- [Promoting new habits at work through implementation intentions (Journal of Occupational and Organizational Psychology, 2024)](https://bpspsychub.onlinelibrary.wiley.com/doi/10.1111/joop.12540) — workplace study, implementation intentions increase frequency and automaticity of a new behavior; cited for why the chapter's weekly "if you only do one thing" framing works.
- [Instant habits versus flexible tenacity: Do implementation intentions accelerate habit formation? (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10585941/) — research on implementation intentions and habit acceleration, relevant to the book's un-cited pacing instinct.
- [Reinforcing implementation intentions with imagery increases physical activity habit strength and behaviour (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11920387/) — further implementation-intentions research, supports the if-then plan mechanism underlying the chapter's one-task-per-week structure.
- [How to Build Better Habits in 30 Days (Backed by Psychology)](https://www.newtraderu.com/2025/04/11/how-to-build-better-habits-in-30-days-backed-by-psychology/) — summarizes Phillippa Lally's UCL 66-day habit-formation research and the "never miss twice" rule, relevant context for the chapter's 30-day window.
- [GitHub - eugeniughelbur/obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain) — independent 2026 community project building the same markdown-vault + Claude Code pattern described in this book.
- [GitHub - coleam00/second-brain-starter](https://github.com/coleam00/second-brain-starter) — Cole Medin's own companion repo and PRD-generation skill, recommending a phased build plan matching this chapter's calendar approach.
- [Full Guide - Build Your Own AI Second Brain with Claude Code (YouTube, Cole Medin)](https://www.youtube.com/watch?v=1FiER-40zng) — verified video matching the chapter's own citation of Cole Medin's channel and video title.

## Appendix A — The Copy-Paste Artifacts Pack

- [Hooks reference - Claude Code Docs](https://code.claude.com/docs/en/hooks) — official schema for hookSpecificOutput/additionalContext, used to verify A2's five hook handlers.
- [Create custom subagents - Claude Code Docs](https://code.claude.com/docs/en/sub-agents) — official frontmatter reference, used to verify A4's three subagent files.
- [Claude Code Slash-Command Frontmatter Reference](https://devpane.tools/claude-agent/slash-command-frontmatter) — community reference used to verify A3/A5 skill file frontmatter conventions.
- [regardo911/claude-obsidian-second-brain (DeepWiki documentation)](https://deepwiki.com/regardo911/claude-obsidian-second-brain) — confirms the companion repo named in A6 is real and matches the book's described layout.
- ["Obsidian + Claude Code: The Second Brain Setup That Actually Works" (YouTube)](https://www.youtube.com/watch?v=Y2rpFa43jTo) — a general tutorial covering the same CLAUDE.md + hooks + Obsidian pattern this appendix packages.

## Appendix B — The 20-Minute Vault Diagnostic

- [Google SRE — Troubleshooting Methodology: A Learning Path](https://sre.google/sre-book/effective-troubleshooting/) — structured divide-and-conquer troubleshooting and the value of documenting results.
- [CompTIA — Use a Troubleshooting Methodology for More Efficient IT Support](https://www.comptia.org/en-us/blog/use-a-troubleshooting-methodology-for-more-efficient-it-support/) — standard IT troubleshooting cycle (identify, test, plan, implement, verify, document).
- [systematic-debugging — Agent skill, Alex Cinovoj](https://alexcinovoj.com/skills/systematic-debugging) — community Claude Code pattern requiring root-cause-before-fix discipline.
- [obra/superpowers systematic-debugging SKILL.md, GitHub](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) — mirrored version of the systematic-debugging skill pattern.
- [Vault Health Check: a read-only Claude Code routine, Obsidian Forum](https://forum.obsidian.md/t/vault-health-check-a-read-only-claude-code-routine-that-audits-your-vault-free-mit/117831) — free, MIT-licensed, read-only community vault diagnostic.
- [Vault Maintenance: Claude Code Skill for Obsidian Health, mcpmarket.com](https://mcpmarket.com/tools/skills/vault-maintenance) — packaged skill for automated vault-gardening checks.
- [vault-health - Claude Code AI Agent Skill, skills.lc](https://skills.lc/npolgado/.nporc/npolgado-nporc-claude-skills-vault-health-skill-md) — community skill checking orphans, dead ends, and broken links.
- ["Claude Code + Obsidian Memory Is Incredibly Powerful" (YouTube)](https://www.youtube.com/watch?v=Npchvg2cEKo) — general Claude Code + Obsidian memory workflow video, supporting context rather than a direct diagnostic companion.

## Appendix C — Reading List

- [llm-wiki.md gist by Andrej Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — the canonical source pattern the whole book builds on
- [breferrari/obsidian-mind](https://github.com/breferrari/obsidian-mind) — the published Obsidian + Claude Code vault behind several of the book's subagents
- [logancyang/obsidian-copilot](https://github.com/logancyang/obsidian-copilot) — local-embedding Obsidian Copilot plugin
- [YishenTu/claudian](https://github.com/YishenTu/claudian) — Obsidian plugin embedding Claude Code as an editor panel
- [mordechaipotash/brain-mcp](https://github.com/mordechaipotash/brain-mcp) — cross-tool AI conversation-history search
- [MemPalace/mempalace](https://github.com/MemPalace/mempalace) — heavyweight open-source AI memory system
- [Nate Herk | AI Automation — YouTube channel](https://www.youtube.com/@nateherk) — home of the "Andrej Karpathy Just 10x'd Everyone's Claude Code" video
- [KJ Rainey — "How To Build The ULTIMATE AI Second Brain" video](https://www.youtube.com/watch?v=4l8MXYUqGaA)
- [Cole Medin — "Full Guide - Build Your Own AI Second Brain with Claude Code" video](https://www.youtube.com/watch?v=1FiER-40zng)

