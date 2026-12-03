---
title: "Chapter 5 — The 10 Essential Plugins That Transform Obsidian"
book: "[[Obsidian Second Brain - MOC|Obsidian Second Brain]]"
chapter: 5
tags: [book-notes, obsidian, second-brain, plugins]
status: done
---

# Chapter 5 — The 10 Essential Plugins That Transform Obsidian

> [!cite] Book reference
> *Obsidian Second Brain: The Complete System for Knowledge Management, Note-Taking, and Getting Things Done* — Chipak, Anderson. Chapter 5: "The 10 Essential Plugins That Transform Obsidian." Source: your uploaded EPUB; no public URL exists for this title.

> [!summary] One-line takeaway
> Ten free, actively-maintained plugins turn Obsidian from a Markdown editor into a full second-brain operating system — but install them slowly, one at a time, not all at once.

## Why this chapter matters
Obsidian's plugin ecosystem (1,000+ community plugins) is both its greatest strength and the #1 cause of beginner overwhelm. This chapter is a curated, opinionated shortlist — the ones experienced users return to regardless of workflow.

## Direct quotes from the book
> [!quote] On the trap
> "The temptation... is to install too many, too fast, and end up with a vault that feels more like a software project than a thinking tool."

> [!quote] On Dataview
> "Without Dataview, answering these questions means searching manually. With Dataview, you write one query and get a live, always-updated answer."

> [!quote] On Obsidian Git
> "Your second brain is irreplaceable... Obsidian Git prevents this with automatic, frequent, silent backups to the cloud."

> [!quote] On Smart Connections
> "As your second brain grows to hundreds or thousands of notes, some of the most valuable connections become invisible... Smart Connections reads both notes semantically and surfaces the relationship."

## The chapter in full (so you never need to go back to the source)
Obsidian's plugin directory has over a thousand community plugins — "some are brilliant, some are redundant, some are abandoned" — and the chapter's whole premise is that most of that is noise. These ten are the ones "experienced Obsidian users return to again and again, regardless of their workflow, profession, or note-taking philosophy." Every one is free and actively maintained. Installation is always the same four-click process: Settings → Community Plugins → Browse → search → Install → Enable (turning on community plugins is required once, the first time).

**Plugin 1 — Dataview.** Turns the vault into a queryable database: instead of manually tracking which books you've read, which projects are active, or which notes share a tag, you write one query and get a live, always-updated table. Queries live in ` ```dataview ` code blocks and read like simplified SQL. The book's three worked queries: a `TABLE` of book notes sorted by rating (`TABLE author, rating, "date-read" AS "Date Read" FROM #book SORT rating DESC`), a project-status table (`TABLE status, deadline, owner FROM "Projects" WHERE status != "Done" SORT deadline ASC`), and a `LIST` of everything touched in the last 7 days (`FROM "" WHERE file.mtime >= date(today) - dur(7 days)`). The "pro tip": add frontmatter (`author:`, `rating:`, `date-read:`, `tags: [book]`, `status: reading`) to your templates so every new note is automatically queryable with zero manual database entry.

**Plugin 2 — Templater.** Goes beyond the core Templates plugin's static text insertion: it supports JavaScript execution, user prompts, file manipulation, and precise date arithmetic. Where core Templates gives you `{{date}}` in a fixed format, Templater's `<% tp.date.now("YYYY-MM-DD") %>` syntax gives full control, including offsets like `-1` or `1` for yesterday/tomorrow navigation links. Setup: point Settings → Templater at your templates folder, enable "Trigger Templater on new file creation." The book shows an enhanced Daily Note template with auto-calculated yesterday/tomorrow links, and a permanent-note template that uses `tp.system.prompt(...)` to pause and ask "What is the core idea?" before populating the title and placing the cursor with `tp.cursor()`.

