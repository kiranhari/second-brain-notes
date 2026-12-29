---
title: "Chapter 8 - Distributed Email Service"
source: "System Design Interview, Volume 2"
author: "Alex Xu, Sahn Lam"
chapter: 8
tags: [system-design, sources/system-design-interview-vol2, chapter/8, storage, nosql, search]
status: complete
---

> [!cite] Source
> Alex Xu & Sahn Lam, *System Design Interview: An Insider's Guide, Volume 2*, Chapter 8: "Design a Distributed Email Service," pages 296–322.

## One-line takeaway
Design a Gmail/Outlook-scale email service around a custom-built, highly denormalized NoSQL metadata store (never relational, never a general blob store) partitioned by `user_id`, with attachments in S3, Elasticsearch or a custom LSM-tree-based index for search, and separate decoupled send/receive pipelines built on message queues — because email's real engineering challenge isn't throughput, it's petabyte-scale per-user storage plus the notoriously hard, reputation-driven problem of actually getting mail delivered instead of spam-filtered.

## Why this matters
Email is the book's purest "storage-bound, not compute-bound" system: the back-of-the-envelope numbers (730 PB/year of metadata, 1,460 PB/year of attachments) dwarf anything in earlier chapters, and almost every design decision traces back to minimizing disk I/O and storage cost at that scale. It's also the chapter most grounded in **legacy protocol history** (SMTP/POP/IMAP, MX records, Maildir) — a reminder that real systems often must interoperate with decades-old standards that were never designed for today's scale, a constraint most of this book's other chapters don't have to deal with. And "email deliverability" (spam reputation, IP warm-up, SPF/DKIM/DMARC) is a genuinely distinct, non-technical-in-the-usual-sense problem most system design material never covers at all.

## Direct quotes
> "It is easy to set up a mail server and start sending emails. The hard part is to get emails actually delivered to a user's inbox."

> "At the Gmail or Outlook scale, the database system is usually custom-made to reduce input/output operations per second (IOPS), as this can easily become a major constraint in the system."

> "Data recency impacts data usage. Users usually only read the most recent emails. 82% of read queries are for data younger than 16 days."

## The chapter in full

### Step 1 — Requirements

**Scope, established via Q&A:** 1 billion users. Authentication explicitly out of scope. In-scope features: send/receive emails, fetch all emails, filter by read/unread, search by subject/sender/body, anti-spam/anti-virus. Client-server communication is simplified to **HTTP** for this interview (acknowledging that real clients traditionally use SMTP/POP/IMAP/vendor protocols). Attachments are supported.

**Non-functional requirements:**
- **Reliability** — no email data loss.
- **Availability** — replicated across nodes; continues functioning under partial failure.
- **Scalability** — performance shouldn't degrade as users/emails grow.
- **Flexibility/extensibility** — traditional protocols (POP/IMAP) are too limited for modern features, motivating custom protocols/APIs.

