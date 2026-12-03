---
tags: [book-notes, claude-code, obsidian, quiz, answers]
chapter: 3
---

# Chapter 3 - Quiz - Answers

Back to [[Chapter 3 - Karpathy's Trick]].

## Medium

1. **C. Andrej Karpathy.** He posted the `llm-wiki.md` gist; Nate Herk, Cole Medin, and KJ Rainey are named only as YouTube creators who later taught the pattern.
2. **B. Raw, Wiki, Schema.** These are the chapter's three named layers. "Input, Model, Output" and "Draft, Review, Publish" are generic project-management phrasing never used in the text; "Source, Index, Cache" mixes in a real term (index) but not the actual layer names.
3. **A. Ingest, Query, Lint.** These are the three named operations. The other options reuse plausible-sounding verbs (Capture/Sort/Archive, Read/Write/Delete, Import/Search/Export) that are not the gist's terminology.
4. **B. A topic-organized catalog of the wiki's contents.** The chapter explicitly says index.md gives the LLM "a starting point for any Query." It is not a backup of raw files, not limited to broken links (that's closer to a Lint function), and not the same file as the schema.
5. **C. The chronological record of every Ingest event.** This is log.md's stated purpose, distinct from index.md's topic catalog role.
6. **B. qmd.** Named as "a local hybrid search engine for markdown files," explicitly as an optional tool. Dataview and Whisper are real tools but are named elsewhere in the chapter for different purposes (obsidian-plus plugin, audio transcription); Pinecone is never mentioned in the chapter.
7. **C. 417,275.** That figure is attributed to Nate Herk's video specifically. 55,204 is Cole Medin's, 45,219 is KJ Rainey's, and 866,518 is the cumulative total across all 21 tracked tutorials.

## Hard

8. **C. Markdown-purist camp.** Defined as staying close to the gist as written, using only Claude Code plus a text editor and possibly a CLI search tool. The tool-ensemble and obsidian-plus camps both add significantly more tooling; "hybrid-retrieval camp" is not a term used in the chapter.
9. **A. Dataview, Templater, obsidian-copilot.** These three are explicitly named as the obsidian-plus camp's typical additions. The other option sets either name real Obsidian plugins not mentioned in the chapter or mix in unrelated tools (qmd/Whisper/Otter belong to other parts of the chapter, not this camp specifically).
10. **B. A vector database and an MCP retrieval server.** This is the tool-ensemble camp's defining addition, alongside a transcription pipeline. A text editor and CLAUDE.md are present across all camps to varying degrees, not unique to this one; "markdown formatting rules" is not a named element of any camp.
11. **B. Between the markdown-purist and obsidian-plus camps, deferring tool-ensemble pieces to later chapters.** The chapter states this directly, naming Chapters 9 and 10 for the deferred tool-ensemble pieces. It does not reject camp one, nor fully commit to tool-ensemble or an unnamed fourth approach.
12. **C. Chapters 9 and 10.** Chapter 9 covers audio transcription, Chapter 10 covers semantic search — both tool-ensemble-camp topics. Chapters 1, 2, 4, 5, 11, and 12 cover other material per the chapter's own forward references.
13. **B. The PDF should be extracted to markdown first, e.g. via `pdftotext`, before Claude reads it.** The chapter gives this exact adapter pattern and explicitly says Claude handles inline PDFs unevenly across long vault sessions, so direct reading every time is the behavior being advised against, not the recommended one.
14. **B. It is the contract between you and the model, telling the AI how to read and write the wiki.** This is the chapter's explicit description of the Schema layer's role; the other options describe the Raw layer, index.md, or simply mischaracterize Schema as optional, which contradicts the text.

## Very Hard

15. **D. A major price cut on Claude subscriptions.** This is never mentioned in the chapter. The three real signals are the gist's inherent weight (from its author), Claude Code's new lifecycle hooks, and the primed buyer base already frustrated with memory loss.
16. **B. SessionStart.** The chapter states "SessionStart is exactly the right place to run an Ingest pass," distinguishing it from Stop, which it names as the right place to write back, not ingest.
17. **B. Lifecycle hooks didn't exist yet when the gist was written, and a specific folder schema depends on the reader's own domain.** This is the chapter's explicit stated reasoning. There's no claim in the text that Karpathy forgot anything, considered these unnecessary, or intended qmd as a replacement for them.
18. **B. Text-first, with small adapters needed for anything arriving in another format.** This is the chapter's explicitly declared scope. Full native PDF/audio/image support is directly contradicted by the "Format-Coverage Honest Read" section, and the chapter never claims audio-first or image-first priority.
19. **A. Following the gist costs one weekend of setup; the third-party tool means your data lives elsewhere and can break if the product changes.** This is the chapter's explicit trade-off statement, ending with the author's stated preference for the gist-based approach. The chapter does not claim cost equivalence, does not claim the third-party tool is cheaper overall, and never mentions hardware purchases.
20. **C. 671.** This is the stated number of comment-thread entries on the gist. 55,204 and 45,219-style figures are video view counts (866,518 is the cumulative total; 21 is the creator count), not comment counts.

Back to [[Chapter 3 - Karpathy's Trick]].
