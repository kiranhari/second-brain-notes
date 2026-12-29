---
title: "Chapter 5 — Metrics Monitoring and Alerting System"
book: "[[System Design Interview Volume 2 - MOC|System Design Interview, Volume 2]]"
chapter: 5
tags: [book-notes, system-design, observability, time-series, distributed-systems]
status: done
---

# Chapter 5 — Metrics Monitoring and Alerting System

> [!cite] Source reference
> *System Design Interview: An Insider's Guide, Volume 2* — Alex Xu & Sahn Lam. Chapter 5: "Metrics Monitoring and Alerting System," pages 185–214. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> A production-grade metrics system is less about inventing new architecture and more about correctly recognizing that metrics data is time-series data with a specific write-heavy/read-spiky access pattern — which should steer you toward a purpose-built time-series database and, in most real organizations, toward buying rather than building the alerting and visualization layers.

## Why this matters
This chapter directly reuses Chapter 4's message-queue vocabulary (Kafka as an optional ingestion buffer, partitioning strategies, push/pull debates echoing Chapter 1's pull-vs-push geospatial-indexing framing) while introducing the specific concerns of observability systems: time-series data modeling, cardinality management, downsampling/retention tiering, and the build-vs-buy question that recurs as an explicit, recommended default ("you probably shouldn't build this yourself") rather than a neutral tradeoff. The chapter's honesty about build-vs-buy is itself a transferable interview skill distinct from the technical content.

## Direct quotes from the source
> [!quote] On knowing your own scope before designing anything
> "A metrics monitoring and alerting system can mean many different things to different companies, so it is essential to nail down the exact requirements first with the interviewer. For example, you do not want to design a system that focuses on logs... if the interviewer has only infrastructure metrics in mind."

> [!quote] On why a general-purpose database is the wrong tool
> "A general-purpose database, in theory, could support time-series data, but it would require expert-level tuning to make it work at our scale... computing the moving average in a rolling time window requires complicated SQL that is difficult to read."

> [!quote] On the pull-vs-push debate having no universal winner
> "Pull vs push is a routine debate topic and there is no clear answer... Knowing the advantages and disadvantages of each approach is more important than picking a winner during an interview."

> [!quote] On the build-vs-buy conclusion
> "There are many industrial-scale alerting systems available off-the-shelf... In the real world, it is a tough call to justify building your own alerting system... A high-quality visualization system is hard to build. The argument for using an off-the-shelf system is very strong."

## The chapter in full (so you never need to go back to the source)

### Step 1 — Requirements
Clarifying questions establish: this is an **internal** system (not a SaaS competitor to Datadog/Splunk), scoped to **operational system metrics** only (CPU, memory, disk, requests/sec, server counts) — explicitly **not** business metrics, logs (ELK stack territory), or distributed tracing. Scale: 100M DAU, 1,000 server pools × 100 machines/pool × 100 metrics/machine ≈ **10 million metrics**. Retention is tiered: raw for 7 days → 1-minute resolution for 30 days → 1-hour resolution for 1 year total. Alert channels: email, phone, PagerDuty, webhooks.

**Non-functional requirements:** scalability (growing metrics/alert volume), low query latency for dashboards/alerts, reliability (missing a critical alert is a real failure, not a minor inconvenience), and flexibility to swap in new technology as the field evolves.

### Step 2 — High-level design

**Five core components**, true of essentially any monitoring system: **data collection** (gather from sources), **data transmission** (move collected data to the system), **data storage** (organize/persist), **alerting** (detect anomalies, notify), **visualization** (graphs/charts — humans spot patterns visually far better than from raw numbers).

**Data model — metrics are time series.** A time series is uniquely identified by a **metric name** plus an optional set of **labels/tags** (key:value pairs, e.g. `host:i631, env:prod`), with an array of (value, timestamp) pairs. The **line protocol** format (`metric_name tags timestamp value`) is a common ingestion format across Prometheus, OpenTSDB, and similar systems — a single line like `CPU.load host=webserver01,region=us-west 1613707265 50` is the atomic unit of this data model.

