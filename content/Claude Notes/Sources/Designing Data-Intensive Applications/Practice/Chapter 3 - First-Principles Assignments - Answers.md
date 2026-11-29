---
title: "Chapter 3 - First-Principles Assignments - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 3
tags: [book-notes, first-principles, assignments, answers, ddia]
status: done
---

# Chapter 3 - First-Principles Assignments - Answers

Model answers to [[Chapter 3 - First-Principles Assignments]]. Try each assignment yourself first.

## Assignment 1 - "No single data model is universally best"

1. **Restated plainly**: how you lay out data physically only makes certain kinds of lookups fast, so whichever model you pick will make some questions easy and others awkward.
2. **One assumption**: this assumes your application actually needs to ask more than one kind of question of its data, if you only ever ask one kind of question forever, the "best" model stops being ambiguous.
3. **Ground truth**: a physical storage layout can only be contiguous/colocated for one access pattern at a time, grouping data together for fast "give me everything about X" access structurally works against fast "find all things connected to X through an arbitrary chain" access, and vice versa, these are competing goals for the same bytes on disk.
4. **Rebuilt in plain words**: if you organize your closet by outfit (everything for one event together), getting dressed for that event is instant, but finding "every blue item I own" means checking every outfit. If you instead organize by color, the reverse is true. No single arrangement makes both tasks equally fast.
5. **Situation where this stops mattering**: a small, low-traffic application where every model would perform acceptably well regardless of fit, at small scale, the awkwardness of a mismatched model mostly shows up as slightly more verbose code, not as an actual performance or correctness problem, so the choice genuinely matters less until data volume or query complexity grows.

## Assignment 2 - "Schemaless document databases are misleadingly named"

1. **Restated plainly**: calling a document database "schemaless" suggests there's no structure at all, but really there's always structure, it's just not checked by the database itself.
2. **One assumption**: this assumes the application code that reads the data makes any assumption whatsoever about its shape, for example expecting a field to exist or have a certain type.
3. **Ground truth**: code that processes data must, by necessity, know what to do with specific fields, you cannot write "display the user's name" without the code assuming a name-shaped field exists somewhere in the record, that assumption is itself a schema, regardless of whether a database ever checks it.
4. **Rebuilt in plain words**: not labeling your kitchen drawers doesn't mean your kitchen has no organization, you still know, from memory, that forks are in the top-left drawer. The database not labeling the drawers (not enforcing a schema) doesn't mean there's no actual arrangement, it just means nothing stops you from putting a spoon in the fork drawer, and your code has to handle that possibility if it happens.
5. **Boundary case**: a database used purely as a generic blob store, where the application never reads individual fields at all (just stores and retrieves whole opaque documents by key, e.g. a cache of pre-rendered HTML pages) comes closest to genuinely schemaless, there the application truly makes no assumption about internal structure, because it never looks inside the document at all. The moment any code reads a specific field, the schema-on-read reality reappears.

## Assignment 3 - "Event sourcing reduces irreversible actions in a system"

1. **Restated plainly**: because nothing is ever deleted or overwritten in an event log, you can always add a new event to cancel out an earlier mistake, instead of needing to directly undo something that's already gone.
2. **One assumption**: this assumes every state change can be meaningfully represented and reversed as a *new* event layered on top (e.g., "booking canceled" after "booking made"), not every real-world action has a clean, well-defined undo-event.
3. **Ground truth**: because materialized views are always rebuilt deterministically from the full event history, adding a later, corrective event that a view-builder correctly incorporates has the same end effect as having "undone" the original action, the original mistake is still in the log, but its *effect* on every derived view can be fully neutralized going forward.
4. **Rebuilt in plain words**: instead of erasing a wrong diary entry (impossible without ripping out a page and disturbing everything written after it), you just write a new entry saying "ignore what I said on page 4," and from then on anyone reading the diary correctly accounts for the correction without the original entry ever needing to be destroyed.
5. **Situation where this claim breaks down**: the chapter's own example, external side effects. If an event triggered an irreversible real-world action outside the system itself (an email was already sent, a payment was already charged to a third-party processor), appending a later "cancel" event to the log does not undo that external action, it only updates the system's own internal derived state. Event sourcing makes *internal* state changes reversible, it does not make external, already-executed side effects reversible, that would require a separate compensating action (a refund, an apology email), which is a different mechanism entirely.
