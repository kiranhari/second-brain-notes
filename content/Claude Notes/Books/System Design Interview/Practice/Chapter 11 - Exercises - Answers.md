---
title: "Chapter 11 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 11 exercises — answers

Questions: [[Chapter 11 - Exercises]].

## 1. A 50-friend user posts a photo

The post hits the API servers, which pass authentication and rate-limit checks, then hand off to the post service, which persists the post to database and cache. In parallel, the fanout service fetches the poster's friend IDs from the graph database, pulls each friend's info from the user cache and filters by mute/privacy settings, then sends the filtered friend list plus the new post's ID to a message queue. Fanout workers consume that queue entry and write a `<post_id, user_id>` entry into each of the 50 friends' news feed cache slots. A minute later, when the friend refreshes their feed, their client calls the news feed service, which reads the post IDs already sitting in their feed cache (already populated by the fanout step above), then hydrates those IDs into full post and user objects from the content and user caches, and returns the assembled JSON feed. The photo itself, if large media, is served from a CDN rather than the feed cache.

## 2. A 3-million-follower user posts

Because the author's follower count crosses the book's hybrid threshold, the system routes this post through fanout-on-read (pull) instead of fanout-on-write. This means the fanout service does NOT write a `<post_id, user_id>` entry into all 3 million followers' feed caches at post time; doing so would mean 3 million cache writes for one single post, the exact hotkey/write-amplification problem the chapter names. Instead, the post is simply recorded under the author's own post index. When a follower's client requests their feed, the news feed service's retrieval step does extra work specifically for this post: alongside pulling the follower's own pre-computed feed IDs, it separately checks whether any accounts the follower follows (that are over the pull threshold) have new posts, and merges those in at read time. The follower's feed-load request is slower for this one post's worth of content, but the cost is paid only by followers who actually load their feed, not multiplied by the full 3 million follower count on every single post.

## 3. Caching full post objects instead of IDs

The design mistake is storing denormalized, duplicated copies of mutable data (the post's full text, which can be edited later) across every follower's feed cache entry, rather than storing a stable reference (the post ID) and fetching the current, single source of truth at read time. The chapter's own reasoning is explicit: the feed cache should store only `<post_id, user_id>` pairs, and the news feed service should hydrate those IDs into full objects from the separate content and user caches at retrieval time. Under that design, editing a popular post means updating exactly one row, the single canonical post object in the content cache or database, and every follower's feed automatically reflects the edit on their next read, since they were only ever holding a reference to it, never a private copy.

## 4. Where mute filtering happens

Filtering happens at step 2 of the fanout service's internal steps: after fetching friend IDs from the graph database (step 1), the service pulls each friend's info from the user cache and filters based on that friend's own settings, including mutes, before the filtered list is ever sent to the message queue (step 3) or written into any feed cache (steps 4-5). This means a muted friend's post never reaches the muting user's feed cache in the first place. The book chooses this write-time filtering over read-time filtering because it means privacy and mute enforcement happens exactly once, at write time, rather than needing to be re-checked on every single feed read for that user, which would repeat the same check far more often than necessary.

## 5. "Just throw more servers at fanout-on-write"

More servers address throughput (how many fanout operations the system can process per second), but they do not address the structural problem the first-principles breakdown names: for a single post from a 3-million-follower account, fanout-on-write triggers roughly 3 million downstream writes from one single write event. That ratio, one write in, millions of writes out, is fixed by the choice of fanout model itself, not by how much hardware processes those writes. Adding servers lets you process that write amplification faster, but you are still performing millions of unnecessary writes for followers who may never even open their feed before the post is stale, and you are still paying that cost again for every single post the same account makes. Switching to pull for that account removes the amplification itself, rather than just making the amplified work complete more quickly.

## 6. A one-sentence switching rule

Switch an account from push to pull once the fanout cost of a single post (proportional to follower count) meaningfully exceeds the read-cost savings fanout-on-write is meant to buy, in practice once an account's follower count is large enough that most followers will never read most of that account's individual posts before they are buried by newer content, since at that point you are pre-computing feed entries that a large fraction of recipients will simply never retrieve.
