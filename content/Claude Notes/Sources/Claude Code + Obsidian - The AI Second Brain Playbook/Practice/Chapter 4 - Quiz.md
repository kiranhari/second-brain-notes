Back to chapter: [[Chapter 4 - Your 5-Folder Vault, In One Sitting]]

# Chapter 4 - Quiz

No answers in this file. Answers: [[Chapter 4 - Quiz - Answers]]

## Medium

**M1.** What are the five folder names the chapter creates at the vault root?
A. inbox, active, log, contacts, old
B. _inbox, projects, daily, people, _archive
C. capture, projects, journal, team, trash
D. drafts, work, calendar, contacts, backup

**M2.** Why do `_inbox/` and `_archive/` use a leading underscore?
A. Obsidian requires an underscore prefix for any folder that syncs
B. The underscore makes Claude Code treat the folder as read-only
C. The underscore sorts before letters, floating those two folders to the top of the alphabetical file pane
D. The underscore hides the folder from Obsidian's search index

**M3.** According to the chapter, what is a vault, fundamentally?
A. A SQLite database managed by Obsidian
B. A directory of markdown files, with no database and no server
C. A cloud-hosted workspace synced through the Obsidian API
D. A special file format only Claude Code can parse

**M4.** What does the chapter say to do with notes already in an existing vault before applying the five-folder scheme?
A. Delete them to start clean
B. Leave them exactly where they are and ignore the new folders
C. Move them into `_archive/` for now and process them later during weekly review
D. Export them to a separate backup vault before touching anything

**M5.** What is the exact smoke-test prompt's purpose?
A. To benchmark Claude Code's response speed
B. To prove Claude can create a file that Obsidian picks up without a manual refresh
C. To test whether Obsidian Sync is configured correctly
D. To verify the CLAUDE.md file loads on launch

**M6.** Per the chapter, how does a reader actually set Claude Code's working directory?
A. By editing a `claude.config.json` file in the vault root
B. By passing a `--vault` flag when launching `claude`
C. By `cd`-ing into the target directory before running `claude`
D. By setting an environment variable named `CLAUDE_VAULT_DIR`

**M7.** What does the `projects/README.md` say should happen to a project untouched for two weeks?
A. It gets deleted automatically by a hook
B. It gets archived
C. It gets flagged in the daily note
D. Nothing; the two-week mark is only a soft suggestion with no action attached

**M8.** Which of these is explicitly named as NOT a real Claude Code feature, despite a Reddit post asking about it?
A. CLAUDE.md
B. The smoke test
C. "Claude dispatch" for migrating Apple Notes
D. The Obsidian Importer plugin

## Hard

**H1.** The chapter lists four named causes of first-install failure. Which of the following is NOT one of them?
A. Node version older than 18 causing npm install errors
B. Running the npm install with `sudo`, leaving global modules owned by root
C. A missing `ANTHROPIC_API_KEY` environment variable blocking first launch
D. Installing the Claude Code PowerShell script before Git for Windows is present

**H2.** Why does the chapter recommend the curl installer over the npm installer for troubleshooting Node version issues?
A. The curl installer is faster to download
B. The curl installer does not depend on Node at all
C. The curl installer installs a newer version of Claude Code than npm
D. The curl installer automatically upgrades Node to version 18

**H3.** What two files, beyond README.md, does the closing project-seeding exercise ask Claude to scaffold inside a new project folder?
A. `tasks.md` and `log.md`
B. `decisions.md` and `notes.md`
C. `summary.md` and `archive.md`
D. `meeting-notes.md` and `todo.md`

**H4.** In the sanity tour, what does the chapter ask the reader to do after confirming the smoke-test file's creation, to test a second capability?
A. Delete the file and recreate it to test idempotency
B. Ask Claude to read the file and append a new line, to confirm Claude can edit, not just create
C. Rename the file and confirm Obsidian tracks the rename
D. Move the file into `_archive/` and confirm Claude can find it there

**H5.** Which sync option does the author say they personally use, between a laptop and a home server?
A. Obsidian Sync
B. Dropbox
C. iCloud Drive
D. Syncthing

**H6.** What does the chapter say is the destination folder the Importer plugin should default to when migrating from Apple Notes or Notion?
A. `projects/`
B. `_inbox/`
C. `_archive/`
D. A brand-new `migrated/` folder created just for imports

**H7.** The chapter's "Quick Sanity Tour" closes with a prompt asking Claude to do what?
A. Summarize every project in `projects/`
B. List every file in the vault, recursively, with relative paths
C. Count the number of notes in each folder
D. Generate a table of contents note linking all five folders

## Very Hard

**V1.** The chapter frames the README in each folder as serving two distinct readers. Who are they?
A. The vault owner and their manager
B. Future-you and Claude
C. Obsidian's indexer and Claude Code's permission system
D. New team members and auditors

**V2.** The chapter explicitly states the underscore-prefix convention is which of the following?
A. A hard requirement enforced by Obsidian's folder API
B. A hard requirement enforced by Claude Code's file-reading logic
C. A book-specific convention that neither tool imposes, replaceable with any consistent scheme such as numeric prefixes
D. A deprecated convention the author recommends against in later chapters

**V3.** What is the stated relationship between this chapter's five-folder scheme and the common PARA method (Projects, Areas, Resources, Archive), based on a close reading of the chapter's own folder list?
A. The chapter explicitly implements PARA under different folder names
B. The chapter's scheme has no folder equivalent to PARA's "Areas" or "Resources" categories, replacing them instead with `daily` and `people`
C. The chapter rejects PARA by name and argues against using any of its four categories
D. The chapter uses all four PARA categories plus a fifth, `daily`

**V4.** According to the "What Goes Wrong on First Install" section, what is the recommended general-purpose tactic for an install error that does not match any of the four named failure modes?
A. Reinstall the operating system and start fresh
B. Grep the exact error message against the Anthropic docs site or GitHub issue tracker before reasoning about the problem from scratch
C. Contact Anthropic support directly before attempting any further troubleshooting
D. Switch permanently to the npm install path regardless of Node version

**V5.** The chapter's closing exercise asks the reader to add a one-line entry to which file, after seeding their first project?
A. `projects/<slug>/notes.md`
B. `_inbox/README.md`
C. `daily/<today>.md`
D. `_archive/log.md`

**V6.** Which statement best captures why the chapter considers the "Your First Real Project Folder" exercise more important than the smoke test alone?
A. The smoke test only proves the loop works in principle; the project exercise proves the vault works on the reader's actual, real content
B. The smoke test is optional and can be skipped entirely if the project exercise is completed
C. The project exercise is required to configure Claude Code's working directory correctly
D. The project exercise is the only step that creates files Obsidian can actually detect

Back to chapter: [[Chapter 4 - Your 5-Folder Vault, In One Sitting]]
