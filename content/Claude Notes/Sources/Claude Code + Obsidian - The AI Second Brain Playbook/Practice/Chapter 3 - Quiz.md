---
tags: [book-notes, claude-code, obsidian, quiz]
chapter: 3
---

# Chapter 3 - Quiz

Back to [[Chapter 3 - Karpathy's Trick]].

## Medium

1. Who posted the `llm-wiki.md` gist this chapter is built around?
   A. Nate Herk
   B. Cole Medin
   C. Andrej Karpathy
   D. KJ Rainey

2. What are the three layers named in the gist?
   A. Input, Model, Output
   B. Raw, Wiki, Schema
   C. Draft, Review, Publish
   D. Source, Index, Cache

3. What are the three operations named in the gist?
   A. Ingest, Query, Lint
   B. Capture, Sort, Archive
   C. Read, Write, Delete
   D. Import, Search, Export

4. What does `index.md` serve as, according to the chapter?
   A. A backup copy of every raw file
   B. A topic-organized catalog of the wiki's contents
   C. A list of broken links only
   D. The CLAUDE.md schema file itself

5. What does `log.md` track?
   A. Every query ever asked
   B. Every linting pass and its results
   C. The chronological record of every Ingest event
   D. A list of all plugins installed

6. Which tool does Karpathy name as one optional retrieval option, without requiring it?
   A. Dataview
   B. qmd
   C. Pinecone
   D. Whisper

7. Which chapter view-count figure is given for Nate Herk's video in the text?
   A. 55,204
   B. 45,219
   C. 417,275
   D. 866,518

## Hard

8. Which camp does the chapter describe as staying closest to the gist as written, with minimal tools beyond Claude Code and a text editor?
   A. Tool-ensemble camp
   B. Obsidian-plus camp
   C. Markdown-purist camp
   D. Hybrid-retrieval camp

9. Which plugins are named as examples of the obsidian-plus camp's typical additions?
   A. Dataview, Templater, obsidian-copilot
   B. Excalidraw, Kanban, Calendar
   C. qmd, Whisper, Otter
   D. Git, Sync, Publish

10. According to the chapter, what does the tool-ensemble camp typically add that the other two camps don't?
    A. A text editor
    B. A vector database and an MCP retrieval server
    C. A CLAUDE.md file
    D. Markdown formatting rules

11. Where does this book position itself relative to the three camps?
    A. Fully inside the tool-ensemble camp from day one
    B. Between the markdown-purist and obsidian-plus camps, deferring tool-ensemble pieces to later chapters
    C. Fully inside the obsidian-plus camp, rejecting markdown-purist entirely
    D. Outside all three camps, using a fourth undisclosed approach

12. Which chapters does the book reserve for tool-ensemble-camp topics specifically?
    A. Chapters 1 and 2
    B. Chapters 4 and 5
    C. Chapters 9 and 10
    D. Chapters 11 and 12

13. What does the chapter say about how Claude Code should handle a PDF dropped into `_inbox/`?
    A. Claude should read the PDF directly inside the vault session every time
    B. The PDF should be extracted to markdown first, e.g. via `pdftotext`, before Claude reads it
    C. PDFs are unsupported and must be manually retyped
    D. PDFs should be converted to audio and transcribed

14. What role does Karpathy's gist assign to the Schema layer?
    A. It is optional and rarely used
    B. It is the contract between you and the model, telling the AI how to read and write the wiki
    C. It stores the immutable raw source files
    D. It replaces the need for an index.md file

## Very Hard

15. The chapter attributes the recent tutorial wave to three signals lining up at once. Which of the following is NOT one of the three signals named?
    A. The weight carried by the gist coming from an OpenAI co-founder
    B. Claude Code shipping lifecycle hooks earlier in the year
    C. A primed buyer base already frustrated with Claude's memory
    D. A major price cut on Claude subscriptions

16. Which specific lifecycle hook does the chapter say is "exactly the right place to run an Ingest pass"?
    A. Stop
    B. SessionStart
    C. PreToolUse
    D. UserPromptSubmit

17. What is the chapter's stated reasoning for why Karpathy's gist does not name a 5-folder schema or list lifecycle hooks?
    A. He forgot to include them and later added an update
    B. Lifecycle hooks didn't exist yet when the gist was written, and a specific folder schema depends on the reader's own domain
    C. He considered folder schemas and hooks unnecessary for any use case
    D. He intended readers to use only the qmd tool instead

18. According to the chapter's "Format-Coverage Honest Read," what is the book's honestly declared scope?
    A. Full native support for PDFs, audio, and images with no adapters needed
    B. Text-first, with small adapters needed for anything arriving in another format
    C. Audio-first, since voice is the primary capture method recommended
    D. Image-first, since screenshots are the most common capture method

19. What specific trade-off does the chapter draw between following the gist and using a third-party tool like the one referred to as "Openclaw"?
    A. Following the gist costs one weekend of setup; the third-party tool means your data lives elsewhere and can break if the product changes
    B. The third-party tool is always cheaper in total cost of ownership
    C. There is no meaningful trade-off; both approaches are described as equivalent
    D. The gist approach requires buying additional hardware

20. Which number does the chapter give for comments on the gist's thread?
    A. 55,204
    B. 866,518
    C. 671
    D. 21

Back to [[Chapter 3 - Karpathy's Trick]].
