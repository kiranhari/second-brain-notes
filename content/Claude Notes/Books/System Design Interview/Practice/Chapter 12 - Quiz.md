---
title: "Chapter 12 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 12 quiz

Multiple choice, no answers here — see [[Chapter 12 - Quiz - Answers]].

## Medium

1. Why is WebSocket chosen over long polling for this chat system?
   - A. WebSocket requires no handshake at all
   - B. WebSocket is persistent and bidirectional, avoiding long polling's reconnection and server-mismatch problems
   - C. WebSocket cannot pass through firewalls, which is considered safer
   - D. Long polling is not supported by modern browsers

2. What is the one stateful component in this chapter's architecture?
   - A. The API servers
   - B. The load balancer
   - C. The chat service
   - D. The notification servers

3. What database type does the book recommend for chat history?
   - A. A relational database, for ACID guarantees
   - B. A key-value store, for scale and low latency
   - C. A plain text file system
   - D. An in-memory cache only, with no persistent storage

4. What is the role of service discovery in this chapter?
   - A. It stores chat history
   - B. It recommends the best chat server for a client to connect to
   - C. It sends push notifications
   - D. It encrypts messages end to end

5. Why does a message table use `message_id` as the primary key instead of `created_at`?
   - A. `created_at` is not a valid database column type
   - B. Two messages can share the same creation timestamp and still need a strict order
   - C. `message_id` is always smaller in storage size
   - D. The book does not actually use `message_id` as the primary key

## Hard

6. Why is a literal single-server design treated as a red flag, even though the book's own math shows 1 million connections could theoretically fit in one server's memory?
   - A. The math is actually wrong
   - B. A single server is a single point of failure, among other factors, regardless of whether its memory capacity is theoretically sufficient
   - C. WebSocket connections cannot be held in server memory at all
   - D. Single servers are illegal under most cloud providers' terms of service

7. What does the heartbeat mechanism actually determine?
   - A. The exact millisecond a user's connection dropped
   - B. Whether a heartbeat arrived within a defined timeout window, used to decide online versus offline status
   - C. The encryption key for a session
   - D. Which chat server a user should connect to

8. Why does the book recommend a local, per-conversation message ID instead of a global sequence number?
   - A. Local IDs are always numerically smaller
   - B. Nothing in the system's feature set compares message order across unrelated conversations, so a global guarantee would be solving a stronger problem than necessary
   - C. Global sequence numbers are not possible in any database
   - D. Local IDs are required by the WebSocket protocol

9. In the group chat design, what does "copying a message into each member's inbox" refer to?
   - A. Sending an actual physical copy to each member's device permanently
   - B. Writing the message into each member's own message sync queue, so each client only needs to check its own queue
   - C. Printing a transcript for compliance purposes
   - D. A step that only applies to one-on-one chat, not groups

10. What happens to presence fanout at very large group sizes, per the book?
    - A. Nothing changes regardless of scale
    - B. Broadcasting every status change to every member becomes too expensive, so the fix switches to on-demand fetching instead of proactive push
    - C. Presence is disabled entirely above 1,000 members
    - D. The chat service becomes stateless at scale

## Very Hard

11. Two chat servers both serve different chat connections. User A sends a message while connected to server 1; User B is connected to server 2. What specifically must happen for the message to reach User B, given the system's design?
    - A. Nothing extra; server 1 can deliver directly to any client regardless of which server they are connected to
    - B. After persisting the message, the system determines which specific chat server User B is connected to and forwards the message there, since server 1 has no direct connection to User B
    - C. User B must manually refresh to retrieve the message from server 1
    - D. The message is lost, since cross-server delivery is not supported

12. A system switches from a local per-conversation message ID to a global snowflake ID (Chapter 7), citing "stronger guarantees are always better." What specific cost does this introduce that the original design avoided?
    - A. None; it is a strict improvement with no downside
    - B. The added complexity and coordination overhead of global uniqueness (datacenter/machine IDs, clock synchronization) for a guarantee the system's actual features never use
    - C. It would make messages arrive out of order within a single conversation
    - D. It would prevent multi-device sync from working at all

13. Why does the book treat the heartbeat timeout window as a tradeoff rather than a free improvement?
    - A. It trades detection latency (up to the timeout window) for a large reduction in false-positive status flips
    - B. It has no tradeoff; longer timeouts are strictly better in every way
    - C. It only affects group chats, not one-on-one chats
    - D. Heartbeats are purely a security feature with no effect on presence accuracy

14. A system's presence fanout uses one dedicated pub/sub channel per friend pair. A single user has 150,000 mutual connections in one large community group. What does this chapter's own reasoning say happens when that user's status changes?
    - A. A single, efficient broadcast event handles all 150,000 updates at once with no added cost
    - B. The naive design generates one event per connection, producing an overwhelming number of events from a single status change, which the book names as the point this design breaks down
    - C. This scenario is impossible under the book's data model
    - D. Only the first 100 connections receive the update

15. Why does the book recommend storing generic user data (profile, settings, friend list) in a relational database, while chat history goes into a key-value store, rather than using one database type for everything?
    - A. Relational databases cannot store any user data
    - B. Different data has different access patterns; chat history's enormous volume, recency-skewed access, and need for fast random access favor a key-value store, while generic relational data does not share those demands
    - C. Key-value stores cannot hold user profile information under any circumstances
    - D. This is an arbitrary stylistic choice with no technical reasoning behind it
