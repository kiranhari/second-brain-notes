---
tags: [practice, quiz, answers]
---
# Chapter 5 — Quiz — Answers

## Medium
**M1. B.** Dataview reads existing notes' metadata/content and generates live views — it doesn't create a separate SQL database (A), doesn't write new notes (C), and frontmatter is still useful/required for its most powerful queries, not replaced (D).

**M2. C.** QuickAdd is explicitly a hotkey-bound capture action system. Templater (A) is about dynamic template content, not a capture-action palette. Natural Language Dates (B) only parses date text. Periodic Notes (D) manages weekly/monthly files.

**M3. B.** Calendar uses darker shading for more-written days. There's no numeric word count on the cell itself (A), no tag-colored border (C), and no project-link icon (D) described in the chapter.

**M4. C.** This is the chapter's own stated distinction. Templater doesn't run only on mobile (A); it's core Templates that lacks JavaScript, not the reverse (B); and the two plugins are explicitly described as meaningfully different, not a reskin (D).

**M5. B.** The book's setup steps require creating a GitHub repo and connecting the local vault folder as a Git remote before the plugin can back anything up — it doesn't work out of the box (A), doesn't require a paid GitHub tier (C), and has nothing to do with other plugins being enabled (D).

## Hard
**H1. B.** Smart Connections compares semantic embeddings (meaning), which is exactly why it catches a connection between two notes that share no literal keywords — that's the chapter's own worked example. Dataview (A) and Calendar (D) work on structured metadata/dates, not meaning; Tasks (C) is unrelated to semantic similarity.

**H2. B.** This is literally the chapter's "Today's Tasks" query example using the Tasks plugin's own query language. Dataview's LIST (A) doesn't filter by task-completion status the same way; Templater (C) and core Templates (D) don't query tasks at all.

**H3. B.** The chapter's own "pro tip" states this directly — frontmatter makes every future book note automatically queryable without manual entry. It's not a markdown requirement in general (A), it's functionally significant not cosmetic (C), and it has nothing to do with the Calendar plugin (D).

**H4. C.** This is the explicit tradeoff given in the chapter: local = free + private + slightly less accurate; API = small cost + slightly more accurate. Not "otherwise identical" (A) — accuracy differs; it's not free-vs-paid in the direction stated in (B); and there's no stated note-count limit for the local option (D).

**H5. B.** The chapter's "typical day" walkthrough states the book note's frontmatter populates the dashboard automatically — that's the entire point of Dataview's live-query behavior. Manual re-running (A), Git triggering (C), and Calendar notifying Dataview (D) are not how the integration is described to work.

## Very Hard
**VH1. B.** This is the single most important, source-verified capability gap flagged in [[Bases vs Dataview - 2026 Decision Notes]]: Bases reads YAML frontmatter only. An inline `rating:: 8` written in a note's body (Dataview's inline-field syntax) is invisible to Bases — confirmed by direct testing cited in that note (Dataview showed the value, Bases showed an empty cell). (A) is the opposite of the confirmed finding; (C) and (D) are fabricated — Dataview specifically *can* read inline fields, which is exactly why the gap exists.

**VH2. A.** Natural Language Dates solves friction specifically for *date entry* ("@next Friday" → a formatted link) — a narrow, specific friction point. QuickAdd solves friction for *capture of any thought*, a broader and more general friction point — they're complementary, not competing, which is the nuance this question is testing. Calendar (B) is about navigating existing notes, not capturing new ones — not a friction-reduction tool for capture at all. Obsidian Git (C) and Smart Connections (D) solve entirely unrelated problems (backup, and discovering connections, respectively).

**VH3. B.** This is the exact failure mode surfaced by community research cited in both Chapter 1's and Chapter 5's own "what the book doesn't tell you" sections — overwhelm from configuring too much before writing anything, independently confirmed across multiple sources as the most common beginner mistake. (A) contradicts that research directly; (C) ignores the community pushback entirely, treating the book's "Putting the Plugins Together" section as prescriptive rather than describing a later steady state; (D) understates the risk — the documented failure is behavioral/habit-based, not merely a performance issue.