**Plugin 3 — Calendar.** A visual monthly calendar in the sidebar; days with a Daily Note are clickable cells, darker shading for more words written. Configure via Settings → Calendar: enable week numbers for weekly-review navigation, connect to Periodic Notes (Plugin 5) so clicking a week number opens that week's note, and set your week-start day. Turns "what did I capture on March 15th" into a single click.

**Plugin 4 — Tasks.** Extends checkboxes with due dates, scheduled dates, completion dates, priorities, and recurrence, plus — the real value — global queries that pull tasks from every note in the vault into one place while the task still physically lives in its original note (meeting note, project note, daily note). Syntax example: `- [ ] Review Q3 proposal draft 📅 2024-03-20 🔺 high priority`. The book builds two dedicated query notes: "Today's Tasks" (`not done / due on today / sort by priority`) and "Upcoming Tasks" (`not done / due after today / due before in 7 days / group by due / sort by priority`). Clicking any task in a query result jumps straight to its source note.

**Plugin 5 — Periodic Notes.** Extends the Daily Note concept to Weekly/Monthly/Yearly notes, each auto-created with its own template on first open, integrated with Calendar for sidebar navigation. Settings → Periodic Notes: enable each period, set its folder (`Periodic Notes/Weekly/`, etc.), and its date format (`YYYY-[W]WW` for weekly, `YYYY-MM` for monthly, `YYYY` for yearly). The book's Weekly Review template includes a "What I Completed / Pushed Forward / Didn't Get To" triage, a Key Insights section, Inbox Processing, Top 3 Priorities for next week, and an embedded Dataview query auto-listing every note touched that week.

**Plugin 6 — Excalidraw.** A full hand-drawn-style whiteboard built into Obsidian for visual thinking — system diagrams, mind maps, visual book summaries, workflow charts — created via the command palette ("New Excalidraw Drawing") and embedded in any note with `![[My System Diagram.excalidraw]]`. Drawings update live everywhere they're embedded, and shapes can link to notes two-way (click a shape, open its documentation note).

**Plugin 7 — Obsidian Git.** Connects the vault to a Git repository and auto-commits/pushes on a schedule — free version history and off-device backup without an Obsidian Sync subscription. Setup: create a free private GitHub repo, install Git locally, `git init` the vault folder, connect it with `git remote add origin`, then configure the plugin's auto-backup interval (book suggests every 10 minutes), enable auto-pull on startup (so new devices get the latest version), and a timestamped commit message template. Because Git tracks every change, any file can be restored from any point in history — "accidentally deleted a note three weeks ago? Check out that commit."

**Plugin 8 — Natural Language Dates.** Type `@next Friday`, `@in 3 days`, `@April 1` and it auto-converts to a properly formatted date link (e.g. `[[2024-03-22]]`) that integrates with Daily Notes and the Tasks plugin's date filtering. Removes the friction of typing exact `YYYY-MM-DD` strings every time a due date is needed. Configure the preferred date format to match whatever your Daily Notes use.

**Plugin 9 — QuickAdd.** A command palette specifically for capture workflows: define custom actions, each bound to its own hotkey, that execute instantly from anywhere in Obsidian. The flagship use: a global "Quick Capture" hotkey (book suggests `Ctrl+Shift+C`) that opens a text prompt and appends whatever you type straight to today's Daily Note's Captures section — "press your shortcut... type your thought, press Enter, and return instantly to what you were doing. Nothing was interrupted." Setup: Settings → QuickAdd → Add Choice → Capture, configure capture target/format/append-vs-prepend, then bind a hotkey under Settings → Hotkeys. Additional uses shown: a "New Permanent Note" capture with a title prompt, a "Book Note" capture, and a "Meeting Note" capture dated to today.

**Plugin 10 — Smart Connections.** AI-powered semantic search: builds an embedding of every note's meaning (not just its keywords) and surfaces the top 10 most related notes in a sidebar panel, updated live as you write. Finds connections plain-text search can't — a 2022 note about "creative constraints" and a 2024 note about "design under brand guidelines" share no keywords but are semantically related, and Smart Connections catches that. First run indexes the whole vault (minutes for large vaults, then runs in the background). Three practical uses given: checking for forgotten related notes while writing a permanent note, surfacing everything related to a topic you've just started researching, and a weekly-review pass to catch missed links before filing. Runs either fully local (free, private, no data leaves your computer, slightly less accurate) or via the OpenAI API (small per-use cost, slightly more accurate) — your choice.

