---
tags: [book-notes, kafka, first-principles, answers]
---

# Chapter 3 — First-Principles Assignments — Answers

Related note: [[Chapter 3 - Kafka clients and message production]] · Questions: [[Chapter 3 - First-Principles Assignments]]

## Assignment 1 — `acks=all`
1. **Restate**: the producer waits until enough copies of a message exist across brokers that one broker dying won't lose it.
2. **Assumption**: that "enough copies" (the in-sync replica set) is more than one. If `min.insync.replicas=1`, "enough" can mean just the leader, and the assumption of redundancy silently fails.
3. **Ground truths required**: (a) at least two independently-failing physical brokers must actually hold the data before ack; (b) those brokers must not share a single point of failure (same rack/power/disk); (c) "in-sync" bookkeeping (based on `replica.lag.time.max.ms`) must reflect genuine data presence, not just recent heartbeat liveness.
4. **Rebuild**: durability isn't one setting, it's an agreement between three dials — how many copies exist (`replication.factor`), how many of those must be caught-up before you're told "done" (`min.insync.replicas`), and whether the producer even asks to wait for that (`acks`). Set any one of them weakly and the strongest-sounding setting of the other two doesn't save you.
5. **Boundary**: correlated failure — if all in-sync replicas happen to sit in the same rack/datacenter and that rack loses power simultaneously, `acks=all` with even `min.insync.replicas=2` or 3 still loses the data, because the guarantee assumes independent failure, not correlated failure. This matters once you design for cross-AZ/cross-region durability.

## Assignment 2 — Key-based partitioning preserves ordering
1. **Restate**: sending messages with the same key to the same partition keeps their relative order intact for reads.
2. **Assumption**: that the partition count never changes while that key's history matters. If partitions are added later, previously-hashed keys can remap to different partition numbers, splitting one key's history across two partitions going forward.
3. **Ground truths required**: (a) Kafka's hash function is deterministic for a given key and partition count; (b) a single partition is read by, at most, one consumer thread at a time within a consumer group (chapter 4's content) — ordering preserved on write is only useful if it's also preserved on read; (c) the partition count is stable for the lifetime that ordering matters.
4. **Rebuild**: ordering isn't magic — it's just "same input, same bucket, and buckets are read one-at-a-time." The moment either half of that breaks (bucket count changes, or something reads a bucket with more than one reader concurrently), the ordering promise breaks with it.
5. **Boundary**: adding partitions to an existing topic. Because the hash-to-partition mapping depends on partition count, growing a topic from, say, 6 to 12 partitions silently reshuffles where future messages for existing keys land, breaking continuity of ordering across the repartition event even though nothing else about the producer config changed.

## Assignment 3 — Large `retries` means indefinite retry
1. **Restate**: a huge retry counter sounds like "never give up," but it's actually just a very loose upper bound on attempt count, not on time.
2. **Assumption**: that something else is bounding how long those retries are allowed to take. If `delivery.timeout.ms` is also set unreasonably high (or the operator assumes `retries` alone governs behavior), the producer really could hang for a very long time — but that's a *configuration* choice, not a Kafka guarantee of indefinite patience.
3. **Ground truths required**: (a) each retry attempt still consumes real wall-clock time (network round trip + broker processing); (b) `delivery.timeout.ms` is the property that actually caps total elapsed time across all retries; (c) application-level callers (HTTP requests, upstream services) have their own patience limits that don't care about Kafka's internal retry counter.
4. **Rebuild**: "max retries = 2 billion" isn't a promise, it's a non-constraint — the real behavior is entirely determined by the *time* bound (`delivery.timeout.ms`), and the retry count is just along for the ride underneath that.
5. **Boundary**: a sustained partial outage (e.g., one broker flapping) where each retry attempt itself takes close to `request.timeout.ms`. In that scenario, `delivery.timeout.ms` will be exhausted and the producer will give up and throw, long before anywhere near 2 billion retries are attempted — the retry *count* was never the limiting factor.

## Assignment 4 — Idempotent producers deliver exactly once, in order, no duplicates
1. **Restate**: turning on one setting removes the risk of accidental duplicate or out-of-order messages caused by network retries.
2. **Assumption**: that `acks=all` and a bounded `max.in.flight.requests.per.connection` (≤5 in modern Kafka) are also correctly configured alongside idempotence — the guarantee is a *package deal*, not a property of `enable.idempotence=true` in isolation.
3. **Ground truths required**: (a) the broker can assign each producer a unique ID and sequence number per partition, so it can detect and silently discard an exact duplicate retry; (b) in-flight request ordering must be bounded so sequence numbers can be verified without unbounded reordering; (c) this all operates *per producer session* — it doesn't span producer restarts or multiple distinct producer instances writing the same logical data.
4. **Rebuild**: idempotence works because the broker, not the producer, is the one keeping score — it remembers "I already saw sequence #42 from this producer ID" and throws away the resend, so a retry caused by a lost ack can't create a duplicate. It only works within the scope the broker is actually tracking: one producer session, one partition.
5. **Boundary**: a producer process restart generates a new producer ID (unless transactional producers with a fixed `transactional.id` are used — a chapter 7 topic), so if an application-level retry resends a message from a *new* producer instance after a crash, idempotence as described here does not prevent that application-level duplicate — it only guards against network-level retries within one producer's live session.

## Assignment 5 — Listeners enable different security postures on one physical service
1. **Restate**: one Kafka process can expose different ports with different trust/security rules for different kinds of traffic.
2. **Assumption**: that the operator correctly maps security protocols to listener names (`listener.security.protocol.map`) and that no client can simply connect to the "wrong" port (e.g., a less-trusted external client reaching the plaintext `INTERBROKER` port if network-level access isn't also restricted).
3. **Ground truths required**: (a) network-level access control (firewalls, security groups) must independently prevent untrusted clients from even reaching the more trusted ports — the listener model itself doesn't stop a client from attempting a connection on the wrong port if nothing blocks it at the network layer; (b) each listener's declared security protocol must actually match what's enforced, not just labeled; (c) `advertised.listeners` must return addresses reachable and correct for the client that asked.
4. **Rebuild**: listeners are a labeling and routing mechanism inside Kafka's own process, not a substitute for actual network segmentation — Kafka trusts that if a connection arrived on the `INTERBROKER` port, it's broker-to-broker traffic, but nothing in the listener config itself stops an untrusted client from trying that port unless the network around it also enforces that boundary.
5. **Boundary**: a misconfigured firewall/security-group rule that exposes the `INTERBROKER` or `INTERNAL` port to the public internet. In that case, the listener model's security *intent* (plaintext only for trusted internal traffic) is completely undermined by an external network-layer failure the Kafka configuration itself has no power to prevent.
