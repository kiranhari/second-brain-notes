---
title: "Chapter 7 — Run Your Projects Inside Obsidian: No Notion Needed"
book: "[[Obsidian Second Brain - MOC|Obsidian Second Brain]]"
chapter: 7
tags: [book-notes, obsidian, second-brain, projects, dataview]
status: done
---

# Chapter 7 — Run Your Projects Inside Obsidian: No Notion Needed

> [!cite] Book reference
> *Obsidian Second Brain: The Complete System for Knowledge Management, Note-Taking, and Getting Things Done* — Chipak, Anderson. Chapter 7: "Run Your Projects Inside Obsidian — No Notion Needed." Source: your uploaded EPUB; no public URL exists for this title.

> [!summary] One-line takeaway
> Keep project notes, meeting notes, research, and decisions in the same linked vault instead of a separate project-management app — the Backlinks panel assembles a complete project dossier automatically, and a Dataview dashboard replaces a manual status spreadsheet.

## Why this chapter matters
The usual failure mode of knowledge workers: notes in one app, tasks in another, meetings in a third — so six months later, nobody can reconstruct *why* a decision was made. This chapter shows the alternative: one project note as the single source of truth, surrounded by links.

## Direct quotes from the book
> [!quote] On fragmentation
> "When a task lives in Asana, it is isolated from everything else you know. It is a to-do item floating in a void... When that same task lives in Obsidian, it sits inside a project note that links to the meeting where the task was born, the research that informed the decision behind it..."

> [!quote] On the Decisions Made section
> "The '## Decisions Made' section is often the most valuable part of a project note, even though most people skip it... Decision memory is one of the things your second brain does better than any project management tool."

> [!quote] On discipline
> "The Dataview dashboard is only as truthful as the notes it reads. Your second brain reflects back what you put into it. Give it accurate information, and it will give you clarity. Neglect the updates, and it becomes a graveyard of stale projects — which is exactly what you were trying to escape when you left the spreadsheet behind."

> [!quote] On why this beats dedicated tools
> "The answer is context. When a task lives in Asana, it is isolated from everything else you know... You can reconstruct the full story of any project simply by following links... Asana can show you tasks. Obsidian shows you the thinking behind them."

## The chapter in full (so you never need to go back to the source)

**The problem the chapter opens with.** Knowledge workers typically scatter a single project across four tools: a note-taking app for ideas, a project-management app for tasks, a calendar for meetings, a document tool for writing. Four contexts, no connective tissue. Six months later, reconstructing *why* a decision was made means searching all four and usually finding nothing. Obsidian's pitch is to collapse this into one vault where everything links together like synapses, so the project becomes a node in your second brain rather than an island in a separate app.

**Why manage projects in Obsidian at all, when Notion/Asana/Linear are more polished?** The book gives three reasons. First, *context*: a task in Asana is isolated — a to-do floating in a void. The same task in Obsidian sits inside a project note that links to the meeting where it was born, the research behind the decision, and the person responsible (who is also mentioned in other project notes elsewhere). Second, *continuity of thinking*: your notes, book highlights, and weekly reflections already live in the vault, so splitting project management into a separate tool fragments your own thinking for no reason. Third, *Dataview*: it turns the vault into a queryable database — show me every active project, every task due this week, every project tied to a client — generated live from your notes, no manual spreadsheet.