**Putting it together — a full day.** Morning: Git has already pulled the latest vault version; Calendar → today's note, pre-filled by Templater with date/navigation links and a Tasks query showing what's due. During the day: QuickAdd captures a stray thought in one keystroke; Natural Language Dates turns "@next Thursday" into a real date link; finishing a book auto-populates the Dataview reading dashboard via its frontmatter. Evening: Excalidraw for a quick diagram; Smart Connections surfaces two forgotten related notes on a new permanent note. Weekly: Periodic Notes opens the weekly template with an embedded Dataview query of everything touched that week; Git has been committing silently every 10 minutes the entire time. "You built it with ten free plugins and one good habit. Now maintain it — and watch it grow."

## Core concepts (quick-scan version)
| # | Plugin | What it does | Cost |
|---|---|---|---|
| 1 | **Dataview** | Query your vault like a database (tables/lists from frontmatter + tags) | Free |
| 2 | **Templater** | Dynamic templates — JS, prompts, date math, file ops | Free |
| 3 | **Calendar** | Visual monthly calendar in sidebar, click to open any Daily Note | Free |
| 4 | **Tasks** | Global task queries across the whole vault, due dates/priority/recurrence | Free |
| 5 | **Periodic Notes** | Extends Daily Notes to Weekly/Monthly/Yearly, each auto-templated | Free |
| 6 | **Excalidraw** | Hand-drawn-style whiteboard embedded in notes | Free |
| 7 | **Obsidian Git** | Auto-commit/push vault to GitHub on a schedule — free version history + backup | Free |
| 8 | **Natural Language Dates** | Type `@next Friday` → auto-converts to a formatted date link | Free |
| 9 | **QuickAdd** | Global hotkey → capture prompt → appends straight to today's note | Free |
| 10 | **Smart Connections** | AI semantic search — surfaces conceptually related notes, not just keyword matches | Free (local) or small API cost (cloud) |

### Templater vs. core Templates plugin
| Feature | Core Templates | Templater |
|---|---|---|
| Insert date | Limited formats | Any format, any offset |
| Prompt user for input | No | Yes |
| Run JavaScript | No | Yes |
| Move/rename files | No | Yes |
| Trigger on file creation | No | Yes |

### How the ten work together in one day (per the book)
Morning: Git pulls latest → Calendar → today's note, pre-filled by Templater + a Tasks query. During the day: QuickAdd captures a thought; Natural Language Dates formats a due date; a finished book populates the Dataview reading dashboard via its frontmatter. Evening: Excalidraw for a diagram; Smart Connections surfaces two forgotten related notes. Weekly: Periodic Notes' weekly template, with an embedded Dataview query listing everything touched that week; Git has been quietly committing every 10 minutes the whole time.

## Explain it simply (the Feynman test)
Obsidian by itself is like a filing cabinet with blank index cards — useful, but you have to do everything by hand. A plugin is a little helper that automates one specific chore. **Dataview** is like having an assistant who reads every card in the cabinet every morning and hands you a neat typed list ("here are all your books, best-rated first") without you asking twice. **Templater** is a rubber stamp that fills in today's date and a blank-to-be-filled-in title automatically, instead of you writing it by hand every time. **QuickAdd** is a sticky note dispenser bolted to your desk — press one button, anywhere, and a blank note pops out already addressed to the right drawer. **Smart Connections** is a friend who has read every card in your cabinet and taps you on the shoulder saying "hey, this reminds me of that other card from two years ago," even though the two cards don't share a single word. None of these change what's in the cabinet — they just remove the manual labor of using it well.