**Data access pattern — the key design constraint.** Write load is **heavy and constant** (10M metrics/day, many at high frequency); read load is **spiky** (visualization and alerting both query on-demand, bursty by nature). This asymmetric profile — not raw volume alone — is what actually disqualifies a general-purpose database.

**Why not a general-purpose database (relational or NoSQL)?** A relational database *could* theoretically hold time-series data, but: (a) time-window aggregate queries (rolling averages) require convoluted SQL that's hard to write/read/maintain (the chapter shows a concrete multi-level nested SQL query for an exponential moving average, contrasted with a few lines of InfluxDB's Flux language for the same computation); (b) tag/label-based querying needs a dedicated index per tag, which a general relational schema doesn't give you for free; (c) relational engines aren't tuned for this specific sustained-heavy-write profile without significant custom tuning. A general-purpose NoSQL store (Cassandra, Bigtable) *can* technically work, but doing so well requires deep internal-mechanics knowledge to design an effective schema — effort better spent adopting a database already purpose-built for this exact workload.

**Time-series databases, named.** OpenTSDB (built on Hadoop/HBase — adds real operational complexity), Twitter's MetricsDB, Amazon Timestream, and — per DB-Engines' popularity ranking at the time — **InfluxDB and Prometheus** as the two most prominent. Both lean on an in-memory cache plus on-disk storage and handle durability/performance well (the book cites an InfluxDB benchmark sustaining 250,000+ writes/sec on an 8-core/32GB server). The chapter is explicit that interview-level understanding doesn't require knowing a time-series database's internals — just recognizing *that* this class of tool exists and why it fits.

**Cardinality — the one label-design rule that matters.** A strong time-series database builds indexes on labels for fast by-label lookup, but this only stays performant if each label has **low cardinality** (a small set of distinct possible values) — overusing high-cardinality labels (e.g., a unique request ID as a label) defeats the indexing strategy these databases are built around.

