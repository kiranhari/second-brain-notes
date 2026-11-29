---
title: "Sources - Index"
tags: [moc, source-notes, index]
---

# Sources - Index

Index of every source processed into this vault via the book-to-obsidian-notes workflow (books, blog posts, articles, papers, or the user's own notes). Each source lives in its own folder under `Claude Notes/Sources/` with unit notes, a source-level MOC, a Cheat Sheet, a flashcard deck, a Links note, and any worked examples or follow-up guides.

Books completed before this convention existed still live in `Claude Notes/Books/`, see [[Books - Index]], and were left in place rather than silently restructured.

## Sources

- [[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]] (book) — Martin Kleppmann & Chris Riccomini. Deep technical reference on data systems: storage engines, replication, sharding, transactions, distributed systems, batch/stream processing. *(in progress — Chapters 1-6 done of 14, each with original book figures, exercises, a tiered quiz, first-principles assignments, and flashcards; Cheat Sheet and Links note growing per chapter; MOC, Canvas, and Study Plan not yet built)*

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
