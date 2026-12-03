---
tags: [book-notes, claude-code, obsidian, example]
chapter: 3
---

# Worked example: Karpathy's three layers mapped onto this actual vault

This is a small, concrete demonstration of Chapter 3's abstract pattern, using this very vault as the example, so the pattern is visible as real files rather than only as a diagram.

## Layer mapping

| Karpathy's layer | What it is in the gist | What it maps to in this vault right now |
|---|---|---|
| Raw | Immutable original sources | `Sources/Claude Code + Obsidian - The AI Second Brain Playbook/` — the original book's extracted chapter text, treated as untouched source material |
| Wiki | LLM-owned markdown notes | This chapter note itself (`Chapter 3 - Karpathy's Trick.md`), the practice files, and the flashcard/cheat-sheet fragments — all written by the AI, all safe to regenerate or edit |
| Schema | The rules-of-the-road file | A future root-level `CLAUDE.md` (shipped in Chapter 5) that would tell Claude how to read this `Sources/` folder and how to write notes like this one |

## A worked Ingest log entry
If this vault were running the full Karpathy loop today, an Ingest event for this chapter would produce a `log.md` entry that looks like this:

```
2026-11-29 | Ingested: 03-karpathys-trick.txt (Chapter 3, pages 25-35)
  -> Created: Chapter 3 - Karpathy's Trick.md
  -> Created: 6 practice files under Practice/
  -> Created: fragment-ch3.md under Flashcards/
  -> Created: cheatsheet-fragment-ch3.md, links-fragment-ch3.md (root)
  -> Linked from: Chapter 2 note (previous), Chapter 4 note (next), MOC
```

## A worked index.md-style entry
The `index.md` the gist describes would carry one line per wiki page. This chapter's line would read:

```
- Chapter 3 - Karpathy's Trick — Karpathy's gist, its 3 layers/3 operations, the 3 tutorial camps, and the format-coverage gap this book closes
```

## Why this matters as a worked example
The point of this file is not to add new content about the chapter — it is to make the abstract Raw/Wiki/Schema split tangible by pointing at actual folders and actual files that already exist in this vault, so the reader can see the pattern is not hypothetical.

Back to [[Chapter 3 - Karpathy's Trick]].
