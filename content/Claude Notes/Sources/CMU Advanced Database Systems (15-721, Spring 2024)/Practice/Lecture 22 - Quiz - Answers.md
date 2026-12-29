---
title: "Lecture 22 - Quiz - Answers"
tags: [book-notes, course-notes, practice, quiz, answers]
---

# Lecture 22 — Amazon Redshift: Quiz — Answers

See questions: [[Lecture 22 - Quiz]]. Full note: [[Lecture 22 - Amazon Redshift Data Warehouse System]].

## Medium

**M1. B — ParAccel.** Redshift is directly based on licensed, modified ParAccel source code — the paper itself is explicit about this lineage (§3). (A) Greenplum, (C) Vertica, and (D) Data Allegro were all separate Postgres-fork OLAP systems acquired by *other* companies (EMC, HP, Microsoft respectively), not the system Amazon licensed.

**M2. B — About $20 million.** Pavlo states Amazon paid roughly $20 million for the ParAccel source-code license (§3), calling it "a steal" relative to Redshift's current revenue. (A) $2 million is a figure Pavlo briefly misspeaks before self-correcting to $20 million. (C) and (D) are the ballpark figures paid for *other* companies (Vertica ~$100M, Data Allegro reportedly similar), not ParAccel's license.

**M3. B.** Spectrum is software on the regular compute/worker nodes that reads raw Parquet/ORC files directly from S3 without requiring a load into Redshift Managed Storage first — resolved through extended Q&A in §5. (A) is explicitly the misconception the Q&A corrects (Spectrum is not a separate standalone tier with its own dedicated nodes). (C) describes AQUA, and (D) describes the compilation service — both distinct components.

**M4. C.** AQUA (Advanced Query Accelerator) is the FPGA-based computational storage layer performing predicate and aggregation pushdown between compute and storage (§9). (A) is QRF, (B) is the compilation/fragment cache (a related but separate global service), and (D) is AZ64.

**M5. B.** Per the lecture, AQUA's ability to be explicitly enabled quietly disappeared from the console around 2022, with AWS's public messaging characterizing it as "always on" rather than announcing a retirement (§9) — independently corroborated by AWS's own current CLI documentation marking the configuration operation as retired. (A), (C), and (D) are not supported by the lecture or the community research in this note.

**M6. C.** Redshift uniquely (among systems covered this semester) does both pre-compiled AVX2 primitives for scan/filter leaves *and* full holistic source-to-source C++ compilation for the rest of the plan (§6, §8). (A) is false — Redshift compiles extensively. (B) describes only half the strategy. (D) (WebAssembly) is not mentioned anywhere in the lecture.

**M7. C.** ParAccel was later acquired by Actian (2013), rebranded Actian Matrix, and discontinued by 2016 (§15). (A), (B), and (D) misattribute the acquirer and/or rebrand.

## Hard

**H1. C.** The lecture is explicit: cached compiled fragments encode only the physical/structural shape of the operation (e.g., "scan this table on this type with this kind of filter"), never actual customer data — so reusing a fragment across customers poses no security risk regardless of what data either customer's table actually contains (§8). (A), (B), and (D) are not mentioned in the lecture and would be unnecessary given (C)'s structural argument.

**H2. B.** Pavlo explicitly frames the global, decoupled architecture of the compilation and acceleration services as "a little bit... a remnant of them originally being a shared-nothing system" (§9) — having already had to think in decoupled, non-cluster-tied terms, globalizing shared infrastructure followed naturally once something needed to serve more than one customer. (A), (C), and (D) are not given as reasons in the lecture.

**H3. B.** The only two adaptivity mechanisms the lecture says the Redshift paper discloses are the vectorized-string-function fallback and oversizing the Bloom filter when the hash join's build side is spilling to disk (§7). (A), (C), and (D) describe adaptivity techniques attributed in this course to *other* systems (Snowflake, Photon/BigQuery), explicitly contrasted against Redshift's comparatively limited disclosed adaptivity.

