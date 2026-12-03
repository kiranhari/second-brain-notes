---
title: "Chapter 2 example — text-to-regex prompt"
tags: [book-notes, ai-engineering, example]
---

# Text-to-regex prompt (from Chapter 2, "Structured Outputs")

Reproduced from the book's own worked example of semantic parsing via prompting.

**System prompt:**
```
Given an item, create a regex that represents all the ways the item can be written. Return only the regex.

Example:
US phone number -> \+?1?\s?(\()?(\d{3})(?(1)\))[-.\s]?(\d{3})[-.\s]?(\d{4})
```

**User prompt → model output:**
```
Email address -> [a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}
Dates -> (?:\d{1,2}[\/\-\.])(?:\d{1,2}[\/\-\.])?\d{2,4}
```

Try a boundary case the book doesn't test: ask for a regex for "ISBN-13" and check whether the model's pattern actually rejects an invalid checksum-length string (e.g., 12 digits instead of 13) — a simple way to probe whether prompting alone (vs. constrained sampling or finetuning) is reliable enough for your own structured-output needs.
