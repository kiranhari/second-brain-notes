# Lecture 16 — Quiz

Related note: [[Lecture 16 - Query Optimization Part 2]] · Answers: [[Lecture 16 - Quiz - Answers]]

## Medium

**M1.** What are the two optimizer components this lecture focuses on, building on top of Lecture 15's transformation rules?
A) The parser and the binder
B) The search algorithm and the cost model
C) The storage engine and the buffer pool
D) The catalog and the statistics collector

**M2.** Why does Pavlo say a cost model's raw output number is "meaningless" compared across systems?
A) Cost units are internal, system-specific values meant only to rank plans within that same optimizer, not to predict real runtime or compare to another system's units
B) Every system actually uses the exact same cost units internally
C) Cost models are only used for logging, never for decisions
D) The cost model only runs once per day as a background job

**M3.** Which systems use the bottom-up (forward-chaining) search approach, per the lecture?
A) Volcano, Cascades, and SQL Server
B) System R, DB2, Postgres, MySQL, and DuckDB
C) Only System R, with no modern successors
D) Oracle and MongoDB exclusively

**M4.** In System R's level-by-level dynamic programming, what happens at each level?
A) Every generated plan is kept regardless of cost
B) Only the cheapest plan per distinct set of already-joined relations is kept; the rest are discarded
C) The search restarts from scratch each level
D) Only plans using nested-loop join are considered

**M5.** What is the Postgres `geqo_threshold`, and what happens once it's crossed?
A) It's the number of indexes a table can have before `ANALYZE` is disabled
B) Once a query joins 13 or more tables, Postgres abandons dynamic programming and switches to a genetic algorithm
C) It's a memory limit that aborts queries using too much RAM
D) It controls how often statistics are refreshed

**M6.** What is a "logical cost" as distinguished from a "physical cost"?
A) The estimated output size (tuple count) of an operator, independent of which physical algorithm implements it
B) The exact disk I/O count for a specific join algorithm
C) The CPU cycles consumed by a specific access method
D) The network packets sent in a distributed query

**M7.** What is the uniformity assumption used for in selectivity estimation?
A) Assuming every value within a histogram bucket occurs with equal frequency
B) Assuming all tables in a database are the same size
C) Assuming every query has exactly one predicate
D) Assuming all indexes are B+Trees

## Hard

**H1.** Why does top-down (Cascades-style) search need a memo table even though it already does branch-and-bound pruning?
A) To avoid recomputing the same sub-problem's cost when it's revisited from a different branch during depth-first traversal
B) Because branch-and-bound pruning is unreliable without it
C) To store the final physical plan only, not intermediate sub-plans
D) Memo tables are only used to log query text for debugging

**H2.** What is an "enforcer node" in a Cascades-style optimizer, and what does it do?
A) A node that forces the query to use a specific join algorithm regardless of cost
B) A marker that requires a candidate sub-plan to already satisfy a required physical property (e.g., sort order) before it's considered further, letting the search skip candidates that can't satisfy it
C) A node that enforces row-level security policies
D) A node that aborts the query if it exceeds a time budget

**H3.** Using the join-cardinality formula `N_R × N_S / max(V(A,R), V(A,S))`, what does this formula actually compute conceptually?
A) The Cartesian-product size divided by the larger side's distinct-value count for the join key
B) The sum of both tables' row counts
C) The smaller table's row count alone
D) The average of both tables' distinct-value counts

**H4.** What does the containment principle assume, and why is it necessary for the join-size formula to work at all?
A) It assumes every join-key value on one side has a matching value on the other side; without it, the formula has no defined way to estimate unmatched keys
B) It assumes both tables have identical schemas
C) It assumes join keys are always primary keys on both sides
D) It assumes joins are always evaluated using nested-loop join

**H5.** Why do higher-end commercial systems like DB2 and Oracle run microbenchmarks at install/startup time rather than using Postgres's static `postgresql.conf`-style constants?
A) To measure actual disk/network/CPU performance on that specific machine so the cost model adapts automatically to new hardware, rather than relying on guessed, hand-set values
B) Because static constants are illegal under SQL standard
C) To avoid needing a cost model entirely
D) Because microbenchmarking is required to install the software at all

