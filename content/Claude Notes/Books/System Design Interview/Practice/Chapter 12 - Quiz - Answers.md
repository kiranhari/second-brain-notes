---
title: "Chapter 12 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 12 quiz — answers

Quiz: [[Chapter 12 - Quiz]].

## Medium

1. **B.** WebSocket's persistence and bidirectionality solve long polling's server-mismatch and inefficiency problems in one mechanism. (A) is false, there is an HTTP upgrade handshake. (C) is false, WebSocket works through most firewalls via ports 80/443. (D) is false and irrelevant to the book's reasoning.

2. **C.** The chat service is explicitly named the system's only stateful component, since clients hold persistent connections to specific servers. (A), (B), and (D) are all stateless in this design.

3. **B.** The book recommends a key-value store (HBase, Cassandra) specifically for scale, low latency, and weak relational performance on long-tail random access. (A) is the opposite of the book's recommendation for this specific data. (C) and (D) are not proposed.

4. **B.** Service discovery's job is recommending the best chat server for an incoming client. (A), (C), and (D) are other components' responsibilities.

5. **B.** Two messages can share a creation timestamp and still need strict ordering, which `created_at` alone cannot guarantee; `message_id` can. (A) is false. (C) and (D) are not the book's reasoning.

## Hard

6. **B.** Single point of failure is named as the single biggest reason among several, independent of whether the memory math works out. (A) is false, the math is presented as plausible. (C) and (D) are fabricated.

7. **B.** The heartbeat mechanism's entire purpose is this timeout-window-based online/offline decision. (A) overstates its precision. (C) and (D) are unrelated to presence.

8. **B.** The book's reasoning is that no feature compares message order across unrelated conversations, making a global guarantee stronger than necessary. (A), (C), and (D) are false or irrelevant.

9. **B.** Copying means writing the message into each member's own sync queue (inbox), so each client checks only its own queue. (A) and (C) are fabricated. (D) is false, this specifically describes the group chat design.

10. **B.** At large scale, broadcasting every change to every member is too expensive, so the book's fix is on-demand fetching rather than proactive push. (A), (C), and (D) are not what the book describes.

## Very Hard

11. **B.** Because chat servers each hold only their own clients' persistent connections, server 1 has no way to reach User B directly; the system must determine User B's actual connected server and forward the message there. (A) and (D) are false; (C) ignores the chapter's actual delivery mechanism (push notification or live forward), not a manual refresh.

12. **B.** The switch adds real coordination complexity, datacenter/machine ID assignment, clock synchronization sensitivity, for a global ordering guarantee that nothing in the chat system's actual features (which only need per-conversation order) ever uses. (C) and (D) are false; local IDs already handle both correctly.

13. **A.** The heartbeat window is explicitly a tradeoff: a longer window tolerates more false positives in detection latency in exchange for fewer false-positive status flips, not a free improvement. (B), (C), and (D) misstate or ignore this tradeoff.

14. **B.** The naive per-friend-pair channel design generates one event per connection; at 150,000 connections, one status change naively produces 150,000 events, matching the book's own stated breaking point around very large group or follower counts. (A), (C), and (D) are false.

15. **B.** The book's reasoning is grounded in differing access patterns, chat history's volume and recency-skewed, random-access-needing profile favors a key-value store, while generic user data has different demands relational databases serve well. (A), (C), and (D) misstate or ignore this reasoning.
