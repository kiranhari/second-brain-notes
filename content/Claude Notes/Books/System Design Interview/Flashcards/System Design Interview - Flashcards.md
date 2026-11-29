---
title: "System Design Interview — Flashcards"
tags: [book-notes, flashcards, system-design]
---

# System Design Interview — flashcards

One running spaced-repetition deck for the whole book, written in [Obsidian Spaced Repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition) syntax. Install the community plugin (Settings → Community plugins → browse → "Spaced Repetition") to get automated daily scheduling; these cards are plain Markdown and are readable without the plugin too.

Cards are tagged per chapter with `#flashcards/system-design-interview/chN`, so the plugin can schedule each chapter's cards as its own deck.

## Chapter 1

#flashcards/system-design-interview/ch1

What does a load balancer remove from the web tier?::A single point of failure, by distributing traffic across multiple servers and rerouting around a failed one.

What is the read-through caching pattern?::On a cache miss, query the database, store the result in the cache, then return it.

What is the difference between a stateful and a stateless web server?::A stateful server holds a specific client's session data in its own memory; a stateless server reads session state from a shared store, so any server can serve any request.

What does sticky sessions do, and what is its main cost?::It routes a given client's requests to the same server every time; the cost is added overhead, harder scaling, and lost sessions if that server fails.

What is the "celebrity problem" in sharding, also called?::The hotspot key problem — excessive load concentrated on one shard because of a small number of disproportionately popular rows.

What is the single most important decision when implementing sharding, per the book?::The choice of sharding key (partition key), since it determines how evenly data and load are distributed.

Name the three new problems sharding introduces, per the book.::Resharding data, the celebrity/hotspot problem, and losing the ability to do cross-shard SQL joins.

What technique does the book flag as the standard fix for the resharding problem?::Consistent hashing (covered in full in Chapter 5).

What does a CDN serve, and from where?::Static content (images, CSS, JS, video), served from the edge server geographically closest to the requesting user.

Name the four considerations for running a CDN in production, per the book.::Cost, expiry tuning, fallback behavior on CDN outage, and invalidation (vendor API or object versioning).

What are the three benefits of master/slave database replication, per the book?::Better performance (parallel reads), reliability (data survives a disaster at one location), and high availability (another node serves data if one goes offline).

What happens when a database master goes offline, per the book's design?::A slave is promoted to become the new master; a data-recovery script may need to backfill any lag between the old master and the promoted slave.

What two distinct technical problems must a true multi-data-center setup solve?::Traffic redirection (routing users to the nearest healthy data center, via geoDNS) and data synchronization (keeping data consistent across regions).

What is the core value of a message queue between a producer and a consumer?::It lets the producer and consumer scale independently, and neither needs to be online at the same time as the other.

What is the difference between storage-balance and load-balance in sharding?::Storage-balance means each shard holds a similar amount of data; load-balance means each shard receives a similar amount of read/write traffic — a scheme can have one without the other.

## Chapter 2

#flashcards/system-design-interview/ch2

What is the primary purpose of back-of-the-envelope estimation, per the book?::To get a good feel for which designs will plausibly meet requirements, not to produce an exact figure.

What does the book say about precision during estimation?::Precision is not expected; round and approximate aggressively.

Why does the book insist on writing down assumptions?::A written assumption can be challenged or revisited, unlike a hidden one buried in unstated reasoning.

What is the book's rule of thumb for peak QPS?::Roughly double the average QPS.

What do the "nines" of availability represent?::Each additional nine is roughly a 10x reduction in allowed downtime, and a correspondingly harder engineering target.

What is the single most important filter for deciding whether to compute a number, per this chapter's first-principles section?::Whether a 10x-wrong answer would actually change the design decision; if not, the calculation is decoration.

Why does labeling units matter, writing "5 MB" not "5"?::A bare number is ambiguous and can hide a 1000x-scale error between KB and MB.

What is the chapter note's community-cited failure mode of estimation in real interviews?::"False precision", carrying exact-looking numbers through a calculation that started from a guess.

## Chapter 3

#flashcards/system-design-interview/ch3

What does the book say a system design interview actually simulates?::Two coworkers collaborating on an ambiguous problem toward a shared goal, not a trivia contest.

What is the "Jimmy" anti-pattern?::Answering fast without first understanding the actual requirements.

