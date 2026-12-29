---
title: "Lecture 13 - Quiz"
tags: [quiz, database-systems, query-optimization, course-notes]
---

# Lecture 13 — Quiz

Multiple choice, three difficulty tiers. No answers here — see [[Lecture 13 - Quiz - Answers]].

## Medium

**M1.** Per the lecture, what computational complexity class does the overall problem of finding the truly optimal query plan belong to?
A. P (polynomial time)
B. NP-complete
C. Undecidable
D. Linear in the number of tables

**M2.** What is the key difference between a logical plan and a physical plan, per the lecture?
A. A logical plan specifies the exact algorithm to use; a physical plan only specifies which tables are involved
B. A logical plan describes *what* to do (e.g. scan, join) without specifying the algorithm; a physical plan specifies the actual algorithm and depends on real data properties
C. A logical plan is written in SQL; a physical plan is written in relational algebra
D. There is no real difference — the terms are used interchangeably by every system

**M3.** According to the lecture, which optimizer-implementation style does a brand-new database system, built from scratch, most commonly implement first?
A. A fully unified, memoized, top-down Cascades-style search
B. A heuristic-based optimizer using if/else pattern matching, with no cost model
C. A randomized genetic-algorithm search
D. A distributed cost-based optimizer requiring a cluster of machines

**M4.** What does the lecture say about Oracle's early "semantic optimizer"?
A. It performed a true cost-based search using detailed statistics
B. It determined join order based on the order tables appeared in the SQL string, and the "semantic" branding was more marketing than a technical description
C. It was identical in implementation to IBM's System R
D. It used machine learning to predict join order

**M5.** Per the lecture, what was a notable limitation of the first version of Ingres?
A. It could not execute any SQL queries at all
B. It could not execute joins
C. It only supported a single user at a time
D. It had no notion of tables, only files

**M6.** What is the purpose of predicate pushdown, per the lecture's heuristic rewrite rules?
A. To delay filter evaluation until after all joins have completed
B. To push filter operators as far down the plan tree as possible, discarding unneeded rows before joins process them
C. To convert every filter into a join
D. To eliminate all filters from the query plan entirely

**M7.** Per the lecture, what is the defining feature of an "optimizer generator," as pioneered by projects like IBM Starburst and Exodus/Volcano/Cascades?
A. It automatically rewrites SQL into a different query language
B. It compiles a high-level declarative rule DSL (patterns + transformations) into the actual optimizer/search code, rather than requiring hand-written if/else logic
C. It generates random query plans to test the system's robustness
D. It replaces the need for a cost model entirely

## Hard

**H1.** In System R's bottom-up plan enumeration, per the lecture, in what order are access methods and join ordering decided?
A. Join ordering is decided first, then access methods are chosen for the winning join order
B. Access methods for each table are chosen independently first, then join ordering is enumerated separately
C. Both are decided simultaneously via a single combined cost function
D. Access methods are never explicitly chosen; they are inferred at execution time

**H2.** What real limitation does this order of decisions (per H1) create, according to the lecture's class discussion?
A. It guarantees the plan will always be incorrect
B. It can miss the case where a different access method would have been better for a different join order than the one assumed when the access method was independently chosen
C. It makes the search run in exponential time regardless of query size
D. It prevents the system from ever using an index

**H3.** How does System R handle a query that requires a physical property (e.g., sorted output) that its winning cost-based plan doesn't naturally provide, per the lecture?
A. It cannot handle this case at all and simply returns an error
B. It separately tracks the cheapest plan overall and the cheapest plan satisfying the required property, then compares (cheapest-overall + an explicit added operator) against the cheapest-with-property plan at the end
C. It always re-runs the entire search with the property as a hard constraint from the start
D. It ignores the required property and returns unsorted results regardless of the query

**H4.** What does the lecture identify as Microsoft's distinctive, "hardware-independent" approach to search termination?
A. A fixed wall-clock timeout identical across all hardware
B. Counting the number of transformations actually applied during the search, and stopping once a calibrated threshold is reached, rather than using wall-clock time
C. Waiting until the optimizer process is manually killed by an administrator
D. Running the search exactly once per query with no termination logic at all

