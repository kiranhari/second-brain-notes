---
title: "Sources - Index"
tags: [moc, source-notes, index]
---

# Sources - Index

Index of every source processed into this vault via the book-to-obsidian-notes workflow (books, blog posts, articles, papers, or the user's own notes). Each source lives in its own folder under `Claude Notes/Sources/` with unit notes, a source-level MOC, a Cheat Sheet, a flashcard deck, a Links note, and any worked examples or follow-up guides.

Books completed before this convention existed still live in `Claude Notes/Books/`, see [[Books - Index]], and were left in place rather than silently restructured.

## Sources

- [[AI Engineering - MOC|AI Engineering]] (book) — Chip Huyen. Technical reference on building applications on top of foundation models: foundation models, evaluation, prompt engineering, RAG and agents, finetuning, dataset engineering, inference optimization, and production architecture. *(complete — all 10 chapters + Epilogue, each with original book figures, exercises, a tiered quiz, first-principles assignments, and flashcards; Cheat Sheet, Links note, MOC, Canvas, and Study Plan all built)*
- [[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]] (book) — Martin Kleppmann & Chris Riccomini. Deep technical reference on data systems: storage engines, replication, sharding, transactions, distributed systems, batch/stream processing. *(complete — all 14 chapters with beginner scaffolding, original book figures, 12 runnable examples, exercises, tiered quizzes, first-principles assignments, and flashcards; Amateur's Foundation, Architecture Decision Quick Reference, Cheat Sheet, Links note, MOC, Canvas, and Study Plan all built)*
- [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian: The AI Second Brain Playbook]] (book) — J. Cook. Practical guide to giving Claude Code persistent memory of an Obsidian vault: 5-folder structure, CLAUDE.md, hooks, skills, subagents, role adaptations, scaling, diagnostics, 30-day rollout. *(complete — Chapters 1-12 + Appendices A-C, each with exercises, a tiered quiz, first-principles assignments, flashcards, and real example artifacts; MOC and Canvas built; Study Plan not yet built — pending the user's goal/timeline/pace answers)*
- [[Hands-On Large Language Models - MOC|Hands-On Large Language Models]] (book) — Jay Alammar & Maarten Grootendorst. Technical reference on LLMs: tokenization, Transformer internals, classification, clustering, prompt engineering, agents, RAG, multimodal models, and fine-tuning (LoRA, QLoRA, DPO). *(complete — all 12 chapters, each with original book figures, a runnable example, exercises, a tiered quiz, first-principles assignments, and flashcards; Cheat Sheet, Links note, MOC, and Canvas built; Study Plan not yet built — pending the user's goal/timeline/pace answers)*
- [[Database Internals - MOC|Database Internals]] (book) — Alex Petrov. Deep technical reference on storage engines (B-Trees, file formats, transactions, LSM Trees) and distributed systems (failure detection, leader election, replication, consensus). *(complete — all 14 chapters + both Part conclusions, each with original book figures, exercises, a tiered quiz, first-principles assignments, and flashcards; Cheat Sheet, Links note, MOC, Canvas, and a 7-week Study Plan all built)*

## Folder convention for new sources

```
Claude Notes/
  Sources/
    <Source Title>/
      Chapter 1 - <Title>.md
      Chapter 2 - <Title>.md
      ...
      Conclusion - <Title>.md            (if applicable)
      <Source Title> - MOC.md
      <Source Title> - Canvas.canvas      (curated visual board, multi-unit sources)
      <Source Title> - Cheat Sheet.md     (one-page quick reference)
      <Source Title> - Study Plan.md      (built last, personalized schedule)
      Where Does This Go - Quick Reference.md   (if the source has a classification system)
      Archive/                            (local snapshot of fetched web content, if opted in)
      Examples/
      Images/
      Practice/
        Chapter N - Exercises.md / - Answers.md
        Chapter N - Quiz.md / - Answers.md
        Chapter N - First-Principles Assignments.md / - Answers.md
      Flashcards/
        <Source Title> - Flashcards.md
      <Source Title> - Links.md
      <Practical Setup Guide>.md     (if applicable)
      <Use Case Guide>.md            (if applicable)
```

Add a new line above for each source as it's completed (or mark "in progress" with a status note, as above).
