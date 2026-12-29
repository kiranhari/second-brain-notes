## Lecture 17 — Quiz: Answers
Quiz: [[Lecture 17 - Quiz]]

### Medium

**M1. B.** Dremel was built so engineers could run SQL queries over data scattered across GFS instead of writing C++ MapReduce jobs — the lecture's explicit framing of the original 2006 motivating problem. (A) misstates the motivation as compression; (C) and (D) confuse Dremel with Google's transactional systems (BigTable, Spanner), which the lecture explicitly separates out as a different category.

**M2. C.** Stage N workers write their output to the in-memory shuffle service; Stage N+1 workers pull their input from there, never directly from Stage N's workers. (A) describes the MapReduce/worker-to-worker model the lecture explicitly contrasts BigQuery against. (B) and (D) aren't how the architecture works — a re-scan of source files only happens for the very first stage, not for intermediate stage-to-stage data flow.

**M3. B.** Determinism and idempotence are what make it safe to kill a straggler or crashed task and re-run it elsewhere with a guaranteed-identical result. (A), (C), and (D) describe real but unrelated concerns — caching, cost estimation, and compression aren't the stated reason for this requirement.

**M4. A.** Capacitor is Google's own closed-source columnar file format, broadly comparable to Parquet/ORC but with compressed-data predicate pushdown. (B) confuses it with the optimizer; (C) confuses it with the shuffle service's hardware; (D) confuses it with Zeta SQL.

**M5. C.** Zeta SQL is described as effectively dead: infrequent updates, unanswered PRs/issues, and essentially only Apache Beam (a stream processor, not a database) implements it. (A) is the opposite of what happened; (B) and (D) aren't what the lecture describes — Postgres's grammar becoming the de facto standard is a separate, unrelated point the lecture makes, not something Zeta SQL merged into.

**M6. B.** BigQuery supports only inverted/search indexes and only hash joins, per the "table stakes" checklist in §4. The other options all claim broader support than the lecture states.

### Hard

**H1. B.** Observing a smaller-than-expected table in the shuffle service is exactly the trigger the lecture describes for switching from a shuffle join to a broadcast join. (A) contradicts the whole point of adaptive recovery (no full restart needed); (C) and (D) aren't behaviors the lecture describes at all.

**H2. A.** This is the lecture's explicit three-way contrast in §7: Hadoop wrote to disk every stage (fault-tolerant, slow); classical parallel DBs had no checkpoint (fast, not fault-tolerant, full restart on failure); BigQuery's in-memory shuffle targets a middle ground. (B), (C), and (D) all invert or scramble this relationship.

**H3. B.** Impala installs an execution component on each HDFS data node for pushdown performance, which the lecture explicitly frames as a partial break from pure storage/compute disaggregation. (A) is factually wrong (Impala does support SQL); (C) and (D) aren't claims the lecture makes.

**H4. B.** BigQuery shuffles between every stage unconditionally; Snowflake shuffles only when a given query actually needs it. (A), (C), and (D) are not distinctions the lecture draws — the lecture explicitly says Snowflake does support shuffle joins, just not unconditionally.

**H5. C.** The star-schema-specific rule builds hash tables on all dimension tables first, then streams the fact table through one pipeline probing each hash table — the specific mechanism named in §8. (A), (B), and (D) describe behaviors the lecture never attributes to this rule.

**H6. B.** Batching the catalog request up front avoids thousands of workers independently flooding the catalog service when their tasks start, and lets the coordinator embed everything needed directly into the logical plan. (A), (C), and (D) are fabricated constraints not discussed in the lecture.

### Very Hard

**VH1. C.** Non-determinism breaks exactly the property that makes straggler/crash recovery safe: a re-executed task could silently produce a different result than the original would have, with no detection mechanism catching the discrepancy — this is the lecture's own stated reason for requiring determinism/idempotence in the first place (§5). (A) is wrong because durability of inputs doesn't guarantee a non-deterministic task re-derives the same output; (B) and (D) aren't consequences the lecture or the mechanism itself implies.

**VH2. B.** Unconditional shuffling pays a fixed overhead on *every* stage boundary regardless of whether adaptation is ever actually used — so a workload of high-volume, single-stage queries that never need join-strategy or worker-count adaptation is precisely where that overhead is pure cost with no compensating benefit. (A) is the opposite case — exactly where unconditional shuffling earns its keep, per Exercise 3's reasoning. (C) and (D) don't map cleanly onto the overhead-vs-benefit tradeoff being asked about.

**VH3. B.** The lecture's throughline (synthesized explicitly in this note's first-principles breakdown) is that a durable, centrally-observable pause point between stages — not any single hardware or serialization detail — is what simultaneously enables fault tolerance, rescaling, and join-strategy switching. (A), (C), and (D) each name a real feature of the system, but not the one underlying mechanism connecting all three capabilities.

**VH4. B.** Classical parallel databases assumed higher-end, rarely-crashing hardware, so they judged the cost of writing/replicating intermediate results for crash recovery not worth paying — contrasted explicitly with Hadoop's cheap, failure-prone-machine assumption that made the opposite tradeoff. (A), (C), and (D) are not reasons given in the lecture.

**VH5. B.** BigQuery's adaptive replanning provides no benefit specifically when the pre-execution plan already matches reality — if Stage 1's real output exactly confirms whatever estimate (or lack of one) the system started with, there's nothing for the mid-query observation to correct, and the adaptive machinery's only effect is its own overhead. (A) overstates the claim (the lecture frames adaptivity as valuable precisely because estimates are usually wrong, not that it's never valuable); (C) and (D) aren't the relevant condition — table count and materialized-view status don't by themselves determine whether an estimate was accurate.

**VH6. A.** Because materialized views are uncommon relative to total query volume (per the lecture), most real queries get only the rule-based layer even in cases where accurate statistics, had they existed, would have changed the optimal plan — the narrowness is about coverage of the condition ("do stats exist"), not about cost-based optimization being disabled or harmful. (B), (C), and (D) misstate or invert the lecture's actual claims.
