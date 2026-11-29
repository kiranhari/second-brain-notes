---
title: "Chapter 11 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 11 quiz

Multiple choice, no answers here — see [[Chapter 11 - Quiz - Answers]].

## Medium

1. What does the news feed cache store, per this chapter?
   - A. Full post text and images
   - B. Only `<post_id, user_id>` pairs
   - C. Only user profile photos
   - D. A copy of the entire social graph

2. What is fanout on write (push)?
   - A. The feed is assembled only when a user requests it
   - B. The feed is pre-computed and delivered to friends' caches at post time
   - C. Posts are never cached at all
   - D. Only celebrities use this model

3. Which component filters a post based on a friend's mute setting?
   - A. The CDN
   - B. The fanout service
   - C. The load balancer
   - D. The notification service

4. What does the book's hybrid fanout model do differently for celebrities?
   - A. It deletes their posts after 24 hours
   - B. It lets followers pull their content on demand instead of pushing it out
   - C. It blocks celebrities from posting more than once a day
   - D. It stores their posts only on one shard

5. Why are media files served from a CDN rather than the news feed cache?
   - A. The news feed cache cannot store binary data of any kind
   - B. CDNs are free to use, caches are not
   - C. CDNs are built for fast delivery of static content from a location near the user
   - D. This chapter does not use a CDN at all

## Hard

6. What is the "hotkey problem" in this chapter most precisely describing?
   - A. A caching problem where one key is read too often
   - B. A write-amplification problem where one post triggers a number of downstream writes proportional to follower count
   - C. A problem exclusive to database sharding
   - D. A networking problem related to DNS

7. How does consistent hashing (Chapter 5) help with the hotkey problem in this chapter?
   - A. It eliminates write amplification entirely
   - B. It distributes the resulting read/write load more evenly, but does not reduce the amplification itself
   - C. It is not actually relevant to this chapter
   - D. It replaces the need for a fanout service

8. Why does the news feed service hydrate post IDs into full objects at read time rather than storing full objects in the feed cache?
   - A. It decouples what belongs in a feed from what that content currently looks like, so edits do not require touching every feed referencing it
   - B. Hydrating at read time is required by the HTTP protocol
   - C. Full objects cannot be serialized to JSON
   - D. It has no real benefit, it is just a stylistic choice

9. Which of the five cache layers stores whether a user liked or replied to a post?
   - A. Content
   - B. Social Graph
   - C. Action
   - D. Counters

10. What does the book recommend regarding feed ranking in this chapter's scope?
    - A. A full machine-learning ranking model is required
    - B. The feed is sorted by reverse chronological order, for simplicity, not a weighted ranking
    - C. Feed ranking is identical to the sharding key choice
    - D. Ranking is handled entirely by the CDN

## Very Hard

11. A system caches full post objects (not just IDs) in every follower's feed cache for fast reads. The author edits a popular post's text an hour later. What specifically goes wrong, per this chapter's own reasoning?
    - A. Nothing, the system recomputes automatically
    - B. Every follower's cached copy is now stale and must be individually updated or invalidated, since there was no single shared reference
    - C. The post simply disappears from all feeds
    - D. The CDN automatically fixes the staleness

12. A celebrity account is switched to pull (fanout on read). A normal user with 50 friends follows this celebrity. At feed-load time, what must the news feed service do differently to include the celebrity's latest post, compared to a normal friend's post?
    - A. Nothing different; both are retrieved identically from the pre-computed feed cache
    - B. It must separately check the celebrity's own post index at read time and merge that content into the pre-computed feed, since the celebrity's posts were never pushed into the feed cache
    - C. It must wait for the celebrity to go offline before retrieving their posts
    - D. It must re-run the entire fanout service synchronously during the read

13. Why does privacy/mute filtering happen inside the fanout service rather than inside the news feed retrieval flow, per this chapter's reasoning?
    - A. Filtering at write time means the check happens once per post, rather than being re-evaluated on every single feed read
    - B. The retrieval flow has no access to user settings at all
    - C. It is arbitrary; either location would work identically
    - D. Privacy settings cannot technically be checked at read time

14. A platform decides every account, regardless of follower count, should use fanout-on-write, and plans to compensate purely with more fanout worker servers. Per this chapter's first-principles breakdown, what problem does this plan fail to solve?
    - A. Nothing; more servers fully solve any fanout cost issue
    - B. The fixed ratio between one write and its many downstream writes (write amplification) is unaffected by server count; more servers process the same wasted work faster, they do not reduce it
    - C. This would violate the HTTP protocol
    - D. This problem only exists for inactive users, not active ones

15. Why does the book treat "pre-computing feeds for inactive users" as a real cost, specifically?
    - A. Inactive users cost more in database storage than active users
    - B. The fanout cost is paid at write time regardless of whether that user ever reads the resulting feed entry, so if they never log in, that computation was wasted
    - C. Inactive users are charged differently by cloud providers
    - D. This is not something the book actually discusses