**The Project Note Template, field by field.** Every project starts with one note as its single source of truth. Frontmatter: `Status` (the book's own stages are `Active`, `On Hold`, `Completed`, `Archived` — this single field powers the whole dashboard), `Due`, `Client` (a link to a client note), and a one-sentence `Goal` describing what success looks like. Body, in order: a `## Tasks` section where every checkbox uses `due::` syntax (e.g. `- [ ] Define project scope (due:: 2025-06-01)`) — this is Tasks-plugin notation that makes the date queryable anywhere in the vault; `## Meeting Notes`, just links to the relevant meeting notes; `## Resources`, links to research/reference notes; `## Decisions Made`, a timestamped bullet log (e.g. "2025-05-15: Chose a phased delivery approach over a single launch") — explicitly called out as the most-skipped, most-valuable section, because six months later when a client or new team member asks "why did we go this direction," you have a dated answer instead of a guess; and `## Next Actions`, the immediate next checkboxes.

**The Project Dashboard, exactly as specified.** One note (the book names it `Project Dashboard`, placed in the Projects folder) with three Dataview blocks: an **Active Projects** table (`TABLE Status, Due, Client, Goal FROM "Projects" WHERE Status = "Active" SORT Due ASC`), an **On Hold** table (same fields, `WHERE Status = "On Hold"`, sorted by last-modified descending), and a **Completed This Month** table (`WHERE Status = "Completed" AND due >= date(today) - dur(30 days)`, sorted by Due descending). Dataview scans the Projects folder, reads frontmatter, and renders live — add a project with `Status: Active` and it appears immediately; flip the field to `Completed` and it migrates sections with zero manual work. The book calls this "your second brain's executive function — the part that sees the whole field at once, not just the next step."

**Task querying with the Tasks plugin.** Install it, then create a `Today's Tasks` note with a single global query: ```tasks / not done / due before tomorrow / sort by due``` — this scans every note in the vault for unchecked, due-soon tasks regardless of which note they live in. You can scope a query to one project (`path includes Projects/Project - Q3 Revenue Push`), or build a weekly rollup (`due before {{date+7d}} / sort by due / group by path`). The Tasks plugin also understands recurrence ("every week on Monday") and priority flags (⏫ urgent, 🔼 high) — but the book's advice is to start simple; the core value is tasks living where they have context, still viewable together on demand.

**Linking projects to everything — the actual mechanism.** Every meeting note gets a `Project: [[Project Name]]` line; every research note gets `Related Project: [[Project Name]]`; mentioning a person gets `[[Person - Name]]`. None of this requires remembering to update an index — opening the project note and checking its Backlinks panel surfaces every meeting, research note, and mention automatically. The book is explicit that this, not the dashboard or the task queries, is the actual superpower: "Asana can show you tasks. Obsidian shows you the thinking behind them."

**When Obsidian isn't enough — n8n automation.** For projects that originate *outside* the vault (a CRM, an inbox, a form), n8n (a free, self-hosted automation platform, run locally or on a cheap VPS) bridges the gap via the free **Local REST API** community plugin. Three worked use cases: (1) auto-create a project note the instant a CRM deal moves to "Won" — webhook fires, n8n reads client name/value/deadline/owner, fills the template via a Set node, writes the file to the vault over HTTP; (2) auto-update a project's `Status` field from `Active` to `Contract Signed` the moment an e-signature tool reports a signed contract, so the dashboard reflects reality without you touching the note; (3) a daily 8:50am standup digest — n8n reads every task due today via the REST API, formats it, and pushes it to Telegram or email, so the vault becomes proactive rather than purely something you have to go check. The book frames all three as optional "next level" automation, not required for the core system to work.

**The closing discipline the chapter insists on.** The whole system depends on one habit: update the project note *as things change* — log the decision the moment it's made, check off the task the moment it's done, flip the status field the moment it changes — not in a batch at the end of the week. A dashboard is only as honest as the notes feeding it; neglect updates and you've rebuilt the exact "graveyard of stale projects" you were trying to escape by leaving the spreadsheet. The chapter's closing metaphor: a project note is a neuron, a linked meeting note is a synapse, and the Dataview dashboard is the prefrontal cortex — the part that holds the whole plan at once.

## Core concepts (quick-scan version)

### The Project Note anatomy
Frontmatter: `Status` (Active / On Hold / Completed / Archived), `Due`, `Client`. Body sections: Tasks (with `due::` syntax for Tasks-plugin queries), Meeting Notes, Resources, **Decisions Made** (timestamped log — the most-skipped, most-valuable section), Next Actions.

### The Project Dashboard (Dataview)
A single note with three live queries — Active, On Hold, Completed This Month — reading frontmatter from every note in the Projects folder. Change a project's `Status` field and it moves sections automatically; no manual spreadsheet maintenance.

### Task querying across the vault
Tasks written anywhere (project notes, meeting notes, daily notes) using `due::` syntax become globally queryable: a "Today's Tasks" note (`not done, due before tomorrow`), a per-project query (`path includes Projects/X`), or a weekly rollup.

### Linking projects to everything
Every meeting note, research note, and person-note that touches a project should link back to it with `[[Project Name]]` — the Backlinks panel then assembles the complete dossier with zero manual indexing.

### When Obsidian isn't enough — n8n automation
For projects that originate *outside* the vault (CRM deal won, contract signed), n8n (free, self-hosted automation) can auto-create or auto-update project notes via the Local REST API plugin — webhook → n8n → formatted file in your vault. Three examples given: auto-create on CRM "Won," auto-update status on signature, and a daily standup digest sent to Telegram/email.

## Explain it simply (the Feynman test)
Imagine your project is a patient file at a doctor's office, and right now the file is scattered across four different drawers in four different rooms — the appointments are in one drawer, the test results in another, the doctor's notes in a third, the billing in a fourth. Every time someone needs the full picture, they have to run between rooms. This chapter is about keeping the whole patient file in *one* folder instead: appointments, results, notes, and billing all clipped into the same folder, with little tabs (links) connecting related pages across the folder. The "dashboard" is just a clerk who walks past every folder in the filing cabinet each morning and writes a one-line status on a whiteboard — not because the clerk is smart, but because every folder already has a sticky note on the front saying "Active" or "Done," so the clerk's job is purely mechanical. If nobody updates the sticky note, the whiteboard lies — that's the whole "discipline" warning in one sentence.

## First-principles breakdown
**The claim:** co-locating a project's artifacts (tasks, meetings, decisions) in one linked note beats splitting them across specialized tools.

**What has to be true for this to hold:** (1) the cost of context-switching between tools to reconstruct a decision's history must exceed the cost of a slightly less polished task/calendar UI inside a text-based note; (2) the person maintaining the vault must be disciplined enough to update status/decisions in real time, or the dashboard's value collapses to zero; (3) the work must be genuinely solo or small-team, since the book's own "context" argument (a task "remembers" who's responsible) breaks down the moment multiple people need to edit the same note simultaneously without conflict.

