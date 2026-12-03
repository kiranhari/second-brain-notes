« Back to [[Chapter 2 - Why Your Vault Becomes a Junk Drawer]]

# Chapter 2 — Quiz

No answers in this file. See [[Chapter 2 - Quiz - Answers]].

## Medium

**M1.** According to the chapter, what is the actual nature of the failure mode that makes a vault a "junk drawer"?
A. The vault has no tags, folders, or titles at all
B. The vault has working tags, folders, and backlinks, but notes still cannot be routed to where they're needed
C. The vault has too many top-level folders competing with each other
D. The vault's notes are all stored in a single flat file with no metadata

**M2.** The chapter cites roughly what note count as the size an unstructured vault reaches within its first year?
A. 200 notes
B. 500 notes
C. 2,000 notes
D. 10,000 notes

**M3.** Per the chapter, what is the primary signal Claude uses when deciding what's relevant in a vault?
A. The tags attached to a note
B. The file's path and folder structure
C. The note's word count
D. The note's last-modified timestamp

**M4.** What does the chapter say happens to a `projects/` subfolder if it has not been touched in two weeks?
A. It gets deleted permanently
B. It stays in `projects/` but gets a "stale" tag
C. It moves to `_archive/`
D. It gets merged into `_inbox/`

**M5.** Why are `_inbox/` and `_archive/` given a leading underscore in the schema?
A. To mark them as hidden system folders Obsidian won't index
B. To make them sort to the top of the file tree alphabetically
C. To prevent Claude Code from reading their contents
D. Because Obsidian requires a prefix for folders containing dated files

**M6.** What is the chapter's stated rule for how long a note should sit unprocessed in `_inbox/` before it needs to move?
A. 24 hours
B. 3 days
C. 7 days
D. 30 days

**M7.** According to the chapter, what determines whether someone should split their notes into multiple vaults?
A. The total number of notes they have
B. Whether their graph view looks cluttered
C. Privacy and access control over what's in the vault and who reads it
D. Whether they use Claude Code or the Obsidian desktop app

**M8.** How many total top-level folders does the chapter's core schema specify?
A. Three
B. Four
C. Five
D. Seven

## Hard

**H1.** The chapter argues tags fail to help Claude primarily because:
A. Tags are stored in a separate database Claude cannot access
B. Tags carry no implicit hierarchy, forcing the model to guess the relationship between labels
C. Obsidian limits tags to 20 characters, truncating useful information
D. Tags are case-sensitive and Claude normalizes all text to lowercase

**H2.** Reddit user u/docNNST's setup, as described in the chapter, involves:
A. One vault total, with a different CLAUDE.md per job
B. A vault per job plus a personal vault plus a separate development vault, with claude.ai as a cross-vault planner
C. A single shared vault accessed by his entire team
D. Separate Obsidian installs with no connection between them

**H3.** What two root causes does the chapter name for a "doesn't fit" list running longer than three items during the BUILD STEP exercise?
A. Poor tagging habits and missing backlinks
B. A note that's secretly multiple notes welded together, or a hidden recurring category that needs to become a `projects/` subfolder
C. Using the wrong Obsidian theme and having too many plugins installed
D. Notes being too short and notes being too long

**H4.** Per the chapter, where should reusable templates (daily note format, meeting format, etc.) actually live?
A. In a new top-level `templates/` folder
B. Inside `.claude/` as part of skill files, or in `_archive/templates/` for editing convenience
C. Inside `people/` since they relate to how people take notes
D. Nowhere — the chapter says templates should be memorized, not stored

**H5.** What specific exception does the chapter give for when a sixth top-level folder is legitimate?
A. When the user has more than 2,000 notes total
B. When the folder is needed purely for aesthetic organization in graph view
C. When it represents a genuinely new domain with its own lifecycle that doesn't fit the existing five
D. When Claude Code explicitly recommends it during setup

**H6.** What does the chapter say is the relationship between `projects/` and `_archive/` for a dormant project?
A. Dormant projects are deleted, not archived
B. Dormant projects stay in `projects/` indefinitely but get a lower priority flag
C. Dormant projects move to `_archive/`, e.g. `_archive/projects/<name>/`
D. Dormant projects move to `_inbox/` for reprocessing

**H7.** According to the chapter, what should happen before a single line of CLAUDE.md is written?
A. The user should install all Claude Code hooks and skills first
B. The folder schema should already be correct and in place
C. The user should tag every existing note with a project identifier
D. The user should pick which LLM provider to use

## Very Hard

**V1.** The chapter's worked BUILD STEP example classifies "Slack DM from Jamie about the Q3 rollout, links to the PRD" into which folder, and why?
A. `projects/q3-rollout/`, because it's clearly project work already
B. `_inbox/`, because it is an unprocessed capture that will later move into `projects/q3-rollout/`
C. `daily/`, because it arrived on a specific day
D. `_archive/`, because Slack DMs are inherently low-value

**V2.** What does the chapter say is the deeper problem with adding a `references/` folder?
A. Obsidian does not support folders with that name
B. Reference material benefits from living next to what consumes it (inside `projects/<name>/refs/` or `_archive/refs/`), while a standalone folder accumulates indefinitely and is rarely searched
C. Claude cannot read folders named `references/` due to a reserved keyword conflict
D. Reference material should always go directly into `daily/` entries instead

**V3.** The chapter frames the "one vault or many" debate using which analogy?
A. The tabs-vs-spaces debate
B. The vim-vs-emacs debate
C. The iOS-vs-Android debate
D. The PC-vs-Mac debate

**V4.** Per the chapter's closing section, what is the stated build order across the whole book?
A. Skills, then hooks, then CLAUDE.md, then folders
B. CLAUDE.md, then folders, then hooks, then skills
C. Folders, then CLAUDE.md, then hooks, then skills, then subagents
D. Hooks, then folders, then subagents, then CLAUDE.md

**V5.** Who does the chapter credit with the foundational version of the "schema first" argument, to be unpacked in the next chapter?
A. Tiago Forte
B. Andrej Karpathy
C. u/tensorfish
D. Sharbel

**V6.** What exact two-part test does the chapter give for deciding whether a note belongs in two folders?
A. Check the note's tags, then check its backlinks
B. Ask Claude to decide automatically
C. Pick one folder without debating; ambiguous notes with two homes end up in neither
D. Split the note in half and file each half separately

**V7.** What does the chapter say happens to the "search-bar trick" once a vault reaches roughly 2,000 notes?
A. It becomes faster due to Obsidian's indexing improvements at scale
B. It stops working — a remembered phrase returns dozens of hits, mostly copy-pasted Claude conversations
C. It automatically suggests the correct folder for new notes
D. It gets replaced by a mandatory tag-based filter

« Back to [[Chapter 2 - Why Your Vault Becomes a Junk Drawer]]
