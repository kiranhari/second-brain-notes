---
title: "Obsidian Second Brain: Cheat Sheet"
tags: [book-notes, cheat-sheet, obsidian, second-brain]
---

# Obsidian Second Brain: Cheat Sheet

One-page, low-prose quick reference for every named term, shortcut, plugin, and pattern across all 10 chapters. See [[Obsidian Second Brain - MOC]] for the full map. See each linked chapter note for the full explanation.

## Chapter 1: Setting Up Obsidian
- **Vault**: a plain folder on disk. Every note is a `.md` text file, with no proprietary database and no lock-in. See [[Chapter 1 - Setting Up Obsidian]].
- **`[[Double Brackets]]`**: the single most important feature. It links two notes and populates both notes' Backlinks panels automatically.
- **Live Preview mode**: the default editing mode. It renders formatting inline without a separate preview pane.
- **Backlinks panel**: in the right sidebar. It shows every note that links *to* the current note.
- **Graph View**: `Ctrl/Cmd+G`. It visualizes notes as nodes and links as edges. It is sparse at first and becomes useful after months of linking.
- **Command Palette**: `Ctrl/Cmd+P`. It gives instant access to every command by keyword.
- Sync options: **Obsidian Sync** ($10/mo, official), **iCloud Drive** (free, Apple-only), **Google Drive/Dropbox** (free, occasional conflicts), **Obsidian Git** (free, needs Git, covered in Ch.9).

