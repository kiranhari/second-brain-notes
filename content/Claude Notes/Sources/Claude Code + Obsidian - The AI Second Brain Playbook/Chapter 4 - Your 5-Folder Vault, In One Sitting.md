---
title: "Chapter 4: Your 5-Folder Vault, In One Sitting"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: 4
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Chapter 4: Your 5-Folder Vault, In One Sitting

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook*, J. Cook. Chapter 4: "Your 5-Folder Vault, In One Sitting." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> In about one hour, following eight concrete steps, you install Obsidian and Claude Code, create five named folders (`_inbox/`, `projects/`, `daily/`, `people/`, `_archive/`), drop a README in each, and verify with a smoke test that Claude can read and write directly into the same folder Obsidian displays.

## Why this matters
Chapter 2 gave the reader a schema for why a vault needs structure. Chapter 3 gave the reader Karpathy's framing of markdown-as-memory. Neither chapter produced a folder on disk. This chapter is the first one in the book with a literal, typed-into-a-terminal artifact: five `mkdir` targets, five README files, and a verified read-write loop between Obsidian and Claude Code. Readers who stall at the empty-vault moment (the blank file pane, the "0 notes" graph view) now have a fixed, time-boxed path out of that stall: sixty minutes, eight steps, one working vault.

## Direct quotes from the source

> [!quote] On the empty-vault stall
> "This is exactly the moment most people stall. The empty vault feels both very simple (it is just a folder) and very intimidating (where does the first note go?)."

> [!quote] On what a vault actually is
> "This is the load-bearing fact for the rest of the book: a vault is just a directory. Claude Code will read from this directory the same way it would read from any folder of markdown files."

> [!quote] On the underscore naming convention
> "A note on the leading underscores. _inbox/ and _archive/ start with an underscore on purpose. Obsidian's file pane sorts alphabetically, and the underscore character sorts before letters."

> [!quote] On sync
> "Sync is a non-issue. The vault is a folder. Whatever syncs the folder syncs the vault."

> [!quote] On the payoff of a populated vault
> "A blank vault is intimidating. A vault with one real project in it is a vault you'll open tomorrow."

## The chapter in full (so you never need to go back to the source)

### The setup: why this chapter exists
The chapter opens on the exact moment a reader hits after installing Obsidian for the first time: an empty file pane and a graph view reading "0 notes." The author names this as the single most common stall point for new users. The chapter promises a fix: within the next sixty minutes, the reader will have five folders, a README in each, and a verified Claude Code session that reads from and writes to the vault, confirmed by a smoke-test prompt that makes a file appear in Obsidian without a manual refresh. There are eight steps total. Readers who already have Obsidian and Claude Code installed can skip straight to step three.

### Step 1: Install Obsidian
Download from `obsidian.md/download`. macOS, Windows, and Linux all get native installers; mobile exists but is not the target of this chapter, since Claude Code talks to the desktop app. macOS uses a `.dmg` (drag Obsidian into Applications). Linux offers an AppImage, Snap, Flatpak, or `.deb`, the chapter recommends the AppImage as the path of least resistance. Windows uses a one-click installer; the chapter cites a real r/ObsidianMD thread titled "Why is it so complicated to connect Claude to Obsidian on windows?!" and clarifies that Obsidian itself installs cleanly on Windows, any friction is on the Claude Code side, addressed in step two.

After install, the reader picks a vault folder path (example given: `~/vault` on macOS/Linux, `C:\Users\<you>\vault` on Windows). Obsidian creates a `.obsidian/` directory inside it for its own settings, described as "the only sidecar metadata the app needs." Everything else is plain markdown files and folders: no database, no server. This is called out as the load-bearing fact for the whole book, the vault is the directory, full stop, and Claude Code reads that directory exactly as it would read any folder of markdown files.

