---
tags: [practice, quiz]
---
# Chapter 7 — Quiz

See [[Chapter 7 - Run Your Projects Inside Obsidian]]. Answers: [[Chapter 7 - Quiz - Answers]]

## Medium

1. What frontmatter field powers the entire Project Dashboard?
   A. `Due`
   B. `Client`
   C. `Status`
   D. `Goal`

2. According to the book, which section of a project note is most often skipped despite being the most valuable?
   A. Next Actions
   B. Decisions Made
   C. Meeting Notes
   D. Resources

3. What syntax makes a task checkbox queryable by the Tasks plugin?
   A. `#task`
   B. `due::`
   C. `!!date`
   D. `@due`

4. What does the Project Dashboard use to build its live tables?
   A. A manually maintained spreadsheet
   B. The Tasks plugin
   C. Dataview reading frontmatter
   D. The Backlinks panel

5. What free automation platform does the book introduce for connecting external tools to Obsidian?
   A. Zapier
   B. n8n
   C. IFTTT
   D. Make

## Hard

1. A project's `Status` field is set to `Completed`, but it still has unchecked boxes in its Tasks section. What does the Project Dashboard do?
   A. It automatically re-opens the project
   B. It still shows the project under "Completed," regardless of task checkbox state
   C. It throws an error
   D. It hides the project entirely

2. Why does the book say Obsidian project management has a real ceiling for team use?
   A. Obsidian doesn't support Markdown tables
   B. Dataview can't read frontmatter from multiple files at once
   C. Multi-user concurrent editing and shared views aren't natively supported the way dedicated team tools provide them
   D. Mobile Obsidian can't open project notes

3. In the book's n8n CRM example, what triggers the automated project-note creation?
   A. A calendar event is created
   B. A deal's status changes to "Won" in the CRM
   C. A new email arrives
   D. The user manually runs a script

4. What is the primary reason the book gives for preferring linked project notes over a dedicated PM tool?
   A. Obsidian is free
   B. Context — a task inside a linked note carries its surrounding decisions and relationships with it
   C. Obsidian has better keyboard shortcuts
   D. PM tools don't support Markdown

5. If you query `path includes Projects/Project - Q3 Revenue Push` in a Tasks block, what will it return?
   A. Every task in the vault
   B. Only tasks whose file path contains that project's name
   C. Only completed tasks
   D. An error, since `path includes` isn't valid syntax

## Very Hard

1. Your vault has two projects both named similarly: "Fossil BE Health Check" and "Fossil Health Check - Archive." You use `path includes Fossil` in a Tasks query. What's the risk?
   A. No risk, the query is fully precise
   B. It may pull tasks from both projects since the substring "Fossil" matches both paths
   C. It will throw a syntax error
   D. It will only match the archived project

2. The book's "Decisions Made" section and this vault's `Where Does This Go` classification logic (Chapter 2) share an underlying design principle. What is it?
   A. Both rely on folder names alone
   B. Both exist specifically to reduce the cognitive cost of re-deciding or re-deriving something you've already resolved once
   C. Both require a paid plugin
   D. Neither principle is actually related

3. Combining Chapter 4's permanent-note formula with Chapter 7's project note: should a genuinely novel insight discovered *while* working on a project (not just a decision about the project itself) go in the project's Decisions Made section, or become its own permanent note?
   A. Always Decisions Made, since it happened during the project
   B. Always a separate permanent note — Decisions Made is for project-specific choices, not general ideas, per the one-idea-per-note Zettelkasten rule
   C. Neither — delete it
   D. It must go in both, duplicated

4. What boundary condition from this chapter's first-principles breakdown directly predicts the "team collaboration ceiling" flagged in the community research section?
   A. The requirement that frontmatter must use YAML
   B. The assumption that the note has a single maintainer willing to update it in real time — this breaks down under concurrent multi-person editing
   C. The requirement that Dataview must be installed
   D. The assumption that Markdown files can't contain links

5. Why might Bases (not Dataview) now be the better first choice specifically for the Project Dashboard built in this vault, even though the book only describes Dataview?
   A. Bases is faster at rendering for vaults over 10,000 notes in all cases
   B. The dashboard's three views are simple frontmatter filters/sorts — exactly what Bases, a core plugin needing no install, already covers, per [[Bases vs Dataview - 2026 Decision Notes]]
   C. Dataview was deprecated by Obsidian
   D. Bases supports JavaScript scripting and Dataview doesn't
