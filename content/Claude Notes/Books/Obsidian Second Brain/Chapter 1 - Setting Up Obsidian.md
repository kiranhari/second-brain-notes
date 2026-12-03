---
title: "Chapter 1 — Setting Up Obsidian: Your Knowledge Vault in 15 Minutes"
book: "[[Obsidian Second Brain - MOC|Obsidian Second Brain]]"
chapter: 1
tags: [book-notes, obsidian, second-brain, setup]
status: done
---

# Chapter 1 — Setting Up Obsidian: Your Knowledge Vault in 15 Minutes

> [!cite] Book reference
> *Obsidian Second Brain: The Complete System for Knowledge Management, Note-Taking, and Getting Things Done* — Chipak, Anderson. Chapter 1: "Setting Up Obsidian — Your Knowledge Vault in 15 Minutes." Source: your uploaded EPUB; no public URL exists for this title, so this note cites page/chapter location only.

> [!summary] One-line takeaway
> Obsidian is a free, local-first, Markdown-based note app — your "second brain" needs a home before it needs a system, and that home takes about 15 minutes to build.

## Why this chapter matters
Before any method (PARA, Zettelkasten, daily capture) can work, you need the container. This chapter is pure setup: install Obsidian, create a vault, learn the interface, learn minimal Markdown, memorize a few shortcuts, and decide how (or whether) to sync across devices. Nothing here requires a paid account.

## Direct quotes from the book
> [!quote] On the philosophy of local-first
> "That home is Obsidian — a free, local-first note-taking application that stores everything as plain Markdown files on your own computer... No paid subscriptions required. No data sent to a cloud server you do not control."

> [!quote] On vault portability
> "A vault in Obsidian is simply a folder on your computer... your data is never locked inside a proprietary database. You can open your vault folder in any file manager and see exactly what is there."

> [!quote] On linking
> "Of all these elements, [[Double Brackets]] is the most important feature in Obsidian... Every time you notice that a note relates to another note and you add a link, you are adding intelligence to the system."

> [!quote] On the two shortcuts that matter most
> "The two shortcuts to internalize first are Ctrl+O and Ctrl+P... Once these two shortcuts are in your muscle memory, Obsidian becomes dramatically faster to use."

> [!quote] On the first decision that matters
> "Since you are starting fresh, choose 'Create new vault.' This single step is the most important decision you will make in this chapter — it determines where your second brain lives on your hard drive."

> [!quote] On what you've actually accomplished
> "You have installed Obsidian, created a vault, toured the interface, learned the core Markdown patterns, and memorized the shortcuts that will save you hundreds of hours over the coming years."

## The chapter in full (so you never need to go back to the source)

The chapter opens with a framing line: before any "neuron" of your second brain can fire, it needs a home, and that home is Obsidian — free, local-first, Markdown-based, no account required, no data leaving your machine. The promise is explicit: zero to a working environment in under fifteen minutes, no paid subscription anywhere in the process.

**Step 1: Download and Install Obsidian.** Go to obsidian.md; the site auto-detects your OS (Windows, macOS, Linux, iOS, Android all supported from one free account). Installation takes about two minutes. On first launch you're prompted to open an existing vault or create a new one — since you're starting fresh, you choose "Create new vault," which the book calls the single most important decision in the chapter, because it fixes where your second brain physically lives on disk. A separate but important aside: Obsidian does **not** require an account for the core app. You'll see Obsidian Sync sign-up prompts, but these are fully dismissible — everything in the book works with zero account and zero subscription.

**Step 2: Create Your First Vault.** A vault is just a folder. Every note, attachment, and template is an ordinary file inside it — nothing is locked into a proprietary database, and you can inspect the folder in Finder/Explorer at any time. Naming guidance: keep it simple, e.g. `Second-Brain`, placed somewhere stable — `~/Documents/Second-Brain` on macOS/Linux, `C:\Users\YourName\Documents\Second-Brain` on Windows. One explicit warning: if you plan to use the Obsidian Git plugin later (covered in Ch.9) for sync, avoid nesting your vault inside a cloud-sync folder (Dropbox/Drive) now, since Git and cloud-sync clients can conflict over the same files. If you're *not* planning to use Git and want backup from day one, putting the vault inside Dropbox or Google Drive is explicitly called "perfectly safe for most users." Once created, the vault opens with a single empty welcome note — intentionally empty, "full of potential."

