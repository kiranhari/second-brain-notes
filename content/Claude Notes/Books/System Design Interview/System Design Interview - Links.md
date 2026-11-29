---
title: "System Design Interview — Links"
tags: [book-notes, links, system-design]
---

# System Design Interview — external links

Every external link used across this book's notes, one running reference, updated as each chapter is finished. De-duplicated across chapters.

## Chapter 1: Scale From Zero to Millions of Users

- [Reading & Explaining System Design Interview (Alex Xu), Chapter 1, Study With Me](https://www.youtube.com/watch?v=WcjaCqXpttw) — the chapter's video
- [The Celebrity Problem: How One Viral Post Breaks Sharded Databases](https://towardsdev.com/the-celebrity-problem-how-one-viral-post-breaks-sharded-databases-and-how-rust-helped-prove-it-ade26571f140) — Aaron Philip, Towards Dev
- ["The Justin Bieber Problem": When Celebrities Break the Internet](https://medium.com/@koulvidhi2/the-justin-bieber-problem-when-celebrities-break-the-internet-and-how-engineers-fix-it-0350dee56295) — Vidhi Koul, Medium
- [Designing a Distributed Session Store: Why Sticky Sessions Break Under Load](https://www.josedacruz.com/2026/11/06/designing-a-distributed-session-store-why-sticky-sessions-break-under-load/) — José da Cruz
- [Redis for Session Management: The Right Way to Handle State at Scale](https://prasweb.com/redis-session-management-at-scale/)
- [Sticky Sessions, Session Affinity Trade-offs](https://adhdecode.com/networking/load-balancing/sticky-sessions/) — ADHDecode
- [Hypertext Transfer Protocol](https://en.wikipedia.org/wiki/Hypertext_Transfer_Protocol) — footnote 1
- [Should you go Beyond Relational Databases?](https://blog.teamtreehouse.com/should-you-go-beyond-relational-databases) — footnote 2
- [Replication](https://en.wikipedia.org/wiki/Replication_(computing)) — footnote 3
- [Multi-master replication](https://en.wikipedia.org/wiki/Multi-master_replication) — footnote 4
- [NDB Cluster Replication, Multi-Master and Circular Replication](https://dev.mysql.com/doc/refman/5.7/en/mysql-cluster-replication-multi-master.html) — footnote 5
- [Caching Strategies and How to Choose the Right One](https://codeahoy.com/2017/08/11/caching-strategies-and-how-to-choose-the-right-one/) — footnote 6
- [Single point of failure](https://en.wikipedia.org/wiki/Single_point_of_failure) — footnote 8
- [Amazon CloudFront Dynamic Content Delivery](https://aws.amazon.com/cloudfront/dynamic-content/) — footnote 9
- [Configure Sticky Sessions for Your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-sticky-sessions.html) — footnote 10
- [Active-Active for Multi-Regional Resiliency](https://netflixtechblog.com/active-active-for-multi-regional-resiliency-c47719f6685b) — footnote 11
- [Amazon EC2 High Memory Instances](https://aws.amazon.com/ec2/instance-types/high-memory/) — footnote 12
- [What it takes to run Stack Overflow](http://nickcraver.com/blog/2013/11/22/what-it-takes-to-run-stack-overflow) — footnote 13
- [What The Heck Are You Actually Using NoSQL For](http://highscalability.com/blog/2010/12/6/what-the-heck-are-you-actually-using-nosql-for.html) — footnote 14

## Chapter 2: Back-of-the-Envelope Estimation

- [Back-of-the-Envelope, Revisited](https://www.designgurus.io/course-play/advanced-system-design-fundamentals/doc/backoftheenvelope-revisited)
- [The calculation that makes System Design interviews feel scary, but should not](https://www.mhayk.com/2026/07/21/system-design-how-to-estimate-scale-without-panic/)
- [Do you really need to do back of the envelope calculations/estimates to succeed in System Design interviews?](https://www.teamblind.com/post/Do-you-really-need-to-do-back-of-the-envelope-calculationsestimates-to-succeed-in-System-Design-interviews-NezgkYY6) — Blind
- [The System Design Interview Trap in 2026: Why Engineers Fail and How to Succeed?](https://medium.com/@fahimulhaq/the-system-design-interview-trap-why-engineers-fail-and-how-to-succeed-a3984b16c35c) — Fahim ul Haq, Medium
- [J. Dean, "Google Pro Tip: Use Back-Of-The-Envelope-Calculations To Choose The Best Design"](http://highscalability.com/blog/2011/1/26/google-pro-tip-use-back-of-the-envelope-calculations-to-choo.html) — footnote 1
- [System design primer](https://github.com/donnemartin/system-design-primer) — footnote 2
- [Latency Numbers Every Programmer Should Know](https://colin-scott.github.io/personal_website/research/interactive_latency.html) — footnote 3
- [Amazon Compute Service Level Agreement](https://aws.amazon.com/compute/sla/) — footnote 4
- [Compute Engine Service Level Agreement (SLA)](https://cloud.google.com/compute/sla) — footnote 5
- [SLA summary for Azure services](https://azure.microsoft.com/en-us/support/legal/sla/summary/) — footnote 6

## Chapter 3: A Framework for System Design Interviews

- [The Four-Step System Design Interview Framework: Worked Examples and Methodology](https://www.designgurus.io/system-design-interview/framework)
- [System Design Interviews Changed in 2026. Here's the New Playbook.](https://designgurus.substack.com/p/system-design-interviews-changed)
- [Ultimate System Design Interview Guide for 2026](https://medium.com/@fahimulhaq/ultimate-system-design-interview-guide-for-2025-c5dfa0ca6557) — Fahim ul Haq, Medium

## Chapter 4: Design a Rate Limiter

- [Rate Limiter System Design: Token Bucket, Leaky Bucket, Scaling](https://www.youtube.com/watch?v=YXkOdWBwqaA) — video
- [Rate-limiting algorithms compared: token bucket, leaky bucket, sliding window, and fixed window](https://blog.arcjet.com/rate-limiting-algorithms-token-bucket-vs-sliding-window-vs-fixed-window/) — Arcjet
- [From Token Bucket to Sliding Window: Pick the Perfect Rate Limiting Algorithm](https://api7.ai/blog/rate-limiting-guide-algorithms-best-practices) — API7.ai
- [Token Bucket vs. Sliding Window: Building Rate Limiters That Actually Hold Under Load](https://dev.to/darshilsomani019/token-bucket-vs-sliding-window-building-rate-limiters-that-actually-hold-under-load-4h7i) — DEV Community
- [Rate-limiting strategies and techniques](https://cloud.google.com/solutions/rate-limiting-strategies-techniques) — footnote 1
- [Twitter rate limits](https://developer.twitter.com/en/docs/basics/rate-limits) — footnote 2
- [Google docs usage limits](https://developers.google.com/docs/api/limits) — footnote 3
- [IBM microservices](https://www.ibm.com/cloud/learn/microservices) — footnote 4
- [Throttle API requests for better throughput](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-request-throttling.html) — footnote 5
- [Stripe rate limiters](https://stripe.com/blog/rate-limiters) — footnote 6
- [Shopify REST Admin API rate limits](https://help.shopify.com/en/api/reference/rest-admin-api-rate-limits) — footnote 7
- [Better Rate Limiting With Redis Sorted Sets](https://engineering.classdojo.com/blog/2015/02/06/rolling-rate-limiter/) — footnote 8
- [System Design, Rate limiter and Data modelling](https://medium.com/@saisandeepmopuri/system-design-rate-limiter-and-data-modelling-9304b0d18250) — footnote 9
- [How we built rate limiting capable of scaling to millions of domains](https://blog.cloudflare.com/counting-things-a-lot-of-different-things/) — footnote 10
- [Redis website](https://redis.io/) — footnote 11
- [Lyft rate limiting](https://github.com/lyft/ratelimit) — footnote 12
- [Scaling your API with rate limiters](https://gist.github.com/ptarjan/e38f45f2dfe601419ca3af937fff574d#request-rate-limiter) — footnote 13
- [What is edge computing](https://www.cloudflare.com/learning/serverless/glossary/what-is-edge-computing/) — footnote 14
- [Rate Limit Requests with Iptables](https://blog.programster.org/rate-limit-requests-with-iptables) — footnote 15
- [OSI model](https://en.wikipedia.org/wiki/OSI_model#Layer_architecture) — footnote 16

## Chapter 5: Design Consistent Hashing

- [Consistent Hashing | Algorithms You Should Know #1](https://www.youtube.com/watch?v=UF9Iqmg94tk) — video
- [Consistent Hashing Algorithms: Jump Hash vs Ring Hash vs Rendezvous Hash](https://umitunal.net/2025/09/consistent-hashing-algorithms-jump-hash-vs-ring-hash-vs-rendezvous-hash/) — Umit Unal
- [Consistent hashing: rendezvous hashing and jump consistent hash](https://saifhatem.substack.com/p/consistent-hashing-rendezvous-hashing) — Saif Hatem
- [Consistent hashing architecture, ring, virtual nodes, bounded loads, variants](https://aicassindra.com/blogs/algorithms/algo_consistent_hash.html) — Belgavi.AI Lab
- [Consistent hashing](https://en.wikipedia.org/wiki/Consistent_hashing) — footnote 1
- [Consistent Hashing](https://tom-e-white.com/2007/11/consistent-hashing.html) — footnote 2
- [Dynamo, Amazon's Highly Available Key-value Store](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) — footnote 3
- [Cassandra, A Decentralized Structured Storage System](http://www.cs.cornell.edu/Projects/ladis2009/papers/Lakshman-ladis2009.PDF) — footnote 4
- [How Discord Scaled Elixir to 5,000,000 Concurrent Users](https://blog.discord.com/scaling-elixir-f9b8e1e7c29b) — footnote 5
- [CS168, The Modern Algorithmic Toolbox, Lecture 1](http://theory.stanford.edu/~tim/s16/l/l1.pdf) — footnote 6
- [Maglev, A Fast and Reliable Software Network Load Balancer](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/44824.pdf) — footnote 7

## Chapter 6: Design a Key-Value Store

- [System Design Interview: Designing a Distributed Key-Value Store (Dynamo Style)](https://www.youtube.com/watch?v=j8iDY_RudJw) — video
- [Vector Clocks and Conflicting Data](https://devmahmud.github.io/distributed-systems-field-guide/docs/dynamo/vector-clocks-and-conflicting-data) — Distributed Systems Field Guide
- [Hybrid Logical Clocks vs Vector Clocks: Event Ordering for Distributed IoT](https://iotdigitaltwinplm.com/hybrid-logical-clocks-vector-clocks-event-ordering-distributed-iot-2026/)
- [Vector Clocks in Depth](https://aicassindra.com/blogs/distributed/dist_vector_clocks.html) — Belgavi.AI Lab
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — footnote 1
- [memcached](https://memcached.org/) — footnote 2
- [Redis](https://redis.io/) — footnote 3
- [Dynamo, Amazon's Highly Available Key-value Store](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) — footnote 4
- [Cassandra](https://cassandra.apache.org/) — footnote 5
- [Bigtable, A Distributed Storage System for Structured Data](https://static.googleusercontent.com/media/research.google.com/en//archive/bigtable-osdi06.pdf) — footnote 6
- [Merkle tree](https://en.wikipedia.org/wiki/Merkle_tree) — footnote 7
- [Cassandra architecture](https://cassandra.apache.org/doc/latest/architecture/) — footnote 8
- [SStable](https://www.igvita.com/2012/02/06/sstable-and-log-structured-storage-leveldb/) — footnote 9
- [Bloom filter](https://en.wikipedia.org/wiki/Bloom_filter) — footnote 10

## Chapter 7: Design a Unique ID Generator in Distributed Systems

- [Snowflake ID and Distributed ID Generation: Time-Ordered Unique IDs at Scale](https://codefarm.in/guides/system-design/04-core-algorithms/snowflake-distributed-id) — codefarm
- [UUIDv7 vs Snowflake ID vs ULID: Distributed IDs](https://iotdigitaltwinplm.com/distributed-id-generation-explained-snowflake-ids-vs-uuidv7-vs-ulid-vs-database-sequences-2026/)
- [Global ID Generation, Snowflake, ULID, KSUID](https://adhdecode.com/databases/real-world-incident-case-studies/global-id-generation-snowflake-ulid/) — ADHDecode
- [Universally unique identifier](https://en.wikipedia.org/wiki/Universally_unique_identifier) — footnote 1
- [Ticket Servers, Distributed Unique Primary Keys on the Cheap](https://code.flickr.net/2010/02/08/ticket-servers-distributed-unique-primary-keys-on-the-cheap/) — footnote 2
- [Announcing Snowflake](https://blog.twitter.com/engineering/en_us/a/2010/announcing-snowflake.html) — footnote 3
- [Network time protocol](https://en.wikipedia.org/wiki/Network_Time_Protocol) — footnote 4

## Chapter 8: Design a URL Shortener

- [URL Shortener Design, Why Auto-Increment Kills at Scale](https://thecodeforge.io/system-design/design-url-shortener/)
- [The URL Shortener System Design Lie: What Prep Guides Hand-Wave](https://dev.to/gvegacl/the-url-shortener-system-design-lie-what-prep-guides-hand-wave-and-what-production-actually-needs-1cka) — DEV Community
- [Hashing Strategies: Base62, Counters, and Collision Avoidance](https://wittycoder.in/courses/url-shortener/url-shortener-hashing) — Witty Coder
- [A RESTful Tutorial](https://www.restapitutorial.com/index.html) — footnote 1
- [Bloom filter](https://en.wikipedia.org/wiki/Bloom_filter) — footnote 2

## Chapter 9: Design a Web Crawler

- [JavaScript Crawling: Build One, Then Scale It](https://www.browserless.io/blog/javascript-crawling)
- [Rendering JavaScript at Scale Without a Browser Farm: An Architecture Walkthrough](https://dev.to/promptcloud_services/rendering-javascript-at-scale-without-a-browser-farm-an-architecture-walkthrough-4nn5) — DEV Community
- [Why AI Crawlers Are Breaking JavaScript SEO in 2026](https://aiinsightsnews.net/javascript-seo-ai-crawlers-2026/)
- [US Library of Congress](https://www.loc.gov/websites/) — footnote 1
- [EU Web Archive](http://data.europa.eu/webarchive) — footnote 2
- [Digimarc](https://www.digimarc.com/products/digimarc-services/piracy-intelligence) — footnote 3
- [Mercator, A scalable, extensible web crawler](http://infolab.stanford.edu/~olston/publications/crawling_survey.pdf) — footnote 4/5
- [Google Dynamic Rendering](https://developers.google.com/search/docs/guides/dynamic-rendering) — footnote 12

## Chapter 10: Design a Notification System

- [Design a Notification System | System Design Interview (Complete HLD Explained)](https://www.youtube.com/watch?v=ZEN59RT-1Xc) — video
- [Notification System Design Interview: Multi-Channel Delivery, Fanout, and Idempotency at Scale](https://www.systemdesign.academy/interview/design-notification-system)
- [Why Real-Time Notification Systems Break in Production](https://blog.damir-karimov.com/real-time-notification-systems-are-harder-than-most-teams-expect-and-how-to-build-them-right)
- [Designing a notification system that won't bury your OTP](https://www.techinterview.org/post/3233476887/designing-a-notification-system/)
- [Twilio SMS](https://www.twilio.com/sms) — footnote 1
- [Nexmo SMS](https://www.nexmo.com/products/sms) — footnote 2
- [Sendgrid](https://sendgrid.com/) — footnote 3
- [Mailchimp](https://mailchimp.com/) — footnote 4
- [You Cannot Have Exactly-Once Delivery](https://bravenewgeek.com/you-cannot-have-exactly-once-delivery/) — footnote 5
- [Security in Push Notifications](https://cloud.ibm.com/docs/services/mobilepush?topic=mobile-pushnotification-security-in-push-notifications) — footnote 6

## Chapter 11: Design a News Feed System

- [Fan-Out on Write vs Fan-Out on Read: How Twitter and Instagram Build News Feeds](https://codemia.io/blog/path/Re-evaluating-Fan-Out-on-Write-vs-Fan-Out-on-Read-Under-Celebrity-Traffic-Spikes-2025) — Codemia
- [News Feed Architecture: Fan-Out on Write vs Read, Hybrid Strategies and Feed Ranking](https://www.calibreos.com/learn/hld-news-feed) — CalibreOS
- [Designing a news feed and where fanout falls apart](https://www.techinterview.org/post/3233476400/designing-a-news-feed-where-fanout-falls-apart/)
- [How News Feed Works](https://www.facebook.com/help/327131014036297/) — footnote 1
- [Friend of Friend recommendations with Neo4j and SQL Server](http://geekswithblogs.net/brendonpage/archive/2015/10/26/friend-of-friend-recommendations-with-neo4j.aspx) — footnote 2

## Chapter 12: Design a Chat System

- [Design Slack, Fixing WebSocket Fanout Amplification](https://thecodeforge.io/system-design/design-slack/) — TheCodeForge
- [Designing a Real-Time Chat System at Scale](https://dev.to/damir-karimov/designing-a-real-time-chat-system-at-scale-53k7) — DEV Community
- [How to Build a Chat or Messaging App, Architecture, WebSockets and Scaling](https://getstream.io/blog/build-chat-messaging-app/) — GetStream
- [Erlang at Facebook](https://www.erlang-factory.com/upload/presentations/31/EugeneLetuchy-ErlangatFacebook.pdf) — footnote 1
- [Messenger and WhatsApp process 60 billion messages a day](https://www.theverge.com/2016/4/12/11415198/facebook-messenger-whatsapp-number-messages-vs-sms-f8-2016) — footnote 2
- [Long tail](https://en.wikipedia.org/wiki/Long_tail) — footnote 3
- [The Underlying Technology of Messages](https://www.facebook.com/notes/facebook-engineering/the-underlying-technology-of-messages/454991608919/) — footnote 4
- [How Discord Stores Billions of Messages](https://blog.discordapp.com/how-discord-stores-billions-of-messages-7fa6ec7ee4c7) — footnote 5
- [Announcing Snowflake](https://blog.twitter.com/engineering/en_us/a/2010/announcing-snowflake.html) — footnote 6
- [Apache ZooKeeper](https://zookeeper.apache.org/) — footnote 7
- [From nothing, the evolution of WeChat background system](https://www.infoq.cn/article/the-road-of-the-growth-weixin-background) — footnote 8
- [End-to-end encryption](https://faq.whatsapp.com/en/android/28030015/) — footnote 9
- [Flannel, An Application-Level Edge Cache to Make Slack Scale](https://slack.engineering/flannel-an-application-level-edge-cache-to-make-slack-scale-b8a6400e2f6b) — footnote 10

## Chapter 13: Design a Search Autocomplete System

- [System Design: Search Autocomplete/Typeahead, Trie, Elasticsearch, Ranking, Debouncing, Personalization, Trending](https://www.techinterview.org/post/3233474192/system-design-search-autocomplete-typeahead-trie-elasticsearch-ranking-debouncing-personalization-trending-queries/)
- [Search Autocomplete System Design: Tries, Caching, and Sub-100ms Scale](https://singhajit.com/search-autocomplete-system-design/) — Ajit Singh
- [Design Search Autocomplete: Prefix Matching at Scale](https://sujeet.pro/articles/design-search-autocomplete) — Sujeet Jaiswal
- [The Life of a Typeahead Query](https://www.facebook.com/notes/facebook-engineering/the-life-of-a-typeahead-query/389105248919/) — footnote 1
- [How We Built Prefixy, A Scalable Prefix Search Service for Powering Autocomplete](https://medium.com/@prefixyteam/how-we-built-prefixy-a-scalable-prefix-search-service-for-powering-autocomplete-c20f98e2eff1) — footnote 2
- [Prefix Hash Tree, An Indexing Data Structure over Distributed Hash Tables](https://people.eecs.berkeley.edu/~sylvia/papers/pht.pdf) — footnote 3
- [MongoDB (Wikipedia)](https://en.wikipedia.org/wiki/MongoDB) — footnote 4
- [Unicode frequently asked questions](https://www.unicode.org/faq/basic_q.html) — footnote 5
- [Apache Hadoop](https://hadoop.apache.org/) — footnote 6
- [Spark Streaming](https://spark.apache.org/streaming/) — footnote 7
- [Apache Storm](https://storm.apache.org/) — footnote 8
- [Apache Kafka](https://kafka.apache.org/documentation/) — footnote 9

## Chapter 14: Design YouTube

- [AV1 Encoding in 2026: When It Cuts Your CDN Bill](https://www.forasoft.com/blog/article/av1-codec-production-streaming-2026) — Fora Soft
- [The Developer's Guide to Video Encoding for Streaming](https://www.mux.com/articles/video-encoding-for-streaming-developers-guide) — Mux
- [Video Transcoding Pipeline Design](https://sujeet.pro/articles/video-transcoding-pipeline) — Sujeet Jaiswal
- [YouTube by the numbers](https://www.omnicoreagency.com/youtube-statistics/) — footnote 1
- [SVE, Distributed Video Processing at Facebook Scale](https://www.cs.princeton.edu/~wlloyd/papers/sve-sosp17.pdf) — footnote 8
- [Content Popularity for Open Connect](https://netflixtechblog.com/content-popularity-for-open-connect-b86d56f613b) — footnote 13

## Chapter 15: Design Google Drive

- [Cloud Sync Conflicts and Scaling for Teams](https://sesamedisk.com/cloud-storage-synchronization-conflicts/) — Sesame Disk
- [Delta Sync and Merkle Trees](https://www.systemdesignsandbox.com/learn/delta-sync) — System Design Sandbox
- [File Storage System Design (Dropbox / Google Drive)](https://intervu.dev/blog/file-storage-dropbox-google-drive-system-design/)
- [Differential Synchronization](https://neil.fraser.name/writing/sync/) — footnote 4
- [How We've Scaled Dropbox](https://youtu.be/PE4gwstWhmc) — footnote 6
- [Amazon S3 Glacier](https://aws.amazon.com/glacier/faqs/) — footnote 11

## Related
- MOC: [[System Design Interview - MOC]]
- Cheat sheet: [[System Design Interview - Cheat Sheet]]
- Flashcards: [[System Design Interview - Flashcards]]