**H4. C.** Pavlo attributes the TPC-H/TPC-DS split purely to implementation complexity: TPC-DS requires a more capable optimizer (CTEs, more elaborate joins) and is harder to get running correctly, making it a higher bar for academic work but a more realistic test for mature commercial systems (§14) — he draws the same distinction for TPC-C vs. TPC-E. (A), (B), and (D) are not stated in the lecture and are not accurate characterizations of the TPC benchmarks.

**H5. B.** QRF is a DSL-based pattern-matching/transformation-rule framework for one-off query-plan fixes, which Pavlo explicitly likens to Yellowbrick's own hardcoded, per-customer rule-patching approach rather than deep changes to the optimizer's core search logic (§10). (A), (C), and (D) misattribute QRF's function and misstate the cross-lecture comparison (Yellowbrick's Kubernetes use and Snowflake's FoundationDB-backed catalog are each distinct points made about different systems in different lectures).

**H6. B.** Amazon's documentation advises putting fact tables on S3 and dimension tables in RMS specifically so the optimizer has real statistics on the dimension side to inform hash-join build-side decisions, since RMS-resident data gets real `ANALYZE`-derived statistics that S3-resident data generally lacks (§10). (A) defeats the purpose of using Spectrum/S3 at all; (C) and (D) are not the advice given.

## Very Hard

**VH1. A.** The lecture's closing argument is specifically that the techniques catalogued (vectorization, push-based execution, compilation strategies) are now broadly available — including via open-source engines like Velox and DataFusion — and matched by essentially every serious competitor, which is why the competitive battleground has moved to harder-to-benchmark qualities (UX, optimizer quality) that this lecture's technical content doesn't itself cover (§13). (B), (C), and (D) each draw an unsupported or overly narrow inference from a single fact in the lecture rather than reconstructing the argument's actual logical structure.

**VH2. C.** The resolution requires combining two separate facts from the lecture: Amazon's reported query volume is high enough ("a billion times a day" for a repeated primitive) that even a small per-call savings compounds into a large aggregate benefit, and Pavlo is explicit that this is a decision *driven by Amazon's own telemetry* identifying the inefficiency, not an assumption made in advance (§8). (A) and (B) contradict facts stated directly in the lecture (local compilation does take real, nonzero time; the student's question concerns genuine engineering tradeoffs, not billing). (D) is not discussed in the lecture.

**VH3. C.** Both AQUA (this lecture) and S3 Select ([[Lecture 1 - Modern OLAP Database Systems]]'s community-research section) show a cloud vendor retiring or absorbing a *named* implementation of a capability (FPGA-based pushdown; S3-level filtering) into more general infrastructure, while the underlying *capability* persists in some form (Nitro's generic acceleration; Athena/Object Lambda/client-side filtering) — the defensible general inference is about architectural fragility of depending on a specific named feature, not a blanket claim about AWS's product management quality or about FPGAs/pushdown being unreliable in general. (A), (B), and (D) overgeneralize well beyond what two data points can support.

**VH4. A.** The innovator's-dilemma explanation specifically claims incumbents *underinvested because of a disincentive tied to protecting existing revenue* — if it were true that Oracle/Teradata had equivalent technology ready and chose not to deploy it for reasons entirely unrelated to protecting on-prem revenue (and would have won the market regardless of timing), that would directly contradict the causal mechanism Pavlo describes, even though the outcome (Snowflake won) would be unchanged. (B), (C), and (D) are either irrelevant to the causal claim or consistent with (not contradicting) it.

**VH5. B.** The first-principles breakdown argues the dual-compilation/caching strategy's payoff depends on high query volume *and* high cross-tenant structural overlap (many customers' queries compiling to the same shapes). A scenario with low volume *and* low shape overlap (distinct, rarely-repeated queries across many small customers) removes both conditions the strategy depends on, making the caching/dual-compilation investment far less likely to pay off. (A) actually strengthens the case (high repetition, even if single-customer). (C) is a separate architectural question (shared vs. dedicated hardware) not directly about compilation strategy. (D) describes a system with no compilation step to begin with, which is a different design choice, not evidence against dual compilation specifically.
