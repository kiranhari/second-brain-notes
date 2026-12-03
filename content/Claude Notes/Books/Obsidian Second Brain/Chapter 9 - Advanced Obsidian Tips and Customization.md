---
title: "Chapter 9 — Advanced Obsidian Tips and Customization"
book: "[[Obsidian Second Brain - MOC|Obsidian Second Brain]]"
chapter: 9
tags: [book-notes, obsidian, second-brain, customization, reference]
status: done
---

# Chapter 9 — Advanced Obsidian Tips and Customization

> [!cite] Book reference
> *Obsidian Second Brain: The Complete System for Knowledge Management, Note-Taking, and Getting Things Done* — Chipak, Anderson. Chapter 9: "Advanced Obsidian Tips and Customization." Source: your uploaded EPUB; no public URL exists for this title.

> [!summary] One-line takeaway
> This is a reference chapter, not a build-it-today chapter — seven independent topics (CSS, hotkeys, workspaces, Canvas, publishing, mobile, writing) to dip into one at a time, long after the core system (Ch.1-8) is running.

## Why this chapter matters
By this point your second brain is functional. This chapter is polish and ergonomics — explicitly *not* meant to be implemented all at once. "Pick one thing, learn it thoroughly, and move to the next when the first feels natural."

## Direct quotes from the book
> [!quote] On scope
> "You do not need to implement everything here at once — in fact, you should not."

> [!quote] On CSS as ergonomics, not vanity
> "Making it look exactly the way you want is not vanity — it is ergonomics."

> [!quote] On keyboard-first workflow
> "The goal is to reach the point where you never take your hands off the keyboard when you are in Obsidian... It is the difference between a tool that feels like an extension of your mind and one that feels like software you are fighting."

> [!quote] On why the vault is not just storage
> "Your vault is not just a knowledge management system. It is the place where your knowledge becomes output — articles, books, reports."

## The chapter in full (so you never need to go back to the source)

**1. Custom CSS Snippets.** Obsidian's default look is clean but generic; since you spend hours a day in the app, tuning its appearance is framed explicitly as ergonomics, not decoration. The mechanism: Settings → Appearance → scroll to CSS snippets → click the folder icon to open the snippets folder on disk → create a new `.css` file (e.g. `my-vault.css`) → write rules → toggle it on back in Obsidian. No restart required, and changes apply the instant you save and toggle. Snippets layer on top of whatever theme is active and survive theme switches. The book gives four concrete starter snippets: (a) widen the note body — `.markdown-preview-view, .markdown-source-view.mod-cm6 .cm-contentContainer { max-width: 800px; margin: 0 auto; }`, since the default column is narrow; (b) switch the body font to something more readable for long sessions — `body { --font-text: 'Georgia', serif; --font-text-size: 17px; --line-height-normal: 1.8; }`; (c) give H1 headings a colored left border for visual anchoring — `.markdown-preview-view h1 { border-left: 4px solid #4a90d9; padding-left: 12px; color: #1a1a2e; }`; (d) make blockquotes (used for permanent-note highlights) visually stand out with a tinted background and left border. Multiple rules can live in one snippet file.

**2. Custom Hotkeys.** The book's framing: every click-through-a-menu action is friction, and friction compounds across dozens of repetitions a day. Setup: Settings → Hotkeys → search the command → click the `+` icon → press the desired combination (Obsidian warns on conflicts). The book's recommended starter set: `Ctrl+D` open today's daily note, `Ctrl+O` Quick Switcher, `Ctrl+P` command palette, `Ctrl+E` toggle reading/editing view, `Ctrl+Shift+D` insert current date, `Ctrl+N` new note, `Ctrl+Shift+F` search all files, `Ctrl+\` toggle left sidebar, `Ctrl+G` graph view, `Ctrl+Enter` toggle a checkbox. The same mechanism extends to any plugin-registered command — e.g. binding a key to the Tasks plugin's "Create or edit task" or Templater's "Open Insert Template modal." The goal state the book describes: never taking your hands off the keyboard while working in Obsidian.