**High-level architecture (Figure 6):** metrics sources (app servers, DBs, queues) → metrics collector (gathers and writes to storage) → time-series database → query service (a thin wrapper, possibly skippable if the time-series database's own query interface is good enough) → alerting system + visualization system, both consuming via the query layer.

### Step 3 — Deep dive

**Metrics collection: pull vs. push.** Explicitly framed as a debate with no universal winner, each side with real-world production examples.

- **Pull model (Prometheus is the canonical example).** Dedicated collectors periodically pull from a known `/metrics` HTTP endpoint on each monitored service. The naive approach (a static file of endpoints) doesn't scale operationally in an environment where servers come and go constantly — the fix is **service discovery** (etcd/ZooKeeper): services register themselves, and collectors are notified of endpoint-list changes rather than needing to poll for them manually. At scale, a single collector can't handle every server, so a **pool of collectors** is needed — and because multiple collectors could otherwise duplicate-pull the same source, the chapter proposes **consistent hashing** (echoing Chapter 1/2's hash-ring pattern) to deterministically assign each monitored server to exactly one collector.
- **Push model (Amazon CloudWatch, Graphite as examples).** A long-running **collection agent** on each monitored server pushes metrics periodically to a central collector, optionally **aggregating locally first** (e.g., pre-summing a counter) to cut data volume before it ever leaves the host. If the collector is temporarily overwhelmed, the agent can buffer locally and retry — but this buffering is risky in auto-scaling environments, since a server rotated out of service can take its buffered-but-unsent data with it, permanently. To avoid the collector itself becoming the bottleneck, it should sit behind a load balancer in its own auto-scaling cluster, scaling with its own CPU load.
- **The actual comparison (Table 3), condensed:** pull wins on debuggability (you can literally curl the `/metrics` endpoint yourself) and on health-check semantics (no response = clearly down, vs. push's ambiguous "no data received — network issue, or is it actually down?"); push wins for short-lived/batch jobs that don't live long enough to be pulled (though push gateways can patch this gap into a pull-based system) and for firewall/multi-datacenter situations where having every endpoint be pull-reachable is operationally painful; TCP (pull) vs. UDP (push) performance tradeoffs are debated but the chapter treats the TCP-connection-overhead counterargument as largely neutralizing push's latency edge; pull has a natural data-authenticity advantage (endpoints are pre-configured, so sources are known-good) while push requires extra whitelisting/auth to establish the same trust. **A large real organization typically needs both** — serverless environments, in particular, often have nothing available to install a push agent *on*, forcing a pull-compatible design regardless of preference.

**Scaling the transmission pipeline.** Whichever model is chosen, the collector cluster auto-scales to absorb load, but writing directly into the time-series database risks data loss if that database is ever unavailable. The fix: insert a **queue (Kafka)** between collection and storage, with stream processors (Storm/Flink/Spark) consuming from Kafka and writing into the time-series database. This buys: a reliable/scalable buffering layer, decoupling of collection from processing, and — critically — data retention *in Kafka itself* during any downstream database outage, rather than losing data outright. Kafka's own partitioning (from Chapter 4) is reused directly here: partition by metric name (so consumers naturally aggregate per-metric), optionally further by tags/labels, and optionally prioritize certain metric categories for faster processing.

**A named alternative to Kafka:** Facebook's **Gorilla** in-memory time-series database is explicitly cited as a real production system that achieves high write availability (even under partial network failure) *without* an intermediate queue — the chapter frames this as a legitimate, arguably equally-reliable alternative, not a lesser option, specifically to pre-empt an interviewer pushing back on "do you really need to operate a production Kafka cluster for this."

**Where aggregation can happen — three options, each with a real cost:**
- **Collection agent (client-side)** — only simple logic (e.g., summing a counter over a minute) before data leaves the host; limited expressiveness but cheapest.
- **Ingestion pipeline (stream processing, e.g., Flink)** — meaningfully reduces write volume (only aggregated results get persisted), but handling late-arriving events is a real challenge, and once raw data isn't stored, you permanently lose precision and query flexibility for that data.
- **Query side (at query time, over raw data)** — no data loss at all (raw data is preserved), but every query now computes its aggregate fresh against the full underlying dataset, which can be slower.

**Query service.** A thin, dedicated layer decoupling the time-series database from its consumers (visualization, alerting) — primarily valuable because it lets you swap the underlying database or the consuming systems independently later. An optional **cache layer** in front of the time-series database absorbs repeated/expensive queries. The chapter is candid that this entire layer may be unnecessary: most industrial visualization/alerting tools already have first-class plugins for popular time-series databases, which can make a custom query service (and its cache) redundant engineering effort.

**Why time-series databases use their own query language, not SQL.** The chapter contrasts a genuinely gnarly nested SQL query for an exponential moving average against the equivalent few lines of InfluxDB's Flux language — a concrete illustration of why purpose-built query languages exist for this domain rather than being needless reinvention.

**Storage layer — the 85%-recency property.** A cited Facebook research finding: **at least 85% of all queries hit data from the past 26 hours** — a time-series database that explicitly optimizes for fast access to recent data (keeping it hot, tiering older data more aggressively) directly exploits this access-pattern skew for a large real-world performance win.

**Space optimization, three techniques:**
1. **Encoding/compression** — e.g., delta-encoding timestamps: since consecutive samples often differ by a small, predictable interval (10 seconds needs only ~4 bits of delta vs. 32 bits for a full absolute timestamp), storing a base value plus small deltas dramatically shrinks storage, and this is typically built into a good time-series database rather than something you implement yourself.
2. **Downsampling** — converting high-resolution data to lower resolution over time per the retention tiers (7 days raw → 30 days at 1-minute → 1 year at 1-hour), concretely demonstrated by averaging 10-second-resolution samples up into 30-second buckets.
3. **Cold storage** — inactive, rarely-accessed data moved to much cheaper storage tiers.

The chapter's blunt storage-layer conclusion: **"we should probably use third-party visualization and alerting systems, instead of building our own."**

**Alert system (Figure 19), end to end:**
1. Alert rules are defined as config files (commonly YAML — the chapter shows a concrete Prometheus-style rule: alert if `up == 0` for more than 5 minutes, with a configured severity).
2. Rules are loaded into cache servers; the alert manager fetches them from there.
3. At a configured interval, the alert manager queries the query service per rule; a threshold violation creates an alert event. The alert manager is also responsible for **filtering, merging, and deduplicating** alerts (e.g., collapsing multiple alerts triggered within one instance into a single notification, rather than paging someone three times for the same underlying issue), **access control** (restricting who can manage alert configuration), and **retry** logic (guaranteeing at-least-once notification delivery by tracking alert state).
4. An **alert store** (a KV database like Cassandra) tracks each alert's lifecycle state — inactive, pending, firing, resolved — which is what makes reliable at-least-once notification delivery possible (the state machine, not the notification send itself, is the source of truth).
5. Eligible alerts are inserted into Kafka.
6. Alert consumers pull alert events from Kafka.
7. Consumers dispatch notifications to the configured channels (email, SMS, PagerDuty, HTTP webhook).

**Alert system and visualization — build vs. buy, stated directly.** The chapter explicitly recommends leaning toward off-the-shelf solutions for both: commercial/open-source alerting systems already integrate tightly with popular time-series databases and common notification channels, and a genuinely good visualization system (the chapter names Grafana specifically) is hard to build well from scratch. For a senior-level interview, the chapter's advice is to be ready to *justify* a build decision explicitly, rather than defaulting to "we'll build our own" without a stated reason.

### Step 4 — Wrap-up (the book's own summary)
Covered: data collection (pull vs. push), using Kafka to scale ingestion, choosing the right time-series database, downsampling to manage storage growth, and the build-vs-buy decision for alerting/visualization — converging on a final design that chains metrics sources → collectors → Kafka → stream processing → time-series database → query service → alerting/visualization.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Time series | A named, optionally-labeled sequence of (value, timestamp) pairs — the core data model for metrics |
| Line protocol | A common text ingestion format: `metric_name tags timestamp value` |
| Cardinality (of a label) | How many distinct values a label can take; must stay low for time-series database indexes to stay efficient |
| Pull model | Collectors periodically fetch from a known endpoint (e.g., Prometheus); easy to debug, clean health-check semantics |
| Push model | Agents on monitored hosts send data to a central collector (e.g., CloudWatch, Graphite); better for short-lived jobs and restrictive network setups |
| Service discovery (for pull) | etcd/ZooKeeper-based mechanism so collectors learn about new/removed endpoints without manual config |
| Consistent hashing (for collector assignment) | Assigns each monitored server to exactly one collector, avoiding duplicate pulls |
| Kafka as an ingestion buffer | Decouples collection from storage writes and prevents data loss if the time-series database goes down |
| 85%-recency property | Most queries hit data from the last ~26 hours — a key optimization target for time-series database design |
| Downsampling | Reducing resolution of older data (per retention tier) to control long-term storage growth |
| Alert state machine | inactive → pending → firing → resolved, tracked durably to guarantee at-least-once notification |
| Build vs. buy (alerting/visualization) | The chapter's explicit, stated-upfront recommendation to default toward buying for both |

## Explain it simply (the Feynman test)
Imagine a hospital that needs to constantly record every patient's vital signs (heart rate, temperature) and alert a nurse the instant something looks wrong. The vital-signs readings are "metrics" — each one is really just a name (whose heart rate), a timestamp, and a number. You could try to write these down in a regular filing-cabinet system (a general-purpose database), but filing cabinets are built for looking up "patient #4213's full chart," not for "give me the trend of everyone's heart rate over the last hour" — that second question is what this whole chapter is actually optimizing for, which is why a specialized "vitals chart" system (a time-series database) exists instead of a filing cabinet.

Getting the readings in the first place can work two ways: either a nurse walks around every few minutes and checks each patient's monitor (pull), or each patient's monitor automatically radios its reading to the nurses' station (push). Walking around is easy to verify ("I just checked, the monitor's screen is blank — it's broken") but doesn't work for a patient who's only in a room for 2 minutes during a quick procedure (too short to walk around and check). Having monitors radio in is great for quick visits but means if the nurses' station stops hearing from a room, you genuinely don't know if the patient's fine and the radio broke, or something's actually wrong.

Once a vital sign crosses a dangerous threshold, you don't want to page the same nurse five times for the same patient's same problem — so there's a dedicated "alert manager" whose whole job is merging duplicate alerts, remembering which alerts are still active ("firing") versus already handled ("resolved"), and guaranteeing the page actually goes out at least once, even if the first attempt fails.

## First-principles breakdown

**Claim: "Metrics workloads are fundamentally write-heavy and read-spiky, and this specific access-pattern asymmetry — not raw data volume alone — is what disqualifies general-purpose databases."**

1. **State it plainly.** It's not merely "there's a lot of data" that breaks a normal database here; it's that the *shape* of the traffic (constant high writes, bursty reads) is mismatched with what general-purpose databases are tuned to optimize for (typically some balance of read and write, often leaning read-optimized for OLTP).
2. **Ground truths this depends on.** (a) Any storage engine makes tradeoffs favoring certain access patterns over others — there's no engine optimized equally well for every combination of read/write ratio, update frequency, and query shape (this is the same lesson as [[Database Internals]]'s buffering/immutability/ordering framework: every engine's choices imply a shape of workload it's suited for). (b) A workload that's write-heavy with almost no updates/deletes (true of time-series ingestion — you basically never update a past measurement) can use fundamentally simpler, faster storage structures (append-oriented, like the WAL pattern from Chapter 4) than one that needs to support arbitrary updates.
3. **What's empirically grounded vs. asserted.** The specific 85%-recency statistic (from the cited Facebook research) is a real, measured property of operational monitoring workloads specifically — it's not something you could derive purely from "writes >> reads" reasoning alone, and it's exactly the kind of empirical access-pattern fact that, once known, directly justifies a design decision (recency-optimized storage tiering) that reasoning from first principles alone wouldn't necessarily predict.
4. **Rebuild independent of the book's framing.** The real principle isn't "time-series data is special" in some mystical sense — it's that **once you know your workload's actual read/write ratio, update frequency, and typical query recency, you can choose (or build) a storage engine whose internal tradeoffs match those specifics**, and a generic database's tradeoffs, chosen to be reasonable for a broad range of workloads, will almost never be optimal for any one specific, skewed workload like this one.
5. **Boundary condition the chapter doesn't flag explicitly.** The "don't build your own storage, don't build your own alerting/visualization" advice implicitly assumes your metrics workload's shape genuinely matches what off-the-shelf time-series tools were built for (operational infra metrics, broadly similar to what Prometheus/InfluxDB/Datadog were designed around). A workload with a meaningfully different shape — e.g., extremely high-cardinality business metrics per individual user, or metrics requiring complex multi-way joins across unrelated entities — might not fit these tools' assumptions well, and the "just buy a time-series database" advice would need real re-evaluation rather than being applied reflexively.

## Visual representation

![Five components of a metrics monitoring system](../System%20Design%20Interview%20Volume%202/Images/Ch5-Fig2-FiveComponents.png)
*Figure 2 (book's original). Data collection, data transmission, data storage, alerting, and visualization — the five universal components of a monitoring system.*

```mermaid
flowchart LR
    Collection[Data collection] --> Transmission[Data transmission]
    Transmission --> Storage[(Data storage:\ntime-series DB)]
    Storage --> Alert[Alert system]
    Storage --> Viz[Visualization system]
```

![High-level design](../System%20Design%20Interview%20Volume%202/Images/Ch5-Fig6-HighLevelDesign.png)
*Figure 6 (book's original). Metrics sources, collector, time-series database, query service, and the alerting/visualization systems that consume it.*

```mermaid
flowchart TD
    Source[Metrics sources:\napp servers, DBs, queues] --> Collector[Metrics collector]
    Collector --> TSDB[(Time-series database)]
    TSDB --> QS[Query service]
    QS --> Alerting[Alerting system]
    QS --> Viz[Visualization system]
```

![Consistent hashing to assign collectors to servers](../System%20Design%20Interview%20Volume%202/Images/Ch5-Fig11-ConsistentHashing.png)
*Figure 11 (book's original). Each metrics collector owns a distinct range on a hash ring, so each monitored server is pulled by exactly one collector.*

```mermaid
flowchart TD
    A[New server added] --> B[Hash server's unique name\nonto the consistent hash ring]
    B --> C[Ring position maps to\nexactly one collector]
    C --> D[That collector alone\npulls this server's metrics —\nno duplicate pulls]
```

![Adding a queue between collection and storage](../System%20Design%20Interview%20Volume%202/Images/Ch5-Fig15-AddQueues.png)
*Figure 15 (book's original). Metrics collectors write to Kafka; stream processors (Storm/Flink/Spark) consume and write to the time-series database, preventing data loss during database outages.*

```mermaid
flowchart LR
    Collector[Metrics collector] --> Kafka[(Kafka:\npartitioned by metric name\n+ optionally by tags)]
    Kafka --> Stream[Stream processor\nFlink / Storm / Spark]
    Stream --> TSDB[(Time-series database)]
```

![Alert system flow](../System%20Design%20Interview%20Volume%202/Images/Ch5-Fig19-AlertSystem.png)
*Figure 19 (book's original). Config-driven alert rules, an alert manager that filters/merges/dedupes, a durable alert-state store, and Kafka-buffered notification dispatch.*

```mermaid
sequenceDiagram
    participant Cfg as Config (YAML rules)
    participant AM as Alert manager
    participant QS as Query service
    participant AS as Alert store (Cassandra)
    participant K as Kafka
    participant NC as Notification consumer
    Cfg->>AM: load rules (cached)
    loop at configured interval
        AM->>QS: evaluate rule threshold
        QS-->>AM: current value
        AM->>AM: filter, merge, dedupe
    end
    AM->>AS: update alert state\n(inactive/pending/firing/resolved)
    AM->>K: push eligible alert event
    K->>NC: pull alert event
    NC->>NC: send to email / SMS / PagerDuty / webhook
```

![Final design](../System%20Design%20Interview%20Volume%202/Images/Ch5-Fig22-FinalDesign.png)
*Figure 22 (book's original). The complete pipeline: sources → collectors → Kafka → stream processing → time-series database → query service → alerting + visualization.*

## Worked example — built directly in your vault
This chapter is architectural/comparative rather than a single bounded algorithm, so nothing was built as a runnable artifact. The delta-encoding example (Figure 18) is a strong candidate for a tiny `Examples/` script (encode a timestamp series as a base value + deltas, measure the size reduction) given how concrete and self-contained it is — flagged as an open question below, consistent with earlier chapters.

## Real-world implementation guide
1. Before choosing a storage system for any metrics/observability pipeline, explicitly characterize your actual read/write ratio and query recency pattern (this chapter's 85%-in-26-hours finding is a specific, checkable instance of a general habit worth adopting for any workload).
2. If you're choosing between pull and push for a real metrics pipeline, use Table 3's comparison directly as a checklist (debuggability, health-check clarity, short-lived-job support, network/firewall topology, authenticity) rather than picking based on familiarity alone — and expect that a sufficiently large, heterogeneous organization will need both.
3. Before building a custom alerting or visualization layer, explicitly check whether your chosen time-series database already has mature off-the-shelf integrations (Grafana, PagerDuty, existing alerting platforms) that cover your actual requirements — the chapter's default recommendation is to buy, and deviating from that should be a deliberate, justified choice, not a default.
4. If you're managing label/tag cardinality in any time-series system, audit for accidentally high-cardinality labels (unique IDs, raw timestamps-as-labels) before they degrade index performance — this is a common, avoidable production mistake the chapter flags directly.

Checklist for this week:
- [ ] For a metrics/monitoring system you operate or use, check whether it matches the 85%-recency pattern, and if your storage/retention tiering actually exploits that.
- [ ] Audit one real alerting pipeline you rely on for its actual delivery guarantee (at-least-once? exactly-once? best-effort?) and whether that matches what you assumed.

## What the source doesn't tell you — community perspective (2025–2026)
- **OpenTelemetry has become the dominant vendor-neutral standard for metrics (and traces/logs) collection since this chapter's content was likely written**, providing a standardized collection/transmission layer (the OpenTelemetry Collector) that can push or pull and export to many different backends (Prometheus, InfluxDB, Datadog, etc.) — effectively absorbing much of the custom "metrics collector" design this chapter builds from scratch into a now-standard, widely-adopted off-the-shelf component. Worth knowing as the modern default starting point for new designs rather than building a bespoke collector.
- **Prometheus's own "pull doesn't scale, or does it?" blog post (cited directly in the book's own reference list, [21]) remains a widely-referenced rebuttal to the common claim that pull-based metrics collection can't scale** — worth reading directly if evaluating pull vs. push for a real system, since it's a primary source the chapter itself points to but doesn't fully summarize.
- **High-cardinality metrics have become enough of a recognized production pain point that several newer time-series/observability platforms (e.g., Honeycomb, with its emphasis on high-cardinality event analysis) are explicitly built to handle what Prometheus/InfluxDB-style systems structurally struggle with.** This is a genuine, actively-discussed tension in the observability space beyond what this chapter covers — the "keep labels low-cardinality" advice is correct for the Prometheus/InfluxDB model specifically, but isn't a universal law of all observability systems; some newer systems trade other things to support exactly the high-cardinality analysis this chapter's model avoids.

## Deeper commentary — how this applies to your setup specifically
For interview prep: this chapter's build-vs-buy honesty is worth explicitly rehearsing as a talking point — being able to say "here's what I'd build vs. buy, and here's why" for both the alerting and visualization layers demonstrates senior-level judgment the chapter calls out directly ("be ready to justify your decision"). For general learning: if you operate or have operated any metrics/monitoring stack (Prometheus, Datadog, CloudWatch, etc.), this chapter is a good opportunity to identify which of its architectural pieces (collector, time-series DB, alert manager, visualization) map onto real components you already use, and whether your actual retention/downsampling configuration matches the tiered pattern described here.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to explain, from memory, why a general-purpose database is a poor fit for metrics storage, citing the specific write-heavy/read-spiky access pattern, not just "it's a lot of data."
- [ ] Be able to reproduce Table 3's pull-vs-push comparison across at least 3 dimensions without looking it up.
- [ ] Be able to state the chapter's build-vs-buy recommendation for alerting and visualization, and justify it.
- [ ] Know OpenTelemetry as the modern standard answer to this chapter's custom "metrics collector" design.

## Questions / things to decide for your own vault
- Should the delta-encoding example (Figure 18) be the first runnable `Examples/` artifact for this source, given how concrete and self-contained it is compared to the rest of this chapter's architecture-level content?

## Practice
- Exercises: [[Chapter 5 - Exercises]] · Answers: [[Chapter 5 - Exercises - Answers]]
- Quiz: [[Chapter 5 - Quiz]] · Answers: [[Chapter 5 - Quiz - Answers]]
- First-principles assignments: [[Chapter 5 - First-Principles Assignments]] · Answers: [[Chapter 5 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/system-design-interview-vol2/ch5` — see [[System Design Interview Volume 2 - Flashcards]]

## Video
- Search "Design a metrics monitoring and alerting system" on the authors' own ByteByteGo YouTube channel for an independent walkthrough of this exact design — omitted as a single hardcoded link since none could be verified live in this session.

## Sources (external, beyond the original material)
- [OpenTelemetry](https://opentelemetry.io/) — modern vendor-neutral standard for metrics/traces/logs collection, referenced above as the contemporary evolution of this chapter's custom collector design.
- [Prometheus: "Pull doesn't scale – or does it?"](https://prometheus.io/blog/2016/07/23/pull-does-not-scale-or-does-it/) — the primary source the book itself cites for the pull-scalability rebuttal.
- [Honeycomb — observability for high-cardinality data](https://www.honeycomb.io/) — referenced above as a system explicitly built around the high-cardinality case this chapter's model avoids.

## Footnotes
[^1]: Datadog. https://www.datadoghq.com/
[^2]: Splunk. https://www.splunk.com/
[^3]: PagerDuty. https://www.pagerduty.com/
[^4]: Elastic (ELK/Elastic Stack). Cited by the book as the standard log-monitoring stack, explicitly out of scope for this chapter. https://www.elastic.co/elastic-stack
[^5]: Sigelman et al. "Dapper, a Large-Scale Distributed Systems Tracing Infrastructure." Google Research. Cited by the book for distributed tracing, explicitly out of scope. https://research.google/pubs/pub36356/
[^6]: Twitter Engineering. "Distributed Systems Tracing with Zipkin." Cited by the book alongside Dapper.
[^7]: Prometheus documentation. https://prometheus.io/docs/introduction/overview/
[^8]: OpenTSDB. http://opentsdb.net/
[^9]: Prometheus data model documentation. Cited by the book for the time-series data model definition. https://prometheus.io/docs/concepts/data_model/
[^11]: Google Cloud Bigtable documentation. "Schema design for time-series data." Cited by the book as a NoSQL option for time-series storage.
[^12]: Twitter Engineering. "MetricsDB." Cited by the book as Twitter's internal time-series database.
[^13]: Amazon Timestream. https://aws.amazon.com/timestream/
[^14]: DB-Engines Ranking of time-series DBMS. Cited by the book for InfluxDB/Prometheus's relative popularity. https://db-engines.com/en/ranking/time+series+dbms
[^15]: InfluxDB. Cited by the book for benchmark figures and label-cardinality best practices. https://www.influxdata.com/
[^16]–[^17]: etcd and ZooKeeper, cited by the book as service-discovery backends for the pull model.
[^18]–[^19]: Amazon CloudWatch and Graphite, cited by the book as real-world push-model examples.
[^20]–[^24]: Cited by the book for the push-vs-pull comparison (Table 3), including the Prometheus "pull doesn't scale" rebuttal referenced in the community-perspective section above.
[^26]: Facebook. "Gorilla" research paper. Cited by the book both for the no-intermediate-queue alternative design and the 85%-recency statistic.
[^27]: Cited by the book for the contrasting SQL vs. Flux exponential-moving-average query example.
[^28]: InfluxDB storage engine design documentation, cited by the book for readers wanting deeper storage-engine detail.
[^29]: YAML. Cited by the book as the common alert-rule configuration format.
[^30]: Grafana. Cited by the book as the visualization system example (Figure 21).

## Claude's pick — what I'd flag as most important
- The single most important reasoning move in this chapter is recognizing metrics data's specific access-pattern shape (write-heavy, read-spiky, recency-skewed) *before* picking a storage technology — the technology choice is a direct consequence of that analysis, not a separate decision made on vendor reputation or familiarity.
- The chapter's explicit, stated-upfront build-vs-buy recommendation (for storage, alerting, and visualization alike) is a genuinely useful interview stance to internalize: knowing when *not* to build something is as much a signal of seniority as knowing how to build it.
- The pull-vs-push comparison table is worth memorizing in full, not just the headline conclusion ("no clear winner") — the individual dimensions (debuggability, health checks, short-lived jobs, network topology, authenticity) are exactly the kind of concrete, checkable criteria that distinguish a strong interview answer from a hand-wavy one.

## Related
- Previous: [[Chapter 4 - Distributed Message Queue]]
- Next: [[Chapter 6 - Aggregate Ad Click Events]]
- MOC: [[System Design Interview Volume 2 - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[System Design Interview Volume 2 - Cheat Sheet]]
