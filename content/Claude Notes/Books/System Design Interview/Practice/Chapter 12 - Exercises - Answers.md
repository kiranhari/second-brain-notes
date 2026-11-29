---
title: "Chapter 12 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 12 exercises — answers

Questions: [[Chapter 12 - Exercises]].

## 1. User A to User B, both online, different servers

User A sends the message over her existing WebSocket connection to chat server 1. Chat server 1 requests a message ID from the ID generator (a local, per-conversation sequence number). The message is sent to a message sync queue, then persisted to the key-value store holding chat history. Since User B is online, the system determines which chat server User B is actually connected to (chat server 2, in the book's running example) and forwards the message there. Chat server 2 then delivers the message to User B over her own persistent WebSocket connection, the same connection established when she originally logged in and service discovery assigned her to server 2.

## 2. Same scenario, User B offline

Everything proceeds identically through message ID assignment and persistence to the key-value store. The difference comes at the delivery step: since User B has no active chat server connection, the system cannot forward the message live, so a push notification is sent instead, via the push notification servers (Chapter 10's system), informing User B's device that a new message has arrived even though the app may not be running. When User B later opens the app and logs back in, service discovery assigns her to a chat server and her client establishes a new WebSocket connection; from there, her device (using its own `cur_max_message_id`) queries the key-value store for anything newer than what it has already seen, retrieving the message that arrived while she was offline.

## 3. Multi-device sync without direct device-to-device communication

Each device, the phone and the laptop, maintains its own independent `cur_max_message_id`, tracking the newest message ID that specific device has already processed. Neither device ever talks to the other directly. Instead, both devices independently query the same shared key-value store: a message counts as new for a given device if its recipient matches the logged-in user and its message ID exceeds that device's own counter. Because the key-value store is the single shared source of truth both devices read from, the phone can be behind the laptop (or vice versa) at any given moment, and each device simply catches itself up from that shared store whenever it checks, with no need for the devices to be aware of each other's existence at all.

## 4. Why a global snowflake ID is the wrong scope

The junior engineer is assuming that a stronger guarantee (global uniqueness and global ordering, across every conversation in the entire system simultaneously) is automatically better than a weaker, cheaper one. But nothing in this chat system's actual feature set ever compares message order across two unrelated conversations; a user only ever needs to know the correct order of messages within one specific one-on-one or group conversation. Paying for Chapter 7's full snowflake machinery (global 64-bit coordination, datacenter and machine IDs, clock synchronization concerns) would mean solving a strictly harder problem than the one that exists, adding real implementation and coordination complexity for a guarantee nothing in the system actually uses. The local, per-conversation sequence number is not a shortcut or a compromise; it is the correctly scoped solution, matching the guarantee's strength to the actual requirement.

## 5. Why presence cannot flip on every disconnect

Real network connections are not perfectly stable; a mobile connection in particular drops and reconnects constantly for mundane reasons (a brief loss of signal, switching between WiFi and cellular, and so on). If the system marked a user offline the instant any connection dropped, and online again the instant it reconnected, the presence indicator would flicker rapidly during these ordinary, harmless blips, creating a poor and confusing user experience, since friends would see someone's status flipping on and off many times a minute despite the user being, for all practical purposes, continuously present. The replacement mechanism is a heartbeat: the client periodically sends a small signal (every 5 seconds in the book's example), and the server only marks the user offline if no heartbeat arrives within a longer timeout window (30 seconds in the book's example), absorbing brief reconnects without ever flipping the visible status for them.

## 6. Where 50-to-200,000-member growth breaks this design

First, the group chat message-copy design: the book's small-group flow copies every message into each member's own inbox (message sync queue). At 50 members, that is 50 copies per message, cheap. At 200,000 members, that becomes 200,000 copies for every single message sent, which the book explicitly names as the point this simple design stops working, since copying a full message into every member's inbox becomes prohibitively expensive at that scale. Second, the online status fanout design: the book's publish-subscribe model sends a status-change event to every member's dedicated channel pairing. A single member's status change in a 200,000-member group would naively generate 200,000 separate events, vastly more than the book's own stated breaking point example of 100,000-member groups producing 100,000 events per change. Both failures come from the same underlying issue: a design that does a fixed amount of work per member, multiplied by group size, which only stays affordable while group size itself stays small.
