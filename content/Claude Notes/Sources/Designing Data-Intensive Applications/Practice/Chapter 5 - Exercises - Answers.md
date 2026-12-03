---
title: "Chapter 5 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 5
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 5 - Exercises - Answers

Detailed answers to [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - Exercises]]. Try each question yourself first.

## 1. Adding an optional field with a new tag number in Protobuf

This is both backward and forward compatible, exactly as the chapter describes. Forward compatibility: when old code (unaware of the new tag) reads data written by new code that includes this field, it simply encounters a tag number it doesn't recognize, and because every field in the encoding carries a type annotation telling the parser how many bytes to skip, the old code skips over that field cleanly and keeps the rest of the record intact, preserving the unknown field rather than losing it (directly avoiding the Figure 5-1 data-loss problem). Backward compatibility: when new code reads data written by old code (which never included this field at all, since it didn't exist yet), the new code simply finds the field absent and fills in its default value instead. Both directions work because field tags, not field names or field position, carry all the meaning in protobuf's encoding.

## 2. Removing an Avro field with no default value

This breaks forward compatibility specifically. Per the chapter's precise rule, you may only add or remove a field that has a declared default value while preserving compatibility. Removing a field *without* a default means: new code (using the new schema, missing this field) reading data written by *old* code (using the old schema, which still includes the field) is fine, the new reader's schema just never asked for that field. But old code (using the old schema, still expecting this field) reading data written by *new* code (using the new schema, no field present, and no default to fall back on) has no way to fill in a sensible value for a field it still expects, Avro cannot resolve the mismatch, which is exactly a forward-compatibility break: older code cannot read data written by newer code.

## 3. Why Avro needs the exact writer's schema, but Protobuf doesn't

Avro's binary encoding contains no field identifiers of any kind, no names, no tags, just the concatenated raw values of each field, in schema-definition order, with nothing in the byte stream itself saying what type or field any given sequence of bytes represents. The only way to know "this next length-prefixed byte sequence is the `userName` string field, not some other field, and not an integer" is to already have, in hand, the *exact* schema that was used to produce that specific sequence of field values in that specific order. Protobuf's encoding, by contrast, embeds a field tag and type annotation with every single field inline in the data itself, so a reader can always determine which field it's looking at and how many bytes to read, directly from the encoded bytes, without needing the exact original schema at all, only enough of a compatible schema to know what to do with each tag it recognizes.

## 4. Two ways a network call differs from a local function call

Two concrete examples straight from the chapter's own list: first, a network request can return *no result at all*, via a timeout, an outcome a local function call simply does not have (a local call either returns, throws, or the whole process has already crashed), so the mobile app genuinely cannot know whether the backend ever received or processed the request at all. Second, network latency is both much higher than a local call's near-instant execution and wildly variable (sometimes under a millisecond, sometimes many seconds under congestion or an overloaded remote service), whereas a local function call takes roughly the same, predictable amount of time on every single invocation.

## 5. Why Temporal doesn't double-charge the credit card on retry

Durable execution frameworks log every RPC call and state change to durable storage as the workflow executes, functioning like a write-ahead log of everything that has actually happened so far. When the workflow crashes after the credit card debit succeeds but before the bank deposit runs, re-executing (replaying) the workflow does not blindly re-run every step from the beginning, it first replays the log, and for any RPC call already recorded as completed (the credit card debit), the framework pretends to make that call again but actually just returns the previously logged result, without re-executing the real side effect. Only the step that was never recorded as completed (the bank deposit) actually gets executed for real this time, which is precisely how the framework achieves exactly-once effects across the whole workflow despite the mid-execution crash.

## 6. "Data outlives code," a concrete example

A personal finance app's database might hold expense records entered five years ago using an old schema version (say, just an `amount` field with no `currency` field, because the app only supported one currency back then) sitting right alongside records entered yesterday using the current schema (which now includes `currency`). The application code itself gets fully replaced the moment you deploy a new version, within minutes, but the five-year-old database rows are not automatically rewritten into the new shape just because the code changed, they stay exactly as they were originally encoded unless something explicitly migrates them. This is harder to manage than a code deploy specifically because code is a single, current, fully-replaceable artifact, while a database may contain many different historical encodings simultaneously, any code that reads the database must therefore be able to handle every one of those historical shapes still sitting on disk, not just the newest one, exactly the scenario schema evolution rules (defaults, optional fields, careful handling of removed fields) exist to make manageable.