## First-principles breakdown
**Claim:** ten specific plugins, installed together, turn Obsidian into "a second brain operating system."

**Decompose:** what has to be true for that claim to hold? (1) The *marginal labor cost* of maintaining structure (tagging, dating, cross-referencing, backing up) must currently be high enough that people skip it — otherwise automating it adds nothing. (2) The automation must be *trustworthy* enough that you stop checking it manually, or it adds cognitive load instead of removing it (a Dataview query you don't trust is worse than no query, because now you also have to remember to double-check it). (3) The plugins must *compose* without fighting each other (Tasks reading Natural Language Dates' output, Dataview reading Templater's frontmatter) — the value is disproportionately in the integration, not any single plugin in isolation.

**Empirical vs. anecdotal:** the chapter's "typical day" walkthrough is a single illustrative narrative, not a study — there's no measured before/after on time saved or notes retained. The claim that 10 plugins "transform" Obsidian is plausible on priors (automation generally does reduce friction) but the specific number ten, and the specific selection, is the author's curation, not a tested optimum. Community research elsewhere in this project (minimalism being the dominant counter-advice) is itself anecdotal in the same way — neither side has hard data.

**Rebuilt plainly:** a plugin is worth installing exactly when the manual version of its job is both (a) something you'd otherwise skip doing consistently, and (b) cheap to verify when automated. That's the actual underlying test — not "is it on this list of 10."

**Boundary condition surfaced:** the integration-value argument (point 3) implies these plugins are worth *more* together than separately — which cuts against the install-slowly advice elsewhere in this note. The honest resolution: install slowly to build trust in each one individually first, then the integration value compounds once several are running together — the two pieces of advice aren't actually in tension, they're sequential.

## Visual representation

```mermaid
flowchart LR
    A[Bases\ncore, enable only] --> B[Templater]
    B --> C[Tasks]
    C --> D[/2-week pause\nactually use them/]
    D --> E[QuickAdd]
    E --> F[Obsidian Git\nor Calendar+Periodic Notes]
    F --> G{Hit a Bases gap?}
    G -->|Yes| H[Dataview]
    G -->|No| I[Skip Dataview]
    F --> J[Smart Connections\nlast, once vault has content]
```

## Worked example — built directly in your vault
Three dashboard notes were created at `Dashboards/` (a new top-level folder — a deliberate, book-sanctioned deviation from strict PARA, since these are cross-cutting utilities rather than Projects/Areas/Resources/Archive material):
- **`Reading Dashboard.md`** — the exact Dataview query from the chapter, ready to populate once you create book notes from the Ch.3 template.
- **`Today's Tasks.md`** / **`Upcoming Tasks.md`** — the Tasks-plugin queries from the chapter.

> [!warning] These won't render yet
> The query blocks are written correctly but will only actually render as live tables once you install the Dataview and Tasks community plugins inside the real Obsidian app (Settings → Community Plugins → Browse → search by name → Install → Enable). Until then they just show as plain code blocks — that's expected, not a bug.

## Real-world implementation guide
Concretely, for your two real projects:
1. **Gloss Local** (no-subscription local fork of Nutlope/gloss; Ollama + SQLite + Drive backups; Mac hub, Windows + phone clients) — a Bases/Dataview table over its project note's frontmatter (`Status`, `Due`) gives you an at-a-glance build-progress view without opening a terminal; Obsidian Git is a natural fit if you're already comfortable with Git for this project, unifying your backup story across both projects.
2. **Fossil BE Health Check** (Playwright suite for fossil.com/en-be, tracks a geo-redirect gotcha, updates an xlsx) — a Dataview/Bases table over per-run result notes (date, pass/fail, geo-redirect status) would give you a trend view of the suite's health over time, something a flat xlsx can't show as easily; Tasks plugin can track "fix the geo-redirect gotcha" as a living checklist item linked to the actual run note where it was first observed, rather than it living only in your head or in a one-off xlsx comment.

This week's checklist:
- [ ] Enable Bases (core, zero install) and confirm it covers your two existing dashboards
- [ ] Install Templater, point it at `05-Templates/`
- [ ] Install Tasks, verify `Today's Tasks` / `Upcoming Tasks` render
- [ ] Wait two weeks before adding anything else
- [ ] Decide whether a per-run Dataview/Bases table for Fossil BE Health Check is worth building once the above three are stable

## What the book doesn't tell you — community perspective (r/ObsidianMD, 2026 guides) — and one important update
- **Minimalism is the dominant community advice, even more strongly than the book states.** Multiple 2026 sources note that even power users with 30–40 plugins installed name only ~8 as truly essential, and recommend starting with just **four**: Dataview, Templater, one AI plugin, one sync plugin — master those before adding more. This matches the book's own warning but community sentiment pushes it further: add plugins with real gaps between each, not all ten in one sitting as this chapter might tempt you to.
- **Important 2026 development the book doesn't cover**: Obsidian added **Bases** — native database-style Table/List/Cards/Kanban/Map views over note properties — as a **core plugin** (since v1.9, no install needed) in 2026. Full deep-dive, with confirmed syntax and exact capability gaps, now in [[Bases vs Dataview - 2026 Decision Notes]]. Short version: Bases reads frontmatter only (not Dataview's inline `field:: value` syntax), can't do task-level queries or JavaScript scripting, but covers simple frontmatter tables and dashboards — like the Reading Dashboard above — natively, with no plugin install. Both this chapter's dashboards now have a working `.base` file as the recommended default, Dataview kept as a documented fallback.
- **Smart Connections specifically now ships a Model Context Protocol (MCP) server**, meaning Claude Desktop (or another MCP-aware agent) can read your vault through it directly — directly relevant to how this vault is already being built, with an agent (me) reading and writing files in it. Worth knowing if you want a second, complementary way for an AI to query your vault beyond direct filesystem access.
- **Plugin 7 numbering gap**: the book's own table of contents lists "Plugin 7: Obsidian Git" immediately after Plugin 5 (Periodic Notes) — Plugin 6 (Excalidraw) exists in the chapter body but was dropped from the chapter's own nav/TOC. Minor editing inconsistency in the source material, not a reflection of anything wrong in your vault — flagging it so the numbering doesn't confuse future reference.

