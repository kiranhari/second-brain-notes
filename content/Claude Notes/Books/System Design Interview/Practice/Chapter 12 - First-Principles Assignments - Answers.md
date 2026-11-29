---
title: "Chapter 12 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 12 first-principles assignments — answers

Assignments: [[Chapter 12 - First-Principles Assignments]].

## Assignment 1: the chat service must be stateful

1. **Restated claim:** A server can only deliver a message to a specific person right away if it already knows exactly how to reach that specific person directly.
2. **Assumption:** Delivering a message "live" (without the recipient re-requesting it) requires an open, addressable channel to that exact client, not just the ability to respond to a request that client happens to send.
3. **Ground truths needed:** A server cannot initiate contact with a client out of nowhere over plain HTTP; it can only respond to a request the client already sent. The only way to let a server speak first is to keep a channel open from an earlier client-initiated request. That open channel, by definition, lives on one specific server, tying that client to that server for as long as the channel stays open.
4. **Rebuilt argument:** If you want to be told the instant someone says something to you, someone has to be holding a phone line open to you specifically. A stateless design, where any server could handle any request, works great when every answer can wait for the next time you happen to call in and ask, but breaks down the moment you need to be interrupted immediately, since nobody is holding your line unless somebody is deliberately holding it.
5. **Boundary, what can still be stateless:** Login, signup, profile management, authentication, and service discovery itself (deciding which chat server to assign a client to) can all remain fully stateless, exactly as the book's own three-category breakdown shows; only the actual message-delivery channel needs to be stateful, not the whole system around it.

## Assignment 2: the heartbeat timeout window

1. **Restated claim:** Waiting up to 30 seconds of silence before declaring someone offline correctly separates a real disconnection from a brief network hiccup.
2. **Assumption:** Most harmless, real-world network blips (a tunnel, a brief WiFi drop) resolve themselves well within that 30-second window, while a genuine disconnection stays silent past it.
3. **Ground truth:** There is a fundamental tradeoff between how fast you can detect a real problem and how often you mistakenly flag a non-problem; you cannot simultaneously minimize both with a single fixed number, since shrinking the window to catch real disconnects faster also means catching more harmless blips as false positives, and growing it to avoid false positives means a genuine disconnect sits undetected longer.
4. **Rebuilt argument:** A shorter window is twitchier (reacts fast, but overreacts to normal noise); a longer window is calmer (ignores normal noise, but reacts slower to a real problem). Any single fixed number you choose is a deliberate point on that spectrum, not a value that eliminates the tradeoff; "30 seconds" is a choice, not a law of nature.
5. **Boundary, too slow versus too twitchy:** A high-frequency trading-style live collaboration tool, where seeing a co-editor disappear instantly actually matters, would find a 30-second window far too slow. A mobile chat app used in an area with routinely flaky cellular coverage (frequent 5-10 second blips) would find a much shorter window (say, 5 seconds) far too twitchy, flipping users offline constantly for ordinary signal loss.

## Assignment 3: local message IDs are sufficient

1. **Restated claim:** A message's ID only needs to correctly order it relative to other messages in the same conversation, never relative to messages in a different conversation entirely.
2. **Hidden assumption:** None of this chat app's actual features (viewing a conversation's history, syncing a device, detecting a new message) ever require comparing a message in one conversation against a message in a completely different conversation.
3. **Ground truth justifying the narrower scope:** Every query this system actually runs is scoped to one conversation at a time (one channel_id, one one-on-one pairing), so an ID only ever needs to be meaningfully comparable within that same scope; no function in the system ever asks "did message X in conversation A happen before message Y in conversation B."
4. **Rebuilt argument:** Building for the guarantee you actually need, instead of the strongest guarantee you could theoretically provide, is not corner-cutting; it is correctly matching the solution's cost to the problem's real shape. A global ordering guarantee costs real coordination complexity (datacenter and machine IDs, clock synchronization) to provide something nothing in the system ever asks for, which is pure waste, not extra safety.
5. **Boundary where this would break:** A hypothetical "global activity timeline" feature, showing a user every message they sent across every one-on-one and group conversation combined, in one single chronological order, would require comparing message order across different conversations directly, which local per-conversation IDs cannot support without an additional global timestamp or sequence to fall back on.