What should you do when an interviewer asks you to make your own assumption?::Write it down visibly and keep moving, rather than getting stuck.

What are the book's 4 steps, in order?::Understand the problem and establish scope; propose high-level design and get buy-in; design deep dive; wrap up.

What is the book's time budget for a 45-minute interview?::Step 1: 3-10 min, Step 2: 10-15 min, Step 3: 10-25 min, Step 4: 3-5 min.

Why is going deep on Facebook's EdgeRank internals a mistake during a news feed deep dive, per the book?::It doesn't demonstrate scalable-system-design ability and burns time needed elsewhere.

What must a candidate never say about their own design, per a direct quote from the book?::That it is perfect and nothing can be improved.

Why does this chapter note call depth calibration a "signal-to-noise problem," not a knowledge problem?::Because the issue with a wrong-but-correct detail is that it doesn't discriminate between a strong and weak designer, not that the candidate lacks knowledge.

## Chapter 4

#flashcards/system-design-interview/ch4

Why is client-side rate limiting unreliable, per the book?::Client requests can be forged, and you may not control the client's implementation.

What HTTP status code indicates a rate-limited request?::429 (too many requests).

What are token bucket's two parameters?::Bucket size (max tokens) and refill rate (tokens per second).

What is the fixed window counter's core weakness?::Traffic concentrated at a window boundary can let through up to double the allowed quota.

What does sliding window log store, and what does that cost?::Every individual request timestamp; very accurate but memory-heavy.

What is the sliding window counter's formula?::requests in rolling window = requests in current window + requests in previous window times overlap percentage.

What race condition can occur with a naive "read, check, write" counter update?::Two concurrent requests can both read the same stale value and both write back the same incorrect incremented result, undercounting the true total.

Why does the book reject locks as the fix for this race condition?::Locks would slow the system down meaningfully, conflicting with the low-latency requirement.

What does the book recommend instead of sticky sessions for multi-instance rate limiter synchronization?::A centralized data store (Redis) shared by every instance.

What is the difference between hard and soft rate limiting?::Hard never allows the threshold to be exceeded; soft tolerates a brief overage.

Per Cloudflare's own measurement cited in the book, how accurate is the sliding window counter at scale?::Only 0.003% of requests wrongly allowed or rate limited among 400 million requests.

## Chapter 5

#flashcards/system-design-interview/ch5

What problem does consistent hashing solve that plain modulo hashing (hash % N) does not?::Modulo hashing remaps nearly every key when N changes; consistent hashing only remaps keys in the affected arc of the ring.

What is the clockwise lookup rule?::To find a key's server, walk clockwise from the key's position on the ring until you reach the first server.

What are virtual nodes, and why do they exist?::Multiple ring positions representing one physical server; they fix uneven partition sizes and non-uniform key distribution by smoothing out random clustering.

Per the book's cited research, what standard deviation results from 100 vs. 200 virtual nodes per server?::About 10% at 100 virtual nodes, about 5% at 200.

Name two problems the basic (no-virtual-node) ring has.::Uneven partition sizes, and non-uniform key distribution (most keys landing on one server).

What is the main cost of adding more virtual nodes?::More memory to store virtual-node metadata per server.

Name three real-world systems the book cites as using consistent hashing.::Amazon's Dynamo, Apache Cassandra, and Discord (also Akamai's CDN and Google's Maglev).

How does consistent hashing help mitigate the celebrity/hotspot problem?::More even data distribution reduces the odds that several popular accounts land on the same shard by chance, but it does not guarantee even access load.

What is jump consistent hash's key limitation versus the ring?::It only supports adding/removing buckets at the end of a sequential range, not arbitrary removal.

What is rendezvous hashing's key cost at scale?::Lookup cost scales with node count, since it hashes the key against every node on every lookup.

## Chapter 6

#flashcards/system-design-interview/ch6

What does CAP theorem say, and why can't CA systems exist in practice?::A distributed system can guarantee at most 2 of consistency, availability, partition tolerance; CA is impossible because network partitions are unavoidable in real systems.

What does W=1 actually mean in the quorum model?::The write still goes to all N replicas; the coordinator just waits for only one acknowledgment before declaring success.

What is the formula for guaranteed strong consistency in a quorum system, and why does it work?::W + R > N; it guarantees any write quorum and any read quorum share at least one common replica.

