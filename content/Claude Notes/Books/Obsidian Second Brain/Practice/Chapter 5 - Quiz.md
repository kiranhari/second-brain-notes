---
tags: [practice, quiz]
---
# Chapter 5 — Quiz

## Medium

**M1.** What does Dataview fundamentally do to your vault?
A. Converts markdown files into a relational SQL database on disk
B. Reads notes' metadata/content to generate live, auto-updating tables and lists
C. Automatically writes new notes based on your reading history
D. Replaces the need for frontmatter in any note

**M2.** Which plugin is described as "a command palette for your capture workflows," built around custom hotkey-bound actions?
A. Templater
B. Natural Language Dates
C. QuickAdd
D. Periodic Notes

**M3.** What does the Calendar plugin use to indicate how much was written on a given day?
A. A numeric word count displayed on the cell
B. Darker shading on days with more writing
C. A colored border matching the note's tags
D. An icon showing the note's linked project

**M4.** According to the chapter, what is the main functional difference between the core Templates plugin and Templater?
A. Templater only works on mobile
B. Core Templates can run JavaScript; Templater cannot
C. Templater supports dynamic variables, prompts, and JavaScript; core Templates only inserts static text
D. There is no real difference, Templater is just a reskin

**M5.** What must happen before Obsidian Git can start auto-backing up your vault?
A. Nothing — it works immediately on install with no setup
B. You must first initialize the vault folder as a Git repo and connect it to a remote
C. You must pay for a GitHub Pro subscription
D. You must disable all other community plugins first

## Hard

**H1.** A note about "creative constraints" from 2022 and a note about "design under brand guidelines" from 2024 share zero keywords. Which plugin is specifically designed to surface a connection between them anyway, and why does that work?
A. Dataview — because it can query by date range across years
B. Smart Connections — because it compares semantic embeddings, not keyword overlap
C. Tasks — because it tracks when each note was created
D. Calendar — because both notes exist in the vault's timeline

**H2.** You want a single note that shows every unchecked task across your entire vault that is due before tomorrow. Which plugin and feature combination does this?
A. Dataview's `LIST FROM ""` query
B. The Tasks plugin's global query syntax (`not done`, `due before tomorrow`)
C. Templater's `tp.date.now()` function
D. The core Templates plugin's folder scanning

**H3.** Why does the chapter recommend adding frontmatter fields like `author:`, `rating:`, `date-read:` to the Book Note template specifically in the context of Plugin 1?
A. Frontmatter is required for any note to be valid markdown
B. It makes each book note automatically queryable by Dataview without manual database entry
C. It's purely cosmetic and has no functional effect
D. It's required for the Calendar plugin to recognize the note as a book

**H4.** What's the key operational difference between how Smart Connections' local model option and its OpenAI API option behave?
A. The local option is slower but otherwise functionally identical in every way including privacy
B. The OpenAI API option is free; the local option costs money
C. The local option keeps all data on your computer and is free but slightly less accurate; the API option costs a small amount and is slightly more accurate
D. The local option cannot index more than 10 notes

**H5.** In the book's "typical day" walkthrough, what triggers the Dataview reading dashboard to update when you finish a book?
A. You manually re-run the Dataview query every time
B. The new book note's frontmatter automatically populates the dashboard, since the query reads frontmatter live
C. Obsidian Git commits the change and that triggers the dashboard
D. The Calendar plugin notifies Dataview of the new file

## Very Hard

**VH1.** Bases (the 2026 core plugin) and Dataview both can produce the chapter's "Reading Dashboard" (a table of book notes by rating). What is the one concrete capability gap that would force you back to Dataview even for this simple-looking dashboard, if your book note template used an inline `rating:: 8` written in the note body instead of frontmatter?
A. There is no gap — Bases handles inline fields identically to Dataview
B. Bases only reads YAML frontmatter, not inline `field:: value` syntax in the note body, so an inline rating would not appear in a Bases table at all
C. Bases requires a paid add-on to read any numeric field
D. Dataview also cannot read inline fields, so neither would work

**VH2.** The chapter frames QuickAdd as "arguably the most powerful capture tool available," referencing Chapter 3's claim that "friction is the enemy of the capture habit." Which other plugin in this chapter most directly competes with QuickAdd for reducing capture friction, and what is the key difference in *what* each one reduces friction for?
A. Natural Language Dates — it reduces friction for typing dates, not for capturing arbitrary thoughts; QuickAdd reduces friction for the act of capture itself regardless of content type
B. Calendar — it reduces friction for navigating past notes, which is the same thing QuickAdd does
C. Obsidian Git — it reduces friction for backups, which is unrelated to capture
D. Smart Connections — it reduces friction for linking, which is identical to QuickAdd's purpose

**VH3.** If you installed all 10 plugins simultaneously on day one, which specific piece of community research elsewhere in this project (not this chapter's own text) predicts the most likely failure mode, and what is it?
A. The research predicts better results from installing everything at once since integration value is immediate
B. The research (echoed from Ch.1 and this chapter's own community section) predicts "system-building" overwhelm — spending more time configuring than actually writing notes, the single most common beginner failure pattern
C. There is no documented risk; the book's own "Putting the Plugins Together" section shows this is the intended steady state from day one
D. The only risk identified is a performance slowdown, not a behavioral one