**H5.** Per the lecture, what is the key structural difference between "stratified search" and "unified search"?
A. Stratified search applies heuristic (non-cost-based) transformations first, then a separate cost-based search; unified search folds logical-to-logical and logical-to-physical transformations into one cost-based search stage
B. Stratified search only works for OLTP workloads; unified search only works for OLAP workloads
C. Stratified search requires a distributed cluster; unified search runs on a single node
D. There is no real difference; the terms are synonyms used by different vendors for the same technique

**H6.** According to the lecture, why does Pavlo say he does not assign the original Cascades paper as required reading?
A. The paper is too short to cover the material adequately
B. He considers it poorly written and effectively unimplementable as a primary source, recommending a 1998 master's thesis instead
C. The paper has been retracted by its author
D. The paper only covers randomized search, not unified search

## Very Hard

**V1.** Consider Cascades's placeholder-based "multi-expression" mechanism (per the lecture's Section 19-21). Which of the following best explains why this mechanism is specifically compatible with top-down search but would not make sense in System R's original bottom-up search?
A. Multi-expressions require more memory than System R's approach, so they would never be used regardless of search direction
B. In a top-down search, a placeholder can stand in for an unexpanded lower part of the tree while reasoning proceeds from constraints visible above it; in a bottom-up search, nothing exists above yet to provide such constraints, so everything must be fully materialized from the leaves up before any higher-level reasoning is possible
C. Multi-expressions are a renaming of System R's access-path selection step with no functional difference
D. System R's search already uses an equivalent placeholder mechanism, so Cascades added nothing new here

**V2.** The lecture traces a direct lineage: Exodus → Volcano → Cascades, all by the same author (Goetz Graefe). Combined with the lecture's description of Volcano's own optimizer-generator component, which of the following best characterizes the relationship between Volcano's iterator/exchange-operator contributions and its optimizer-generator contribution, per the lecture?
A. Both contributions were equally and widely adopted by essentially every modern database system
B. The iterator model and exchange operator became foundational and widely used, while Volcano's own top-down optimizer generator saw little real adoption (with Calcite's claimed lineage to it treated by Pavlo as uncertain)
C. Neither contribution was ever adopted by any real system
D. The optimizer generator became standard while the iterator model was abandoned in favor of vectorized execution

**V3.** A system implements a rule-firing search engine with a transformation rule that converts a left-deep join tree into a right-deep join tree, and a separate rule that converts right-deep back into left-deep, with no memo table. Per the lecture's reasoning about relational algebra's equivalence properties, what is the most likely outcome if both rules are allowed to fire without restriction?
A. The search will always terminate quickly because the two rules cancel out mathematically
B. The search risks an infinite loop, repeatedly flipping between equivalent left-deep and right-deep forms with no record of having already explored the same cost/state before
C. The search will automatically detect the redundancy without needing any additional data structure
D. This scenario cannot occur because relational algebra forbids defining inverse transformation rules

**V4.** The lecture notes that Pavlo is genuinely uncertain whether Apache Calcite performs stratified or unified search, despite Calcite claiming a Volcano-based lineage. Given the lecture's broader framing of "the lines get blurry" across multiple real systems (Microsoft's Cascades implementation, Calcite, CockroachDB), which of the following best captures the lecture's own implied lesson about classifying real systems this way?
A. Vendor-claimed lineage (e.g. "based on Volcano") reliably determines a system's actual search strategy, so classification by lineage is sufficient
B. A system's actual search behavior must be verified by reading its code or detailed documentation; its claimed lineage or branding (e.g. "Cascades-style," "Volcano-based") does not reliably predict whether it is stratified, unified, top-down, or bottom-up in practice
C. All real systems are identical in search strategy once implemented, regardless of their stated design
D. The lecture concludes that classification by lineage is always more reliable than reading source code directly

**V5.** Combining Section 10's access-method-then-join-order sequencing problem (System R) with Section 18's Cascades priority mechanism (placeholders expanded in a configurable order), which of the following best describes how Cascades's top-down, priority-driven approach could, in principle, avoid System R's specific access-method/join-order disconnect?
A. Cascades cannot avoid this problem either, since all top-down search engines must fix access methods before considering join order
B. Because Cascades considers access-method and join-structure implementation rules together within the same unified, top-down search (rather than committing to access methods independently and in advance), it can in principle explore access-method choices in the context of a specific join ordering rather than fixing them beforehand
C. Cascades solves this by banning index access methods entirely
D. Cascades solves this only by running System R's algorithm as a subroutine, which reintroduces the exact same disconnect