**Step 3: The Obsidian Interface Tour.** Four main areas, learnable in about five minutes each:
- **File Explorer** (left panel) — the vault's table of contents; navigate notes, right-click to create new folders/notes.
- **Note Editor** (center) — default is split view (raw Markdown left, rendered right); toggle to single-pane Reading or Editing mode via the top-right control. Most people settle on **Live Preview** mode, which renders formatting inline as you type without a separate preview pane.
- **Right Sidebar** — three panels: **Backlinks** (every note that links to the currently open note — this is what makes the graph self-navigating), **Tags** (browse by tag), **Outline** (heading structure of the current note, for navigating long documents).
- Two features get their own spotlight outside the four areas: the **Command Palette** (`Ctrl+P`/`Cmd+P`) — called "the most important part of the entire interface," giving instant access to every command (new notes, theme changes, plugin actions, view toggles) by typing a keyword — and the **Graph View** (`Ctrl+G`/`Cmd+G`), which renders the vault as an interactive node-and-edge web. New vaults look sparse here; the book explicitly notes it becomes "a genuine visualization of how your knowledge is connected" after a few months of consistent use, often surfacing relationships you'd forgotten existed.

**Step 4: Markdown Basics — Only What You Need.** The book's position: you don't need to master Markdown, just about ten patterns, learned through repetition. The patterns given: `# / ## / ###` headings, `**bold**`, `*italic*`, `-` bullets (with indented sub-bullets), `[[Link to Another Note]]`, `>` blockquotes, `> [!NOTE]` callout blocks (rendered with a colored border and icon). Of all of these, `[[double brackets]]` gets singled out as **the single most important feature in Obsidian** — typing `[[` opens a search menu to link to any note in the vault, and the book frames this explicitly as neurons connecting into synapses: every time you link two related notes, "you are adding intelligence to the system." A full worked example is given — a meeting note ("Meeting Notes — Product Roadmap Kickoff") with a Date/Attendees header, a Key Decisions section linking out to `[[Project Feature X]]` and `[[Q2 Budget Overview]]`, an Action Items section with checkbox tasks assigned to named people, and a Raw Notes section with a direct quote attributed to a meeting attendee. The payoff the book highlights: because the note links to those two other notes, opening either one later shows this meeting note automatically in its Backlinks panel — "without any extra work on your part."

**Step 5: The Most Important Keyboard Shortcuts.** A table of shortcuts you'll supposedly use "dozens of times a day": Command Palette (`Ctrl+P`/`Cmd+P`), Quick Open/search-any-note (`Ctrl+O`/`Cmd+O`), new note (`Ctrl+N`/`Cmd+N`), Graph View (`Ctrl+G`/`Cmd+G`), toggle Edit/Reading (`Ctrl+E`/`Cmd+E`), start an internal link (`[[` on both platforms), search across all notes (`Ctrl+Shift+F`/`Cmd+Shift+F`), undo (`Ctrl+Z`/`Cmd+Z`). The book explicitly ranks **Quick Open and Command Palette** as the two to internalize first, arguing Quick Open beats clicking through the File Explorer for speed, and Command Palette covers "everything else" — once both are muscle memory, "Obsidian becomes dramatically faster to use."

**Step 6: Sync Options — Keeping Your Vault Across Devices.** Skippable entirely if you're single-device. Four options laid out with explicit tradeoffs: **Obsidian Sync** ($10/month) — official, fully automatic (encryption, conflict resolution, version history), most reliable, directly funds Obsidian's development, but costs money, and the book says "for most users building a free second brain, there are better alternatives." **iCloud Drive** (macOS/iOS only) — automatic across Apple devices, but locks you into the Apple ecosystem. **Google Drive or Dropbox** (cross-platform) — same mechanism, place the vault in the synced folder; works across Windows/macOS/Android; the one caveat is occasional conflicts if you edit the same note on two devices before sync completes. **Obsidian Git plugin** (free, technical) — connects the vault to a Git repo (GitHub/GitLab/self-hosted), auto-commits and pushes on a schedule, giving both sync *and* full version history; requires Git familiarity; fully detailed in Chapter 9. The book's own recommendation for most readers: Drive/Dropbox to start, add Git later once you want more control — and it explicitly notes the rest of the book's folder structure and workflows "work identically regardless of which sync method you choose."

