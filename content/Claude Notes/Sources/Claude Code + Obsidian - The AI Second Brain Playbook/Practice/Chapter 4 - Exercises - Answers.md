Back to chapter: [[Chapter 4 - Your 5-Folder Vault, In One Sitting]]

# Chapter 4 - Exercises - Answers

**1. Migrating a 400-note flat vault**
Create the five folders at the vault root first, exactly as in Step 3. Do not sort the 400 existing notes into the new folders individually on day one. Instead, move the entire existing pile into `_archive/`, following the chapter's explicit instruction for pre-existing material. Then build and run the smoke test to confirm Claude Code and Obsidian are talking correctly, using the new empty `_inbox/`. Reclassification of the 400 old notes happens later, in batches, during weekly review, pulling items out of `_archive/` into `projects/`, `people/`, or `daily/` only as they become relevant again. The goal on day one is a working loop, not a perfectly sorted vault.

**2. Numeric prefixes vs underscore convention**
Command: `mkdir -p 01-inbox 02-projects 03-daily 04-people 05-archive`. Each README content stays identical in substance to the book's versions; only the folder name in the path changes. Tradeoff of numeric prefixes: sort order is fully explicit and matches a fixed priority ranking, which is useful if you want control over all five folders' positions, not just two. Tradeoff of the underscore convention: it only visually distinguishes two folders (`_inbox`, `_archive`) and leaves the middle three in plain alphabetical order, which is less rigid but requires fewer characters and reads more naturally as plain English folder names in links and search.

**3. Why have a separate people/ folder**
The chapter's reasoning is that time-based and entity-based information have different natural shapes: a meeting note tied only to a project will fail to surface when you are prepping for a 1:1 with a specific person, especially once that person appears across multiple unrelated projects. A dedicated `people/<name>/` folder lets Claude read everything about one person in one place regardless of which project that person is attached to, which is exactly the use case the chapter names: "When Claude preps you for a 1:1, it reads people/<name>/."

**4. Smoke test troubleshooting**
Check, in the order the chapter gives: first, confirm Claude Code was actually launched from inside the vault directory (the terminal prompt should display the vault path, not your home directory or some other folder). Second, confirm `_inbox/` exists at the vault root with `ls _inbox`. Third, confirm Claude Code has write permission to the directory, which is rarely the actual problem if Claude Code was installed without `sudo`. The chapter names launching Claude from the wrong directory as the single most common real-world cause of a failed smoke test.

**5. Three prompts for a real project**
Scaffold prompt: "Create a new project folder at projects/<slug>/. Inside it, create three files: README.md, decisions.md, and notes.md, with the README describing the project in three sentences, decisions.md with a 'Decisions' heading and an empty bulleted list, and notes.md with just a 'Notes' heading." Hand-fill step (done by you, not Claude): open decisions.md and add three real bullet points of decisions already made; open notes.md and write two paragraphs of real context. Summarize prompt: "Read the files in projects/<slug>/ and summarize what the project is, what's been decided, and what's still open. Write the summary to a new file at projects/<slug>/summary.md."

**6. The missing sixth "reference" folder**
Case for adding one: readers who accumulate durable, non-dated, non-project-specific reference material (research papers, how-to guides, permanent documentation) have nowhere clean to put it under the book's five folders; stuffing reference material into `_archive/` misrepresents it as dormant, and stuffing it into `projects/` misrepresents it as active. Case against adding one: most casual knowledge-worker use cases this book targets do not actually accumulate much durable reference material, and adding a sixth category before it is needed reintroduces the classification overhead the five-folder scheme exists to avoid. The chapter's own position, implicitly, is to start with five and add only once a real, recurring need for a sixth category appears.

Back to chapter: [[Chapter 4 - Your 5-Folder Vault, In One Sitting]]
