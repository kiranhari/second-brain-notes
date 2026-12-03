Back to chapter: [[Chapter 4 - Your 5-Folder Vault, In One Sitting]]

# Chapter 4 - First-Principles Assignments - Answers

**Assignment 1 - Five folders, exactly**
1. Plain sentence: give every note a small, fixed set of possible homes so filing stays fast.
2. Assumption: a typical reader's information genuinely splits into exactly these five shapes (unsorted capture, active work, dated log, people, dormant). If a reader's work generates a sixth distinct shape of information (durable reference material, for instance), this assumption breaks and the scheme undersupplies them.
3. Ground truths required: unclassified capture needs a landing zone or it will not happen at all; active and dormant material need different visibility; time-based and entity-based information have different natural shapes; deletion is costlier and riskier than archiving. The first-principles breakdown in the chapter note calls out the first as the most empirically grounded (tied to basic capture-friction research) and the rest as architectural judgment calls rather than measured results.
4. Rebuilt in plain language: keep the list of places a new thought can go short enough to hold in your head without a decision tree, and make sure every item on that list maps to a genuinely different kind of information, not a cosmetic variation of another item already on the list.
5. Boundary case: a researcher or writer who accumulates large amounts of permanent, non-dated, non-project-tied reference material (papers, sourced quotes, long-lived how-to notes) has no clean folder for that material in this scheme; stuffing it into `_archive/` mislabels it as dormant, and stuffing it into `projects/` mislabels it as active. This is the gap the chapter note's first-principles section flags directly: a sixth, PARA-style "resources" category is a deliberate omission, not an oversight to silently work around.

**Assignment 2 - Underscore sorting as a UI convention**
1. Plain sentence: putting an underscore in front of two folder names makes them show up first in the file list, purely because of how alphabetical sorting treats that character.
2. Assumption: the reader's eye benefiting from seeing `_inbox` and `_archive` first is actually useful day to day. If a reader rarely opens the file pane and instead navigates by search or links, this benefit mostly disappears.
3. Ground truths required: Obsidian's file pane sorts folder names alphabetically by default; the underscore character has a lower sort value than any letter in most common sort orders; a convention only works if applied consistently across every folder it is meant to affect.
4. Rebuilt in plain language: pick a visual marker, any marker, and apply it only to the folders you want to see first, then never deviate from it, because the marker's only power comes from consistency, not from any property Obsidian or Claude Code specifically understands.
5. Boundary case: a reader syncing the vault to a system or tool that sorts folders differently (case-sensitive sort, a mobile app with a different sort order, a secondary tool indexing the folder) may see the underscore convention fail to produce the same visual effect, since the trick is purely a side effect of one sorting implementation, not a portable rule.

**Assignment 3 - Archive, never delete**
1. Plain sentence: when something stops being active, move it to a kept-but-out-of-the-way folder instead of deleting it.
2. Assumption: storage space and search clutter from old material are both cheap enough that keeping everything indefinitely is not itself a cost. If a reader's vault grows into tens of thousands of notes, search and recall quality can degrade even with content safely archived rather than deleted, which Chapter 10 of this same book (per its title, "Memory at 2,000 Notes") appears to address directly.
3. Ground truths required: deletion is often a one-way decision made in haste and regretted later; archived material still needs to remain searchable (by Claude and by grep) to retain any value; "dormant" and "gone" are meaningfully different states a reader needs to distinguish.
4. Rebuilt in plain language: default to keeping things you are not sure you need anymore, just move them somewhere less visible, since undoing a bad delete is much harder than undoing a bad archive.
5. Boundary case: material containing sensitive information a reader genuinely wants gone (not just out of the way) is a case where "archive, not delete" is the wrong default; the chapter does not address secure deletion or data-retention needs at all.

**Assignment 4 - The vault is just a directory**
1. Plain sentence: because the vault is nothing but a folder of plain text files, any two programs that can read and write files can work with it together, no special connector needed.
2. Assumption: both Obsidian and Claude Code only need filesystem-level access to function together, with no need for structured metadata, locking, or conflict resolution beyond what the filesystem itself provides. If a reader needed guaranteed atomic multi-file edits or real-time collaborative editing, this assumption would start to strain.
3. Ground truths required: Obsidian watches its vault directory for filesystem changes and re-renders automatically; Claude Code can read and write arbitrary files in its working directory; markdown is plain text, so no proprietary format stands between the two programs.
4. Rebuilt in plain language: two tools that both just read and write ordinary files do not need to be taught about each other at all, they only need to be pointed at the same folder.
5. Boundary case: if two processes write to the exact same file at the exact same moment (for example, a human mid-edit in Obsidian while Claude Code is also writing to that file), there is no conflict resolution described anywhere in the chapter; this is a real gap the simple "it's just a folder" framing does not cover.

**Assignment 5 - Populate before you trust it**
1. Plain sentence: an empty, correctly-structured vault does not actually prove the system will stick, only a vault holding one real piece of your actual work does that.
2. Assumption: the reader's hesitation to keep using a new tool comes from doubting whether it works on real content, not from some other blocker (cost, habit, a competing tool). If the real blocker is something else, filling the vault with one real project will not by itself fix the adoption problem.
3. Ground truths required: trust in a new workflow is built through direct, successful experience, not through verifying it in the abstract; a throwaway smoke-test file carries no emotional or practical stake for the reader, while a real project does; the gap between "works in principle" and "works for me" is a known behavior-change hurdle, not unique to this book.
4. Rebuilt in plain language: do not stop at proving a new system technically works, prove it works on something you actually care about, because that is the only test that changes what you do tomorrow.
5. Boundary case: a reader with no single clearly-defined "project" in their life right now (for example, someone in a highly reactive, ticket-driven role with no discrete bounded work) may struggle to find a natural first project to seed, and the exercise's slug-and-decisions-and-notes structure assumes bounded, nameable work exists to seed it with.

Back to chapter: [[Chapter 4 - Your 5-Folder Vault, In One Sitting]]
