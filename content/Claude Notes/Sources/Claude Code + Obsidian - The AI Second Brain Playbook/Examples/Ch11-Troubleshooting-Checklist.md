# Ch11 — The 20-Minute Diagnostic (Troubleshooting Checklist)

> Built from Chapter 11's "BUILD STEP" section, reproduced to match the extracted source text. This is the chapter-level **introduction** to the diagnostic. The book's **Appendix B** is referenced separately in this chapter (as "Appendix B3," for the link-check script specifically) and is described as the fuller, full copy-paste version of the diagnostic. Treat this file as the chapter's working version, not a replacement for Appendix B — if you build Appendix B later in this vault, cross-link the two and note that Appendix B is the canonical, more complete script collection.

## The five questions

Run the 20-minute diagnostic on your vault. The diagnostic is five questions; you answer them by running scripts and looking at file dates. Each question has a threshold that flags a problem.

1. **Dead-link count.** Run your link-checker (the script from failure mode one, Appendix B3). How many dead `[[wikilink]]` references are there?
   - Threshold: **more than five** → run the cross-linker subagent immediately.
   - **Five or fewer** → monitor; address at next weekly review.

2. **Inbox staleness.** List files in `_inbox/`. How many were created more than seven days ago?
   - Threshold: **more than three** → process the inbox now.
   - **Three or fewer** → continue.

3. **Stale projects.** List subfolders in `projects/`. How many haven't been touched in thirty days?
   - Threshold: **more than two** → move them to `_archive/projects/`.
   - **Two or fewer** → continue.

4. **Cross-link gaps.** Run the cross-linker subagent. How many missing-link suggestions does it produce?
   - Threshold: **more than ten** → there's structural drift; spend an hour reviewing the suggestions.
   - **Ten or fewer** → continue.

5. **CLAUDE.md freshness.** Check the modification date of `CLAUDE.md`. When was it last touched?
   - Threshold: **more than ninety days** → update Active Projects, audit the schema, refresh.
   - **Less than ninety days** → continue.

## What to do with the results

The diagnostic surfaces a fix plan: for each question that crossed its threshold, the fix is named in the question itself. Write the plan into `_archive/diagnostics/<today>.md` and act on it during your next session.

**Checkpoint:** the diagnostic identifies at least one specific weakness in your vault with a named fix. If all five questions came in below threshold, your vault is in good shape — the diagnostic still has value as a periodic baseline. If multiple questions crossed threshold, prioritize: dead links and stale projects are usually the cheapest fixes; CLAUDE.md updates and schema review are the most thorough.

**Deliverable:** a diagnostic report at `_archive/diagnostics/<today>.md` plus a fix plan for the next session.

## Cadence

Run the diagnostic monthly. Run the schema review (Failure Mode Two, below) quarterly. Six hours per year, total.

---
Related: [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]
