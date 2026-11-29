---
title: "Chapter 3 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 3
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 3 - Exercises - Answers

Detailed answers to [[Chapter 3 - Exercises]]. Try each question yourself first.

## 1. Note-taking app: relational or document?

A document model fits better here. A note (title, body, tags) is a classic one-to-many, "one-to-few" tree: a handful of tags per note, and the whole note is virtually always read and written as one unit (you load a note to show or edit it, you don't usually query "give me just the title of note 42 without the body"). Per the chapter's own criteria, this is exactly the case for the document model: a tree of one-to-many relationships, typically loaded as a whole, with locality benefits (one read gets the whole note) and no painful many-to-many relationships to represent. The relational "shredding" alternative (separate `notes` and `tags` tables with a join table) adds real complexity for no corresponding benefit here, since you rarely need to query across notes by relational structure in ways a document store couldn't also support with a simple index on the tags array.

## 2. Friends-of-friends, excluding existing friends

This is awkward in plain SQL because it needs a join of unknown, variable "hops": you don't know in advance whether you need exactly one extra join (friends-of-friends) or whether the data model might later need two or three hops, and even "two hops" already requires joining the friendship table to itself, then excluding rows that match the existing-friendship table, an operation SQL can express but that gets more cumbersome as the hop count grows, exactly the chapter's point about graph queries needing "a variable number of joins… not fixed in advance." A graph query language like Cypher expresses this directly as a short traversal pattern (follow one `KNOWS` edge, then another, then filter out anyone already directly connected), because graph languages are specifically built around pattern-matching over chains of relationships, which is precisely the shape of this query.

## 3. Why "schemaless" is misleading

Document databases don't enforce a schema at write time, but the application code reading the documents still assumes some implicit structure (it expects a `title` field, a `tags` array, etc.), so a schema still exists, it's just not checked or enforced by the database. The chapter's more accurate term, schema-on-read, captures this precisely: the structure is "interpreted only when the data is read," in contrast to schema-on-write (the relational default), where the database itself checks and enforces structure as data is written. Calling a document database "schemaless" implies there's no structure at all, when really the structure has simply moved from being the database's job to being the application code's job and assumption.

## 4. Event-sourced orders vs. a single mutable status column

**One concrete advantage**: the full history of what happened to an order (placed, then paid, then shipped, then returned, then refunded) is preserved explicitly and in order, which a single mutable `status` column destroys the moment a transition occurs, you only ever know the *current* state, never how it got there. This matters directly for the chapter's own example use case: a customer dispute ("I never got my refund") is answerable by replaying the actual event history, not reconstructible from a single overwritten status field. **One concrete risk**: the chapter's own caution about external mutable data applies directly here if any event embeds information that can change later, for example a "refund issued" event referencing a live currency conversion rate. If you recompute a materialized view later without having captured that rate inside the event itself (or being able to deterministically look up the historical rate), you'll get a different, wrong answer the second time you rebuild the view, exactly the reproducibility problem the chapter flags.

## 5. Why GraphQL is more restrictive than the other query languages

The chapter ties this directly to who is allowed to send the query: Cypher, SPARQL, Datalog, and SQL are typically used by application developers or trusted internal services writing queries against a system they control. GraphQL queries, by contrast, come from the client, a mobile app or browser JavaScript running on a user's own untrusted device. An expressive, unrestricted query language given to untrusted clients would let a user (accidentally or intentionally) submit an extremely expensive query and cause a denial-of-service condition on the server. That's precisely why GraphQL deliberately excludes recursive queries and arbitrary ad hoc search conditions, unless the service owners specifically choose to expose that functionality, the restriction is a direct, deliberate consequence of the trust boundary the query crosses, not an accident of the language's design.

## 6. Inconsistent country strings: "USA," "United States," "U.S.A."

This is exactly the denormalization problem the chapter describes with the `region_id` example: the same real-world fact (which country) is being represented by multiple different, inconsistent plain-text strings instead of one canonical reference. This creates the problems the chapter lists directly: inconsistent style/spelling across records, no reliable way to group or search "all US records" without first reconciling every spelling variant, and no single place to fix it if the country's canonical name ever needs to change. The fix is normalization: introduce a `countries` table with one canonical row per country (an ID plus the canonical name), and change the `country` column into a foreign key (`country_id`) referencing that table, resolved back to a human-readable name via a join whenever it needs to be displayed.