**What's empirical vs. anecdotal here:** the "four tools, four contexts, no connective tissue" framing is a plausible, widely-reported pain point, not a measured statistic — the book offers no study, just the pattern-matching of experience. The Dataview-as-database claim is mechanically true (it does read frontmatter and render live tables) — that part is verifiable, not anecdotal.

**Rebuilt in plain language:** a single shared record beats four disconnected records *only when* one person (or a tightly synced pair) is the sole maintainer and is willing to update it the moment something changes — otherwise you've just moved the staleness problem from "four stale tools" to "one stale note."

**Boundary condition the book doesn't flag explicitly:** the moment a project needs real multi-person concurrent editing (two people updating the same project note's Decisions Made log independently, same day), the "one note, one source of truth" model starts to strain — Markdown files don't have the conflict-resolution UX of a real multi-user database. This is exactly the "team collaboration ceiling" flagged later in the chapter's own community-research section below.

## Visual representation

```mermaid
flowchart TD
    MN[Meeting Notes] -->|links to| PN((Project Note
Status / Due / Client))
    RN[Research Notes] -->|links to| PN
    PS[Person Notes] -->|links to| PN
    PN -->|Status field| DB[Project Dashboard
auto-updates]
    PN -->|Decisions Made| DL[Decision Log]
    PN -. Backlinks panel
shows all of this automatically .-> PN
```

## Worked example — built directly in your vault
- **`05-Templates/Project Note Template.md`** — the exact structure from the chapter (Tasks / Meeting Notes / Resources / Decisions Made / Next Actions), with `Status`/`Due`/`Client` frontmatter.
- **`Dashboards/Project Dashboard.md` + `Project Dashboard.base`** — the three queries from the chapter, now built *twice*: as the book's own Dataview syntax, and as a working native Bases file (confirmed against Obsidian's official syntax docs) with the same three views (Active / On Hold / Completed This Month). Adjusted to this vault's actual folder name `01-Projects` (the book's own example used a generic `Projects` folder). Full reasoning for defaulting to the `.base` file: [[Bases vs Dataview - 2026 Decision Notes]].
- **`01-Projects/Gloss Local/Project Overview.md`** was updated (not just created) to adopt the Chapter 7 schema — `Status`/`Due`/`Client` frontmatter, a Tasks section, and a Decisions Made section — so it will actually show up correctly in either dashboard implementation. This is a genuine example of the book's own advice: update the project note as things change, don't let it drift out of sync with the dashboard that reads it.

> [!tip] The Bases version needs nothing installed
> Unlike Chapter 5's dashboards, `Project Dashboard.base` works the moment Bases is enabled under Settings → Core Plugins (it ships with Obsidian, no community install) — only the Dataview *option* in `Project Dashboard.md` needs the separate community plugin.

## Real-world implementation guide
Apply this chapter to the two real projects already in your vault, not a hypothetical:

1. **Gloss Local** (no-subscription local fork of Nutlope/gloss; Ollama + SQLite + Google Drive backups; Mac hub, Windows + phone clients) — already has a project note. Go add at least one real `Decisions Made` entry right now (e.g. "chose Ollama over a hosted API for cost/privacy," "Mac as hub because it's always-on") — until you do, the section the book calls most valuable is empty.
2. **Fossil BE Health Check** (your Playwright test suite monitoring fossil.com/en-be's Desktop sheet, with a geo-redirect gotcha and an xlsx results sheet it updates) — this is a genuine second project that should get its own project note under `01-Projects/Fossil BE Health Check/`:
   - `Status: Active`, `Due:` (next scheduled health-check run, if any), `Client:` (internal, or leave blank)
   - `## Tasks` — e.g. `- [ ] Re-run Playwright suite against fossil.com/en-be (due:: <next date>)`
   - `## Decisions Made` — log the geo-redirect gotcha here as a dated decision: "2026-XX-XX: Discovered fossil.com/en-be redirects based on request geo-IP, not just URL path — test suite now pins a BE-specific proxy/header to avoid false failures." This is exactly the kind of six-months-later "why did we do this" question the chapter is built to answer.
   - `## Resources` — link out to wherever the xlsx results sheet lives, and to the Playwright suite's repo/location.
3. **Checklist for this week:**
   - [ ] Add a `Decisions Made` entry to Gloss Local's project note today
   - [ ] Create a project note for Fossil BE Health Check using `05-Templates/Project Note Template.md`
   - [ ] Log the geo-redirect gotcha as a dated decision before you forget the exact reasoning
   - [ ] Open `Dashboards/Project Dashboard.base` (or `.md` if using Dataview) and confirm both projects now appear correctly once frontmatter is set
   - [ ] Decide whether Fossil BE Health Check is really a Project (has it got a natural end state, or is it an ongoing Area — "maintain this health check indefinitely"? Worth running through [[Where Does This Go - Quick Reference]])

## What the book doesn't tell you — community perspective (2026 reviews, dev blogs)
- **Dataview has real scaling limits.** Once a vault grows past a few thousand notes, Dataview queries can visibly lag or glitch when rendering — worth knowing before you build a dashboard you expect to stay instant forever.
- **It's genuinely not relational.** You cannot build a true relational database (clients → projects → tasks → invoices) the way a proper database or Notion's linked databases can — Dataview is read-only over your existing notes, not a real data layer. If your project tracking needs grow complex (multiple clients, invoicing, dependencies), this is a real ceiling, not just a configuration problem.
- **Team collaboration is the clearest gap.** Nearly every comparison source agrees: Obsidian/Dataview works well for a single person's projects, but onboarding teammates onto a Dataview-based system is painful compared to Notion's native multi-user database views. If "projects" ever means *shared with other people*, this chapter's approach has a ceiling you'll hit quickly.
- **The 2026 "Bases" update matters here specifically.** Confirmed against official docs: Bases covers exactly this chapter's use case (frontmatter-only project tables, filtered and grouped by `Status`) natively, no query syntax needed beyond simple YAML. The remaining gap — inline `due::` task-level rollups across every project — is still Dataview/Tasks-plugin territory, not something this dashboard currently needs. See [[Bases vs Dataview - 2026 Decision Notes]] for the full, source-checked breakdown.
- **Common practitioner reality check**: several 2026 reviewers note the realistic pattern is a *hybrid* — Obsidian/Dataview for personal knowledge and solo project tracking, Notion (or similar) for anything involving a team. Worth being honest with yourself about which category your projects fall into before investing further here.

## Deeper commentary — how this applies to your setup specifically
- **Gloss Local** is a solo, local-first project — exactly the profile this chapter's approach fits well (no team-collaboration gap to worry about). The frontmatter update applied above means it'll now show up correctly in the Project Dashboard once Dataview/Bases is installed.
- **Fossil BE Health Check** is a second genuine candidate for this chapter's template — and arguably a sharper example of the "Decisions Made" section's value than Gloss Local, since the geo-redirect gotcha is exactly the kind of non-obvious, easy-to-re-break fix that a future you (or a teammate) would otherwise have to rediscover from scratch.
- Given the scaling caveat above, and that this vault is still small, now is a cheap moment to decide: **Bases first, Dataview only if you hit its limits** — rather than installing Dataview by default the way the book suggests, given the 2026 development the book doesn't know about.
- The n8n automation layer (CRM webhooks, etc.) is almost certainly overkill for your current tracked projects (Gloss Local, Fossil BE Health Check, Second Brain Build-Out) — worth filing as a "maybe later" rather than a Chapter 7 action item, since none currently originate from an external CRM or e-signature tool. (One exception worth a passing thought: if the Fossil health check's Playwright run itself could trigger a webhook on failure, an n8n-style "auto-append failure to today's Daily Note" automation is a more plausible future use case than the book's CRM examples — not urgent, just worth knowing the door is open.)

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [x] Project Note Template and Project Dashboard built, pointed at the correct `01-Projects` folder name
- [x] Gloss Local's project note updated to the new schema so it'll register correctly on the dashboard
- [ ] When installing plugins (per Ch.5's revised order), check whether Bases alone covers this dashboard before adding Dataview
- [ ] Fill in real `Due` dates and start logging actual `Decisions Made` entries for Gloss Local going forward — the section is only valuable if you actually use it
- [ ] Create a project note for Fossil BE Health Check and log the geo-redirect gotcha as a dated decision
- [ ] Hold off on n8n automation until/unless a project genuinely originates outside the vault

## Questions / things to decide for your own vault
- Does Gloss Local have a real target completion date worth putting in `Due`? Leaving it blank long-term reduces the dashboard's usefulness.
- Is Bases sufficient for your project dashboard, or do you already know you'll need Dataview's deeper query features?
- Is Fossil BE Health Check a Project (has an end state) or really an Area (ongoing, indefinite maintenance)? Worth resolving explicitly rather than defaulting.

## Practice
Exercises: [[Chapter 7 - Exercises]] · Answers: [[Chapter 7 - Exercises - Answers]]
Quiz: [[Chapter 7 - Quiz]] · Answers: [[Chapter 7 - Quiz - Answers]]
First-principles assignments: [[Chapter 7 - First-Principles Assignments]] · Answers: [[Chapter 7 - First-Principles Assignments - Answers]]
Flashcards for this chapter are tagged `#flashcards/obsidian-second-brain/ch7` — see [[Obsidian Second Brain - Flashcards]]

Cheat Sheet: [[Obsidian Second Brain - Cheat Sheet]] · Links: [[Obsidian Second Brain - Links]]

## Video
- [How to Build Dataview Powered Dashboards in Obsidian](https://www.youtube.com/watch?v=p3jqxQLHqUY) — walks through list/table queries for project tracking and grouping by status, directly applicable to the Project Dashboard built in this chapter.

## Sources (external, beyond the book)
- [Obsidian finally fixed the one thing Notion always did better — MakeUseOf](https://www.makeuseof.com/obsidian-bases-notion-database/)
- [Why Developers Are Using Obsidian as a Database, Not a Notes App — Code Culture](https://codeculture.store/blogs/developer-culture/obsidian-dataview-plugin-developer)
- [Notion vs Obsidian 2026: Cloud vs Local-First Notes — TrulyCritic](https://www.trulycritic.com/blog/notion-vs-obsidian-2026)
- [Obsidian Reddit Review 2026: Plugins, Pricing, and Honest Opinions](https://www.aitooldiscovery.com/guides/obsidian-reddit)

## Footnotes
This book does not include a formal citations/endnotes section for this chapter — nothing to extract here; see the quotes and Sources list above for everything externally verifiable.

## Claude's pick — what I'd flag as most important
1. **The "Decisions Made" section is the single highest-ROI habit in this chapter**, and the easiest to skip under time pressure. The book's own framing ("most people skip it, but it's the most valuable part") is exactly right — it's the difference between a project note and a real decision log.
2. **Know the team-collaboration ceiling before you hit it.** If "projects" ever means shared with other people, this whole approach has a documented limit — worth knowing now rather than discovering it mid-project.
3. **Bases already covers this chapter's dashboard needs for you specifically** — don't install Dataview preemptively here; see [[Bases vs Dataview - 2026 Decision Notes]].

## Related
- Previous: [[Chapter 6 - Complete Obsidian Workflows]]
- Next: [[Chapter 8 - AI Inside Your Second Brain]]
- MOC: [[Obsidian Second Brain - MOC]]
- Deep-dive: [[Bases vs Dataview - 2026 Decision Notes]]
- Applies to your profile specifically: [[Second Brain Use Cases Guide]] (Software Developer / Local-First Builder section)
- Worked example: `05-Templates/Project Note Template.md`, `Dashboards/Project Dashboard.md`, `Project Dashboard.base`, updated `01-Projects/Gloss Local/Project Overview.md`
- Practice: `Claude Notes/Books/Obsidian Second Brain/Practice/Chapter 7 - *.md`
- Flashcards: [[Obsidian Second Brain - Flashcards]]
