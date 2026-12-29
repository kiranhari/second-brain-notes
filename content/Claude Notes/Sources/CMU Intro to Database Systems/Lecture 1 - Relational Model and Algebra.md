---
title: "Lecture 1 — Relational Model & Algebra"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 1
tags: [book-notes, databases, relational-model, relational-algebra, course-notes]
status: done
---

# Lecture 1 — Relational Model & Algebra

> [!cite] Source reference
> *CMU 15-445/645: Intro to Database Systems (Fall 2025)*, Lecture 1: Relational Model & Algebra. Instructor: Andy Pavlo, Carnegie Mellon University (confirmed on-screen: "PROF. ANDY PAVLO"). Video: [#01 - Relational Model & Algebra — YouTube](https://www.youtube.com/watch?v=7NPIENPr-zk&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=1), lecture 1/25. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Fetched (transcript extracted) 2026-12-28. Runtime: 1:14:50. This note is built from the lecture's full transcript, not a secondhand summary.

> [!summary] One-line takeaway
> The relational model represents everything as simple, unordered sets of tuples (relations) manipulated only through a small, well-defined algebra — and that single design decision, won in a real historical debate against "navigate the data structure yourself" systems, is why you can ask a database *what* you want instead of *how* to get it.

## Why this matters
This is lecture 1 of 25 (plus logistics). Everything that follows in the course — SQL (Lecture 2), storage engines, indexes, query execution, optimization, concurrency control, recovery, and distributed databases — is built *on top of* the relational model and relational algebra introduced here. Pavlo's framing is blunt: "relational data model in my opinion is... the basic building blocks" of database systems the way "1 plus 1 equals 2 is the basic for arithmetic and math." The lecture's real argument is historical and architectural: a **declarative**, set-based model that separates *what* you want from *how* the system gets it (data independence) beat a **procedural**, navigation-based model where the programmer had to know the underlying data structures — and this victory, decided in a specific 1974 conference, is why virtually every database system you've ever used (Postgres, MySQL, Oracle, SQL Server, ClickHouse, even "NoSQL" systems bolting relational features back on) still looks the way it does 50 years later.

## Direct quotes from the source
> [!quote] On why you shouldn't build your own database (23:16–27:04)
> "this is basically why you don't want to write a database system yourself in your application code — people do it all the time, it's a terrible idea"

> [!quote] On the Postgres-first default (29:46–30:00)
> "if you get nothing out of this course, remember — your first choice should be Postgres"

> [!quote] On why the CODASYL "programmer as navigator" model was wrong (37:20–37:29)
> "it's essentially — you as the programmer have to understand exactly how the data is being stored in the system and write code against those data structures"

> [!quote] On declarative querying, the relational model's central idea (44:16–44:40)
> "the way you would manipulate or query the data is through a high level API that you declare what answer you want... I don't care about the actual implementation of the database system in my query. I say this is the answer I want."

> [!quote] On physical/logical data independence (44:47–45:09)
> "any assumptions you made during the time you wrote that query — as the data changes over time... the database system [can decide] here's actually the right way to run the query... rather than what I thought it looked like before"

> [!quote] On query-plan freedom being the whole point (1:13:42–1:13:58)
> "I'm better off maybe doing the filter first then do the join. So this is what the high level language... is going to do for us. I'm going to say this is the answer that I want and I'll figure out that's what actually is."

## The chapter in full

### 1. Course logistics (0:00–15:21)
Housekeeping: enrollment/waitlist mechanics, Piazza/Gradescope/Canvas for discussion and grading, and the policy that questions about a lecture must be asked *during* that lecture, not afterward — "if you have questions, then it's very likely that somebody else is going to have questions too." Projects are built on **BusTub**, CMU's educational DBMS written in C++20; there is no CMU course that teaches C++, so students must already know it. **Project 0** is an ungraded, pass/fail, two-week warm-up implementing a multi-threaded data structure — fail to complete it and you're advised to drop the class, since the real projects get harder. Generative AI tools (ChatGPT, Claude, etc.) are explicitly **allowed** for writing project code ("it's stupid to say don't use these tools"), but a leaderboard rewards code that actually *performs* well, and Pavlo notes LLM-generated code is "sometimes correct" but rarely performant — understanding the fundamentals is what separates a working submission from a fast one. New this semester: Wednesday industry guest lectures from companies in the data ecosystem (the YouTube playlist shows these as the dbt, SingleStore, YugabyteDB, MotherDuck, SpiralDB, Firebolt, ClickHouse, and Databricks/RelationalAI talks woven through later lectures), a recruiting-talk day restricted to database-focused classes, and an optional, non-credit seminar series on data lake systems. A personal, non-technical aside: CMU's database group runs a program to mail course materials to incarcerated students who want to learn databases, prompted by a real case (Preston Thorp) of someone who started following the course from prison.

### 2. What a database and a DBMS actually are (15:21–19:37)
Pavlo poses "name a database" to the class; students answer with product names (Postgres, MySQL, SQLite, ClickHouse, SQL Server, Redis) — and he corrects them: those are **database systems** (DBMS), not databases. A **database** is "a collection of data that's interrelated in some way" that models some part of the real world (e.g., the roster of students in this class — names, emails, birthdates). A **database management system** is the software that lets you create, query, update, and administer that data. At the most abstract level, Pavlo frames all of computer science as input → transformation → output, and argues almost anything (an LLM, a compiler, a game) can be viewed as "a database" in this loose sense — a deliberately provocative generalization meant to motivate why databases matter beyond obviously "database-shaped" problems.

### 3. Strawman: flat files, and why they fail (19:37–27:42)
Worked example: model a Spotify/iTunes-style catalog of artists and albums using plain CSV files (one file per entity, fields comma-separated, line-by-line parsing). Pavlo has the class enumerate flat files' failures, and the list becomes the course's de facto requirements list for what a real DBMS must solve:
- **No efficient lookup** — finding a record means a full linear/sequential scan; there's no indexing.
- **No schema/typing** — every value is a string; field offsets and parsing logic are hardcoded in application code, not declared anywhere the system can check.
- **No integrity guarantees** — nothing stops you from inserting an album whose artist doesn't exist (an orphaned reference), from representing the same real-world artist two inconsistent ways (e.g., "Wu-Tang Clan" vs. "Wu Tang Clan"), or from modeling only one artist per album when real albums have collaborators.
- **No concurrency control** — two threads writing to the same file simultaneously have undefined, racy behavior (foreshadowing ACID/concurrency control, covered much later in the course).
- **No durability/crash safety** — a crash mid-write can silently corrupt or lose data, which matters enormously once "the data" is something like bank balances.
- **No cross-application consistency** — every new application (Python, Rust, whatever) that wants to read this data must reimplement the same parsing logic, and keeping those implementations in sync is its own maintenance burden.
Pavlo ties this to a live example: a database startup (SurrealDB) had shipped with safe writes disabled by default to look faster in benchmarks, risking silent data loss/corruption — "not a new trend," he notes, citing MongoDB's historical reputation for similar tradeoffs. The point: even real, shipped DBMSs can get these guarantees wrong, so understanding what guarantees a system claims (and whether that claim is actually true) is a core skill this course teaches.

### 4. Data models, schemas, and the historical landscape of models (28:40–35:17)
A **data model** is a high-level abstraction defining what kinds of things can exist in a database and how they relate (analogy: the architectural rules for what a building blueprint is allowed to contain — rooms, doors, windows). A **schema** is a specific description of a database's structure under some data model (analogy: an actual blueprint for one specific building). The relational model is one data model among several Pavlo surveys: **key/value** (simplest — hashmap-like, common in caching, e.g., Redis), **NoSQL-family models** (document/JSON/XML databases — "not dead yet"), **array/tensor models** (vectors and matrices, common in ML and increasingly in vector-search/RAG workloads), and legacy **hierarchical and network models** from the 1960s–80s (IBM's IMS, built originally to track Apollo-program parts; General Electric's IDS). Pavlo's claim: nearly every modern general-purpose system uses the relational model (excepting pure key/value stores like Redis), and relational is to databases what basic arithmetic is to math — the foundational building block, with the narrow exception of matrix-heavy ML workloads where relational modeling, while possible, isn't always the best fit.

### 5. The historical fight: CODASYL/navigational vs. relational (35:17–42:53)
Before SQL, the dominant approach (CODASYL, "programmer as navigator," per Charles Bachman's 1973 Turing Award-winning paper) required programmers to write explicit traversal code — nested loops walking the actual underlying data structures (e.g., manually looping over all albums, then all artists, to find which artists appear on a given album) — essentially hardcoding both *what* you want and the exact *execution plan* to get it. This is fragile: if the relative sizes of your tables change over time, the traversal order you hardcoded may no longer be efficient, and there is no way for the system to adapt, because you — not it — chose the plan. A pivotal 1974 meeting at the University of Michigan, Ann Arbor, brought together the CODASYL camp and the relational camp, including **Ted Codd** (who proposed the relational model), **Charles Bachman** (CODASYL), and **Jim Gray** (built IBM's System R) and **Michael Stonebraker** (built Ingres, later Postgres — "Postgres" literally means "post-Ingres"). History judged this decisively: every database students named at the top of the lecture is relational; no one names a surviving CODASYL-based startup database today.

### 6. The three principles of the relational model (42:53–45:16)
1. **Data is represented as relations** — simple, unordered sets/collections, formally called *relations* (informally, "tables").
2. **Relationships are represented by values, not physical pointers** — e.g., an album "belongs to" an artist via a shared identifier value, not a memory address or disk offset. Everything happens at a logical level.
3. **Access is through a high-level declarative interface** — you state the answer you want (as a relational expression over sets), and the system, not you, decides the most efficient physical execution plan and storage layout.
This yields **data independence**: physical storage layout (files, pages, indexes) can change completely without breaking the logical schema (tables, columns) above it, and the logical schema can in turn be insulated from what individual applications are allowed to see via an optional **external schema** (views) layer — e.g., hiding a password column from most application code without altering the underlying table. Pavlo contrasts this directly with IMS, where choosing a tree vs. hash-table physical structure dictated a completely different query API — changing your mind about storage meant rewriting all your application code, exactly the brittleness the relational model eliminates.

### 7. Relations, tuples, domains, and keys (48:37–58:15)
A **relation** is an unordered set of **tuples** (rows); each tuple's components are **attributes** (columns), and each attribute has a **domain** specifying its allowed value range/type (e.g., an unsigned 32-bit integer's domain is 0 to 2³²−1). **NULL** represents "unknown," not a stored sentinel value you can reason about directly (its logical handling is deferred to Lecture 2). A **primary key** uniquely identifies each tuple in a relation; natural keys (e.g., a person's name, or at CMU, an email address) can work but are often unreliable (band names collide), which is why systems commonly introduce **synthetic/surrogate primary keys** — auto-incrementing identity columns. **Foreign keys** let one relation's attribute reference another relation's primary key, enforcing referential integrity (you cannot delete an artist while an album still points at it — no "dangling pointer"). The worked example extends the music-store schema: because an album can have multiple artists (mixtapes, collaborations), a single foreign-key column on `album` is insufficient — the fix is a separate **cross-reference (junction) table** (`artist_album`) holding `(artist_id, album_id)` pairs, whose **primary key is the composite** of both columns. **Constraints** beyond basic data types (e.g., `NOT NULL`, value-range checks, even global assertions checked on every insert) let you encode real-world business rules directly in the schema, though Pavlo flags assertions as expensive in practice and skips deep coverage for time.

### 8. Relational algebra: the seven original operators (58:46–1:14:12)
**DML** (data manipulation language) covers *all* queries, including read-only ones. There are two styles: **procedural** (relational algebra — you specify the exact sequence of operations) and **non-procedural/declarative** (relational calculus, the formal basis of SQL — you specify only the desired result; not needed outside query-optimizer work, and not taught further in this course). Codd's original algebra has seven operators; modern SQL adds sorting and aggregation, absent from the original seven, as later extensions.

- **Select (σ)** — filters tuples by a Boolean predicate (first-order logic: conjunctions/disjunctions over attribute comparisons). SQL equivalent: the `WHERE` clause. Example: `σ_{A=2 ∧ B>102}(R)`.
- **Projection (π)** — chooses, reorders, renames, or *derives* (via expressions) output attributes; this is how you hide columns (e.g., a password column) or compute new values (e.g., `B - 100`). SQL equivalent: the `SELECT` column list. Projection and selection together, e.g. `π_{B-100, A}(σ_{A=2}(R))`, map directly onto `SELECT a, b-100 FROM r WHERE a=2`.
- **Union, Intersection, Difference** — standard set operations; both input relations must share the *same* attributes (schema), since the output must match that schema. Directly expressible in SQL via `UNION`, `INTERSECT`, `EXCEPT`.
- **Cartesian product (×)** — combines every tuple of one relation with every tuple of another, producing all attributes from both; in SQL, an unqualified cross join (or a comma-separated `FROM` list with no predicate) gives this by default. Deliberately shown as the "wrong" tool for "give me all artists on a given album" — it produces a noisy combinatorial explosion with no filtering.
- **Join (⋈)** — conceptually a Cartesian product immediately filtered by a match predicate between the two relations' values; this is the actual tool for "for this album, give me its artists." A **natural join** auto-matches same-named, same-typed attributes across both relations, but Pavlo explicitly recommends against relying on it — an explicit join predicate (`ON`/`WHERE` equality) is safer and clearer about exactly what's being matched.

**Composability**: every operator takes relation(s) as input and produces a relation as output, so operators chain/compose ("daisy-chain") into arbitrarily complex queries — this compositional property is exactly what lets a query execution engine be built as a tree of these same operators.

**The closing argument (plan ordering matters)**: given a query that joins two relations and then filters, versus filtering first and then joining, the two can have "wildly different performance" — Pavlo's standing heuristic, repeated throughout the course, is "always think of extremes": with a trillion-row table, joining everything before filtering wastes enormous work if only a few rows would ever match. Relational algebra, taken literally, *is* an explicit execution order — which is precisely the problem: if you (the programmer) write algebra directly, the system runs exactly what you wrote, with none of the freedom that made the relational model's declarative promise valuable in the first place. SQL's job (Lecture 2) is to let you state *only* the desired relation, leaving order-of-operations entirely to the query optimizer.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Data model | High-level abstraction defining what kinds of things/relationships a database can contain | Contrasted against document/key-value/graph models throughout the course |
| Schema | A specific structure/description of a database under a given data model | SQL `CREATE TABLE` (Lecture 2) |
| Relation / tuple / attribute | Set of rows; a row; a column — the relational model's core vocabulary | Every subsequent lecture |
| Primary key / surrogate key | Uniquely identifies a tuple; synthetic surrogate keys avoid unreliable natural keys | Storage/indexing (Lectures 3, 8) |
| Foreign key | Attribute whose value must exist as a primary key in another relation | Referential integrity, joins |
| Data independence | Logical schema is insulated from physical storage changes, and from application-visible views | Storage engines, query optimization |
| Select (σ) / Projection (π) | Filter tuples by predicate / choose-reorder-derive attributes | SQL `WHERE` / `SELECT` list (Lecture 2) |
| Cartesian product / Join | All-pairs combination / combination filtered by a match predicate | Join algorithms (Lecture 12) |
| Relational algebra vs. calculus | Procedural (explicit steps) vs. declarative (desired result only) | SQL is built on calculus-style declarativeness, Lecture 2 |
| Query plan ordering | Filtering before joining (or vice versa) can change performance by orders of magnitude | Query optimization (Lectures 15–16) |

## Explain it simply (the Feynman test)
Imagine you hire a contractor to build a deck. There are two ways to give them instructions:
1. **The CODASYL way**: you hand them a step-by-step list — "walk to the shed, pick up the third board from the left, carry it to the northeast corner, nail it at exactly this angle..." If the shed's layout changes next week, your entire instruction list is wrong and the deck doesn't get built right.
2. **The relational way**: you hand them a *picture of the finished deck* — "I want it to look like this." The contractor figures out which boards to grab and in what order, and if the shed gets reorganized, your request doesn't change at all — only the contractor's internal plan does.

The relational model is choice #2 applied to data. A table is just a box of index cards, unordered, one card per thing (a tuple). You never tell the database "go to file position 47, read 12 bytes." You say "give me the cards where the artist name is GZA" (select) and "only show me the year field" (projection), and the database — not you — decides whether to flip through cards one by one, use a sorted stack, or some faster trick. If your box of cards doubles in size next year, your request doesn't change; only how the database fulfills it does.

**Primary/foreign keys, simply**: think of a library. Every book gets a unique barcode (primary key) instead of being identified by title, because two different books can share a title. A card in the "checked out" log doesn't repeat the whole book's information — it just writes down the barcode (foreign key), and the system refuses to let you check out a barcode that doesn't exist in the catalog in the first place.

## First-principles breakdown

**Claim examined**: "The relational model's declarative, set-based design is simply the 'natural' or 'obviously correct' way to do databases."

1. **Plain restatement**: you should describe *what* data you want, as a predicate/set-expression over relations, and let the database decide *how* to physically fetch it.
2. **Decomposition into ground truths**: this only works if (a) the system can reliably translate a declared want into *some* correct physical execution plan, and (b) that automatic translation, on average, beats what a specialized human programmer would have hand-coded for the exact same data shape and access pattern. Neither is a law of nature — both are empirical, engineering claims that had to be proven true by building working relational systems (System R, Ingres) after 1974.
3. **Empirical vs. narrative**: the lecture's own framing ("relational data model guys have won... 30, 40 years... later") is a retrospective victory narrative. The actual historical evidence is narrower: at the 1974 conference, the CODASYL side's real objection — "you couldn't build a system like this, it's way too complicated" — was a genuine, open engineering question in 1974, not an obviously wrong position. The relational side won the *theoretical* argument immediately (navigational code is brittle) but had to win the *practical* argument over the following decade by actually building performant relational query optimizers. The claim "relational is naturally superior" conflates these two different, sequential victories.
4. **Rebuilt plainly**: declarative querying only pays off once a sufficiently smart optimizer exists to translate declarations into good execution plans. Before such optimizers existed, "I'll just tell the system what I want" was a *promise*, not a working system. The relational model's actual, provable advantage is narrower and more precise than "it's natural": it decouples a query's *correctness* (does this answer match the predicate?) from its *performance* (how fast can this be computed?) — letting those two concerns be improved independently over decades, without ever touching application code.
5. **Boundary this reveals**: the declarative promise has a load-bearing dependency most engineers never examine directly — the optimizer's quality. When an ORM or query layer generates SQL that a weak optimizer handles badly, you are experiencing the exact failure mode the relational model was supposed to eliminate (a bad plan you didn't choose and can't easily fix) — except now the "navigator" writing the bad plan is the optimizer, not you. Understanding relational algebra (this lecture) is precisely what lets you diagnose *why* a declaratively-written query runs slowly: you reconstruct, by hand, which algebra tree the optimizer likely chose, and ask whether a different, cheaper tree (e.g., filter-then-join instead of join-then-filter) was available.

## Visual representation

### The relational model stack: physical/logical/external data independence (44:16–47:53)
```mermaid
flowchart BT
    STORAGE["Database storage\n(files, pages, extents — raw bits)"]
    PHYS["Physical schema\n(how data is physically laid out:\nfiles, indexes, page layout)"]
    LOG["Logical schema\n(tables, columns, data types —\nthe relational model's view)"]
    EXT["External schema / views\n(what a given application is\nallowed to see, e.g. hides a\npassword column)"]
    APP["Application\n(accesses data via a declarative\nlanguage, e.g. SQL)"]

    STORAGE --> PHYS --> LOG --> EXT --> APP

    PHYS -.->|"Physical data independence:\nchange storage layout WITHOUT\nbreaking the logical schema"| LOG
    LOG -.->|"Logical data independence:\nchange what apps see WITHOUT\nchanging the physical layer"| EXT
```
The entire point of this stack: a change at any lower layer (e.g., switching from a hash index to a B+Tree) should never force a rewrite at any higher layer — this is "data independence," and it's the direct opposite of IMS's design, where choosing a tree vs. hash physical structure dictated the application's entire API.

### The artist/album schema, and why a plain foreign key isn't enough (52:05–55:46)
```mermaid
erDiagram
    ARTIST {
        int id PK
        string name
    }
    ALBUM {
        int id PK
        string title
        int year
    }
    ARTIST_ALBUM {
        int artist_id PK, FK
        int album_id PK, FK
    }
    ARTIST ||--o{ ARTIST_ALBUM : "appears on"
    ALBUM ||--o{ ARTIST_ALBUM : "has artist"
```
A direct `artist_id` foreign key living inside `album` would silently assume one artist per album — false the moment a mixtape or a guest-featured track exists. The junction table `artist_album`, with a **composite primary key** of `(artist_id, album_id)`, is the general-purpose fix for any many-to-many relationship.

### Relational algebra operators and their SQL equivalents (58:46–1:12:16)
```mermaid
flowchart LR
    R1[(Relation R)] -->|"σ (select)\nfilter by predicate"| SEL[σ result]
    SEL -->|"π (projection)\nchoose/reorder/derive columns"| PROJ[π result]
    R1 -->|"× (Cartesian product)\nall-pairs with S"| CP[R × S]
    R2[(Relation S)] -->|"× (Cartesian product)"| CP
    CP -->|"⋈ (join) =\nCartesian product\n+ match predicate"| JOIN[R ⋈ S]
    R1 -.->|"∪ ∩ − \n(same-schema set ops)"| SETOPS[Union / Intersect / Difference]
    R2 -.->|"∪ ∩ −"| SETOPS

    style SEL fill:#333,color:#fff
    style PROJ fill:#333,color:#fff
    style JOIN fill:#333,color:#fff
```
Every arrow's output is itself a relation — this closure property is what lets operators be freely chained into arbitrarily deep query trees, which is exactly how a real query execution engine is structured internally.

## Worked example
Built `Examples/Lecture1-music-store-relational-algebra.sql`: a runnable SQL schema and query set implementing the lecture's own artist/album music-store example end to end — the `artist`, `album`, and `artist_album` (many-to-many junction) tables from ~52:05–57:59, plus every relational-algebra operator the lecture covers (select, projection with a derived value, natural vs. explicit join, Cartesian product shown as the "wrong" tool, union/intersect with matching schemas, and a filter-before-join vs. join-before-filter pair illustrating the closing performance point at ~1:12:39–1:13:50). Load it into SQLite or Postgres and run each query block independently to see the algebra-to-SQL correspondence directly.

## Real-world implementation guide
This lecture is conceptual/foundational rather than a build-this-in-production unit, but its core lessons translate directly into schema-design and query-review habits you can apply this week:
1. When modeling a new entity relationship, explicitly ask "could this be many-to-many, even if it looks one-to-one today?" (the lecture's own album/artist mistake). If yes, use a junction table with a composite key from day one — retrofitting one onto a live system is far more painful.
2. Prefer synthetic/surrogate primary keys over natural keys for anything a human named (people, bands, products) — natural keys collide more often than intuition suggests.
3. When a query is slow, mentally reconstruct the relational-algebra tree the optimizer likely chose (which operator ran first) and ask whether an alternative ordering (filter before join) would touch far fewer rows — this is the same "always think of extremes" heuristic the lecture closes on.
4. Default to Postgres (or SQLite for small/embedded cases) for new projects unless you have a concrete, demonstrated reason not to — per Pavlo's explicit recommendation.

Checklist for this week:
- [ ] Load `Examples/Lecture1-music-store-relational-algebra.sql` into SQLite/Postgres and run each labeled query block.
- [ ] Pick one table in a system you maintain and check: does its primary key risk a real-world collision (a natural key), or is it a surrogate key?
- [ ] Find one join in a query you maintain and check whether an explicit `ON` predicate is used (rather than an implicit/natural join) — rewrite it explicitly if not.
- [ ] Skim the official Lecture 1 slides/notes (https://15445.courses.cs.cmu.edu/fall2025/slides/01-relationalmodel.pdf) before Lecture 2, which the lecture assumes as background for SQL.

## What the source doesn't tell you — community perspective
- **The relational model's "simplicity" is itself a contested claim, not settled fact.** Multiple academic surveys note SQL — the dominant realization of the relational model — has long been criticized as "non-comprehensive" and "quirky," and that commercial SQL implementations don't fully satisfy Codd's own 12 rules for relational systems (e.g., `ORDER BY` imposes an ordering on output, contradicting the model's "relations are unordered sets" premise). *(Source: "Chapter 1: Architectures in relational databases," Academia.edu, 2024; Grokipedia "Relational model" article.)*
- **Relational algebra provably cannot express recursive queries** (e.g., "find everyone reachable from X," organizational-chart traversal, bill-of-materials trees) — this is a known theoretical limit, not a lecture omission. SQL closed this gap only with the `WITH RECURSIVE` / recursive CTE construct added in the SQL:1999 standard, explicitly built as "an extension beyond relational algebra, grafted onto SQL because real data is sometimes recursive." With recursive CTEs, SQL becomes provably Turing-complete — a capability the seven original 1970 operators never had. *(Sources: "The Recursion Problem in Relational Algebra," dev.to, 2026; CMU's own Lecture 2 "Modern SQL" notes, https://15445.courses.cs.cmu.edu/fall2025/notes/02-modernsql.pdf.)*
- **The relational-vs-NoSQL "debate" the lecture gestures at (document/JSON models) has already partly resolved by convergence, not by one side "winning."** Post-2010 SQL standards and engines (Postgres, MySQL, SQL Server) have folded JSON/XML storage and querying directly into the relational engine, giving much of NoSQL's schema flexibility inside a relational system — while document databases like MongoDB have added multi-document transactions to claw back some of relational's consistency guarantees. Current industry consensus (2024–2026 sources) treats this less as "relational won" and more as "the two models borrowed each other's strongest features." *(Source: "Beyond the Hype: A Realistic Guide to Choosing Between SQL and NoSQL," dev.to, 2026; "The Architect's Dilemma," thunderscan.esapiens.ai, 2026.)*

## Deeper commentary — how this applies to your setup specifically
Reasonable assumption: as an experienced backend engineer coming from a Java/Spring/Oracle/Mongo background, you've almost certainly already internalized the relational model's *practical* API (JPA entities, `@OneToMany`/`@ManyToMany`, foreign-key constraints) without necessarily having seen the *algebra* underneath it. The useful translation to carry forward: every Spring Data JPA repository method that compiles down to a `WHERE` clause is literally a σ (select) operator; every `@Query` projection to a DTO is a π (projection); every `@ManyToMany` with a `@JoinTable` is exactly this lecture's `artist_album` junction table, generated for you by Hibernate instead of hand-written. The lecture's closing point about query-plan ordering (filter-before-join vs. join-before-filter) is the single most common silent performance bug in ORM-backed systems: an ORM that naively joins two entity graphs before applying a `WHERE` clause (rather than pushing the predicate down into the join) produces exactly the "trillion-row join then filter" anti-pattern Pavlo warns about — worth checking the generated SQL (not just the JPQL/HQL) on any slow Spring Data query. Your Mongo experience is also directly relevant to the "what the source doesn't tell you" section above: Mongo's historical durability tradeoffs (the lecture's SurrealDB example is structurally the same failure mode) and its recent addition of multi-document transactions are both concrete instances of the relational/non-relational convergence described there.

## In your own words
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run every query block in `Examples/Lecture1-music-store-relational-algebra.sql` and confirm you can map each one back to its relational-algebra operator (σ, π, ×, ⋈, ∪/∩/−) from memory.
- [ ] Audit one real schema you maintain for a hidden many-to-many relationship currently modeled as one-to-many (the album/artist mistake) — decide whether a junction table is overdue.
- [ ] Read the official Lecture 1 notes (https://15445.courses.cs.cmu.edu/fall2025/notes/01-relationalmodel.pdf) before Lecture 2 — the lecture assumes this as background for the SQL lecture that follows.

## Questions / things to decide
- Whether to build a toy "Project 0"-style exercise in this vault's Examples/ folder later in the course, once BusTub-style projects are covered in more depth, or keep this course's notes purely conceptual like this one.
- Whether your own schemas (at work or in side projects) should be audited now for missing junction tables, or deferred until a concrete bug/limitation forces the issue.

## Practice
- Exercises: [[Lecture 1 - Exercises]] · Answers: [[Lecture 1 - Exercises - Answers]]
- Quiz: [[Lecture 1 - Quiz]] · Answers: [[Lecture 1 - Quiz - Answers]]
- First-principles assignments: [[Lecture 1 - First-Principles Assignments]] · Answers: [[Lecture 1 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture1`

## Sources (external, beyond the original material)
- [15-445/645 Database Systems (Fall 2025) — Lecture 2 Modern SQL notes](https://15445.courses.cs.cmu.edu/fall2025/notes/02-modernsql.pdf) — official course notes on relational algebra vs. SQL, recursive CTEs, Turing-completeness
- [CMU 15-445/645 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official schedule, slides, notes
- ["The Recursion Problem in Relational Algebra," dev.to](https://dev.to/maxclerkwell/the-recursion-problem-in-relational-algebra-24l2) — why relational algebra can't express recursive queries, and how SQL:1999 closed the gap
- ["Beyond the Hype: A Realistic Guide to Choosing Between SQL and NoSQL Databases," dev.to](https://dev.to/talo_oyweka_d7847a162c1ad/beyond-the-hype-a-realistic-guide-to-choosing-between-sql-and-nosql-databases-3eif) — current (2026) consensus on relational/NoSQL convergence

## Footnotes
[^1]: Codd, E. F. "A Relational Model of Data for Large Shared Data Banks." CACM, 1970 — the paper underlying the relational model discussed throughout, and referenced directly by the lecture's historical account of the 1974 Ann Arbor conference (~40:25–41:59).
[^2]: Bachman, Charles. "The Programmer as Navigator." CACM, 1973 (Turing Award lecture) — the CODASYL/navigational paper the lecture contrasts against the relational model (~36:40–39:07).
[^3]: Transcript timestamp ~41:46: a YouTube commenter (cited in-video via the lecture's own comment thread, not authoritative on its own) notes C. J. Date was present at the 1974 conference as Codd's collaborator and wrote one of the first database textbooks.

## Claude's pick — what I'd flag as most important
- The three-principle definition of the relational model (sets of tuples; relationships via values not pointers; declarative high-level access) is the single most reusable idea in this lecture — every later lecture's storage/execution/optimization machinery exists to make that third principle (declarative access) actually fast.
- The flat-file "strawman" section (19:37–27:42) is worth re-reading any time you're tempted to roll your own lightweight data storage instead of reaching for Postgres/SQLite — it's a concrete checklist of exactly what you'd be re-inventing badly.
- The closing point about query-plan ordering (filter-before-join) is the practical payoff of the whole lecture: it's the one piece of relational-algebra theory that maps directly onto "why is my query slow," which you'll hit immediately once SQL and query optimization are covered.

## Related
- Previous: none (this is Lecture 1)
- Next: [[Lecture 2 - Modern SQL]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
