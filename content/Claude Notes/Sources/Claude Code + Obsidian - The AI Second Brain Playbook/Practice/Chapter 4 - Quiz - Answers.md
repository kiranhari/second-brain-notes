Back to chapter: [[Chapter 4 - Your 5-Folder Vault, In One Sitting]]

# Chapter 4 - Quiz - Answers

## Medium

**M1. B.** `_inbox, projects, daily, people, _archive` is the exact set created by `mkdir -p _inbox projects daily people _archive` in Step 3. A, C, and D use plausible-sounding but invented names not in the chapter.

**M2. C.** The underscore character sorts before letters in Obsidian's alphabetical file pane, so both prefixed folders float to the top. A and D describe sync/search behavior that underscores have no effect on. B is false; underscores carry no permission meaning.

**M3. B.** The chapter calls this "the load-bearing fact for the rest of the book": a vault is just a directory of markdown files, no database, no server. A, C, and D all invent infrastructure the chapter explicitly says does not exist.

**M4. C.** The chapter's instruction is to move existing notes into `_archive/` and process them in batches during weekly review, not to delete them (A), ignore the new structure (B), or spin up a separate backup vault (D).

**M5. B.** The smoke test exists to prove the read/write loop: a file Claude creates in `_inbox/` appears in Obsidian's pane without a manual refresh. A, C, and D describe things the chapter never tests with this prompt.

**M6. C.** Claude Code always starts in its launch directory; the chapter is explicit that there is no configuration step, only `cd`-ing into the vault first. A, B, and D invent a config mechanism the chapter directly denies exists.

**M7. B.** The `projects/README.md` states a project untouched for two weeks gets archived. A and C invent consequences not in the README text; D contradicts the stated rule.

**M8. C.** "Claude dispatch" is the tool a Reddit poster asked about and the chapter explicitly says does not exist. A, B, and D are all real elements the chapter describes or sets up directly.

## Hard

**H1. C.** An `ANTHROPIC_API_KEY` requirement is never mentioned anywhere in the chapter's four named failure modes (Node version, sudo npm permissions, Windows/Git ordering, and firewalls/VPNs blocking install URLs). A, B, and D are the chapter's actual first three named causes.

**H2. B.** The curl installer has no Node dependency at all, which is exactly why it sidesteps a Node-version problem. A, C, and D state benefits the chapter never claims.

**H3. B.** The scaffold prompt asks for README.md plus `decisions.md` and `notes.md`. A `summary.md` is created later, in a separate step, by Claude synthesizing the other three files, which rules out C. A and D invent filenames not used in the chapter.

**H4. B.** The second sanity-tour prompt asks Claude to read the file and append a line below the verification text, confirming edit capability beyond create. A, C, and D describe actions never mentioned in that step.

**H5. D.** The author states they personally run Syncthing between a laptop and a home server. A, B, and C are all sync options the chapter mentions as valid, but not the one the author says they personally use.

**H6. B.** The chapter recommends defaulting the Importer plugin's destination to `_inbox/`, to be sorted during the next weekly review. A, C, and D are not the stated default.

**H7. B.** The tour's final move asks Claude to list every file in the vault, recursively, with relative paths, as proof Claude can scan the whole vault. A, C, and D describe different, unmentioned actions.

## Very Hard

**V1. B.** The chapter states the README exists for "future-you, who will forget the rules in a month, and Claude, who will read the README to ground its sense of the folder's purpose." A, C, and D invent audiences never named.

**V2. C.** The chapter is explicit: "This naming is a book-specific convention. Obsidian doesn't impose it. Claude Code doesn't impose it." A reader could use numeric prefixes instead, which rules out A and B being hard requirements; D is false since no later chapter walks this back.

**V3. B.** The chapter's five folders are `_inbox`, `projects`, `daily`, `people`, `_archive` — mapping cleanly onto PARA's "Projects" and "Archive" but with no direct folder for PARA's "Areas" or "Resources," replaced instead by the time-based `daily` and entity-based `people` folders. The chapter never names PARA at all, which rules out A and C (both assume an explicit stance the text never takes); D is wrong because `daily` is not one of PARA's four categories.

**V4. B.** The chapter's general-purpose unblock tactic is to grep the exact error text against the Anthropic docs or GitHub issue tracker before reasoning from scratch. A, C, and D are not suggested anywhere in the text.

**V5. C.** The closing exercise asks for a one-line entry in `daily/<today>.md`, for example noting the vault setup and the new project's slug. A, B, and D are real folders/files from the chapter but not the one named in this final step.

**V6. A.** The chapter frames the project exercise as the gap between "the vault works in principle" and "the vault works for my actual project," which is the behavioral difference that determines whether the reader returns to the vault tomorrow. B is false since the smoke test is presented as a required checkpoint, not optional once the project exercise is done. C misattributes the working-directory mechanism to the wrong step. D is false since the smoke-test file itself is also detected by Obsidian.

Back to chapter: [[Chapter 4 - Your 5-Folder Vault, In One Sitting]]