## Deeper commentary — how this applies to your setup specifically
- Given your Mac + Windows + phone setup and the still-open sync decision from Chapter 1, **Obsidian Git** is worth prioritizing early if you lean toward Git/GitHub for Gloss Local already — it would unify your backup story across both projects rather than running two different backup philosophies.
- **Smart Connections' local-vs-cloud choice** (no data leaves your computer vs. OpenAI API with minor cost) lines up with the no-subscription, local-first philosophy already established for Gloss Local (Ollama-based) — the local option is the consistent choice if that principle matters to you here too.
- Given the community's stronger minimalism stance, a reasonable install order for you specifically: enable core **Bases** (already covers both dashboards built so far, zero install) → **Templater** → **Tasks** → stop for two weeks and actually use them → then **QuickAdd** and **Obsidian Git** → install **Dataview** only if you hit one of its five confirmed gaps (see [[Bases vs Dataview - 2026 Decision Notes]]) → evaluate **Smart Connections** last, once there's enough vault content for semantic search to be worth anything.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [x] Dashboard notes built at `Dashboards/` demonstrating Dataview + Tasks queries
- [ ] Check whether Obsidian's native **Bases** (core, 2026+) already covers your dashboard needs before installing Dataview
- [ ] Install only 3 plugins to start (suggested: Templater, Tasks, and either Dataview or confirm Bases suffices) — wait two weeks before adding more
- [ ] Decide Smart Connections: local model (free, private) vs. OpenAI API (small cost, slightly more accurate) — consistent with your Gloss Local no-subscription stance, local is the natural default
- [ ] Set up Obsidian Git once your sync-method decision (flagged since Ch.1) is finalized