### Step 2: Install Claude Code
Canonical install for macOS, Linux, and WSL is a one-line curl install:
```
curl -fsSL https://claude.ai/install.sh | bash
```
An npm alternative exists for readers with Node 18+ already installed:
```
npm install -g @anthropic-ai/claude-code
```
The chapter is explicit that this command must never be prefixed with `sudo`, the Anthropic docs call this out because `sudo npm install -g` causes permission issues on macOS/Linux that take an afternoon to debug. The fix for npm permission complaints is a per-user npm prefix, not elevation.

Windows users run a separate PowerShell installer:
```
irm https://claude.ai/install.ps1 | iex
```
Native Windows requires Git for Windows installed first (from `git-scm.com/download/win`), because the Claude Code installer shells out to Git tools on the PATH; skipping this produces a cryptic first-run error. WSL users do not need this extra step, the macOS/Linux install path works there directly.

Verification: open a new terminal and run `claude --version`. A missing version number means `claude` is not on the PATH, reopen the terminal or check the shell rc file.

The chapter also quotes a second real r/ObsidianMD post: "How to connect the claw code with Obsidian? As I know, it is possible to do that with claude code." The answer given is that there is no connection step, both tools just read the same folder. Steps three through six build that folder.

### What goes wrong on first install (four named failure modes)
1. **Node version mismatch.** An npm install with a cryptic "unsupported engine" or syntax error almost always means Node 16 or older. Anthropic's docs require Node 18 minimum. Check with `node --version`; upgrade via nvm, or skip npm entirely and use the curl installer, which has no Node dependency.
2. **The `sudo npm install -g` permissions trap.** Running the npm install with `sudo` leaves global node modules owned by root, and Claude Code misbehaves on update. Fix: undo the global install, set up a per-user npm prefix (the npm docs cover this under "How to fix npm global permissions"), and reinstall without `sudo`, a five-minute, one-time fix.
3. **Windows + Git for Windows ordering.** A missing-binary error on first run after the PowerShell install usually means Git for Windows was not installed first. Fix order: install Git for Windows (default options, do not touch PATH settings), then re-run the Claude Code installer. Reversing the order leaves Claude Code half-broken until reinstalled.
4. **Corporate firewalls/VPNs.** Managed networks that strip raw bash execution from curl pipes can block the install URL. Workaround: ask IT for an offline install path, or install from a personal machine via npm. Claude Code itself works fine on locked-down networks once installed, it is only the install step that needs cooperative network policy.

General unblock tactic: grep the exact error message against the Anthropic docs site or GitHub issue tracker before reasoning about the problem from scratch, most install issues have already been seen and answered.

### Step 3: Create the 5-folder skeleton
One command, run from the vault root:
```
mkdir -p _inbox projects daily people _archive
```
Verify with `ls -la`, all five folders plus the `.obsidian/` directory Obsidian created should be visible. Reloading Obsidian (or just looking at the file pane) shows the five folders in the tree.

The leading underscores on `_inbox/` and `_archive/` are deliberate: Obsidian's file pane sorts alphabetically, and the underscore character sorts before letters, so both folders float to the top (`_archive/` first alphabetically, `_inbox/` directly under it), with `daily/`, `people/`, and `projects/` underneath. The chapter is explicit that this is a book-specific convention, not something Obsidian or Claude Code enforces, a reader could equally use `01-inbox`, `02-projects`, or `1Inbox`, `2Projects`. What matters is picking one convention and sticking with it; the book uses underscores because it is "the simplest discipline that works."

If a reader already has an existing vault full of notes, the instruction is not to delete anything, move the existing notes into `_archive/` for now, to be processed in batches during weekly review. Treating pre-existing material as legacy and archiving it en masse is framed as the easier starting point versus trying to reclassify everything up front.