**Closing — "Your Vault Is Ready."** The chapter ends by naming exactly what's been accomplished (install, vault creation, interface tour, Markdown basics, shortcuts memorized) and frames the empty vault as *correct*, not incomplete — the next chapter (PARA) is explicitly teased as what turns this empty space into a navigable system.

## Core concepts (quick-scan version)

### 1. What a "vault" actually is
- A vault = a plain folder on your computer. Every note is just a `.md` text file inside it.
- No proprietary database, no lock-in — you can open the folder in Finder/Explorer and see every file.
- Naming convention suggested by the book: `Second-Brain`, placed somewhere stable (e.g. `~/Documents/Second-Brain` on macOS/Linux, `C:\Users\YourName\Documents\Second-Brain` on Windows).
- **No account required** to use core Obsidian — sync prompts can be dismissed entirely.

> [!tip] Your setup
> You're already building inside a vault at `SecondBrain`, with this note stored under a `Claude Notes` subfolder — functionally identical to what the book describes, just named to fit your own system.

### 2. The four interface areas
| Area | Location | Purpose |
|---|---|---|
| File Explorer | Left panel | Vault's table of contents; create/navigate notes and folders |
| Note Editor | Center | Where you write; toggle between Source/Live Preview/Reading mode |
| Right Sidebar | Right panel | Backlinks, Tags, Outline panels |
| Ribbon | Far left | Quick icons for Graph View, Canvas, etc. |

- **Backlinks panel** — shows every note that links *to* the current note. This is what makes the graph self-navigating.
- **Graph View** (`Ctrl/Cmd+G`) — visualizes notes as nodes and links as edges. Sparse at first; becomes genuinely useful after a few months of consistent linking.

### 3. Markdown — the 20% you actually need
```
# Heading 1
## Heading 2
**bold**
*italic*
- bullet point
  - indented sub-bullet
[[Link to Another Note]]
> blockquote
> [!NOTE] callout block
- [ ] task checkbox
```
- `[[Double Brackets]]` is called out as **the single most important feature** — it's how notes link to each other (the "synapses" of the second brain).
- Linking a note automatically populates the *other* note's Backlinks panel — connection happens without extra work.

### 4. Essential keyboard shortcuts
| Action | Windows/Linux | macOS |
|---|---|---|
| Command Palette | `Ctrl+P` | `Cmd+P` |
| Quick Open (search notes) | `Ctrl+O` | `Cmd+O` |
| New note | `Ctrl+N` | `Cmd+N` |
| Graph View | `Ctrl+G` | `Cmd+G` |
| Toggle Edit/Reading | `Ctrl+E` | `Cmd+E` |
| Start internal link | `[[` | `[[` |
| Search all notes | `Ctrl+Shift+F` | `Cmd+Shift+F` |

> [!tip] Priority shortcuts
> The book stresses **Quick Open** and the **Command Palette** as the two to internalize first — master those two before anything else.

### 5. Sync options compared
| Option | Cost | Notes |
|---|---|---|
| Obsidian Sync | $10/month | Official, handles encryption + version history automatically |
| iCloud Drive | Free | Apple-ecosystem only |
| Google Drive / Dropbox | Free (with existing account) | Cross-platform; occasional conflicts if editing on two devices before sync completes |
| Obsidian Git plugin | Free | Push/pull to GitHub/GitLab; requires Git familiarity; covered in Ch. 9 |

- Recommended default for most readers: Drive/Dropbox now, add Git later if you want full version control.
- ⚠️ If planning to use the Git plugin eventually, avoid nesting the vault inside a cloud-sync folder — the two can conflict.

## Explain it simply (the Feynman test)
Imagine your brain is a messy desk that can only hold so many papers before things start falling off and getting lost. Obsidian is like a giant, endless filing cabinet that lives on your computer instead of in your head. Every "note" is just a sticky note you can write anything on. The magic trick is that you can draw an arrow from one sticky note to another just by writing its name in double square brackets, like `[[grocery list]]`. Once you do that, both notes remember they're connected — forever, automatically, without you having to keep a separate index. A "vault" is simply the box that holds all your sticky notes; it's just a folder, so you could, in theory, dump it onto a USB stick and walk away — nothing about it is locked to one company's app. The "Command Palette" is like having a genie: press one button, say what you want ("make a new note," "find Tuesday's note"), and it happens, instead of you hunting through menus.

