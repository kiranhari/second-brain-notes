---
title: "Chapter 15 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 15 exercises — answers

Questions: [[Chapter 15 - Exercises]].

## 1. Which blocks re-upload after an edit near the end

Only the block (or blocks) whose byte range actually contains the edited section gets re-uploaded; with 13 roughly 4MB blocks, an edit near the end of a 50MB file most likely falls within the last block (block 13, the smaller remainder block) or possibly spills into block 12 if the edit shifts byte offsets for everything after it. The other 11 or 12 blocks are untouched and their hashes still match what is already stored, so delta sync skips re-uploading them entirely. This is the direct payoff of block-level storage: the system can prove "this content already exists" per block, not just per file.

## 2. Two offline users, same file, different reconnect times

Per the chapter's first-processed-wins rule, User A's sync, which reaches the server first, succeeds outright and becomes the new accepted version. When User B reconnects and attempts to sync their own edit five minutes later, the server detects that User B's edit is based on an older version than what is now stored (User A's), so User B's update is treated as a conflict rather than silently overwritten. User B is shown both versions, their own local copy and the server's current (User A's) version, and must choose to merge the two manually or pick one to keep.

## 3. Why Chapter 6's NoSQL choice does not transfer

Chapter 6's key-value store explicitly adopted eventual consistency as an acceptable tradeoff, specifically because that system's requirements allowed it. This chapter's requirements are different: strong consistency is stated as a hard, non-negotiable bar, it is unacceptable for a file to appear different to different clients at the same time. Relational databases provide that guarantee natively through ACID; NoSQL databases would require reimplementing that guarantee by hand in application logic. The right database choice follows from the specific consistency requirement of the system being designed, not from which database a previous, differently-shaped chapter happened to use.

## 4. Long polling here, WebSocket in Chapter 12

Both systems notify a client that "something changed, go fetch it," but they differ in two dimensions the book explicitly uses to decide: directionality and frequency/burstiness. This chapter's notifications are purely one-directional (server tells client, client never talks back through this channel) and infrequent, with no burst pattern. Chapter 12's chat system needs genuinely bidirectional communication (sending and receiving messages) at potentially high frequency and burstiness (a fast conversation). WebSocket's persistent, bidirectional connection is worth its overhead specifically when both directions and higher frequency are actually needed; this chapter's notification use case does not need either property, so the simpler long-polling approach is the better fit.

## 5. Storage savings for a 500-edits-per-day document

The most directly applicable technique is the "intelligent backup strategy," specifically weighting recent versions more heavily rather than keeping every single edit. The book's own example names almost this exact scenario (a document edited over 1,000 times in a short period), recommending against preserving every version and instead keeping a smaller, recency-weighted set determined experimentally. Deduplication (the first technique) would help somewhat if many of those 500 daily edits happen to produce identical blocks, but automated edits to a document are less likely to repeat identical content than human edits are, so it is a secondary benefit here, not the primary fix. Moving to cold storage (the third technique) does not apply at all, since this document is, by definition, actively and frequently used, the opposite of the "inactive for months or years" case cold storage targets.

## 6. Full download flow, User A edits while User B is offline, User B reconnects later

1. User A edits the file; the upload flow runs (metadata update plus block upload to cloud storage via block servers), and the file's status in the metadata DB updates to reflect the new version.
2. The notification service attempts to inform User B of the change, but User B is offline, so this information is cached rather than delivered immediately (per the chapter's two-path design for notifying online versus offline clients).
3. An hour later, User B reconnects. The notification service (or the client's own reconnect logic, checking cached pending changes) informs User B's client that a change is waiting.
4. User B's client requests the relevant metadata from API servers.
5. API servers fetch that metadata from the metadata DB and return it to the client.
6. User B's client, now holding the new metadata, requests the actual changed blocks from block servers.
7. Block servers fetch those blocks from cloud storage and return them to the client.
8. User B's client reconstructs the updated file locally from the newly downloaded blocks plus whatever unchanged blocks it already had.