## Questions / things to decide for your own vault
- Does native Bases replace your need for Dataview, given your dashboards are fairly simple right now?
- Local vs. cloud for Smart Connections — same philosophy question as Gloss Local's Ollama choice?

## Practice
- Exercises: [[Claude Notes/Books/Obsidian Second Brain/Practice/Chapter 5 - Exercises]] · Answers: [[Claude Notes/Books/Obsidian Second Brain/Practice/Chapter 5 - Exercises - Answers]]
- Quiz: [[Claude Notes/Books/Obsidian Second Brain/Practice/Chapter 5 - Quiz]] · Answers: [[Claude Notes/Books/Obsidian Second Brain/Practice/Chapter 5 - Quiz - Answers]]
- First-principles assignments: [[Claude Notes/Books/Obsidian Second Brain/Practice/Chapter 5 - First-Principles Assignments]] · Answers: [[Claude Notes/Books/Obsidian Second Brain/Practice/Chapter 5 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are tagged `#flashcards/obsidian-second-brain/ch5` — see [[Obsidian Second Brain - Flashcards]]

## Video
- [How To Use Dataview In Obsidian [2026 Guide]](https://www.youtube.com/watch?v=OFFM4OOQ6kI) — direct video walkthrough of the chapter's single most load-bearing plugin.

## Sources (external, beyond the book)
- [The Best Obsidian Plugins for 2026 — Sébastien Dubois](https://www.dsebastien.net/the-must-have-obsidian-plugins-for-2026/)
- [Best Obsidian Plugins for an AI-Powered Vault (2026) — Locul](https://locul.ai/blog/best-obsidian-plugins)
- [Best Obsidian Plugins for AI Integration in 2026 — Web2MD](https://web2md.org/blog/best-obsidian-plugins-for-ai-integration-2026)
- [11 Best Obsidian Plugins in 2026 (Organized by Job) — Automate My Life](https://automatemylife.blog/best-obsidian-plugins-2026/)
- [The Best Obsidian Plugins in 2026 (and Which to Skip) — Scribelet](https://scribelet.app/blog/best-obsidian-plugins)
- [Obsidian Reddit Review 2026: Plugins, Pricing, and Honest Opinions](https://www.aitooldiscovery.com/guides/obsidian-reddit)
- [How To Use Dataview In Obsidian [2026 Guide]](https://www.youtube.com/watch?v=OFFM4OOQ6kI)

## Footnotes
This book does not include a formal citations/endnotes section for this chapter — nothing to extract here; see the quotes and Sources list above for everything externally verifiable.

## Claude's pick — what I'd flag as most important
1. **Install order matters more than the list itself.** The book presents all ten with equal weight; in practice, installing them slowly with real gaps between each is the one piece of advice every community source independently converged on.
2. **Check Bases before installing Dataview.** This wasn't in the book at all (it predates the 2026 update) but is now the single most consequential update to this chapter — see [[Bases vs Dataview - 2026 Decision Notes]] for the full, source-verified breakdown.
3. **Smart Connections' local-vs-cloud choice isn't just a privacy preference for you specifically** — it's free infrastructure reuse, since Ollama already runs for Gloss Local.

## Related
- Previous: [[Chapter 4 - The Zettelkasten Method]]
- Next: [[Chapter 6 - Complete Obsidian Workflows]]
- MOC: [[Obsidian Second Brain - MOC]]
- Deep-dive: [[Bases vs Dataview - 2026 Decision Notes]]
- Setup sequencing: [[Practical Obsidian Setup Guide]]
- Worked example: `Dashboards/Reading Dashboard.md`, `Reading Dashboard.base`, `Today's Tasks.md`, `Upcoming Tasks.md`
- Practice: `Claude Notes/Practice/Chapter 5 - *.md`
- Flashcards: [[Obsidian Second Brain - Flashcards]]
- Cheat Sheet: [[Obsidian Second Brain - Cheat Sheet]]
- Links: [[Obsidian Second Brain - Links]]