## First-principles breakdown
**Claim:** a local, plain-text, Markdown-based note app is a better long-term foundation for a "second brain" than a cloud-based, proprietary-format note app.

**What has to be true for this to hold:** (1) plain text files remain readable by *something* indefinitely — true today because Markdown is just text with light formatting conventions, parseable by any text editor, scriptable by any programming language, and not dependent on a vendor's servers staying in business; (2) the value of a note-taking system compounds mainly through volume and interlinking over years, not through any single app's polish — if true, the dominant risk isn't "is this app pretty," it's "will my 10,000 notes still open in 5 years," which plain text answers better than a proprietary database by construction. (3) the user's own discipline (capturing, linking, reviewing) is the actual bottleneck, not the software — if this is true, the app's job is to get out of the way, which a lightweight, boring, local tool does better than a feature-rich cloud one that invites fiddling.

**Empirical vs. anecdotal:** the "local-first survives longer" claim is genuinely structural (text files plus a widely-implemented, open spec outlive any single company), not just a preference — this part holds up. The claim that *this specific workflow* (vault → PARA → daily notes → Zettelkasten) will make you meaningfully smarter is mostly anecdotal in the book — it rests on the author's own experience and cited community sentiment, not a controlled comparison against alternative systems.

**Rebuilt, plainly:** store your thinking as files you fully own, in a format you could still read with nothing but a basic text viewer in 20 years, and let a lightweight app add convenience (search, links, graph) on top without ever becoming load-bearing for whether you can get your data back out.

**Boundary condition:** this reasoning breaks down specifically for real-time multi-person collaboration — plain local files don't solve concurrent editing or permissions the way a cloud-native tool does, which is exactly why Chapter 7's community research later flags team collaboration as Obsidian's weakest point.

## Visual representation

```mermaid
flowchart TD
    A[Need the vault on\nmore than one device?] -->|No| B[Skip sync entirely]
    A -->|Yes| C{All Apple devices?}
    C -->|Yes| D[iCloud Drive — free]
    C -->|No| E{Want full version\nhistory + control?}
    E -->|Yes, comfortable with Git| F[Obsidian Git — free]
    E -->|No, want zero setup| G[Google Drive / Dropbox — free]
    E -->|Want official support| H[Obsidian Sync — $10/mo]
```

## Worked example (built inside your vault)
To make the linking mechanic concrete rather than theoretical, three example files were created under `Claude Notes/Examples/`:
- **`Meeting Note Template.md`** — a blank, copy-pasteable version of the book's meeting-note format, ready to duplicate for real meetings.
- **`Example - Product Roadmap Kickoff.md`** — a filled-in sample meeting note that links out using `[[Example - Project Feature X]]`.
- **`Example - Project Feature X.md`** — the target note. Open it in Obsidian and look at the **Backlinks panel**: the kickoff note will appear there automatically, with no manual indexing.

> [!tip] Try it yourself
> Open `Example - Project Feature X.md` in Obsidian right now and glance at the right sidebar. That's the entire value proposition of Chapter 1 made visible in under 10 seconds.

## Real-world implementation guide
This chapter is pure setup, so the "real-world" application is just doing the six steps for real, deliberately, rather than letting Obsidian pick defaults for you:
1. If you haven't already, confirm your actual vault location on disk and write it down somewhere outside the vault itself (e.g. in whatever notes app you used before) — in case you ever need to find it from a fresh machine.
2. Decide your sync answer **now**, using the decision tree above, rather than defaulting to whatever happened to be installed. Given your [[Gloss Local]] project already runs a no-subscription, Mac-hub-plus-Windows-and-phone pattern with Google Drive backups, the path of least friction is to mirror that exact shape here: Drive-synced vault, no Obsidian Sync subscription.
3. If you're also running the **Fossil BE Health Check** Playwright suite (which updates an xlsx report and has to track a geo-redirect gotcha for fossil.com/en-be), that project's own documentation/notes are a good first real test of whether your vault, once built, is actually useful — don't just build empty example folders, drop a real note about that project's geo-redirect gotcha into your vault this week as practice.
4. Spend 10 minutes doing nothing but creating `[[links]]` between two or three notes, even throwaway ones, so the Backlinks panel isn't empty the first time you look at it.
5. Memorize Quick Open and Command Palette this week specifically — not "eventually."