What consistency model does the book recommend, and why?::Eventual consistency, following Dynamo and Cassandra, because strong consistency conflicts with high availability.

What is a vector clock's "sibling" relationship, and what does it mean?::Two versions where neither's counters dominate the other's across every server; it signals a genuine, unresolved conflict.

What is the main downside of vector clocks, per the book?::They push conflict-resolution complexity onto the client, and the counter list can grow unbounded, requiring truncation, which can make descendant checks inaccurate.

What is gossip protocol, and why is it preferred over all-to-all multicasting?::Nodes periodically share heartbeat state with random peers; it scales far better than all-to-all multicasting as cluster size grows.

What is hinted handoff?::A healthy neighboring server temporarily absorbs a down node's reads/writes, then hands the data back once that node recovers.

How does a Merkle tree make replica comparison efficient?::Compare root hashes first; only descend into mismatched subtrees, so resync cost is proportional to actual divergence, not total data size.

Describe the write path this chapter models on Cassandra.::Write to a commit log, then an in-memory cache; once the cache fills or hits a threshold, flush to an SSTable on disk.

Why is a Bloom filter useful in the read path?::It can rule out SSTables that definitely don't contain a key, with no false negatives, without scanning them.

What are CRDTs, and how do they relate to vector clocks?::Conflict-free replicated data types; for commutative data shapes (e.g. a shopping cart as set-union), they resolve conflicts automatically with no client-side reconciliation, unlike vector clocks.

## Chapter 7

#flashcards/system-design-interview/ch7

Why doesn't auto_increment work for a distributed ID generator?::A single DB server runs out of room, and coordinating increments across multiple databases with minimal delay is hard.

What are the four approaches this chapter evaluates?::Multi-master replication, UUID, ticket server, and Twitter snowflake.

What is the snowflake bit layout?::1 sign bit (always 0) plus 41 timestamp bits plus 5 datacenter ID bits plus 5 machine ID bits plus 12 sequence number bits.

How long until a snowflake ID's timestamp field overflows?::About 69 years from its chosen epoch.

How many IDs can one machine generate per millisecond under this layout?::4,096 (2^12 sequence values).

What problem does the book explicitly decline to solve, and why does it matter?::Clock synchronization across machines; snowflake's uniqueness guarantee depends on each machine's clock advancing monotonically.

How does snowflake achieve uniqueness differently from UUID?::UUID relies on randomness and a huge space, making collision improbable; snowflake relies on disjoint, structured bit ranges, making collision impossible by construction given its assumptions hold.

What real-world coordination problem does machine ID assignment reintroduce?::Dynamically created nodes (e.g. Kubernetes pods) still need a uniquely leased machine ID, commonly from ZooKeeper or etcd.

What do ULID and KSUID trade away to avoid needing a machine ID?::Snowflake's compact 64-bit size, in exchange for a roughly 128-bit identifier with no machine-ID coordination needed.

## Chapter 8

#flashcards/system-design-interview/ch8

What are the two requirements a URL-shortening hash function must satisfy?::Each longURL maps to one hashValue, and each hashValue maps back to its longURL.

Why does the book choose base62 conversion over hash-plus-collision-resolution?::Collisions become impossible by construction, since the underlying ID is already unique; no retry loop or Bloom filter is needed.

What determines the hashValue length of 7 characters?::The smallest n such that 62^n exceeds the 365-billion-URL, 10-year volume estimate (62^7 is about 3.5 trillion).

What is the key difference between a 301 and a 302 redirect for a URL shortener?::301 is cached by the browser (lower server load, less analytics); 302 is not cached (every click is observable, more server load).

Why does this chapter reuse Chapter 7's unique ID generator instead of building a new one?::Chapter 7 already solves global uniqueness in a distributed environment without added coordination; re-solving it would duplicate already-correct work.

What security concern does a sequential, counter-based ID create for a URL shortener?::Short codes become predictable/guessable, letting someone enumerate or scrape the entire mapping table by incrementing the code.

## Chapter 9

#flashcards/system-design-interview/ch9

Why is DFS a poor traversal strategy for a web crawler?::Its depth can run arbitrarily deep, a poor fit for the web's graph shape.

What two problems does plain BFS (a single FIFO queue) have for crawling?::It is impolite (floods one host when many links point back to the same site) and ignores page importance entirely.

