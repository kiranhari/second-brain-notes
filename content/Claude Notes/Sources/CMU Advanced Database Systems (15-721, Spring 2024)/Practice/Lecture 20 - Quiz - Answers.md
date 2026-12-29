## Lecture 20 — Quiz — Answers
See [[Lecture 20 - DuckDB Embedded Database System]] and [[Lecture 20 - Quiz]].

### Medium

**M1.** B — An embedded database has no `main()` of its own; it runs only when a host application invokes it, within that host's own address space (§2).

**M2.** D — DuckDB's own pitch is "the SQLite of analytics": same ubiquity goal as SQLite, but targeting fast OLAP rather than OLTP (§2).

**M3.** C — MonetDBLite tried to embed MonetDB for R/pandas users but MonetDB's ~15-20 years of accumulated legacy code was too heavy to strip into a lightweight embeddable package, directly motivating DuckDB's from-scratch design (§2).

**M4.** A — Pull-based (Volcano) execution made per-operator parallelism infrastructure a growing maintenance burden and had no clean way to pause a pipeline blocked on remote I/O and resume a different one (§3).

**M5.** A — Flat, constant, dictionary, and sequence are DuckDB's four in-memory intermediate vector types (§5).

**M6.** D — MotherDuck is a remote-compute option: local DuckDB ships query fragments to a cloud-hosted DuckDB instance based on a data-transfer-cost comparison, not a distributed rewrite of DuckDB itself (§8).

**M7.** C — DuckDB's SQL parsing starts from the Postgres grammar file, extended with DuckDB-specific syntax sugar like bare `FROM table_name` (§2).

### Hard

**H1.** C — Modern single rack-unit servers routinely carry many cores per socket, so even one embedded node benefits substantially from multi-core parallel execution via morsels (§3).

**H2.** A — The unified vector format prevents a combinatorial explosion of compiled primitives across vector-type × data-type combinations by normalizing flat, constant, and dictionary vectors into one shared representation (§5).

**H3.** B — dplyr/Ibis construct DuckDB's internal logical plan representation directly (as if parsed from SQL), then hand it to DuckDB's optimizer — they do not generate SQL text (§6).

**H4.** D — MotherDuck's local/remote decision is based purely on a data-transfer-cost comparison, not computational complexity (§8).

**H5.** D — Push-based execution already separates control flow from data flow, so pausing a pipeline to await data in flight over the network (to/from MotherDuck) requires no new scheduling mechanism (§8, building on §3-4).

**H6.** A — jemalloc's lightweight-latch, small-critical-section design scales well across many cores, making it close to a default choice for high-performance database engines (§7).

### Very Hard

**VH1.** D — DuckDB's defining shared-everything, single-address-space embedded design is explicitly framed by the lecture as incompatible with becoming distributed without "a major rewrite... against the ethos of the original design" (§8's framing of why MotherDuck took a different approach rather than rearchitecting DuckDB itself).

**VH2.** A — The unbundling argument (fast columnar execution doesn't require distributed scale-out) fails to justify DuckDB specifically when the working set and throughput durably exceed what one machine's cores/RAM can serve — at that point you've hit the axis DuckDB deliberately declined (First-principles breakdown).

**VH3.** A — Without the unified format's normalization, a system compiling one primitive per (vector type × data type) combination suffers a combinatorial blowup in compile time and in-memory code size as types/operators grow — not a correctness problem (§5).

**VH4.** C — DuckDB explicitly reimplemented HyPer/Umbra ("German") ideas, and a CMU 15-721 student (Sam Arch) specifically contributed arbitrary-subquery-unnesting support to DuckDB afterward — a traceable lineage, not coincidence or a shared codebase (§3).

**VH5.** B — MotherDuck's transfer-cost-only model would make a worse choice when the smaller-transfer side still requires far more expensive downstream computation once moved — a case the model, by the lecture's own description, never accounts for (§8).

**VH6.** B — The "technical inheritance" factor specifically depends on HyPer/Umbra's techniques having been published/available for DuckDB's team to learn from and reimplement; if that had never happened, DuckDB would have lacked the specific technical foundation Pavlo credits, independent of timing or problem-selection (§9).