- [ ] Vault location confirmed and noted outside the vault itself
- [ ] Sync method decided and configured (not left as whatever's default)
- [ ] At least one real `[[link]]` created between two non-example notes
- [ ] `Cmd+O` and `Cmd+P` used at least 5 times today

## What the book doesn't tell you — community perspective (r/ObsidianMD + 2026 setup guides)
Independent of the book, current practitioner consensus (Reddit's r/ObsidianMD and several 2026 setup guides) converges on a few points worth knowing *before* you over-invest in setup:

- **The "overengineering trap" is the #1 beginner failure mode.** A recurring weekly post pattern on r/ObsidianMD is some version of "spent 10 hours configuring plugins and themes, never wrote a single note." One survey (Forte Labs, cited across multiple 2026 guides) found that system-building itself — not a lack of time — was the single biggest reported time sink among PKM (personal knowledge management) practitioners, ahead of actual note-taking.
- **Minimal recommended starting kit:** enable the core plugins that ship with Obsidian (Daily Notes, Templates, Backlinks, Outgoing Links), then add at most 2–3 community plugins to start — commonly Dataview, Templater, and Calendar (these line up with what the book itself recommends in Chapter 5, so you're not contradicting it, just sequencing it: add plugins gradually, with real use between additions, rather than all at once in Chapter 1).
- **Folder count:** start with 4 folders at most (Inbox, Notes, Daily, Attachments) or go straight to PARA (covered in Chapter 2) — both are considered fine starting points; the point is to not design a 20-folder taxonomy before writing a single note.
- **A counter-opinion worth knowing:** some high-volume users (one cited example has ~4,800 notes and *zero* folders) argue links alone are sufficient organization at scale, and folders are just clutter-reduction, not the "real" system. This is a more advanced, higher-maintenance style — worth knowing exists, but not a recommended starting point for Chapter 1's "15-minute setup" goal.
- **2026 trend relevant to you specifically:** several guides now describe connecting a coding agent (Claude Code or similar) directly to an Obsidian vault via filesystem access, often governed by a standing instructions file at the vault root — which is effectively the exact workflow you're using right now (a Claude session with direct write access to `SecondBrain`). Worth considering a short `CLAUDE.md` or similar instructions note at your vault root later, once the structure settles, so future sessions know your conventions without re-explaining them.

## Deeper commentary — how this applies to *your* setup specifically
A few places where the book's generic advice intersects with decisions you've already made elsewhere:

- **Sync strategy.** Your [[Gloss Local project]] memory already describes a no-subscription, local-first pattern — Mac as hub, Windows + phone as clients, Google Drive for backups. The same shape applies cleanly here: skip the $10/month Obsidian Sync, keep the vault outside any Drive-synced folder only if you plan to adopt Obsidian Git later (Ch. 9); if you don't think you'll touch Git, putting `SecondBrain` inside your existing Drive-synced folder is simpler and consistent with how Gloss Local already handles backups.
- **Where this note itself lives.** Everything generated in this session is scoped to `Claude Notes/` (and `Claude Notes/Examples/` for demos) rather than mixed into your real PARA structure once you build it in Chapter 2 — intentional, so AI-generated scaffolding stays clearly separated from your own notes and is easy to prune or promote later.
- **Where the book's advice is a bit dated/optimistic:** the book implies account-free use is permanent and frictionless; in practice Obsidian still nudges fairly often toward Sync/Sign-in dialogs in the mobile app specifically — dismissible, but worth expecting on your phone client.
- **A second real project, not just Gloss Local:** your **Fossil BE Health Check** project (a Playwright suite monitoring fossil.com/en-be, tracking a known geo-redirect gotcha, updating an xlsx sheet) is a genuinely different flavor of project from Gloss Local — more "operational monitoring," less "build once." It's a useful stress-test for whether this vault's structure holds up for more than one kind of work, not just the local-first-software-build kind.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique.

## Practical / actionable takeaways
- [ ] Vault is created and named consistently (done: `SecondBrain`)
- [ ] Decide sync strategy deliberately (see commentary above) rather than defaulting to whatever's already installed
- [ ] Memorize `Cmd+O` (quick open) and `Cmd+P` (command palette) this week
- [ ] Practice creating at least one more `[[link]]` of your own (beyond the worked examples) before moving to Chapter 2
- [ ] Resist installing more than 2–3 plugins this week — per community consensus, this is the single most common beginner mistake

## Questions / things to decide for your own vault
- Sync strategy: Drive/Dropbox now vs. Git later — decide before the vault has hundreds of notes, since migrating sync methods later is more friction than deciding once up front.
- Whether a `CLAUDE.md`-style instructions note at the vault root (per the 2026 AI-agent trend above) would help future sessions stay consistent with your conventions.

## Practice
- Exercises: [[Chapter 1 - Exercises]] · Answers: [[Chapter 1 - Exercises - Answers]]
- Quiz: [[Chapter 1 - Quiz]] · Answers: [[Chapter 1 - Quiz - Answers]]
- First-principles assignments: [[Chapter 1 - First-Principles Assignments]] · Answers: [[Chapter 1 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are tagged `#flashcards/obsidian-second-brain/ch1` — see [[Obsidian Second Brain - Flashcards]]

## Video
- [Obsidian Setup Tutorial for Beginners — Nicole van der Hoeven](https://www.youtube.com/watch?v=UfzVNsIG7FI) — a practical, from-scratch walkthrough of installing Obsidian and creating a first vault, matching this chapter's own step-by-step structure closely.

## Sources (external, beyond the book)
- [Obsidian Second Brain: 2026 Setup Guide (+ AI) — Ainotely](https://ainotely.com/blog/obsidian-second-brain/)
- [Obsidian Setup Guide (2026): From Empty Vault to Working Second Brain — Rubab's Digital](https://rubabsdigital.com/blog/obsidian-setup-guide)
- [How to Build a Second Brain in Obsidian: Complete Setup Guide + Free Templates — Matt Giaro](https://mattgiaro.com/second-brain-obsidian/)
- [Build an Obsidian Second Brain a Stranger Can Run in 9 Steps](https://blog.atharvashah.com/p/my-second-brain-setup-that-actually-compounds-obsidian)
- [Stop Overengineering Your Obsidian Vault: A Minimal Developer Setup That Works — Code Culture](https://codeculture.store/blogs/developer-culture/obsidian-minimal-developer-setup)
- [Obsidian as a Second Brain for AI Agents — Complete Setup Guide](https://mattmatheson.github.io/RandomPhoneBuilds/obsidian-second-brain-ai/)
- [Obsidian Setup Tutorial for Beginners — Nicole van der Hoeven (YouTube)](https://www.youtube.com/watch?v=UfzVNsIG7FI)

## Footnotes
This book does not include a formal citations/endnotes section for this chapter — nothing to extract here; see the quotes and Sources list above for everything externally verifiable.

## Claude's pick — what I'd flag as most important
If you only remember three things from this chapter:
1. **The vault is just a folder of plain text files** — no lock-in, no proprietary format. This single fact is why everything else in this system (sync choice, AI tools, backups) stays flexible later.
2. **`[[double brackets]]`, not folders, are where this system's real power comes from.** Chapter 2 will give you folders, but the linking habit you build starting now matters more long-term than getting the folder structure perfect.
3. **Don't let the sync-method decision linger.** It's cheap to decide now, expensive to migrate later once you have hundreds of notes — see the open question below.

## Related
- Next: [[Chapter 2 - PARA Folder System]]
- MOC: [[Obsidian Second Brain - MOC]]
- Quick reference: [[Where Does This Go - Quick Reference]]
- Setup sequencing: [[Practical Obsidian Setup Guide]]
- Worked examples: `Claude Notes/Examples/`
- Practice: `Claude Notes/Practice/Chapter 1 - *.md`
- Flashcards: [[Obsidian Second Brain - Flashcards]]
- Cheat Sheet: [[Obsidian Second Brain - Cheat Sheet]]
- Links: [[Obsidian Second Brain - Links]]