What do front queues manage in the URL Frontier?::Priority, a Prioritizer scores URLs and routes them into queues by importance.

What do back queues manage in the URL Frontier?::Politeness, each queue holds URLs for exactly one host, so only one page at a time downloads per host.

Why are Content Seen? and URL Seen? two separate checks?::A URL is not a reliable proxy for unique content (different URLs can serve identical content), so deduplicating by content and by URL catch different problems.

What is a spider trap, and what is the practical fix?::A page engineered to send a crawler into an infinite loop (e.g. an endlessly repeating path); the practical fix is manual detection (abnormally high page count from one site) plus a custom filter, since no universal automatic method exists.

What chapter's technique does Chapter 9 reuse for distributing load across downloader servers?::Chapter 5's consistent hashing.

What does the chapter say about crawling JavaScript-heavy pages?::A crawler that only downloads and parses raw HTML cannot see JavaScript-generated links at all; this is named as an explicit, unresolved limitation.

## Chapter 10

#flashcards/system-design-interview/ch10

What three notification formats does this chapter cover?::Mobile push notification, SMS message, and email.

Why does the book assign each notification type its own message queue?::So an outage in one third-party service does not affect delivery through other channels (failure isolation).

What does the book say about exactly-once delivery?::It is not achievable in a distributed system; duplicates can occur, so the system should dedupe rather than assume exactly-once.

What is the book's dedupe mechanism?::Check whether a notification event's ID has already been seen; if so, discard it as a duplicate, otherwise send it.

What does the notification_setting table track?::user_id, channel (push/email/SMS), and an opt_in boolean, checked before every send.

Why should settings be checked before publishing to the queue, not after?::Checking first avoids wasting queue capacity and worker time on a notification that will ultimately be dropped anyway.

What authenticates push notification API requests on iOS and Android?::An appKey/appSecret pair.

What should happen when a third-party delivery attempt fails?::The event returns to the queue for a bounded number of retries; persistent failure alerts the engineering team instead of retrying forever.

## Chapter 11

#flashcards/system-design-interview/ch11

What does the news feed cache store, per the book?::Only post_id/user_id pairs, never full post or user objects.

What is fanout on write (push)?::Pre-computing a feed entry into every friend's cache at the moment a post is published.

What is fanout on read (pull)?::Assembling a feed on demand, at read time, rather than pre-computing it.

What is the "hotkey problem" in news feed design, more precisely?::A write-amplification problem: one post from a huge-follower account triggers a number of downstream writes proportional to follower count.

What does the book's hybrid fanout model do?::Use push for most users (fast reads), and pull for celebrities/huge-follower accounts (to avoid write amplification).

Where does mute/privacy filtering happen in the fanout service, and why there?::Inside the fanout service, at write time, so the check runs once per post, not once per read.

Why store only IDs, not full objects, in the news feed cache?::It decouples "what belongs in this feed" from "what that content currently looks like," so an edit only requires updating one canonical object, not every feed referencing it.

What does consistent hashing (Chapter 5) help with here, and what does it NOT fix?::It helps distribute the resulting read/write load more evenly; it does not reduce the write amplification itself, only switching to pull does that.

Name the five cache layers in this chapter's cache architecture.::News Feed, Content, Social Graph, Action, Counters.

## Chapter 12

#flashcards/system-design-interview/ch12

Why is WebSocket chosen over long polling for a chat system?::It is persistent and bidirectional, avoiding long polling's server-mismatch, disconnect-detection, and inefficiency problems in one mechanism.

What is the one stateful component in this chapter's architecture?::The chat service itself, since each client holds a persistent connection to one specific server.

Why does the book recommend a key-value store for chat history?::Horizontal scalability, very low read/write latency, and poor long-tail performance of relational indexes at this volume.

Why is a local, per-conversation message ID preferred over a global snowflake ID (Chapter 7) here?::Nothing in the system compares message order across unrelated conversations, so a global guarantee would solve a stronger problem than necessary.

