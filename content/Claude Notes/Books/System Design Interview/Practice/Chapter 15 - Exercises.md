---
title: "Chapter 15 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 15 exercises

Applied, open-ended questions. No answers here, see [[Chapter 15 - Exercises - Answers]].

1. A user edits a 50MB file, changing only a small section near the end. Trace exactly which blocks get re-uploaded and why, assuming the file was originally split into 13 blocks of 4MB each (the last block smaller).

2. Two users, both offline at the time, each edit their own local copy of the same shared file. User A reconnects first and syncs; User B reconnects five minutes later. Walk through what happens to User B's edit, per this chapter's conflict rule, and what User B actually sees.

3. A storage system engineer proposes storing file metadata in a NoSQL document store "because it's what Chapter 6 used for the key-value store." Explain, using this chapter's own reasoning, why that recommendation does not automatically transfer to this system.

4. Explain why the notification service in this chapter uses long polling, while Chapter 12's chat system uses WebSocket for essentially the same job (telling a client "something changed, go fetch it"). What is actually different about the two systems that justifies the different choice?

5. A team wants to reduce storage costs for a document that gets edited 500 times a day by an automated process. Using this chapter's three storage-saving techniques, propose a concrete approach and justify which of the three techniques (or combination) applies best here.

6. Trace the full download flow when User A edits a file while User B is offline, then User B reconnects an hour later. Name every component involved and the order in which they act.