### Keyboard shortcuts quick-reference
| Action | Windows/Linux | macOS |
|---|---|---|
| Command Palette | `Ctrl+P` | `Cmd+P` |
| Quick Open (search notes) | `Ctrl+O` | `Cmd+O` |
| New note | `Ctrl+N` | `Cmd+N` |
| Graph View | `Ctrl+G` | `Cmd+G` |
| Toggle Edit/Reading | `Ctrl+E` | `Cmd+E` |
| Start internal link | `[[` | `[[` |
| Search all notes | `Ctrl+Shift+F` | `Cmd+Shift+F` |
| Today's Daily Note (Ch.9 custom) | `Ctrl+D` | `Cmd+D` |
| Insert current date (Ch.9 custom) | `Ctrl+Shift+D` | `Cmd+Shift+D` |
| Toggle left sidebar (Ch.9 custom) | `Ctrl+\` | `Cmd+\` |
| Toggle a checkbox (Ch.9 custom) | `Ctrl+Enter` | `Cmd+Enter` |

## Chapter 2: PARA Folder System
- **PARA**: Projects / Areas / Resources / Archive, organized by *actionability* (how you currently relate to information), not topic. Created by Tiago Forte. See [[Chapter 2 - PARA Folder System]].
- **Projects**: a definite goal plus a horizon. A finished project archives.
- **Areas**: an ongoing responsibility with no end date, maintained indefinitely.
- **Resources**: reference material you are interested in, with no personal accountability attached.
- **Archive**: cold storage for anything no longer active, not a trash can.
- **The Areas vs. Resources test**: personal accountability. Are you *responsible* for it, or just *interested* in it?
- **Inbox rule**: everything captured goes to `00-Inbox` first. Never stop to classify mid-capture.
- Decision tree: active project, go to Projects. Ongoing responsibility, go to Areas. Reference with no obligation, go to Resources. No longer active, go to Archive. If you do not know, go to Inbox. Full version: [[Where Does This Go - Quick Reference]].

## Chapter 3: The Daily Capture
- **Daily Note**: one auto-created note per day, combining a journal, a capture log, and a task list. See [[Chapter 3 - The Daily Capture]].
- **Forgetting curve**: unrehearsed thoughts decay within minutes. This is the reason immediate capture matters (Ebbinghaus, 1885).
- **Cognitive offloading**: once you trust the vault to hold a thought, working memory clears and focus sharpens.
- **Capture bar**: the test for a capture. Ask, will this still matter in six months?
- **QuickAdd**: a global hotkey opens a capture prompt and appends straight to today's note (full setup in Ch.5).
- **Three-way Inbox triage**: move it, elaborate it, or delete it. Do this during the weekly review, never mid-capture.
- **Ghost note**: link to a note with `[[brackets]]` before it exists, and Obsidian creates a placeholder. It activates once you write the note.
- Three essential templates: **Book Note**, **Meeting Note**, **Article Summary**. Each has frontmatter plus structured sections, built once and reused for years.

## Chapter 4: The Zettelkasten Method
- **Zettelkasten**: German for "slip-box". Niklas Luhmann's method of atomic, linked notes (90,000+ index cards). See [[Chapter 4 - The Zettelkasten Method]].
- **Fleeting note**: a quick, unpolished, temporary capture (your Daily Note captures count as these).
- **Literature note**: a summary of something read or watched, in your own words, never copy-pasted quotes.
- **Permanent note**: your own original idea, claim-titled and linked. "The heart of the Zettelkasten." About one per week is a healthy rate.
- **The Permanent Note Formula**: one idea per note, your own words, always link, and a title that states a claim rather than a topic.
- **MOC (Map of Content)**: a navigation hub linking a cluster of related permanent notes, not a summary.
- **Bridge note**: a note connecting two otherwise-separate graph clusters, often your most original insight.
- **PARA vs. Zettelkasten**: PARA answers *where* (folders, actionability). Zettelkasten answers *what and how it connects* (network, content). "The folder determines navigation. The links determine thinking."

## Chapter 5: The 10 Essential Plugins
See [[Chapter 5 - The 10 Essential Plugins]] and the deep-dive [[Bases vs Dataview - 2026 Decision Notes]].

### Plugins quick-reference
| # | Plugin | What it does | Cost |
|---|---|---|---|
| 1 | **Dataview** | Query the vault like a database: live tables and lists from frontmatter and tags | Free |
| 2 | **Templater** | Dynamic templates: JS execution, user prompts, date math, file ops | Free |
| 3 | **Calendar** | Visual monthly calendar in the sidebar. Click to open any Daily Note | Free |
| 4 | **Tasks** | Global task queries across the whole vault: due dates, priority, recurrence | Free |
| 5 | **Periodic Notes** | Extends Daily Notes to Weekly/Monthly/Yearly, each auto-templated | Free |
| 6 | **Excalidraw** | Hand-drawn-style whiteboard embedded in notes | Free |
| 7 | **Obsidian Git** | Auto-commits and pushes the vault to GitHub on a schedule: free version history and backup | Free |
| 8 | **Natural Language Dates** | `@next Friday` auto-converts to a formatted date link | Free |
| 9 | **QuickAdd** | Global hotkey opens a capture prompt and appends to today's note | Free |
| 10 | **Smart Connections** | AI semantic search that surfaces conceptually related notes | Free (local) or small API cost |
| n/a | **Bases** (2026, core) | Native database-style Table/List/Cards/Kanban/Map views over frontmatter, no install | Free, built-in |

- **Install discipline**: four clicks (Settings, Community Plugins, Browse, Install/Enable). Install slowly, one at a time, with real gaps between each.
- **Bases vs. Dataview**: Bases reads frontmatter only. It has no inline `field:: value` syntax, no task-level queries, and no JS. Check Bases first, and add Dataview only for a gap you checked yourself.

## Chapter 6: Complete Obsidian Workflows
See [[Chapter 6 - Complete Obsidian Workflows]].
- **Daily workflow (15 min)**: Morning (5 min), review yesterday, write **Top 3 Priorities** (outcomes, not tasks), check the calendar. Evening (10 min), process the Inbox (delete, move, or convert), write a 3-line Evening Reflection, and write one permanent note.
- **Weekly review (30 min, Sundays, 4 movements)**: review Daily Notes (10 min), then review Projects and the Project Dashboard (10 min). Then plan next week's Top 3 (5 min), then do maintenance on the graph, Inbox, and MOCs (5 min).
- **Monthly review (1 hr, first Sunday, 4 questions)**: what did I learn, which Areas need attention, start/stop/continue for each project, and one system adjustment.
- **Top 3 Priorities**: outcomes, explicitly not a task list.
- The loops nest: daily feeds weekly, weekly feeds monthly, monthly informs the next daily.

## Chapter 7: Run Your Projects Inside Obsidian
See [[Chapter 7 - Run Your Projects Inside Obsidian]].
- **Project Note anatomy**: frontmatter has `Status` (Active/On Hold/Completed/Archived), `Due`, and `Client`. The body has Tasks (`due::` syntax), Meeting Notes, Resources, and Next Actions.
- **Decisions Made**: a timestamped log inside the Project Note. It is the most-skipped section, and the one that pays off most.
- **Project Dashboard**: one note with three Dataview/Bases queries (Active, On Hold, Completed This Month) that read frontmatter live.
- **`due::` syntax**: Tasks-plugin notation that makes a checkbox's date queryable vault-wide.
- **n8n**: free, self-hosted automation. It bridges external triggers (CRM, e-signature) to auto-create or auto-update vault notes through the Local REST API plugin.
- Team-collaboration ceiling: this whole model assumes a single maintainer and breaks down for real-time multi-person editing.

## Chapter 8: AI Inside Your Second Brain
See [[Chapter 8 - AI Inside Your Second Brain]].
- **Semantic search**: matches by *meaning*, not keywords. It finds relevant notes even with zero shared vocabulary.
- **Smart Connections**: builds note embeddings. A passive "Smart View" sidebar shows 5 to 10 related notes, and a Smart Chat panel answers questions grounded in your own notes. Runs local (free, private) or through the OpenAI API (small cost).
- **Copilot**: full chat with `[[note]]`-referenced context. It summarizes, connects ideas across notes, and drafts from bullets.
- Division of labor, in the book's own words: *"Smart Connections finds the relevant notes you did not think to search for. Copilot helps you think with the notes once you have them."*
- **The closing test**: does the vault feel like coming home to your own mind, or like consulting a well-read stranger?

## Chapter 9: Advanced Obsidian Tips and Customization
See [[Chapter 9 - Advanced Obsidian Tips and Customization]]. Seven independent reference topics. Pick one at a time, and do not implement all at once.
1. **CSS Snippets**: Settings, Appearance, CSS snippets folder, create a `.css` file, toggle it on. No restart needed.
2. **Custom Hotkeys**: Settings, Hotkeys, search the command, assign a combination. The goal is never leaving the keyboard.
3. **Workspace Layouts**: save and switch named panel arrangements (Writing, Research, Review modes).
4. **Canvas**: a built-in infinite whiteboard. `.canvas` files behave like any vault file (searchable, in the graph).
5. **Publishing**: Obsidian Publish ($8/mo, zero setup) compared with Quartz (free, self-hosted, needs GitHub/terminal comfort).
6. **Mobile Workflow**: a minimal toolbar, readable line length, 17px+ font, and a one-tap capture shortcut.
7. **Writers' workflow**: `Writing/Books/[Title]/manuscript/` (one file per chapter), plus `research/`, Novel Word Count, Pandoc for DOCX export, and Hider/Typewriter Scroll for focus mode.

## Conclusion
See [[Conclusion - Your Second Brain Is Alive]].
- **The book's five metaphors**: Structure (PARA), then Nervous system (Zettelkasten), then Heartbeat (workflows), then Command center (projects/Dataview), then Intelligence (AI layer).
- **"Consistency beats architecture"**: a merely-adequate system used daily beats an excellent system used rarely.
- **The three-notes challenge**: a capture (one paragraph), a literature note (one idea, your own words, linked), and a permanent note (your own original claim). This is the one piece of homework that cannot be delegated.
- Narrative compounding timeline (the author's own experience, not a study): month 3, a search finds something half-forgotten. Month 6, a cross-book connection surfaces while writing. Month 12, vault prep before a meeting changes the outcome.

## If you are trying to... (quick lookup)
| You are trying to... | See |
|---|---|
| Decide which folder a note belongs in | [[Where Does This Go - Quick Reference]], Ch.2 |
| Write a note that actually compounds | Ch.4's Permanent Note Formula |
| Stop losing ideas during the day | Ch.3's Daily Note and capture bar |
| Track a project without Notion/Asana | Ch.7's Project Note and Dashboard |
| Pick plugins without overwhelming the vault | Ch.5 and [[Bases vs Dataview - 2026 Decision Notes]] |
| Query your own notes with AI | Ch.8 (Smart Connections and Copilot) |
| Build a repeatable review habit | Ch.6's daily/weekly/monthly loops |
| Customize look, feel, and shortcuts | Ch.9 |

## Related
- MOC: [[Obsidian Second Brain - MOC]]
- Flashcards: [[Obsidian Second Brain - Flashcards]]
- Links: [[Obsidian Second Brain - Links]]
- Quick reference: [[Where Does This Go - Quick Reference]]
- Deep-dive: [[Bases vs Dataview - 2026 Decision Notes]]