**H6.** What is the core difficulty that makes join-size estimation "where it all falls apart," per the lecture?
A) Estimating how many tuples from each side will actually find a match on the other, which is trivial for clean 1:1 lookups but essentially intractable in general for M:N joins
B) Join size can never be estimated without executing the join first
C) Only hash joins require a size estimate; other join algorithms don't
D) Join size estimation was only recently invented and isn't implemented anywhere

## Very Hard

**VH1.** A multi-column correlated-predicate query (e.g., `make = 'Honda' AND model = 'Accord'`) is estimated using the independence assumption. Explain the mechanism by which this specific kind of correlation produces an order-of-magnitude underestimate, not just a minor rounding error.
A) Multiplying two selectivities that are each computed from a predicate that nearly fully determines the other produces a combined estimate far smaller than the true selectivity, because the true overlap is close to the smaller of the two individual selectivities, not their product
B) The error is caused by using an equi-width histogram instead of equi-depth
C) The error only occurs when the table has fewer than 100 rows
D) The error is caused by stale statistics, and fresh `ANALYZE` always fixes it

**VH2.** The 2015 German JOB benchmark study found all five tested systems systematically *underestimate* cardinality as join count increases, rather than scattering randomly above and below the true value. Explain why this specific empirical pattern (not just "errors exist," but errors trending the same direction as joins increase) is strong evidence of a systematic bias rather than ordinary noise.
A) If the errors were unbiased noise, the aggregate trend across many queries would stay flat as join count increases, with roughly as many overestimates as underestimates; a consistent downward drift instead indicates every per-join assumption (uniformity, independence, containment) biases the same direction and those biases compound rather than cancel
B) The pattern is evidence of a hardware bug common to all five systems
C) The pattern only appears because the benchmark used synthetic, not real, data
D) The pattern proves query optimizers have gotten worse since the 1970s

**VH3.** Per the lecture, SQL Server noticeably outperformed the other four systems in the 2015 benchmark. What specific architectural difference does Pavlo attribute this to, and why does that difference directly address the lecture's core failure mode?
A) SQL Server uses sampling (running queries against small samples of real data) rather than purely histogram-based estimation, which sidesteps the uniformity and independence assumptions that histograms are forced to make
B) SQL Server uses a faster programming language for its optimizer
C) SQL Server simply has more RAM allocated to its statistics cache by default
D) SQL Server's advantage was later shown to be a measurement error in the benchmark itself

**VH4.** A query optimizer underestimates the true cardinality of a join's output. Per §15's downstream-consequence discussion, trace the specific causal chain from that underestimate to a concrete bad physical-plan choice.
A) An underestimated input size can lead the optimizer to choose a nested-loop join (efficient only when data fits comfortably in memory) over a hash join, when the true, larger data volume would actually have been better served by the hash join
B) Underestimation only affects which index is chosen, never which join algorithm
C) Underestimation always causes the optimizer to pick sort-merge join by default
D) Underestimation has no effect on physical-operator choice, only on estimated total query cost displayed to the user

**VH5.** Explain why System R's dynamic programming is described as divide-and-conquer with memoization rather than exhaustive full-plan enumeration, and what specifically would be lost (in time, not correctness) if it instead enumerated every complete join-order permutation directly.
A) DP builds and caches optimal sub-plans for each distinct relation set bottom-up, reusing them across many different full-plan candidates that share the same sub-plan, whereas exhaustive permutation enumeration would recompute the cost of the same sub-join repeatedly across many different full orderings, wasting redundant work without changing which plan is ultimately chosen as optimal
B) Exhaustive enumeration would produce a different, more correct answer than DP, which is why DP is a known approximation
C) DP and exhaustive enumeration explore entirely different, non-overlapping sets of plans
D) DP only works when there are fewer than 3 tables; exhaustive enumeration is required above that