How does the heartbeat mechanism decide online vs. offline status?::If a heartbeat arrives within a defined timeout window (30s in the book's example), the user counts as online; otherwise offline, absorbing brief disconnects without flickering.

Why is a literal single-server chat design a red flag, even if the memory math works out?::Single point of failure, among other factors, regardless of whether connection memory theoretically fits on one box.

What breaks the book's small-group "copy to every inbox" chat design at scale?::Copying a full message into every member's inbox becomes prohibitively expensive once group size gets very large.

What breaks the book's publish-subscribe presence fanout design at scale?::A status change in a very large group (100,000+ members) would naively generate one event per member, an overwhelming volume from a single status change.

## Chapter 13

#flashcards/system-design-interview/ch13

What is the basic top-k trie algorithm's time complexity, and what do p and c stand for?::O(p) + O(c) + O(c log c), where p is prefix length and c is the number of children (candidate completions) at the prefix node.

What are the book's two optimizations that reduce trie lookup to O(1)?::Capping maximum prefix length (fixes the O(p) term), and caching the top-k queries directly at every node (fixes the O(c) and O(c log c) terms).

Why is caching top-k at every node described as "trading space for time"?::It uses significantly more memory, storing redundant top-k lists at every node, in exchange for eliminating subtree traversal and sorting at query time.

Why can't this chapter's trie design support real-time trending queries?::The trie is rebuilt and swapped in on a schedule (weekly in the book's example); a sudden spike won't be reflected until the next scheduled rebuild runs.

What two storage options does the book name for the Trie DB?::A document store (e.g. MongoDB, storing a serialized snapshot) or a key-value store (reusing Chapter 6's design, prefix as key, node data as value).

Why is updating a single trie node's frequency directly discouraged?::It requires cascading the update up through every ancestor to the root, since ancestors cache their descendants' top queries, making it slow except for small tries.

Why does naive first-letter sharding of the trie produce unbalanced shards?::Letter frequency in real queries is highly uneven (e.g. far more queries start with "c" than "x"), so equal alphabet ranges don't mean equal data or load.

What is the fix for unbalanced letter-based sharding?::A shard map manager that groups letters into shards based on actual historical query-volume data, not assumed-equal letter ranges.

## Chapter 14

#flashcards/system-design-interview/ch14

What are the two parts most video encoding formats split into?::Container (holds video/audio/metadata, e.g. .mp4) and codec (compression algorithm, e.g. H.264).

Why does the book use a DAG model for video transcoding instead of one fixed pipeline?::Different creators need different processing (watermarks, custom thumbnails, varying quality), and a DAG supports that variability while staying parallel.

What does GOP stand for, and what is it?::Group of Pictures, an independently playable video chunk, usually a few seconds long.

Name the resource manager's three queues.::Task queue (pending tasks), worker queue (worker utilization), running queue (current task-to-worker bindings).

What single data fact drives this chapter's CDN cost-saving optimizations?::Video popularity follows a long-tail distribution, a few videos get most views, most get very few.

What is a pre-signed upload URL used for?::Granting a client temporary, scoped permission to upload directly to the correct storage location.

Why does live streaming need different error handling than on-demand video, per the book?::Any error-recovery step that takes too long is unacceptable for a live broadcast, since the audience watches in real time.

What are the four cost-saving optimizations this chapter names?::Serve only popular videos from CDN; encode unpopular content on demand; skip global distribution for regionally-popular content; build an owned CDN at the largest scale.

## Chapter 15

#flashcards/system-design-interview/ch15

What does block-level storage enable that whole-file storage cannot?::Delta sync (only re-uploading changed blocks) and deduplication (detecting identical content via hash).

Why does this chapter choose a relational database for metadata, against the book's usual NoSQL lean?::Strong consistency is a hard requirement here, and relational databases provide it natively via ACID; NoSQL would require rebuilding that guarantee by hand.

What is the chapter's sync-conflict resolution rule?::Whichever update is processed first wins; the other is shown both versions and must choose how to reconcile.

Why does this chapter use long polling instead of WebSocket for notifications?::Communication is one-directional (server to client only) and infrequent, unlike a chat app's bidirectional, bursty traffic.

Name the three storage-saving techniques for file version history.::Deduplicate identical blocks, cap or recency-weight version retention, move cold (inactive) data to cheaper storage.

What is the first real wall the single-server design hits, per the book's narrative?::Storage fills up, prompting sharding by user_id, which then exposes a data-loss risk if a single storage server fails.

What explicit boundary does this chapter draw around its own conflict-resolution rule?::It does not work for real-time collaborative editing (e.g. Google Docs), which needs operational transformation or CRDTs instead.
