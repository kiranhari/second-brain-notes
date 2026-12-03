Unit note: [[Appendix B - The 20-Minute Vault Diagnostic]]

# Appendix B - Quiz

## Medium

**M1.** Per the B1 diagnostic, what is the threshold for dead wikilinks that triggers "fix this now" instead of "monitor"?
A. More than 3
B. More than 5
C. More than 10
D. More than 20

**M2.** What is the named fix when the inbox-staleness question (Q2) crosses its threshold?
A. Delete everything in `_inbox/` older than 7 days
B. Process the inbox now; route to real folders or `_archive/`
C. Run the cross-linker subagent
D. Move the entire `_inbox/` folder to `_archive/`

**M3.** Where does the appendix say the diagnostic's output should be written?
A. `CLAUDE.md`
B. `_inbox/diagnostics.md`
C. `_archive/diagnostics/<today>.md`
D. `scripts/diagnostic-log.txt`

**M4.** According to B2, what happens to a note that seems to fit two folders?
A. It should be duplicated into both folders
B. It should be left unsorted until it's clearer
C. Ambiguous notes with two homes end up in neither, so pick one
D. It should automatically go to `_archive/`

**M5.** What does the first pass of `link-check.sh` search for?
A. Dead relative markdown links of the form `[text](path.md)`
B. Dead `[[wikilink]]` references
C. Orphaned files with no incoming links at all
D. Duplicate note titles across folders

**M6.** Per B4, which command fixes hooks that are failing because they are not executable?
A. `claude mcp`
B. `bash scripts/link-check.sh`
C. `chmod +x .claude/hooks/*.sh`
D. `claude agents`

**M7.** What does the appendix say about a diagnostic run where all five questions come in under threshold?
A. The diagnostic was a waste of time and should be skipped next month
B. The vault is in good shape, and the run still has value as a periodic baseline
C. The thresholds were set too low and need raising
D. It means the vault has no content worth tracking

## Hard

**H1.** In the `link-check.sh` script, how is the target of a wikilink with display text (`[[Note Name|Display Text]]`) determined?
A. The full string including the pipe is used as the target
B. The display text after the pipe is used as the target
C. The target is extracted before the pipe; display text is irrelevant to the check
D. Both the name and display text are checked independently

**H2.** Why does the first pass of `link-check.sh` exclude paths under `_archive/` by default?
A. Because archived files are always deleted automatically
B. Because `grep` cannot read files inside subfolders starting with underscore
C. Because archived notes are allowed to reference each other and the live vault without needing bidirectional integrity
D. Because the Obsidian app itself hides `_archive/` from search

**H3.** What is the stated threshold and fix for the B1 cross-link-gaps question (Q4)?
A. More than 5 suggestions -> run `link-check.sh` immediately
B. More than 10 suggestions -> spend an hour reviewing and applying high-confidence ones
C. More than 10 suggestions -> auto-apply every suggestion without review
D. More than 20 suggestions -> archive the entire vault

**H4.** For the `link-check.sh` script specifically (section B3), what cadence does the appendix recommend running it on, separate from its role inside the monthly five-question diagnostic?
A. Weekly
B. Quarterly
C. Annually
D. Only when a link error is reported by a user

**H5.** What two-tier action does the appendix specify based on the quarterly dead-link count from `link-check.sh`?
A. Under 5: ignore completely. Over 5: full vault rebuild
B. Over 20: schedule a 30-minute cleanup. Between 5 and 20: fold fixes into the next weekly review
C. Over 10: email the vault owner. Under 10: no action ever
D. Any nonzero count: stop all other vault work until it is zero

**H6.** In the B2 worksheet, what is explicitly listed as something that does NOT belong in `projects/<name>/`?
A. A `decisions.md` file
B. A `notes.md` file
C. Dormant projects (should move to `_archive/`)
D. A README

**H7.** What does the B4 quick-reference card list as the three hook scripts introduced in Chapter 6 alongside `post-tool-use.py` and `pre-compact.sh`?
A. `capture.md`, `daily.md`, `plan.md`
B. `session-start.sh`, `user-prompt-submit.sh`, `stop.sh`
C. `brag-spotter.md`, `slack-archaeologist.md`, `cross-linker.md`
D. `weekly-review.md`, `process-inbox.md`, `weekly-review-<role>.md`

## Very Hard

**V1.** The extracted source text for this appendix is truncated mid-sentence. At which point does the available text cut off?
A. Partway through the B1 five-question table
B. Partway through the `link-check.sh` script body
C. Right after the single "recovery commands when things stall" entry about executable hooks
D. Before the B4 quick-reference card begins

**V2.** Which statement most accurately distinguishes Appendix B's relationship to Chapter 11's diagnostic coverage?
A. They are unrelated; Chapter 11 covers a completely different five-question check
B. Chapter 11 previews the same five-question diagnostic in narrative form; Appendix B is the fuller copy-paste version adding the worksheet, full script, and reference card
C. Appendix B replaces Chapter 11 entirely, and Chapter 11's content should be deleted
D. Chapter 11 is the fuller version, and Appendix B is only a short pointer to it

**V3.** Why does the appendix frame "don't agonize over edge cases" as the core discipline of the B2 worksheet, rather than framing the worksheet's goal as achieving perfectly correct categorization?
A. Because perfect categorization is impossible in any folder system, so accuracy doesn't matter at all
B. Because indecision (leaving a note "ambiguous" between two folders) is the actual failure mode being prevented, not miscategorization into the wrong single folder
C. Because the book considers folder structure unimportant compared to tagging
D. Because Claude Code automatically re-sorts misfiled notes later

**V4.** A vault passes all five B1 diagnostic checks every month for a year. Which limitation of the diagnostic does this scenario best illustrate?
A. The diagnostic guarantees the vault's content is accurate and well-organized at the paragraph level
B. The diagnostic only measures structural/metadata signals, so passing it is a floor, not a guarantee of content quality
C. The diagnostic becomes unnecessary once it passes once and should be discontinued
D. A year of clean runs proves the five thresholds are set correctly for every user

**V5.** Based on the appendix's own wording, which of the following would most directly violate the stated purpose of writing the diagnostic's fix plan to `_archive/diagnostics/<today>.md`?
A. Reviewing the fix plan at the very next session, as instructed
B. Running the diagnostic monthly and overwriting the previous month's file each time with the same filename, so no history accumulates
C. Keeping each month's diagnostic file separately dated and comparing them over time
D. Checking off items in the fix plan as they are completed

**V6.** Which of these is the most accurate statement about where the B1 five-question thresholds (5, 3, 2, 10, 90) come from?
A. They are independently validated by outside academic research on vault maintenance
B. They are the book's own calibration for its own five-folder schema, a reasonable default rather than a measured optimum
C. They are randomly generated and explicitly labeled as placeholders in the text
D. They are derived from a formula based on vault size in megabytes

---
Unit note: [[Appendix B - The 20-Minute Vault Diagnostic]]
