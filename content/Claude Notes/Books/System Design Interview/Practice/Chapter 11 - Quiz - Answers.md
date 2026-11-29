---
title: "Chapter 11 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 11 quiz — answers

Quiz: [[Chapter 11 - Quiz]].

## Medium

1. **B.** The chapter is explicit that the feed cache stores only ID pairs, never full objects, to keep memory bounded. (A) describes what the content cache stores. (C) and (D) describe unrelated caches (user cache, social graph cache).

2. **B.** Push means pre-computing and delivering into friends' caches at write time. (A) describes pull. (C) is false, caching is central to this design. (D) reverses the book's actual rule, celebrities get pull, not push.

3. **B.** Filtering by mute and privacy settings happens inside the fanout service's internal steps, before data reaches any feed cache. (A), (C), and (D) play no role in this specific filtering.

4. **B.** The hybrid model lets followers pull a celebrity's content on demand instead of pushing it to every follower's cache. (A), (C), and (D) are not mechanisms this chapter describes.

5. **C.** A CDN's purpose, established in Chapter 1 and reused here, is fast delivery of static content from a location near the user. (A) is false, caches can store references to media, just not the heavy binary itself in this design. (B) is not the stated reason. (D) is false, the chapter explicitly uses a CDN for media.

## Hard

6. **B.** The chapter's own first-principles breakdown reframes the hotkey problem as write amplification: one post triggering many downstream writes proportional to follower count, not simply a "hot" cache key being read often. (A) describes a caching-only framing the chapter explicitly argues is incomplete.

7. **B.** Consistent hashing spreads the resulting read/write load more evenly across servers but does not reduce the actual number of downstream writes caused by one post; that reduction comes only from switching celebrities to pull. (A) and (D) overstate what consistent hashing does here.

8. **A.** Hydrating at read time decouples "what belongs in this feed" (an ID reference) from "what that content currently looks like" (fetched live), so an edit only needs to change one canonical object. (B) and (C) are fabricated constraints; (D) understates a real, deliberate design benefit.

9. **C.** The Action layer stores like/reply/other interaction data. Content stores full post data; Social Graph stores relationships; Counters store aggregate counts (totals), not individual action records.

10. **B.** The chapter deliberately scopes the feed to simple reverse chronological order, explicitly setting aside more sophisticated ranking models as out of scope for this exercise. (A), (C), and (D) are not accurate to the chapter's stated scope.

## Very Hard

11. **B.** Without a single shared reference, every follower's cached copy becomes an independent, now-stale duplicate that must be found and updated or invalidated individually, exactly the scaling problem the ID-only design (with read-time hydration) avoids.

12. **B.** Since the celebrity's posts were never pushed into any follower's feed cache (they use pull, not push), the news feed service must separately check the celebrity's own post index at read time and merge matching content into the assembled feed, an extra step not required for a normal, push-based friend's posts.

13. **A.** Filtering once at write time (inside the fanout service) means the mute/privacy check runs exactly once per post, rather than being repeated every single time any follower loads their feed, which would multiply the same check across every read.

14. **B.** Server count affects how fast the system can perform the amplified writes, not the fixed ratio between one write event and the number of downstream writes it triggers; the underlying work (and its cost) remains the same regardless of how many servers process it.

15. **B.** Fanout-on-write pays its computation cost immediately, at post time, regardless of whether the recipient ever actually reads that entry; for a genuinely inactive user who never logs back in, that upfront computation produces zero benefit, making it wasted work by the chapter's own definition.