**3. Workspace Layouts.** A free, already-installed core plugin that lets you save and instantly switch between entire panel arrangements, because the vault serves genuinely different modes at different times. To save one: arrange your panels exactly as wanted → open the command palette → type "Manage workspaces" → "Save" → name it. The book proposes three concrete workspaces: **Writing Mode** — single pane, no sidebars, reading view off, Typewriter Scroll plugin active if installed, pure distraction-free focus; **Research Mode** — file explorer on the left, the working note in the main pane, Backlinks panel plus Smart Connections' Smart View stacked in the right sidebar, and a floating Graph View panel, so everything connected to the current note is visible at once; **Review Mode** — today's Daily Note on the left, yesterday's on the right, the Calendar plugin visible in the left sidebar, and the Dataview project dashboard open in a third pane. Switching is a single command-palette action or an assigned hotkey.

**4. Canvas (built-in, no plugin required).** An infinite visual whiteboard inside the vault — notes, images, web links, and freehand text cards can be placed and connected with drawn arrows; the book compares it directly to Miro or FigJam, but free and inside your knowledge base rather than a separate tool. Four named use cases: brainstorming (dump ideas spatially without pre-structuring them, letting patterns emerge from arrangement); project planning (project note at the center, meeting and research notes arranged around it, arrows showing dependencies); book mapping (laying out a book's chapters/themes/arguments visually before committing to permanent notes); and argument mapping (a claim at the center, supporting evidence on one side, objections on the other). Mechanically: click the canvas icon in the ribbon or use the command palette's "New canvas," double-click empty space to create a card, drag a vault file onto the canvas to embed it as a card, and hold Alt while dragging from one card's edge to another to draw a connecting arrow. Canvas boards save as `.canvas` files that behave like any other vault file — they appear in the file explorer, are searchable, and show up in Graph View.

**5. Publishing Your Vault.** Two paths to making part or all of a vault public. **Obsidian Publish** ($8/month, official): select which notes to publish, click "Publish," and Obsidian hosts them with working graph view, search, and backlinks at `yourname.publish.obsidian.md` or a custom domain — zero technical setup, updates whenever you republish. **Quartz** (free, self-hosted): an open-source framework that converts the vault into a static website hosted on GitHub Pages, with your own domain if wanted; requires basic terminal/GitHub familiarity but documented thoroughly. The book's own recommendation: Quartz if you have any technical comfort at all (no subscription, no vendor dependency, you own the infrastructure); Publish if you want zero friction and are fine paying $8/month for it.

**6. Mobile Workflow.** The mobile app (free) syncs via iCloud (iOS), Google Drive, or the paid Obsidian Sync ($4/month per the book — note this is a different, cheaper figure than the $10/month Obsidian Sync price quoted back in Chapter 1 for full desktop+mobile sync; the book doesn't reconcile this discrepancy, so treat the $10/mo figure from Ch.1 as the one to verify against Obsidian's actual current pricing before budgeting). Recommended mobile settings: keep the toolbar minimal — only commands you'll actually use on a phone (new note, open daily note, toggle checkbox, insert template), since the phone is for capturing, not deep research; enable "Readable line length" and bump font size to at least 17px, since a vault that's hard to read on a small screen won't get opened on one; and build a dedicated "Mobile Captures" home-screen shortcut (on iOS, via the Shortcuts app) that opens a new, pre-filled capture note in one tap from the lock screen. The mobile app supports the same plugins as desktop (Dataview, Tasks, Templater) but heavy plugins can slow mobile performance — the book suggests a separate, lighter "Mobile" vault profile with fewer plugins enabled if this becomes a problem.

**7. Obsidian for Writers.** For long-form output (articles, books, reports), the book proposes a specific manuscript folder structure: `Writing/Books/[Title]/manuscript/` holding one file per chapter (e.g. `cap-01-introduction.md`), plus sibling `research/`, an `outline.md`, and a `book-notes.md`; a parallel `Writing/Articles/` with `drafts/` and `published/` subfolders; and a `Writing/Templates/` folder for an `article-template.md`. Splitting a manuscript into one file per chapter keeps individual files manageable and lets Graph View show how chapters relate to research notes. For word counts: the built-in status bar shows per-note counts, and the free community plugin "Novel Word Count" adds folder-level totals so you can see your whole manuscript's word count at a glance. For export: PDF export is built in (right-click menu); professional DOCX export (for editors/publishers) requires the free command-line tool Pandoc plus the "Pandoc Plugin" for Obsidian, supporting custom styles. For focus: the free "Hider" plugin hides toolbar/status bar/sidebars in one toggle, and pairing it with "Typewriter Scroll" (keeps the cursor vertically centered) is claimed to rival dedicated distraction-free writing apps like iA Writer. The chapter's closing argument: keeping research and output in the same vault means your source material is always one link away from the paragraph you're drafting, and today's draft paragraph might itself become tomorrow's permanent note.

## Core concepts (quick-scan version)

### 1. Custom CSS Snippets
Settings → Appearance → CSS snippets folder → create a `.css` file → toggle on. No restart needed; survives theme changes. The book's four starter snippets: wider note body, more readable font, colored H1 border, highlighted blockquotes.

### 2. Custom Hotkeys
Settings → Hotkeys → search command → assign combination. Recommended set: `Ctrl+D` (today's daily note), `Ctrl+O` (quick switcher), `Ctrl+P` (command palette), `Ctrl+E` (toggle view), `Ctrl+Shift+D` (insert date), `Ctrl+N` (new note), `Ctrl+Shift+F` (search all), `Ctrl+\` (toggle sidebar), `Ctrl+G` (graph view), `Ctrl+Enter` (toggle checkbox). Plugin commands (Tasks, Templater) get hotkeys the same way.

### 3. Workspace Layouts
Core plugin, free. Save/switch named panel arrangements. Three suggested: **Writing Mode** (single pane, no sidebars, distraction-free), **Research Mode** (file explorer + note + Backlinks/Smart Connections + floating Graph View), **Review Mode** (today's + yesterday's Daily Note + Calendar + Project Dashboard).

### 4. Canvas (built-in, no plugin)
Infinite visual whiteboard; `.canvas` files live in the vault like any note (searchable, in the graph). Uses: brainstorming, project planning (project note at center, meetings/research around it), book mapping, argument mapping (claim center, evidence/objections on sides).

### 5. Publishing
| Option | Cost | Tradeoff |
|---|---|---|
| Obsidian Publish | $8/month | Zero technical setup, official hosting |
| Quartz (self-hosted, GitHub Pages) | Free | Requires terminal/GitHub comfort; you own the infrastructure |

### 6. Mobile Workflow
Sync via iCloud/Drive/Obsidian Sync ($4/mo per this chapter — note the discrepancy with Ch.1's $10/mo figure, verify current pricing). Minimal toolbar (new note, daily note, checkbox, template only). Readable line length + 17px+ font. A home-screen shortcut (iOS Shortcuts app) opening a pre-filled capture note, one tap from lock screen.

### 7. Obsidian for Writers
Manuscript folder structure (`Writing/Books/[Title]/manuscript/`, one file per chapter), Novel Word Count plugin for folder-level totals, Pandoc + Pandoc Plugin for DOCX export, Hider + Typewriter Scroll plugins for distraction-free focus mode.

## Explain it simply (the Feynman test)
Think of Chapter 9 as the "settings menu" of your second brain. Chapters 1–8 built the actual house — the rooms (folders), the filing system (PARA), the habit of putting things away (daily capture), and the smart assistant (AI layer). This chapter is just: painting the walls the color you like (CSS), putting light switches where your hand already reaches (hotkeys), rearranging the furniture for different activities like reading versus hosting guests (workspaces), getting a whiteboard for sketching ideas (Canvas), deciding whether to let visitors see parts of your house (publishing), making sure you can still get things done when you're not home (mobile), and setting up a proper desk if you do serious writing there (writer's workflow). None of this changes what the house *is* — it just makes it fit you better once you already live in it.

## First-principles breakdown
**Claim:** customizing Obsidian's appearance and shortcuts meaningfully improves how well the system works for you, not just how it looks.

**Decomposing it:** this rests on a well-established finding in human-computer interaction — small, repeated frictions (an extra click, a hard-to-read font, a manual panel rearrangement) impose a real, cumulative cognitive and time cost across hundreds of daily interactions, even though each individual instance feels negligible. Hotkeys and workspace layouts reduce the *number of decisions and physical actions* per repeated task; CSS changes reduce *reading effort* per session. Both are the same underlying mechanism — removing friction from a high-frequency action — applied to different parts of the interaction.

**What's empirical vs. anecdotal here:** the general friction-reduction principle is well-grounded (it's essentially why keyboard shortcuts and ergonomic typography are standard advice across all software, not just Obsidian). What's *not* independently verified is the book's specific claim that "the goal is to never take your hands off the keyboard" — that's a stated ideal, not a measured outcome, and for many people a hybrid mouse/keyboard workflow is just as fast in practice. Treat the "keyboard-only" framing as the author's personal preference presented as a universal goal.

**Boundary condition:** the value of all seven topics is conditional on the *first eight chapters already being a working habit*. Customizing appearance or shortcuts for a vault you don't yet open daily doesn't compound — it's optimizing a system that isn't running yet, which is exactly the "overengineering trap" flagged repeatedly in this project's own community research (Chapters 1, 2, 5, 6). The first-principles takeaway: sequence matters more than content here — the same seven topics are good advice in month three and a distraction in week one.

## Visual representation

```mermaid
flowchart LR
    C((Advanced\nCustomization)) --> C1[1. CSS Snippets]
    C --> C2[2. Custom Hotkeys]
    C --> C3[3. Workspace Layouts]
    C --> C4[4. Canvas]
    C --> C5[5. Publishing]
    C --> C6[6. Mobile Workflow]
    C --> C7[7. Writers' Workflow]
```
*Seven independent branches, not a sequence — pick one at a time per the book's own instruction.*

## Worked example — built directly in your vault
A real CSS snippet file now exists at `.obsidian/snippets/second-brain-starter.css`, containing exactly the four starter rules from the chapter (wider body, Georgia serif, blue H1 border, highlighted blockquotes).

> [!warning] Not enabled yet — on purpose
> The snippet file exists but is **not toggled on**. Go to Settings → Appearance → CSS snippets in the actual Obsidian app and flip it on yourself, so you can see the before/after and decide if you like it, rather than having your vault's appearance changed without you watching it happen.

The other six topics (hotkeys, workspaces, Canvas, publishing, mobile, writing) are app-level or personal-workflow decisions with no corresponding vault file to build — consistent with the book's own framing of this as a reference chapter to return to individually, not a checklist to complete today.

## Real-world implementation guide
Given this project now spans two real tracked efforts — **Gloss Local** (no-subscription local fork of Nutlope/gloss; Ollama + SQLite + Google Drive backups; Mac hub, Windows + phone clients) and **Fossil BE Health Check** (a Playwright test suite monitoring fossil.com/en-be's Desktop sheet, with a known geo-redirect gotcha, updating an xlsx results file) — the single highest-value item from this chapter is a **Review Mode workspace** built around checking Fossil BE Health Check's run status alongside your Daily Note, since that project involves a recurring check-in pattern (did the suite run, did the geo-redirect gotcha resurface, does the xlsx need attention) that's exactly what Review Mode's layout (today's + yesterday's Daily Note + a dashboard pane) is designed for.

1. Set up the **Review Mode** workspace layout today's/yesterday's Daily Note + Calendar + your Project Dashboard, per the book's own instructions above.
2. Next time you check on Fossil BE Health Check, open that workspace instead of navigating panels manually, and note in your Daily Note whether the geo-redirect gotcha showed up again.
3. Only after that's a habit, consider a Research Mode workspace for Gloss Local's architecture/debugging notes (ties to the Decisions Made pattern from Chapter 7).
4. Defer CSS/Canvas/Publishing/mobile/writer's-workflow entirely until one of the above two feels automatic — per the first-principles point above, these only pay off once the base habit is already running.

- [ ] Build and name a "Review Mode" workspace layout
- [ ] Use it at least 3 times when checking Fossil BE Health Check status
- [ ] Revisit this chapter's other 6 topics only once that habit feels automatic

## What the book doesn't tell you — community perspective
This chapter is largely uncontroversial reference material (CSS/hotkeys/workspaces are personal-preference territory, not debated methodology), so the research focus here shifts slightly:
- **Canvas adoption is inconsistent** across the 2026 community — some power users treat it as central to project planning, others find it redundant with a well-linked note graph and rarely open it. Worth trying before assuming you'll use it regularly.
- **Quartz vs. Obsidian Publish** — the $8/month option is overwhelmingly recommended for anyone without existing GitHub/terminal comfort; multiple sources specifically warn against attempting Quartz "to save money" if you're not already comfortable with the tooling, since the time cost of debugging a broken static-site build usually exceeds a year of Publish subscription fees.
- **Mobile remains the most consistently criticized part of Obsidian** across nearly every community source checked in this project so far (echoed in Chapters 1, 3, and here) — temper expectations for how polished the phone experience will feel, especially early on.

## Deeper commentary — how this applies to your setup specifically
- Given your phone is one of your three sync targets (per the multi-device setup noted since Chapter 1), the mobile-workflow section matters more to you than average — worth actually setting up the "one-tap capture shortcut" the book describes rather than treating it as optional polish.
- The CSS snippet was deliberately left disabled rather than silently applied, consistent with how structural changes have been handled throughout this project (e.g. the PARA folders in Ch.2, the plugin install order in Ch.5) — you stay in control of anything that changes how the vault looks or behaves at the app level, while file-level scaffolding (templates, dashboards, example notes) has been built proactively.
- Of the seven topics, **Workspace Layouts** is probably the highest-value one for you specifically given how many distinct "modes" this project has already touched (writing book notes, building folder structure, reviewing dashboards, and now tracking Fossil BE Health Check's run status) — worth setting up the three suggested workspaces once you're driving the vault yourself day-to-day.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique.

## Practical / actionable takeaways
- [x] CSS snippet file built, left disabled for you to review and enable deliberately
- [ ] Try the snippet, decide if you like it, tweak colors/fonts to taste
- [ ] Set up at least the "Quick Switcher" and "Command Palette" hotkeys if not already muscle memory from Chapter 1
- [ ] Set up the three Workspace Layouts once your actual daily usage patterns settle
- [ ] Build the one-tap mobile capture shortcut, given your phone is an active sync target
- [ ] Defer Canvas, Publishing, and the Writers' workflow until/unless a concrete need for them shows up — true optional-reference material for now

## Questions / things to decide for your own vault
- Do you actually want this vault's appearance customized, or is the clean default fine? (purely a taste decision, no "right" answer)
- Publish vs. Quartz vs. neither — is there any future intent to make part of this vault public?

## Practice
- Exercises: [[Chapter 9 - Exercises]] · Answers: [[Chapter 9 - Exercises - Answers]]
- Quiz: [[Chapter 9 - Quiz]] · Answers: [[Chapter 9 - Quiz - Answers]]
- First-principles assignments: [[Chapter 9 - First-Principles Assignments]] · Answers: [[Chapter 9 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are tagged `#flashcards/obsidian-second-brain/ch9` — see [[Obsidian Second Brain - Flashcards]]

## Video
- [Create Workspace Layouts In Obsidian [Masterclass]](https://www.youtube.com/watch?v=ohoFMtOJie4) — directly relevant to the topic flagged above as highest-value for your setup specifically.

## Sources (external, beyond the book)
No additional community research was gathered for this chapter beyond the general consensus already cited above — the seven topics are personal-preference/reference material rather than contested methodology, so the book's own guidance stands largely as-is. The one exception (Quartz vs. Publish tradeoffs) draws on general practitioner consensus already well-represented in this project's other chapter notes.
- [Create Workspace Layouts In Obsidian [Masterclass]](https://www.youtube.com/watch?v=ohoFMtOJie4)

## Footnotes
This book does not include a formal citations/endnotes section for this chapter — nothing to extract here; see the quotes and Sources list above for everything externally verifiable. Note also the unreconciled pricing discrepancy flagged in "The chapter in full" above ($4/mo vs. $10/mo for Obsidian Sync across two different chapters of the same book) — worth verifying against Obsidian's actual current pricing page before budgeting, rather than treating either figure in the book as authoritative.

## Claude's pick — what I'd flag as most important
1. **"Pick one thing, learn it thoroughly, and move to the next"** — the book's own instruction for this chapter, easy to ignore given how tempting a list of 7 features is. Treat this chapter as a menu to revisit, not a to-do list to clear.
2. **Workspace Layouts is the one most worth prioritizing for you specifically**, given how many distinct modes this project has already put you through (writing, structuring, reviewing) — and now a genuine recurring use case in Fossil BE Health Check's status checks.
3. **Mobile is the one section not to skip**, since your phone is an active sync target — the one-tap capture shortcut is small effort for a real daily-habit payoff.

## Related
- Previous: [[Chapter 8 - AI Inside Your Second Brain]]
- Next: [[Conclusion - Your Second Brain Is Alive]]
- MOC: [[Obsidian Second Brain - MOC]]
- Worked example: `.obsidian/snippets/second-brain-starter.css` (disabled by default)
- Practice: [[Chapter 9 - Exercises]], [[Chapter 9 - Quiz]], [[Chapter 9 - First-Principles Assignments]]
- Flashcards: [[Obsidian Second Brain - Flashcards]]
- Cheat Sheet: [[Obsidian Second Brain - Cheat Sheet]]
- Links: [[Obsidian Second Brain - Links]]
