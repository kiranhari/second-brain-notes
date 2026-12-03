---
tags: [practice, first-principles, answers]
---
# Chapter 3 — First-Principles Assignments — Answers

**1. Restate the claim, jargon-free.**
Write down a new thought the instant you have it, without stopping to decide where it belongs — decide where it belongs later, in a separate, scheduled pass.

**2. One assumption, and what breaks if false.**
Assumption: a captured-but-unsorted note retains roughly its original value until the next review happens. If this is false — if un-sorted notes decay in value quickly even while sitting in an Inbox (e.g. you forget *why* something seemed important, or lose the context that made it meaningful) — then "capture now, sort later" stops being better than sorting immediately; you'd just be delaying a loss rather than preventing one. The system only works if un-sorted-but-captured beats un-captured-at-all by enough margin, and stays that way for roughly a week.

**3. Ground truths required.**
(a) Unrehearsed information in working/short-term memory decays within minutes to hours — well supported by basic memory research. (b) The cognitive effort of evaluating/classifying something is meaningfully higher than the effort of just noting it down — otherwise there'd be no real friction to avoid. (c) A brief, low-fidelity written note is sufficient to reconstruct the original thought's value later, at least within a week or two — this is the shakiest ground truth, since very terse notes can become cryptic over time without surrounding context.

**4. Rebuilt argument, no "second brain" branding.**
Thoughts fade fast once you stop actively holding them in mind. Deciding where something belongs takes more mental effort than just writing it down. So if you force yourself to classify every thought the instant it occurs, you'll either interrupt what you were doing to do that classification, or you'll give up and lose the thought entirely. It's more efficient to write thoughts down in one place, as fast and unfiltered as possible, and do the slower sorting work in a single dedicated batch later — as long as your quick notes are detailed enough that you can still reconstruct what you meant when you get back to them.

**5. A realistic boundary case.**
During an active, fast-moving incident on Fossil BE Health Check (e.g. the site is actively broken and you're live-diagnosing it), capturing a one-line note and deferring everything else works fine for *observations*, but it would backfire for *decisions that need to be acted on immediately* — e.g. "disable this flaky test until fixed" isn't safe to just jot down and revisit next week; it needs to be acted on now, not queued. This reveals the real boundary: the system is built for capturing *information and ideas for later processing*, not for *decisions requiring immediate action* — those need a different, faster path (just doing them) rather than being routed through the Inbox/weekly-review pipeline at all.
