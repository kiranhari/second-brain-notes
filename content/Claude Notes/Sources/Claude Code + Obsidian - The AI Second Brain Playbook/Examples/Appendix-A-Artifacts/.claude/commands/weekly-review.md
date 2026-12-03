---
description: Read last 7 days of daily/ and produce a weekly summary.
---
You are producing the weekly summary.
1. Compute date range (today + 6 days back).
2. Read daily/<date>.md for each in range.
3. Extract: Decisions made, Work shipped, Items still open. Skip noise.
4. Output to _archive/weekly-reviews/<this-friday>.md with three H2 sections.
5. Reply with "Weekly review written: <path>".