### Step 4: Drop a README in each folder
Each folder gets a short (3–5 line) README describing what belongs there and what does not. The chapter frames the README as serving two readers: future-you (who forgets the rules within a month) and Claude (which reads the README to ground its sense of the folder's purpose). The five READMEs, given verbatim in the source for direct copying:

- **`_inbox/README.md`**, capture-first folder for anything written down quickly without classifying; notes are temporary by definition, processed and moved or archived within a week; a note older than seven days is "drift."
- **`projects/README.md`**, active work only, one subfolder per project; each project subfolder holds a README, a decision log, and working notes; a project untouched for two weeks gets archived; the active list should fit on one screen.
- **`daily/README.md`**, one file per day, named by ISO date (example given: `2026-04-26.md`); holds standups, meeting notes, scratchpad thinking, end-of-day brain dumps; append-only during the day; action items can optionally extract back into `_inbox/` at day's end.
- **`people/README.md`**, one subfolder per person interacted with regularly; inside each, a profile note, a meetings folder, and an open-asks note; when Claude preps the reader for a 1:1, it reads `people/<name>/`.
- **`_archive/README.md`**, dormant projects and processed daily notes from prior periods; anything worth finding later but not needed in the active workspace; searchable by both Claude and grep; archive is explicitly not delete.

### Step 5: Launch Claude Code inside the vault
The chapter corrects a framing the author says even they got wrong in their own outline: there is no "configure Claude Code's working directory" step. Claude Code simply starts in whatever directory it is launched from, so the actual move is to `cd` into the vault first, then launch:
```
cd ~/vault
claude
```
If a `CLAUDE.md` file existed at the vault root, it would load into context automatically, but there is not one yet (that is Chapter 5's subject). Every file path mentioned to Claude during this session is relative to the vault root. Running Claude for unrelated work elsewhere just means `cd`-ing somewhere else first; each session is anchored to its launch directory.

The chapter recommends an alias for daily use, added to `~/.zshrc` or `~/.bashrc`:
```
alias vault='cd ~/vault && claude'
```
Typing `vault` becomes the single command that launches a vault-anchored session, a 30-second customization that removes ten seconds of friction every morning.

### Step 6: The smoke test
The single prompt that proves the read/write loop works, typed into the Claude session:
> "Create a markdown file at `_inbox/test-vault-check.md` containing the current date and one line that says 'vault read/write loop verified.'"

Claude creates the file, and it appears in Obsidian's `_inbox/` pane with no refresh, no plugin, and no sync trigger needed, Obsidian is watching the directory for file changes, and Claude just wrote one. If the file appears, the loop is closed and "everything else in this book is making the loop richer." If it does not appear, the chapter gives three things to check, in order: (1) Claude was launched from inside the vault directory (the prompt should show the vault path); (2) `_inbox/` actually exists at the vault root (confirm with `ls _inbox`); (3) Claude Code has write permission to the directory (rare if installed without `sudo`). The single most common cause of smoke-test failure named in the text is simply launching Claude from the wrong directory.

### Build step, checkpoint, deliverable
The chapter explicitly packages steps 3 through 6 as the chapter's "build step": create the five folders, drop a README in each, launch Claude Code from inside the vault, run the smoke-test prompt. **Checkpoint:** the file `_inbox/test-vault-check.md` exists, contains the date and the verification line, and shows up in Obsidian's file pane without a manual refresh. **Deliverable:** a working vault scaffold with five folders, a README in each, and a verified Claude Code session that reads from and writes to the vault.

### A quick sanity tour
With the loop verified, the chapter walks the reader through a thirty-second tour meant to make the structure stick before Chapter 5 adds opinions on top of it. In Obsidian's file pane, `_archive/` and `_inbox/` float to the top (underscore sort), then `daily/`, `people/`, `projects/` below. Opening `_inbox/` shows the README and the smoke-test file; the test file should contain the date, the verification line, and optionally a frontmatter block (either outcome is fine, some smoke-test runs produce frontmatter, some do not).

A second, richer prompt confirms edit capability, not just create:
> "Read the file at `_inbox/test-vault-check.md` and append a new line below the verification line that says 'second sanity-tour write.' Save the file."

Claude reads, appends, and saves; Obsidian's view refreshes automatically (the chapter notes it might take half a second) and the new line appears. This establishes the "triplet", read, write, edit, described as the foundation that every later chapter varies on.

A final tour move: ask Claude to "List every file currently in this vault, recursively, with relative paths." A correct tree (five folders, five READMEs, the test file) proves Claude can scan the whole vault, the same capability subagents lean on in Chapter 8. The test file can be deleted afterward since its job is done.

### Step 7: Migrating from Apple Notes (or Notion)
The chapter quotes a real r/ObsidianMD post: "How to migrate from apple notes to obsidian? (Claude dispatch?)", and states flatly that there is no "Claude dispatch" tool; readers should not go looking for one. The real path is Obsidian's official Importer plugin: open Settings → Community plugins, disable safe mode if needed (a first-party plugin, described as safe), search "Importer," install, enable.

For **Apple Notes**: export selected notes via the Notes app's share menu into a folder, then point the Importer plugin at that folder; it converts each note to markdown and drops the result into a destination folder of choice, the chapter recommends defaulting that destination to `_inbox/`, to be sorted into real homes during the next weekly review.

For **Notion**: export to a zip, then point the Importer plugin at the zip, same underlying model.

For loose `.txt` or `.md` files already on a laptop: just copy them directly into `_inbox/`, no tooling required.

The general principle stated: the vault is a folder of markdown files, so anything convertible to markdown, Apple Notes, Notion, OneNote, Bear, plain text, exported emails, has a migration path, and none of those paths is a "Claude dispatch" feature.

### Step 8: The sync question, settled
The chapter quotes a real r/ClaudeAI post: "Best online tool for syncing content for Claude?" and argues the premise behind the question is wrong. Because the vault is just a folder, whatever already syncs a folder, syncs the vault:
- **iCloud Drive**, put the vault inside it; Obsidian opens the folder, Claude Code reads it, iCloud propagates across devices.
- **Dropbox**, same outcome, same mechanism.
- **Obsidian Sync**, the official paid product, end-to-end encrypted, with device sync and plugin-state awareness; optional, chosen for its conflict resolution rather than necessity.
- **Syncthing**, a free, self-hosted option; the author personally runs it between a laptop and a home server, with the vault staying in lockstep without any cloud provider involved.

The conclusion: pick whichever sync layer fits a reader's privacy posture and budget, the vault and Claude are both indifferent to the choice.

### Your first real project folder (the closing exercise)
The smoke test only produced a throwaway file. The chapter closes with a five-minute exercise to seed one real project before ending the session. The reader picks any real, in-progress project (a work bug, a side project, a blog post) and names it with a lowercase-hyphen slug (examples given: `exports-api-bug`, `q3-roadmap-doc`, `home-office-setup`).

Prompt to Claude:
> "Create a new project folder at `projects/<your-slug>/`. Inside it, create three files: README.md, decisions.md, and notes.md. The README should describe what the project is in three sentences. The decisions.md file should have a heading 'Decisions' and an empty bulleted list. The notes.md file should be empty with just a heading 'Notes.'"

Claude generates the three files in seconds; the README description may read generically since Claude only had the slug to go on, that is expected and gets fixed next. The reader then does what Claude cannot: adds real context by hand. In `decisions.md`, three bullet points of decisions already made (example bullets given for the export-bug slug and the roadmap slug). In `notes.md`, two paragraphs of free-form context: what is known, what is not, what is still being figured out.

A follow-up prompt asks Claude to synthesize:
> "Read the files in `projects/<your-slug>/` and summarize what the project is, what's been decided, and what's still open. Write the summary to a new file at `projects/<your-slug>/summary.md`."

Claude reads the three populated files and writes a summary that correctly reflects the logged decisions and surfaces open questions from the notes, described as "the loop in action: you write, Claude reads, Claude synthesizes, you read Claude's synthesis. The vault is the hand-off layer between you and the AI." The exercise is framed as the difference between "the vault works in principle" and "the vault works for my actual project", the gap that determines whether a reader opens the vault again tomorrow or quietly reverts to their old workflow.

The chapter notes readers can repeat the exercise for two more projects immediately, or stop at one and add more during the first week, either path is fine, since the discipline (folder, README, decision log, notes) repeats identically for every project added later; by ten active projects in `projects/`, the pattern becomes automatic.

Final move before closing the laptop: add a one-line entry to `daily/<today>.md` (creating it if needed), for example, "Set up Claude Code + Obsidian vault. Created first project: `<your-slug>`." This gives the day a dated record, useful a month later when trying to recall exactly when the setup became real.

The chapter ends by stating the vault has now shipped, and that the next chapter writes the root-level file that turns the folder from "a place to put notes" into "a system Claude follows": `CLAUDE.md`.

## Core concepts (quick-scan version)

| Folder | Purpose | What goes in it |
|---|---|---|
| `_inbox/` | Capture-first, unclassified landing zone | Anything written down quickly; temporary by nature; processed/moved/archived within 7 days or it counts as drift |
| `projects/` | Active work only | One subfolder per project, each containing a README, a `decisions.md`, and a `notes.md`; archived after 2 weeks of inactivity; active list should fit on one screen |
| `daily/` | Dated journal, one file per day | ISO-dated files (`YYYY-MM-DD.md`); standups, meeting notes, scratchpad thinking, end-of-day dumps; append-only during the day; action items can feed back to `_inbox/` |
| `people/` | Relationship/person-centric notes | One subfolder per regular contact: profile note, meetings folder, open-asks note; read by Claude when prepping a 1:1 |
| `_archive/` | Cold storage, not deletion | Dormant projects, processed daily notes, anything worth keeping but not active; remains searchable by Claude and grep |

## Explain it simply (the Feynman test)
Think of the vault as a small house with five rooms, and the house has just been handed to you empty. `_inbox/` is the front hallway table where you drop mail the second you walk in the door, you have not decided what to do with any of it yet, you just do not want it on the floor. `projects/` is a set of labeled project bins in the home office, one bin per active thing you are working on, and when a project goes dormant, the bin leaves the office. `daily/` is a diary on the nightstand, one page per day, written in order, never erased. `people/` is a small filing cabinet with one drawer per person you see regularly, holding what you know about them and what you still need to ask or follow up on. `_archive/` is the attic: nothing up there is thrown away, it is just not something you need to walk past every day, and you can still go dig through it whenever you need to find something old.

The underscore in front of `_inbox` and `_archive` is like labeling two bins "A" and "B" so they sit at the front of the shelf, it is not magic, it is just alphabetical sorting doing a small favor for your eyes. And the README in every room is a sticky note on the door that says "this is what belongs in here", so you, and Claude, never have to guess twice.

## First-principles breakdown
The chapter's central claim: exactly five folders, no more, no fewer, is the minimum structure that separates every distinct kind of information a typical knowledge worker handles, without fragmenting into so many categories that filing becomes its own chore. The claim is not that five is a universal constant, the chapter itself says the exact folder names and even the underscore convention are "book-specific," not enforced by either tool.

Decomposed into ground truths:
1. **Unclassified capture needs a landing zone, or capture does not happen.** If every new thought has to be filed correctly before it can be written down, friction kills the habit of writing it down at all. This is empirically supported by basic GTD-style capture research and by the chapter's own observation that the empty vault's intimidation comes from "where does the first note go."
2. **Active work and dormant work need different visibility.** Mixing the two forces the eye to scan dead material to find live material. This is a plausible, intuitively grounded claim about attention and search cost, not a cited study in the text.
3. **Time-based and entity-based information have different natural shapes.** A day does not repeat; a person does. Folding people-notes into daily-notes (or vice versa) forces an awkward cross-reference every time. This is an architectural observation, not an empirical one.
4. **Deletion is expensive and reversible-mistake-prone; archiving is cheap and reversible.** `_archive/` exists so "process this later" never collapses into "delete this now." This is presented as a design principle, not a measured result.

What is empirically grounded versus anecdotal: the underscore-sort behavior is a verifiable, mechanical fact about how Obsidian's file pane sorts strings. The "five folders is the right number" claim is the author's practical judgment, built from direct experience (the author mentions running their own Syncthing setup, for instance), not from a controlled comparison against four-folder or seven-folder schemes.

Rebuilt in plain language: give every note exactly one of five possible "reasons to exist", just arrived and unsorted, actively being worked on, dated journal entry, about-a-person, or no-longer-active, and filing decisions become fast because the category list is short enough to hold in working memory.

Boundary conditions: this stops being enough once a reader's work spans domains that do not map to project/person/day at all, for example, a researcher accumulating permanent reference material (papers, long-lived reusable notes) that is neither a dated entry nor a decaying project. The chapter does not introduce a "reference" or "resources" folder (the fourth PARA category), which is a deliberate omission worth flagging rather than a gap to silently patch.

## Visual representation

![[Ch4-Figure-1-eight-step-timeline.png]]

The image above is the chapter's own embedded figure (PDF page 38), titled "From empty to working in one sitting." It shows three laptop screenshots across a sixty-minute timeline (0:00 empty vault, 0:30 five folders plus READMEs, 0:60 smoke test passed) and an eight-step icon strip matching the chapter's eight steps: open Obsidian, install Claude Code, create the 5-folder skeleton, add README.md files, launch Claude Code from inside the vault, run the smoke test, migrate key notes, set up sync.

```mermaid
flowchart TD
    N[New thought or note] --> Q1{Classified yet?}
    Q1 -- "No, just capture it" --> INBOX["_inbox/\n(capture-first, 7-day drift limit)"]
    Q1 -- "Yes, it's active work" --> PROJ["projects/&lt;slug&gt;/\n(README + decisions.md + notes.md)"]
    Q1 -- "Yes, it's today's log" --> DAILY["daily/YYYY-MM-DD.md\n(append-only)"]
    Q1 -- "Yes, it's about a person" --> PEOPLE["people/&lt;name&gt;/\n(profile + meetings + open-asks)"]
    INBOX -- "processed within 7 days" --> PROJ
    INBOX -- "processed within 7 days" --> DAILY
    INBOX -- "processed within 7 days" --> PEOPLE
    PROJ -- "dormant 2+ weeks" --> ARCHIVE["_archive/\n(kept, searchable, not deleted)"]
    DAILY -- "period processed" --> ARCHIVE
```

## Worked example: built directly in your vault
To make this chapter's artifact real rather than theoretical, the actual five-folder skeleton described in the chapter was built inside this Obsidian vault at:

```
Examples/5-Folder-Vault-Template/
├── _inbox/README.md
├── projects/README.md
├── daily/README.md
├── people/README.md
└── _archive/README.md
```

Each `README.md` carries the same purpose/content described in the chapter's own copy-paste READMEs (lightly reworded in a few places to satisfy this vault's house style for plain phrasing, with identical meaning). There are no other files inside, this is a template skeleton, not a populated vault, so a reader can copy the whole `5-Folder-Vault-Template/` directory's contents into the root of their own real vault and have the exact structure from Step 3 and Step 4 ready in one move. This is the chapter's "build step" (steps 3–6) made concrete and inspectable, minus the smoke-test file itself, which is a throwaway artifact by design and was not recreated here.

## Real-world implementation guide
1. Install Obsidian from `obsidian.md/download` and create (or open) a vault at a path you will remember, such as `~/vault`.
2. Install Claude Code with the official installer for your platform (curl script for macOS/Linux/WSL, PowerShell script for native Windows after Git for Windows is installed). Confirm with `claude --version`.
3. Copy the contents of `Examples/5-Folder-Vault-Template/` in this note's vault into the root of your real vault, this gives you the five folders and their READMEs in one copy operation instead of typing `mkdir -p` and five README files by hand.
4. If you already have notes in your real vault, move all of them into `_archive/` for now rather than trying to re-sort everything up front; you will batch-process them during your first weekly review.
5. `cd` into your real vault root and run `claude`. Confirm the terminal prompt shows the vault path.
6. Run the smoke test: ask Claude to create a dated test file in `_inbox/`, confirm it appears in Obsidian without a manual refresh, then ask Claude to append a line to it to confirm the edit path too.
7. Seed one real, in-progress project using a lowercase-hyphen slug: have Claude scaffold `projects/<slug>/README.md`, `decisions.md`, and `notes.md`, then hand-fill `decisions.md` and `notes.md` with real context, and ask Claude to synthesize a `summary.md` from what you wrote.
8. Pick a sync layer (iCloud Drive, Dropbox, Obsidian Sync, or Syncthing) if you need the vault on more than one device, and confirm it is only syncing the vault folder itself.

Checklist:
- [ ] Obsidian and Claude Code both installed and verified (`claude --version` returns a number)
- [ ] Five folders exist at the vault root, each with its own README
- [ ] Smoke test passed: a file created by Claude appears in Obsidian without manual refresh, and an edit by Claude is also reflected
- [ ] Any pre-existing notes moved into `_archive/` rather than deleted
- [ ] At least one real project seeded in `projects/` with README, decisions, notes, and a Claude-written summary
- [ ] A sync layer chosen and confirmed working, if the vault needs to exist on more than one machine

## What the source doesn't tell you: community perspective (web research, 2026)
The chapter's five-folder scheme (`_inbox`, `projects`, `daily`, `people`, `_archive`) is clearly a simplified cousin of Tiago Forte's PARA method (Projects, Areas, Resources, Archive), but it drops the "Areas" and "Resources" categories in favor of `daily` and `people`. Community discussion of PARA itself is relevant background the chapter does not mention:

- A review of the PARA method argues the boundary between "Projects" and "Areas" is fuzzy in practice, and a strict folder-based implementation forces a note into one location even when it logically spans two categories, [PARA Method Review: Does Everyone Really Love the Organizing Method?](https://medium.com/design-bootcamp/para-method-review-does-everyone-really-love-the-organizing-method-c7d1b1bb5ed7).
- A long-running Hacker News thread on PARA debates whether it overclaims as a "universal" system, with several commenters noting it suits file management better than atomic note-taking, [Hacker News discussion of the PARA Method](https://news.ycombinator.com/item?id=30916260).
- A guide on setting up PARA inside Obsidian specifically describes the common failure arc: tidy vault, then a project folder, then a research folder, then a catch-all misc folder, then hundreds of orphaned notes within six months, and argues PARA only holds up with a disciplined weekly review, which is exactly the review cadence this chapter's own `_inbox`/`projects` rules depend on, [How to Set Up the PARA Method in Obsidian](https://www.obsibrain.com/blog/obsidian-para-method-setup/).

On alternatives to folders entirely:
- A first-person account describes abandoning folders altogether in favor of tags plus Properties plus search, arguing folders force a single-location decision that notes do not always deserve, [My Obsidian vault was a mess until I stopped using folders](https://www.makeuseof.com/obsidian-vault-organization-without-folders/).
- An Obsidian Forum guide frames folders as answering "where does this live" (one answer only) versus tags answering "what is this about" (many answers simultaneously), and recommends Maps of Content (MOCs) as a more flexible alternative since one note can appear in multiple MOCs at once, something no folder scheme allows, [Folders vs. linking vs. tags, the definitive guide](https://forum.obsidian.md/t/folders-vs-linking-vs-tags-the-definitive-guide-extremely-short-read-this/78468).

On failure modes specifically: the Obsibrain PARA guide above is itself a direct report of the staleness problem the chapter tries to preempt with its "seven days is drift" and "two weeks inactive gets archived" rules, those numeric thresholds are the book's own answer to a documented community complaint, even though the chapter does not cite that complaint directly.

## Deeper commentary: how this applies to your setup specifically
No specific project or role was given for this note, so this section stays general, aimed at a generic knowledge worker or independent builder who already uses Claude Code day to day. For that reader, the most load-bearing part of this chapter is not the folder names, it is the smoke test: the moment a file created by an AI agent shows up, unprompted, in a GUI note app with zero integration code. That single moment is what proves the entire premise of the book, that Claude Code and Obsidian need no plugin, no API key exchange, no MCP server, just a shared directory. A generic builder who already has a messy existing notes folder should resist the urge to design a perfect taxonomy before starting; this chapter's explicit advice (dump everything into `_archive/` and sort it later) is a deliberately low-ceremony migration path, and skipping straight to "let me redesign my whole system first" reintroduces exactly the stall this chapter exists to prevent.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique, stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Create the five folders (`_inbox`, `projects`, `daily`, `people`, `_archive`) at your real vault root, or copy them from `Examples/5-Folder-Vault-Template/` in this vault
- [ ] Write (or copy) a short README into each folder so both you and Claude know its rules at a glance
- [ ] Run the smoke test before doing anything else, to confirm the read/write loop actually works on your machine
- [ ] Treat any pre-existing vault contents as legacy material: archive first, re-sort later, during a weekly review
- [ ] Seed at least one real project folder before closing the laptop, so the vault proves itself on real content, not just a throwaway test file
- [ ] Pick one sync layer and confirm it only touches the vault folder

## Questions / things to decide for your own vault
- Does your own work generate enough permanent reference material (papers, specs, how-to notes) to justify a sixth folder, given the chapter deliberately omits a PARA-style "Resources" category?
- How will you handle a note that genuinely belongs in two folders at once (for example, a decision that is both a `projects/` artifact and something to discuss with a specific person in `people/`), duplicate, link, or pick one?
- If you already have hundreds of existing notes, will you actually run the weekly review needed to process `_archive/` into the new schema, or will the archive silently become a second junk drawer?
- Is seven days the right drift threshold for `_inbox/`, or does your own capture volume call for a shorter or longer window?

## Practice
- Exercises: [[Chapter 4 - Exercises]] · Answers: [[Chapter 4 - Exercises - Answers]]
- Quiz: [[Chapter 4 - Quiz]] · Answers: [[Chapter 4 - Quiz - Answers]]
- First-principles assignments: [[Chapter 4 - First-Principles Assignments]] · Answers: [[Chapter 4 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/ch4`, see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Sources (external, beyond the original material)
- [PARA Method Review: Does Everyone Really Love the Organizing Method?](https://medium.com/design-bootcamp/para-method-review-does-everyone-really-love-the-organizing-method-c7d1b1bb5ed7)
- [Hacker News discussion of the PARA Method](https://news.ycombinator.com/item?id=30916260)
- [How to Set Up the PARA Method in Obsidian](https://www.obsibrain.com/blog/obsidian-para-method-setup/)
- [My Obsidian vault was a mess until I stopped using folders](https://www.makeuseof.com/obsidian-vault-organization-without-folders/)
- [Folders vs. linking vs. tags, the definitive guide](https://forum.obsidian.md/t/folders-vs-linking-vs-tags-the-definitive-guide-extremely-short-read-this/78468)

## Footnotes
None verifiable beyond the two Reddit threads (r/ObsidianMD and r/ClaudeAI) the chapter itself quotes directly in the body text above; the book does not include numbered footnotes or a bibliography for this chapter.

## Claude's pick: what I'd flag as most important
- The smoke test (Step 6) is the actual thesis of the chapter: everything else is setup, but the smoke test is the proof that the whole book's premise (shared folder, no integration layer) holds on the reader's own machine.
- The explicit instruction to archive, not delete or reorganize, pre-existing notes is the single most important anti-procrastination device in the chapter, it removes the "I need to design the perfect system first" trap.
- The closing project-seeding exercise matters more than the folder creation itself, because an empty, correctly-shaped vault still feels exactly as intimidating as the one the chapter opens on, only a populated vault changes the reader's behavior tomorrow.

## Related
- Previous: [[Chapter 3 - Karpathy's Trick]]
- Next: [[Chapter 5 - The CLAUDE.md That Doesn't Get Ignored]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