**Back-of-the-envelope (the chapter's real headline numbers):**
- 1B users × 10 sent emails/day → **~100,000 QPS for sending**.
- 1B users × 40 received emails/day × 50KB metadata × 365 days → **~730 PB/year** just for metadata.
- 20% of emails have an attachment, average 500KB → **~1,460 PB/year** for attachments.
This single calculation is the chapter's thesis statement: email is fundamentally a **storage-heavy** application, and a distributed storage strategy is non-negotiable before any other design choice is made.

### Step 2 — High-level design

**Email knowledge 101 (legacy context):**
- **SMTP** — the standard protocol for server-to-server email transfer.
- **POP** — downloads and deletes email from the server (single-device access only); simple but loses multi-device access.
- **IMAP** — leaves email on the server, downloads headers first and bodies on demand, supports multi-device access; the most widely used individual-account protocol, and better suited to slow connections.
- **HTTPS** — not a mail protocol per se, but commonly used for webmail (e.g., Outlook's ActiveSync over HTTPS for mobile).
- **DNS / MX records** — resolve a domain's mail server with priority ordering; sending servers try the lowest-priority (most preferred) MX record first, falling back to higher-priority-number alternates on failure.
- **Attachments** — Base64-encoded, size-limited (20–25MB typically), carried via the **MIME** specification.

**Traditional (single-server) mail flow**, Alice → Bob: Alice's Outlook client sends to the Outlook server via SMTP → Outlook server resolves Bob's domain via DNS/MX and relays to Gmail's server via SMTP → Gmail stores the mail and makes it available → Bob's client fetches it via IMAP/POP. **Traditional storage** used filesystem directories (e.g., **Maildir**, one file per email, per-user directories) — this worked at small scale but disk I/O becomes a bottleneck at volume, and local-disk storage doesn't meet modern availability/reliability requirements (a damaged disk or downed server is a hard failure, not a tolerated one).

**Email APIs (webmail, over HTTP):** `POST /v1/messages` (send), `GET /v1/folders` (list folders — default set per RFC 6154: All/Archive/Drafts/Flagged/Junk/Sent/Trash), `GET /v1/folders/{folder_id}/messages` (list messages in a folder, needing real pagination in production), `GET /v1/messages/{message_id}` (full message detail).

**Distributed mail server components:**
- **Webmail** — browser client.
- **Web servers** — public-facing request/response: login, profile, and all the API calls above.
- **Real-time servers** — stateful, persistent-connection servers pushing new mail to online clients; WebSocket preferred, long-polling as a browser-compatibility fallback. (Apache James's JMAP-over-WebSocket is cited as a real-world example.)
- **Metadata database** — stores subject/body/from/to etc. (database choice is the deep dive's centerpiece).
- **Attachment store** — **S3** (or equivalent object store), explicitly *not* Cassandra: Cassandra's blob type has a practical size limit far below its 2GB theoretical max (~1MB in practice), and large blobs defeat row-cache memory efficiency.
- **Distributed cache** — Redis, for the recently-loaded emails that get repeatedly re-fetched.
- **Search store** — a distributed document store using an **inverted index** for fast full-text search (deep dive detail).

**Email sending flow:** compose → load balancer (rate limiting) → web server validation (size limits; same-domain sender/recipient shortcut — if recipient's domain matches sender's, write directly to storage/cache/object store and skip the outgoing queue entirely) → outgoing queue (or error queue on validation failure) → SMTP outgoing workers pull from the queue, spam/virus-check, write to the sender's "Sent" folder, then relay to the recipient's mail server via SMTP. The queue decouples outgoing workers from web servers for independent scaling, and its depth is actively monitored — a growing queue signals either an unreachable recipient server (mitigated with **exponential backoff** retries) or simply too few consumers (scale out).

**Email receiving flow:** inbound mail hits an SMTP load balancer → SMTP servers (can bounce invalid mail immediately at the connection level) → oversized attachments go straight to the attachment store (S3) rather than through the queue → incoming email queue (decouples processing workers from SMTP servers, and buffers volume surges) → mail processing workers run spam/virus filtering → on success, write to storage/cache/object store → if the recipient is online, push via real-time (WebSocket) servers; if offline, the mail simply sits in storage until the client reconnects and pulls via the REST API.

### Step 3 — Deep dive

**Characteristics of email metadata that drive the database decision:**
- Headers are small and frequently accessed; bodies range widely in size but are read infrequently (usually once).
- Access is strictly per-user — no cross-user mailbox sharing, simplifying partitioning.
- **Recency dominates access patterns**: 82% of read queries target data under 16 days old.
- Reliability requirements are absolute — data loss is unacceptable.

**Why neither relational DBs nor plain object storage nor stock NoSQL quite fit:**
- **Relational** — great for building indexes and fast structured search, but optimized for small row sizes; emails routinely exceed 100KB with HTML, and `BLOB` columns, while technically supporting large data, don't support efficient search over unstructured blob content. MySQL/PostgreSQL are explicitly rejected.
- **Pure object storage (S3)** — fine as a backup tier, but doesn't naturally support read/unread marking, keyword search, or threading — the operational features an inbox actually needs.
- **Off-the-shelf NoSQL (Bigtable/Cassandra)** — Bigtable powers Gmail in reality but is proprietary and its internal search mechanism isn't public; Cassandra is plausible but the chapter notes no major email provider is known to use it.
- **The honest conclusion:** none of the standard off-the-shelf options is a clean fit at this scale, and real large providers build **custom databases**. In an interview setting, the practical move is to name the *required characteristics* of that custom store rather than invent a full database: single-digit-MB column values, strong consistency, designed to minimize disk I/O, highly available/fault-tolerant, and easy to incrementally back up.

**Data model (NoSQL, partition key = `user_id` throughout, so mailboxes are never shared across users — acceptable since sharing isn't a requirement here):**
- **Folders by user**: partition key `user_id` — all of a user's folders in one partition.
- **Emails by folder**: composite partition key `(user_id, folder_id)`, clustering key `email_id` (a `TIMEUUID`, so emails naturally sort chronologically within a partition) — this is what renders a sorted inbox view efficiently.
- **Emails by user** (`emails_by_user`): supports direct `SELECT * FROM emails_by_user WHERE email_id = 123`-style lookups and attachment retrieval via `(email_id, filename)`.
- **Read/unread via denormalization**: NoSQL databases generally only support queries on partition/clustering keys, and `is_read` is neither — so filtering `emails_by_folder` by `is_read` directly isn't efficiently queryable at this scale (doable by fetching-and-filtering client-side for a small service, but not at Gmail scale). The fix: **denormalize into two separate tables**, `read_emails` and `unread_emails`; marking a message read means deleting it from one table and inserting it into the other. This adds real application-code complexity but is standard NoSQL practice — a direct trade of write-side complexity for read-side query performance.
- **Conversation threading (bonus point)**: email headers carry `Message-Id`, `In-Reply-To` (parent message ID), and `References` (the full ancestor-ID list for the thread) — with all messages in a reply chain preloaded, a client can reconstruct the full conversation tree purely from these header fields (the classic **JWZ threading algorithm** approach, not elaborated in depth).

**Consistency trade-off.** Because correctness matters for email, the design deliberately keeps a **single primary per mailbox** rather than allowing multi-primary writes. During a failover, that mailbox is simply unavailable until failover completes — an explicit choice of **consistency over availability** (CAP) for the one slice of data (that mailbox) affected by the outage, rather than risking split-brain writes to the same inbox.

**Email deliverability** — the chapter's most distinctive section, because it's about *earning trust with other mail systems*, not a scaling problem at all:
- Over 50% of all email sent is spam, so a brand-new mail server starts with **zero reputation** and is, by default, likely to be treated as spam by receiving providers.
- **Dedicated IPs** — avoid shared/unknown-reputation IP ranges.
- **Classify by IP** — send marketing and transactional/important mail from different IPs, so a complaint-heavy marketing stream doesn't poison the reputation of critical mail.
- **IP warm-up** — gradually ramp sending volume on a new IP (2–6 weeks, per Amazon SES guidance) to build reputation with major providers (Office365, Gmail, Yahoo) before sending at full volume.
- **Ban spammers quickly** — before they damage the sending domain/IP's aggregate reputation.
- **Retries** — failed sends retry, with a dead-letter-style queue (and active monitoring) once retries are exhausted.
- **Feedback-loop processing** — separate queues for **hard bounces** (permanently invalid address), **soft bounces** (temporary failure, e.g., recipient server overloaded), and **complaints** (recipient clicked "report spam") — kept separate so each can be triaged and acted on independently.
- **Authentication (SPF/DKIM/DMARC)** — combats phishing/spoofing, which the chapter notes accounts for 93% of breaches per a cited Verizon report; these are the mechanisms that let a receiving server cryptographically/administratively verify a sender is who it claims to be.

**Search.** Email search differs sharply from general web search (Table 6 in the book): scope is one user's own mailbox (not the whole internet), results sort by user-relevant attributes (time, has-attachment, date-within, unread) rather than relevance ranking, and — critically — email search is **write-heavy, not read-heavy**: every send/receive/delete triggers reindexing, while an actual search query only runs when the user presses "search." Two options are compared:
- **Elasticsearch** — partition by `user_id` so a user's documents stay co-located; reindexing triggered asynchronously (via Kafka, decoupling "what changed" from "who reindexes it") rather than inline with the write path, since search results don't need to be returned synchronously from a send/receive/delete event. Pro: fast to integrate, and the index can always be rebuilt from the primary store if it's lost (no unique data lives only in Elasticsearch). Con: **two copies of data** to keep consistent (metadata store + Elasticsearch), plus the operational cost of running/maintaining a second system at scale.
- **Custom search engine**, built on a **Log-Structured Merge-tree (LSM tree)** — chosen because index-building is inherently write-heavy, and LSM trees (the same structure underlying Bigtable, Cassandra, RocksDB) optimize for sequential writes: new data lands in an in-memory level-0 buffer and is periodically merged down to disk levels as it fills. A further refinement: separate frequently-changing data (folder/label assignments) from rarely-changing data (the email body itself), so a folder-only update never has to touch or rewrite the email content. One engineering system, one copy of data, but significant custom engineering effort — this is explicitly framed as only justified at Gmail/Outlook scale, where a dedicated team can own it.

**Scalability/availability.** Because per-user data access is independent across users, most components scale horizontally without coordination. For availability, data is replicated across multiple data centers, with users routed to a nearby data center; during a network partition, users can still reach their mailbox via another data center (at the cost of the consistency trade-off noted above for the affected mailbox during failover).

## Core concepts

| Concept | What it is | Why it's here |
|---|---|---|
| SMTP / POP / IMAP | Legacy send / download-delete / leave-on-server-sync protocols | Historical constraint this design must coexist with or abstract over |
| MX record | DNS record resolving a domain's mail server, with priority ordering | How a sender finds where to deliver mail |
| Maildir | One-file-per-email, per-user directory storage | The traditional (and now insufficient) storage model |
| Attachment store (S3) | Object storage for attachments, not the metadata DB | Cassandra's blob limits make it a poor fit for attachments |
| Partition key = `user_id` | All per-user data co-located on one shard | Access patterns are strictly per-user; enables horizontal scale |
| `emails_by_folder` composite key | `(user_id, folder_id)` partition + `TIMEUUID` clustering key | Natural chronological inbox ordering |
| Denormalization (read/unread tables) | Separate `read_emails` / `unread_emails` tables | NoSQL can't filter on a non-key column efficiently |
| Single primary per mailbox | No multi-primary writes to one inbox | Consistency over availability trade-off during failover |
| Deliverability / sender reputation | IP warm-up, dedicated IPs, SPF/DKIM/DMARC, bounce handling | Getting delivered, not just sent, is the hard problem |
| Inverted index | Maps terms → documents containing them | The core structure behind full-text email search |
| LSM tree | Write-optimized, level-merging on-disk structure | Fits email search's write-heavy reindexing pattern |
| Elasticsearch vs. custom search | Two-systems-and-sync vs. one-system-more-engineering | Classic build-vs-buy trade-off at increasing scale |

## Explain it simply (Feynman)
Think of email like postal mail at true global scale. The post office (mail server) doesn't just need a big enough warehouse (storage) — it needs other post offices to actually trust its trucks when they show up at the border (deliverability/reputation), or your letters get thrown straight in the trash (spam folder) no matter how well-written they are. And because almost nobody re-reads old letters, but everybody constantly checks what just arrived, the system is built around "make the newest stuff lightning-fast, and don't worry as much about the archive." Search works differently too: it's not like searching the whole world's mail (Google), it's like searching only *your own* filing cabinet — so the system can afford to spend more effort keeping that one filing cabinet perfectly indexed in real time, since nobody else's filing cabinet is involved.

## First-principles breakdown
**Why is denormalization (separate read/unread tables) the "obviously correct" move here, when it clearly adds application complexity?** A NoSQL partition/clustering-key model is a direct physical commitment: data is only efficiently queryable along the exact axes it's organized by. `is_read` is a *value*, not a *location* — querying by it without denormalization would mean scanning an entire folder partition and filtering in application code, which is linear in mailbox size rather than in result size. Since recency dominates usage (82% of reads are recent) but read/unread status is checked constantly across a user's whole folder, the only way to make that query cheap is to physically pre-split the data along that exact axis ahead of time — i.e., pay a small, bounded cost on every write (an extra delete+insert) to buy an unbounded savings on every read. This is the same underlying principle as Chapter 1's geohash-prefix indexing or Chapter 6's star schema: **a query's cost is set at write time, by how the data is physically organized, not by how clever the read-time code is.**

**Why does "single primary per mailbox" trade availability for consistency, when most of this book's other systems lean the other way?** The determining factor is the *cost of an error*, not a fixed rule about databases. A monitoring system ([[Chapter 5 - Metrics Monitoring and Alerting System|Chapter 5]]) or a cache miss costs almost nothing if occasionally wrong or briefly unavailable. An email mailbox that accepts writes from two primaries during a partition risks genuinely **losing or duplicating a user's mail** — an unrecoverable correctness violation for a "reliability: never lose email" requirement. So the trade-off isn't about email specifically; it's the same underlying judgment every chapter in this book makes — CAP's choice should follow from what a wrong answer actually costs the user, and here a brief "your mailbox is temporarily unavailable" is a far smaller cost than "two conflicting, unreconcilable versions of your inbox now exist."

## Visual representation

### High-level design
![[Ch8-Fig5-HighLevelDesign.png]]

```mermaid
flowchart TB
    Web[Webmail Client] --> WS[Web Servers]
    Web <--> RT[Real-time Servers / WebSocket]
    WS --> MDB[(Metadata Database)]
    WS --> Cache[(Distributed Cache - Redis)]
    WS --> Attach[(Attachment Store - S3)]
    WS --> Search[(Search Store)]
    RT --> MDB
```

### Email sending flow
![[Ch8-Fig6-SendingFlow.png]]

```mermaid
flowchart LR
    U[User sends] --> LB[Load Balancer]
    LB --> WebS[Web Servers: validate]
    WebS -->|same domain| Direct[Write direct to storage/cache/S3]
    WebS -->|valid, cross-domain| OutQ[(Outgoing Queue)]
    WebS -->|invalid| ErrQ[(Error Queue)]
    OutQ --> Workers[SMTP Outgoing Workers: spam/virus check]
    Workers --> Sent[Write to Sent Folder]
    Workers --> Recipient[Relay to recipient mail server via SMTP]
```

### Email receiving flow
![[Ch8-Fig7-ReceivingFlow.png]]

```mermaid
flowchart LR
    In[Incoming SMTP] --> LB[SMTP Load Balancer]
    LB --> SMTPS[SMTP Servers: bounce invalid]
    SMTPS -->|large attachment| S3[(Attachment Store)]
    SMTPS --> InQ[(Incoming Email Queue)]
    InQ --> Proc[Mail Processing Workers: spam/virus filter]
    Proc --> Storage[(Storage/Cache/Object Store)]
    Proc -->|recipient online| RT[Real-time Servers]
    Proc -->|recipient offline| Wait[Wait in storage until client reconnects]
```

### Bounce/complaint feedback loop
![[Ch8-Fig8-FeedbackLoop.png]]

```mermaid
flowchart LR
    Event[Delivery attempt] --> HardQ[(Hard Bounce Queue)]
    Event --> SoftQ[(Soft Bounce Queue)]
    Event --> CompQ[(Complaint Queue)]
    HardQ --> Ban[Remove/flag invalid address]
    SoftQ --> Retry[Retry later with backoff]
    CompQ --> SpamCheck[Investigate sender reputation]
```

### Search via Elasticsearch
![[Ch8-Fig10-Elasticsearch.png]]

```mermaid
flowchart LR
    Write[Send/Receive/Delete event] --> Kafka[(Kafka)]
    Kafka --> Reindex[Reindexing Workers]
    Reindex --> ES[(Elasticsearch, partitioned by user_id)]
    Query[User search query] -->|synchronous| ES
```

### LSM tree for a custom search index
![[Ch8-Fig11-LSMTree.png]]

```mermaid
flowchart TB
    New[New email arrives] --> L0[Level 0: in-memory buffer]
    L0 -->|threshold reached| L1[Level 1: on-disk, merged]
    L1 -->|threshold reached| L2[Level 2: on-disk, merged]
```

## Worked example
Trace one email from Alice to Bob, both on the same provider, followed by a search:
1. Alice composes and hits send; the request passes through the load balancer and web servers.
2. Web servers validate (size, format) and check: is Bob's domain the same as Alice's? **Yes** (same provider) → the email is written directly to storage, cache, and the object store, skipping the outgoing queue entirely (the "same-domain shortcut").
3. The email lands in `emails_by_folder` under `(bob_user_id, inbox_folder_id)` with a fresh `TIMEUUID` as the clustering key, and in `unread_emails` (not yet `read_emails`) for Bob.
4. If Bob is currently online, the email is also pushed immediately via the real-time WebSocket server; if not, it just waits in storage.
5. A corresponding reindex event is pushed to Kafka, and a reindexing worker updates Bob's Elasticsearch documents (partitioned by `user_id`) asynchronously — Alice doesn't wait for this.
6. Bob opens his inbox: the client queries `unread_emails` for `(bob_user_id, inbox_folder_id)`, ordered by the `TIMEUUID` clustering key — an efficient, denormalized query, no application-side filtering needed.
7. Bob clicks the email, marking it read: the row is deleted from `unread_emails` and inserted into `read_emails`.
8. Later, Bob searches for a keyword. The search request goes synchronously to Elasticsearch, scoped to his own partition — fast, because it never has to search outside his own mailbox's documents.

## Real-world implementation guide
- A real implementation handling cross-provider delivery would need the full SMTP relay path (not the same-domain shortcut), including proper MX-record resolution, retry/backoff logic, and bounce-handling integration with the sending provider's feedback-loop program — this is a substantial, separate subsystem from the "happy path" webmail flow this chapter focuses on.
- The "check attachment existence before saving" optimization mentioned in the wrap-up (dedup identical attachments sent to multiple recipients, e.g., in a group email) would, in practice, use a content hash (like a SHA-256 of the attachment bytes) as the dedup key in the object store, turning "store N copies" into "store 1 copy + N lightweight references."
- Production-grade deliverability work (IP warm-up schedules, SPF/DKIM/DMARC record management) is typically handled by a managed service (Amazon SES, SendGrid, Mailgun) rather than built from scratch, since it depends heavily on ongoing relationships and reputation data with receiving ISPs that a new entrant can't bootstrap alone.

## What the source doesn't tell you (community research)
- **Google's internal Gmail storage system** is believed to be built on Bigtable/Spanner-derived infrastructure, but the exact schema and search implementation are not public — the chapter is explicit about this uncertainty rather than guessing.
- **Apache James** (cited for JMAP-over-WebSocket) and the **JMAP protocol itself** (a modern, REST-ish replacement proposal for IMAP) are worth a look for anyone wanting to see how a real open-source mail server tackles the "legacy protocols are too limited" problem the chapter raises but doesn't solve in depth.
- **RocksDB** and **Cassandra**'s own documentation on LSM-tree compaction strategies (size-tiered vs. leveled compaction) go well beyond the chapter's simplified "level 0 buffer, merge down" description, and matter a lot for real write-amplification tuning.

## Deeper commentary
This chapter is the book's best illustration of a system where the *hardest* problem isn't a classic CS/distributed-systems problem at all — it's **reputation and trust with external parties you don't control** (ISPs deciding whether to trust your mail server). No amount of clever sharding or caching fixes deliverability; it requires patience (weeks of IP warm-up), process (separate bounce/complaint queues, fast spammer banning), and external relationships. It's a useful reminder, alongside Chapter 7's "sometimes the pragmatic non-purist choice is correct," that real system design problems sometimes have their hardest constraint sitting entirely outside the technical stack.

## In your own words
*(Use this space to restate, in your own words, why email search is fundamentally write-heavy rather than read-heavy, and how that shapes the Elasticsearch-vs-custom-search decision.)*

## Practical takeaways
- [ ] For any system with truly petabyte-scale storage, let the storage/IOPS constraint drive the database choice before anything else — don't default to "pick a familiar database and see if it fits."
- [ ] In NoSQL, if a query needs to filter on a non-key attribute at scale, denormalize into a dedicated table for that access pattern rather than fetching-and-filtering in application code.
- [ ] CAP trade-offs should be decided per-subsystem based on the actual cost of being wrong, not applied uniformly across an entire system.
- [ ] When a new sending identity has no reputation, plan for a deliberate warm-up period — treat deliverability as a multi-week process, not a configuration setting.
- [ ] Distinguish "search over your own narrow, write-heavy dataset" from "search over the whole world's data" — they call for different architectures (LSM-tree custom index vs. relevance-ranked search engine).

## Questions / things to decide for your own vault
- Still-open across the book: build a runnable `Examples/` artifact — this chapter's natural candidate is a small LSM-tree level-merge simulator, or a denormalized read/unread table demo.
- Worth a dedicated note comparing this chapter's partition-key-per-user NoSQL data model against Chapter 6's star-schema fact/dimension model, as two different denormalization strategies solving two different filtering problems?

## Practice
- [[Chapter 8 - Exercises]] / [[Chapter 8 - Exercises - Answers]]
- [[Chapter 8 - Quiz]] / [[Chapter 8 - Quiz - Answers]]
- [[Chapter 8 - First-Principles Assignments]] / [[Chapter 8 - First-Principles Assignments - Answers]]

## Video
- (Search: "distributed email service system design" / "how Gmail stores email at scale" for supplementary walkthroughs — none embedded here.)

## Sources
See [[System Design Interview Volume 2 - Links]] for all external links collected across chapters.

## Footnotes
Book's own numbered references for this chapter (as printed in the chapter's endnotes), mapped where identifiable:
1–2. Gmail/Outlook active user statistics
4. RFC 1939 (POP3)
5. ActiveSync
6. Email attachments / Base64
7. MIME
8. Conversation threading
9. RFC 6154 (IMAP special-use mailboxes)
10. Apache James
11. JMAP subprotocol for WebSocket
12. Cassandra limitations (blob size)
13. Inverted index
14. Exponential backoff
15. Email read-recency research (82%/16-day statistic)
16. IOPS
17. CQL UUID/TIMEUUID types
18. JWZ message-threading algorithm
19. Global spam volume (Statista)
20. Amazon SES — IP warm-up guidance
21. Verizon data breach investigation report (phishing/pretexting statistic)
22–24. SPF, DKIM, DMARC
25. Elasticsearch popularity ranking
26. Log-Structured Merge-tree (LSM)
27. Microsoft Exchange search architecture
28. GDPR
29. Legal intercept
30. Gmail security features

*(Exact citation text/URLs preserved in [[System Design Interview Volume 2 - Links]] rather than duplicated here.)*

## Claude's pick
The email-deliverability section is the standout — it's the rare system design topic where the hard part genuinely isn't architecture at all, and the chapter is honest about that rather than forcing a technical-sounding "solution" onto a fundamentally reputational, relationship-based problem.

## Related
- [[Chapter 6 - Aggregate Ad Click Events]] — another example of denormalization/pre-structuring data at write time to make a specific read cheap (star schema vs. read/unread tables).
- [[Chapter 7 - Hotel Reservation System]] — contrasting CAP trade-off reasoning: both chapters choose consistency over availability for a narrow, high-cost-of-error slice of data.
- [[System Design Interview Volume 2 - Cheat Sheet]]
