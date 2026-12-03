---
title: "Claude Code + Obsidian - The AI Second Brain Playbook - MOC"
tags: [moc, book-notes, claude-code, obsidian, ai-memory]
---

# Claude Code + Obsidian: The AI Second Brain Playbook — MOC

*Build Your AI's Long-Term Memory in a Weekend* (AI Memory Playbooks, Book 1) — J. Cook. Source: user's uploaded PDF file.

A practical, short book on giving Claude Code persistent memory of a specific Obsidian vault: a 5-folder structure, a CLAUDE.md file that actually gets read, 5 hooks that reinforce it, 4 custom skills, 3 subagents, role-specific adaptations, a scaling plan past 2,000 notes, a troubleshooting diagnostic, and a 30-day rollout plan.

## Units

| # | Chapter | One-line hook |
|---|---|---|
| 1 | [[Chapter 1 - The Memory of a Goldfish]] | Why Claude forgets everything between sessions, and the two live Reddit threads proving thousands of people feel the same pain. |
| 2 | [[Chapter 2 - Why Your Vault Becomes a Junk Drawer]] | Raw conversation dumps in Obsidian are useless noise without structure and discipline. |
| 3 | [[Chapter 3 - Karpathy's Trick]] | Andrej Karpathy's `llm-wiki.md` pattern: Raw/Wiki/Schema layers and Ingest/Query/Lint operations for an AI-maintained knowledge base. |
| 4 | [[Chapter 4 - Your 5-Folder Vault, In One Sitting]] | The whole vault in 5 folders (`_inbox/`, `projects/`, `daily/`, `people/`, `_archive/`), buildable in one sitting. |
| 5 | [[Chapter 5 - The CLAUDE.md That Doesn't Get Ignored]] | Why most CLAUDE.md files get ignored, and the 7-section template that doesn't. |
| 6 | [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]] | SessionStart, UserPromptSubmit, PostToolUse, PreCompact, and Stop — the 5 hooks that enforce the rules CLAUDE.md only states. |
| 7 | [[Chapter 7 - Skills That Pay Rent (-capture, -daily, -plan, -process-inbox)]] | 4 custom slash commands that automate the vault's recurring workflows. |
| 8 | [[Chapter 8 - Three Subagents That Pay Rent]] | brag-spotter, slack-archaeologist, and cross-linker — delegated specialists instead of one overloaded main session. |
| 9 | [[Chapter 9 - Your Role, Your Vault (PMs, Founders, Freelancers, Knowledge Workers)]] | How PMs, founders, freelancers, and knowledge workers each adapt the same base system. |
| 10 | [[Chapter 10 - Memory at 2,000 Notes]] | What breaks at scale, and the local-embedding (Ollama + obsidian-copilot) semantic search fix. |
| 11 | [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]] | The 4 real failure modes (dead links, schema decay, privacy/trust, abandonment) and a first diagnostic pass. |
| 12 | [[Chapter 12 - Ship the Next 30 Days]] | The full day-by-day rollout calendar for building the whole system from scratch. |
| A | [[Appendix A - The Copy-Paste Artifacts Pack]] | Every artifact in the book, consolidated as one clonable `.claude/` project tree. |
| B | [[Appendix B - The 20-Minute Vault Diagnostic]] | The full copy-paste diagnostic: 5-question check, folder-mapping worksheet, `link-check.sh`, and the quick-reference card. |
| C | [[Appendix C - Reading List]] | Karpathy's gist, 5 GitHub repos, 3 YouTube channels, 2 subreddits — where to go next. |

## How the units build on each other

```mermaid
flowchart TD
    C1[Ch1: The problem — goldfish memory] --> C2[Ch2: Why naive vaults fail]
    C2 --> C3[Ch3: Karpathy's Raw/Wiki/Schema pattern]
    C3 --> C4[Ch4: The 5-folder vault]
    C4 --> C5[Ch5: CLAUDE.md]
    C5 --> C6[Ch6: 5 hooks enforce CLAUDE.md]
    C6 --> C7[Ch7: 4 skills automate workflows]
    C7 --> C8[Ch8: 3 subagents delegate specialist work]
    C8 --> C9[Ch9: Persona-specific adaptations]
    C4 --> C10[Ch10: Scaling past 2,000 notes]
    C6 --> C11[Ch11: Diagnosing failures]
    C9 --> C12[Ch12: 30-day rollout plan]
    C10 --> C12
    C11 --> C12
    C12 --> AppA[App A: Copy-paste artifacts pack]
    C5 --> AppA
    C6 --> AppA
    C7 --> AppA
    C8 --> AppA
    C11 --> AppB[App B: Full diagnostic]
    AppB --> AppC[App C: Reading list]
```

## Vault structure this source produced

```
Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/
  Chapter 1-12 - <Title>.md              (12 chapter unit notes)
  Appendix A/B/C - <Title>.md             (3 appendix unit notes)
  Claude Code + Obsidian ... - MOC.md             (this file)
  Claude Code + Obsidian ... - Canvas.canvas       (curated visual board)
  Claude Code + Obsidian ... - Cheat Sheet.md      (merged, one entry per concept)
  Claude Code + Obsidian ... - Links.md            (merged, every external link used)
  Claude Code + Obsidian ... - Study Plan.md       (built once you answer the study-plan questions)
  Examples/
    5-Folder-Vault-Template/            (Ch4 — real _inbox/projects/daily/people/_archive structure)
    Ch3-Karpathy-Pattern-Mapped.md
    Ch5-CLAUDE.md                        (Ch5 — real worked CLAUDE.md)
    Ch6-Hooks/                           (Ch6 — 5 real hook scripts + settings.json)
    Ch7-Skills/                          (Ch7 — 4 real custom commands)
    Ch8-Subagents/                       (Ch8 — 3 real subagent definitions)
    Ch9-Persona-Variants.md
    Ch10-Semantic-Search-Setup/
    Ch11-Troubleshooting-Checklist.md
    Ch12-30-Day-Plan.md
    Appendix-A-Artifacts/                (App A — the full consolidated .claude/ project tree)
    Appendix-B-Vault-Diagnostic.md       (App B — the full copy-paste diagnostic)
  Images/                                (4 real figures extracted from the book: Ch4, Ch8, Ch9, Ch12)
  Practice/
    <Unit> - Exercises.md / - Answers.md
    <Unit> - Quiz.md / - Answers.md
    <Unit> - First-Principles Assignments.md / - Answers.md    (all units except Appendix C)
  Flashcards/
    Claude Code + Obsidian ... - Flashcards.md   (merged deck, ~215 cards across all 15 units)
```

## Study coverage overview

| Unit | Exercises | Quiz questions | First-principles assignments | Flashcards |
|---|---|---|---|---|
| Ch1 | 6 | 17 (7M/5H/5VH) | 5 | 17 |
| Ch2 | 6 | 22 (8M/7H/7VH) | 5 | 15 |
| Ch3 | 6 | 20 (7M/7H/6VH) | 5 | 16 |
| Ch4 | 6 | 21 | 5 | 15 |
| Ch5 | 6 | 22 (8M/7H/7VH) | 5 | 16 |
| Ch6 | 6 | 21 | 5 | 18 |
| Ch7 | 6 | 23 | 5 | 17 |
| Ch8 | 6 | 20 (7M/7H/6VH) | 5 | 15 |
| Ch9 | 6 | ~20 | 5 | 16 |
| Ch10 | 6 | 20 (7M/7H/6VH) | 5 | 15 |
| Ch11 | 6 | 18 | 5 | 16 |
| Ch12 | 6 | 21 (7M/7H/7VH) | 5 | 16 |
| App A | 6 | 21 | 5 | 17 |
| App B | 6 | 20 (7M/7H/6VH) | 5 | 16 |
| App C | 4 (lighter) | 8 (single-tier) | — (skipped, light treatment) | 10 |

Total: roughly 86 exercises, ~270 quiz questions, 65 first-principles assignments, and ~215 flashcards across the whole book.

## Open decisions flagged across units

- Which persona (Chapter 9) best matches you — PM, founder, freelancer, or general knowledge worker — and whether the generic build in this vault needs further adaptation for your specific role.
- Whether to run the vault diagnostic (Appendix B / Chapter 11) now, before customizing further, or after you've lived with the base system for a few weeks.
- Whether to adopt the real example artifacts in `Examples/` as-is or treat them as drafts to rewrite with your own project context — none of them were built against a specific project of yours, since no such context was given when this source was processed.
- Whether semantic search (Chapter 10, Ollama + obsidian-copilot) is worth the setup cost before you actually hit the 2,000-note scale problem it solves.

## Recurring theme

Every unit converges on the same idea stated different ways: a system only "pays rent" (Chapter 7's own phrase) if it is used daily and verified periodically — CLAUDE.md, hooks, skills, and subagents all exist to make that daily use cheap and the periodic verification (Chapter 11 / Appendix B) catches drift before it compounds into abandonment.

## Links

- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
- Flashcard deck: [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]
- Links note: [[Claude Code + Obsidian - The AI Second Brain Playbook - Links]]
- Canvas board: [[Claude Code + Obsidian - The AI Second Brain Playbook - Canvas]]
- Study Plan: [[Claude Code + Obsidian - The AI Second Brain Playbook - Study Plan]] (built once you answer the study-plan questions)
