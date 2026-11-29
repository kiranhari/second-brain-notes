---
title: "Chapter 3: Data Models and Query Languages"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 3
tags: [book-notes, data-models, query-languages, graph-databases, beginner-friendly]
status: done
---

# Chapter 3: Data Models and Query Languages

> [!cite] Source reference
> *Designing Data-Intensive Applications*, 2nd Edition, Martin Kleppmann & Chris Riccomini. O'Reilly Media. Chapter 3: "Data Models and Query Languages." Source: the user's uploaded PDF.

> [!summary] One-line takeaway
> There is no single best way to structure data: relational, document, graph, event-sourced, and DataFrame models each make different relationships and queries easy or awkward, so the right choice depends on the shape of your data's relationships, not on which model is newest or most popular.

## Prerequisite concepts (read this first if you are new to this topic)

- **Schema.** The structure a piece of data is expected to follow (which fields exist, their types). A schema can be enforced by the database (schema-on-write) or just assumed by the application code (schema-on-read).
- **Foreign key.** A column in one table that stores the ID of a row in another table, used to link related records together without duplicating data.
- **Join.** Combining rows from two or more tables based on a matching column (often a foreign key), so you can pull related data together in one query result.
- **JSON (JavaScript Object Notation).** A lightweight, nested, human-readable text format for structuring data (objects with key-value pairs, arrays, strings, numbers). Used throughout this chapter as the usual format for "document" data.
- **Index.** A separate data structure a database maintains so it can find rows matching a condition quickly, without scanning the whole table (Chapter 4 explains how these are built).

## Why this chapter matters

Chapter 1 gave you trade-off vocabulary; Chapter 2 gave you measurement vocabulary. This chapter gives you modeling vocabulary: the actual shapes data can take (relational, document, graph, event log, DataFrame) and the query languages built for each. Every later chapter on storage engines (Ch. 4), encoding (Ch. 5), and stream processing (Ch. 11-12) assumes you already understand these models and why an application might pick one over another.

## Direct quotes from the source

> [!quote] On why data models matter so much
> "Data models are perhaps the most important part of developing software, because of the profound effect they have not only on how the software is written, but also on how we think about the problem that we are solving."

> [!quote] On declarative versus imperative query languages
> "[Declarative query languages] specify the pattern of the data you want, what conditions the results must meet and how you want the data to be transformed, but not how to achieve that goal. The database system's query optimizer can decide which indexes and join algorithms to use."

> [!quote] On the normalization trade-off
> "As a general principle, normalized data is usually faster to write (since there is only one copy) but slower to query (since it requires joins); denormalized data is usually faster to read (fewer joins) but more expensive to write."

> [!quote] On "schemaless" being a misleading term
> "Document databases are sometimes called schemaless, but that's misleading as the code that reads the data usually assumes some kind of structure, that is, there is an implicit schema, but it is not enforced by the database. A more accurate term is schema-on-read."

> [!quote] On event sourcing's core idea
> "If we are going to derive one data representation from another anyway, we can choose different representations that are optimized for writing and reading, respectively... Perhaps the simplest, fastest, and most expressive way of writing data is an event log."

> [!quote] On the chapter's closing judgment
> "To some degree, one model can often be emulated in terms of another model, for example, graph data can be represented in a relational database, but the result can be awkward, as we saw with the support for recursive queries in SQL."

## The chapter in full (so you never need to go back to the source)

### Layers of data models

Software is built from layers of data models stacked on each other: application objects, a general-purpose data model (JSON, relational tables, graph), the storage engine's on-disk byte representation (Chapter 4), and finally electrical/physical hardware representation. Each layer hides the complexity below it, letting different groups (database vendors, application developers) collaborate through a clean interface. This chapter is about layer 2: the general-purpose data model you choose to express your application's concepts in.

**Declarative vs. imperative query languages.** SQL, Cypher, SPARQL, and Datalog are all declarative: you describe *what* result you want (conditions, sorting, grouping), and the database's query optimizer decides *how* to get it (which indexes, which join order). This is more concise than an imperative algorithm (as you'd write in Python or Java) and, crucially, lets the database improve performance (e.g., parallelizing across cores/machines) without you having to change your query.

### Relational versus document models

**Historical context.** The relational model (Codd, 1970) organizes data into tables (relations) of rows (tuples). It beat out competitors (network model, hierarchical model, object databases, XML databases) through the 1980s-2000s. The 2010s "NoSQL" movement pushed new data models, schema flexibility, and horizontal scalability, and "NewSQL" aimed to combine NoSQL-style scaling with relational guarantees; both terms have faded as their ideas became mainstream. The lasting legacy of NoSQL is the popularity of the **document model** (JSON-based), originally popularized by MongoDB/Couchbase, though most relational databases now support JSON too.

**The object-relational mismatch.** Object-oriented application code and relational tables don't line up naturally, an "impedance mismatch" (borrowed from electronics, where mismatched circuit impedance causes signal loss). **Object-relational mapping (ORM)** frameworks (ActiveRecord, Hibernate) reduce this boilerplate but are frequently criticized: they can't fully hide the mismatch, they're mostly OLTP-only (data engineers still need the raw relational schema for analytics), diverse data systems (search, graph, NoSQL) often have weak ORM support, auto-generated schemas can be inefficient, and ORMs make it easy to accidentally write the **N+1 query problem** (fetching N related rows with N separate queries instead of one join). ORM advantages: less translation boilerplate for well-suited data, built-in caching, and help with schema migrations.

**Document model for one-to-many relationships.** A résumé (LinkedIn-style profile) illustrates the trade-off directly. Relationally, you'd split positions, education, and contact info into separate tables with foreign keys back to the user (Figure 3-1). As a JSON document, the whole tree nests naturally in one place (Example 3-1). JSON has better **locality**: fetching a profile relationally needs either multiple queries or a messy multiway join, while the JSON version is one self-contained read. The one-to-many relationship here forms a tree (Figure 3-2). The book notes a genuine boundary condition: this is sometimes called "one-to-few" since a résumé has only a handful of positions; if the collection were genuinely huge (e.g., thousands of comments on a celebrity post), embedding them all in one document becomes unwieldy, and the relational/separate-table approach is preferable instead.

### Normalization, denormalization, and joins

Whether to store a region as a plain string ("Washington, DC") or an ID referencing a standardized list is the normalization question. Reasons to normalize (use an ID): consistent spelling, avoiding ambiguity (two places sharing a name), easy global updates (change it once), localization support, and better search (a region ID can encode facts like "on the US East Coast" that a bare string can't). **Normalized** data duplicates nothing (human-meaningful info lives in exactly one place, referenced by ID elsewhere); **denormalized** data duplicates the human-meaningful text directly into every record that uses it. Normalization's upside: IDs never need to change even if what they refer to does, so updates don't need to propagate. Its downside: every display requires a join (or application-level lookup) to resolve the ID.

Document databases are often associated with denormalization, partly because JSON makes embedding extra fields easy, partly because many document databases have weak or no join support (forcing two-step application-level lookups, though MongoDB's `$lookup` aggregation operator is a partial exception).

**General trade-off:** normalized data is usually faster to write (one copy to update) but slower to query (needs joins); denormalized data is faster to read (no joins) but more expensive to write (multiple copies to keep in sync) and riskier for consistency if a crash happens mid-update (atomic transactions, Chapter 8, help here). Normalization tends to suit OLTP (fast reads and writes both matter); denormalization tends to suit analytics (bulk writes, read-heavy, consistency pressure is lower). At small-to-moderate scale, normalized is usually the simpler default; at very large scale, join costs can start to bite.

**Worked case: the social-network timeline revisited.** Chapter 2's materialized timeline is a denormalized cache of a join (posts joined with follows). Crucially, the real implementation (e.g., at X/Twitter) doesn't denormalize everything: it stores only post IDs and sender IDs in the precomputed timeline, not the full post text or username, since likes, replies, usernames, and profile photos change constantly, and denormalizing fast-changing data would both go stale and bloat storage. Reading a timeline still requires two joins at read time, resolving post IDs to content and sender IDs to profile info, a process nicknamed **hydrating the IDs** (essentially a join performed in application code). The lesson: joins at read time are not inherently an obstacle to building scalable, high-performance services, hydration parallelizes well and its cost doesn't scale with your follow/follower counts. Deciding what to denormalize is never one-size-fits-all; it depends on how often the data changes and your read/write cost profile.

### Many-to-one and many-to-many relationships

A region reference is **many-to-one** (many people, one region each). If organizations/schools become referenced entities too, you get **many-to-many** (a person can have many employers; an employer has many past employees), typically represented relationally as an **associative/join table** (Figure 3-3), one row per person-organization pairing, each row holding both foreign keys. Many-to-many relationships are awkward to fit inside one self-contained JSON document (Figure 3-4 shows one approach: group what fits naturally, reference the rest); they fit the normalized relational approach more naturally. These relationships often need querying "both directions" (which orgs did this person work for; which people worked at this org), handled relationally via secondary indexes on both foreign-key columns (Chapter 4), or, if denormalized by storing IDs on both sides, risk the two copies drifting out of sync.

### Star and snowflake schemas for analytics

Data warehouses conventionally use a **star schema**: a central **fact table** (one row per event, e.g. one sale) surrounded by **dimension tables** (foreign-keyed "who/what/where/when/how/why" context for each event, e.g. product, store, customer, date, promotion), visually resembling a star with the fact table at the center (Figure 3-5). Fact tables can be enormous (petabytes at large enterprises) since every individual event is captured for maximum later analytical flexibility. A **snowflake schema** further normalizes dimensions into subdimensions (e.g., product → brand, category as separate referenced tables); star schemas are usually preferred anyway since they're simpler for analysts to query directly, even though less normalized. Warehouse tables are often very wide (100+ columns common). Star/snowflake schemas are mostly many-to-one relationships; genuinely different relationship shapes (e.g., a multi-item purchase) just get denormalized into repeated fact rows sharing the same customer/store/timestamp. Some warehouses go further still with **one big table (OBT)**: precomputing the fact-to-dimension joins into one wide denormalized table, trading storage space for query speed, which is fine for analytics since historical event logs rarely change, unlike OLTP data.

### When to use which model

Document model strengths: naturally tree-shaped (one-to-many/one-to-few) data where the whole tree is usually loaded together; schema flexibility; locality performance; a closer match to in-application object structures; and native support for user-defined ordering (e.g., drag-and-drop reorderable lists stored directly as a JSON array, versus relational databases needing tricks like integer-gap sorting, linked lists of IDs, or fractional indexing). Document model weaknesses: you can't reference a nested item directly (only by path, e.g. "the second position in user 251's list"), and many-to-many relationships don't fit naturally, the relational "shredding" (splitting a tree into many tables) alternative, by contrast, can produce cumbersome schemas and awkward application code when the data really is document-shaped.

**Schema-on-read vs. schema-on-write**, a direct analogy to dynamic vs. static type checking, with the same unresolved debate about which is "better." Schema-on-write (relational default): the database enforces structure at write time. Schema-on-read (typical document-database default, also true of most JSON support in relational databases): structure is implicit, assumed only when data is read, not enforced at write time. The difference shows up sharply during data format changes (e.g., splitting a single "name" field into first/last): schema-on-read just starts writing new-shaped documents and patches old-shaped ones at read time in application code; schema-on-write typically runs an explicit migration (`ALTER TABLE` + backfilling `UPDATE`), fast for adding a nullable column, but potentially slow for large tables needing a full rewrite (tools exist for background, zero-downtime migrations, though this remains operationally hard at scale; a `NULL`-default column plus read-time backfill sidesteps this, mimicking the document-database approach). Schema-on-read is specifically advantageous for genuinely heterogeneous data (many different object types not worth separate tables, or structure dictated by an external system outside your control); when every record genuinely has the same shape, an enforced schema is a useful documentation/safety mechanism, not a burden.

**Data locality for reads and writes.** A document is typically stored as one contiguous encoded string (JSON/XML/BSON), so loading the *entire* document at once is fast (good if your access pattern usually needs most of the document, e.g. rendering a full page), but wasteful if you only need a small part, and updates typically require rewriting the whole document. This locality technique isn't exclusive to documents: Google Spanner lets you declare that a table's rows should be interleaved within a parent table; Oracle offers multi-table index cluster tables; Bigtable/HBase/Accumulo's wide-column model uses column families for a similar purpose.

**Query languages for documents** vary far more than relational SQL: some document stores offer only key-value access by primary key, others add secondary indexes or rich query languages (XQuery/XPath for XML; JSON Pointer/JSONPath as JSON equivalents; MongoDB's aggregation pipeline, a JSON-syntax declarative language roughly as expressive as a SQL subset, for example computing a monthly-sightings aggregate is a `$match`+`$group` pipeline, directly comparable to a SQL `WHERE`+`GROUP BY` query).

**Convergence.** Document and relational databases have grown toward each other over time: relational databases added JSON types, operators, and the ability to index inside documents; several document databases (MongoDB, Couchbase, RethinkDB) added joins, secondary indexes, and declarative query languages. The book notes this convergence is good news in practice, since real applications often want both models' strengths simultaneously (relational-style references *and* schema flexibility in different parts of the same system). Interestingly, Codd's 1970 relational proposal itself already allowed nested, JSON-like "nonsimple domains," an idea SQL only properly caught up to over 30 years later.

### Graph-like data models

When many-to-many relationships are pervasive (not just occasional), modeling data as a **graph** (vertices/nodes/entities + edges/relationships/arcs) becomes natural. Common examples: social graphs (people, "knows" edges), the web graph (pages, hyperlink edges), road/rail networks (junctions, route edges) — each supporting well-known algorithms (shortest path for navigation, PageRank for web ranking). Graphs can be stored as an **adjacency list** (each vertex stores IDs of its one-hop neighbors, good for traversal) or an **adjacency matrix** (good for machine-learning-style linear algebra, see DataFrames below). Graphs aren't limited to one vertex "type": Facebook's single graph mixes people, places, events, check-ins, comments; search engines build **knowledge graphs** of real-world entities (people, places, organizations) from crawled web text, some (e.g. Wikidata) published in structured form directly.

The chapter's running example (Figure 3-6): Lucy (born Idaho, USA) married to Alain (born Saint-Lô, France), both now living in London, UK, with nested within-relationships up through state/région → country → continent. This deliberately shows things awkward in a plain relational schema: different countries' regional hierarchies (France's départements/régions vs. the US's counties/states), historical quirks (a country within a country), and mixed granularity (Lucy's residence is city-level, her birthplace only state-level).

**Property graphs** (implemented by Neo4j, Memgraph, KùzuDB, and others): each vertex has a unique ID, a label (type string), its outgoing/incoming edges, and key-value properties; each edge has a unique ID, a tail vertex, a head vertex, a label (relationship type), and its own key-value properties. This maps naturally onto two relational tables, `vertices` and `edges` (Example 3-3), with indexes on both `tail_vertex` and `head_vertex` so you can traverse forward and backward efficiently; it's essentially a generalized many-to-many join table that can hold many different relationship *types* in one place while staying schema-flexible (any vertex can connect to any other). One named limitation: an edge connects exactly two vertices, so representing a three-or-more-way relationship (that a relational join table could do with multiple foreign keys on one row) needs either an extra vertex standing in for that row, or a hypergraph. Property graphs are praised for **evolvability**: new relationship types or properties can be added without restructuring existing data.

**Cypher** (originally Neo4j's language, now the open `openCypher` standard; also supported by Memgraph, KùzuDB, Amazon Neptune, Apache AGE) uses arrow notation to both create and match patterns: `(idaho) -[:WITHIN]-> (usa)` creates/matches a `WITHIN`-labeled edge. The book's running query, "find people who emigrated from the US to Europe," is four lines in Cypher using `-[:WITHIN*0..]->` (follow a chain of `WITHIN` edges zero-or-more times, like a regex `*` operator) to handle an arbitrary-depth location hierarchy.

**Graph queries in SQL** are possible (graph data fits relational tables, Example 3-3) but clumsy: a graph traversal needs a *variable* number of joins (unknown in advance), unlike typical SQL queries. SQL's `WITH RECURSIVE` common table expressions can express this, but the book's own side-by-side comparison is stark: the same query that takes **4 lines in Cypher takes 31 lines in SQL** with recursive CTEs. This single comparison is the chapter's clearest demonstration that the right data model and query language genuinely change how expressible a problem is, not just how fast it runs. (The new **GQL** ISO standard, based on Cypher and published in 2024, aims to eventually bring more uniformity across graph databases.)

**Triple stores and SPARQL.** A triple store represents everything as `(subject, predicate, object)` statements, e.g. `(Jim, likes, bananas)`. This is conceptually equivalent to a property graph (subject = vertex; predicate+object is either an edge-to-another-vertex, or a property key-value pair if the object is a primitive value), just different vocabulary. The **Turtle** format (a subset of Notation3) is a common, fairly readable triple encoding, and semicolons let you compactly state multiple facts about the same subject. Triple stores trace back to the early-2000s **Semantic Web** effort (internet-wide, machine-readable data exchange), which didn't succeed as originally envisioned but left a real legacy: JSON-LD, biomedical ontologies, Facebook's Open Graph protocol (used for link unfurling), knowledge graphs like Wikidata, and Schema.org's structured-data vocabularies. The underlying data model is **RDF (Resource Description Framework)**; RDF triples often use full URIs for predicates specifically so that two organizations' data can be merged without silent naming collisions (their `within` and your `within` are different URIs unless you intend them to match). **SPARQL** (a recursive acronym, "SPARQL Protocol and RDF Query Language") predates and visibly inspired Cypher's pattern-matching syntax; the chapter's same running query is similarly concise in both languages, since RDF doesn't distinguish properties from edges (both are just predicates), the same pattern syntax matches both.

**Datalog**, older than both (1980s academic research, a subset of Prolog), is relational (not graph) in its underlying data model but is discussed here specifically because recursive graph-style queries are one of its particular strengths; used by Datomic, LogicBlox, CozoDB, and LinkedIn's LIquid. Facts are rows (`location(2, "United States", "country")`); **rules** define derived, queryable "virtual tables" built from existing facts or other rules (comparable to SQL views), written as `head :- body`, meaning the head is derivable whenever every pattern in the body matches. Crucially, rules can be recursive (a rule invoking itself), which is exactly what lets a rule like `within_recursive` walk an arbitrarily deep location hierarchy (Figure 3-7 traces this derivation step by step). This "build complex queries from small, composable, even self-referential rules" style is a genuinely different way of thinking than Cypher/SPARQL/SQL's more direct pattern-matching.

**GraphQL** is deliberately far more restrictive than every other language in this chapter: designed for OLTP use by client apps (mobile/web frontends) requesting a specific JSON shape matching exactly what their UI needs to render. It's intentionally limited (no recursive queries, no arbitrary ad hoc search conditions) *because* its queries come from untrusted client devices, and an expressive, unrestricted query language would open the door to accidental or intentional denial-of-service via expensive queries. The worked example (a Slack/Discord-style group chat query, Example 3-13/3-14) shows its key trade-off directly: the response duplicates sender name/photo across every message from that sender, and duplicates "replyTo" content/sender inline, rather than returning bare IDs the client would need a second round-trip to resolve, trading a larger response payload for simpler client-side rendering code. Despite "graph" in its name, GraphQL can be implemented on top of *any* backing database (relational, document, or graph); it is a client-facing API shape, not a backing data model.

### Event sourcing and CQRS

Every model discussed so far is queried in the same form it's written in. An alternative: write in one form optimized purely for writing, then derive multiple read-optimized representations from it. The simplest write-optimized form is an **event log**: an append-only, immutable sequence of self-contained, timestamped facts, you only ever append, never mutate or delete (though a later event can supersede an earlier one logically). **Event sourcing** is the practice of treating this event log as the actual source of truth and expressing every state change as an event; **CQRS (command query responsibility segregation)** is the complementary principle of maintaining separate, derived, read-optimized representations ("materialized views" or "projections") built from that write-optimized log (Figure 3-8, a conference-management example: registrations, bulk company orders, cancellations, room changes all become events, with separate materialized views for booking status, organizer dashboards, and badge-printing). A user request is a **command**; once validated (e.g., enough seats available), it becomes an immutable **event** appended to the log, events are conventionally named in the past tense ("the seats were booked") since they record something that *already happened*, even a later cancellation is a new event layered on top, not a rewrite of the original.

A star-schema fact table and an event log are similar (both are historical records of things that happened), but differ in two important ways: fact tables have one uniform column set, event logs can have many different event *types* with different shapes; and fact tables are an unordered collection, while event order is semantically essential (booking-then-cancel must process in that order, or it makes no sense).

**Advantages of event sourcing/CQRS:** events communicate developer-facing *intent* clearly ("the booking was canceled" vs. a pile of raw row updates across three tables); materialized views are reproducibly derivable, you can delete and rebuild one from the event log with corrected code whenever you find a bug, making debugging and iteration easier; you can maintain multiple views, each optimized for a different query need, in different databases/data models, even purely in-memory if recomputing from the log on restart is acceptable; adding new views or new event types/properties is straightforward and doesn't disturb old events; a bad event can be reversed with a new, later deletion event rather than requiring destructive edits, directly reducing irreversible actions in the system (tying back to Chapter 2's evolvability principle); the log doubles as a genuine audit trail, valuable under regulatory auditability requirements; and append-only sequential writes typically sustain higher throughput than regular database writes, smoothing out load spikes since downstream materialized-view builders can catch up at their own pace.

**Disadvantages:** external, *mutable* reference data (e.g., a currency exchange rate) embedded into event processing breaks reproducibility unless you either snapshot the rate directly into the event, or guarantee a historical-rate lookup always returns the same value for the same timestamp; immutability directly conflicts with personal-data deletion rights (e.g., GDPR) when an event log spans multiple users, mitigations like storing personal data outside the event itself, or **crypto-shredding** (encrypting it with a key you can later destroy), both add real complexity to recomputing derived state later; and reprocessing events with real external side effects (e.g., sending confirmation emails) needs deliberate care to avoid re-triggering them on every rebuild. Purpose-built systems exist (EventStoreDB, MartenDB, Axon Framework), or you can build it atop a message broker like Kafka with stream processors maintaining the views (Chapter 12). The one non-negotiable requirement: every materialized view must process events in *exactly* the same order as the log, which Chapter 10 shows is genuinely hard to guarantee in a distributed system.

### DataFrames, matrices, and arrays

DataFrames (R, Python's Pandas, Apache Spark, ArcticDB, Dask) resemble a relational table or spreadsheet, supporting relational-like bulk operations (apply-to-all-rows, filter, group-and-aggregate, and `merge`, the DataFrame term for what a database calls a join). Unlike SQL's declarative style, a DataFrame is typically manipulated through an incremental sequence of commands, "wrangling" matching how data scientists iteratively explore a private local copy of a dataset before sharing results. DataFrames are commonly used to transform relational-shaped data into a **matrix** (the shape most ML algorithms expect as input): Figure 3-9 shows user-movie ratings pivoted into a sparse user×movie matrix (many empty cells, which sparse-array libraries like NumPy handle efficiently, unlike a relational table with many thousands of near-empty columns). Nonnumerical columns get converted to numbers for this purpose: dates get scaled to a numeric range; small fixed-category fields (e.g., movie genre) get **one-hot encoded** (one column per possible category, 1 if that row has it, 0 otherwise, naturally generalizing to multi-category rows too). Once in matrix form, data becomes usable with linear algebra, the mathematical basis of most ML algorithms. Specialized **array databases** (e.g., TileDB) store large multidimensional number arrays directly, common for scientific data (geospatial raster grids, medical imaging, astronomical observations); DataFrames are also used in finance for time-series data (asset prices/trades over time), and have been added to batch frameworks like Spark and Flink given their popularity with data scientists (Chapter 11).

### Chapter summary, and what's deliberately left out

The relational model remains dominant, especially in data warehousing/BI, despite being over 50 years old. The document model suits tree-shaped, rarely-cross-referenced data; graph models suit densely interconnected, variable-depth-traversal data (served well by Cypher/SPARQL/Datalog's recursive queries); DataFrames bridge relational data and the multidimensional arrays ML needs. Models *can* emulate each other (graph-in-relational via join tables) but often awkwardly, as the 4-line-Cypher-vs-31-line-SQL comparison showed directly. Databases increasingly blend models (relational databases gaining JSON/graph support; document databases gaining joins) rather than staying purist. A shared theme across non-relational models: they typically don't *enforce* a schema, but your application code still assumes some structure regardless, the real question is only whether that schema is explicit (schema-on-write) or implicit (schema-on-read), never truly absent.

The book explicitly flags data models it chose not to cover in depth: genome/DNA sequence-similarity search (needs specialized software like GenBank, not covered by any model in this chapter); double-entry-accounting ledgers (financial systems, representable relationally, but also served by specialist databases like TigerBeetle, and the basis of cryptocurrency/blockchain distributed ledgers); and full-text search (treated as its own large specialist subject, touched on only briefly elsewhere in the book, under "Full-Text Search").

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Relational model | Data as tables (relations) of rows (tuples); dominant since the 1980s |
| Document model | Nested, tree-shaped JSON/XML-style records; popularized by NoSQL/MongoDB |
| Impedance mismatch | The awkward translation between in-memory objects and relational tables |
| ORM | Framework reducing object-relational translation boilerplate (with real trade-offs) |
| N+1 query problem | Accidentally running N extra queries instead of one join, often via an ORM |
| Normalization | Storing a fact once, referenced by ID elsewhere; denormalization duplicates it |
| Star schema / fact table / dimension table | Central event table + surrounding context tables, the standard warehouse shape |
| Snowflake schema | A star schema with dimensions further normalized into subdimensions |
| One big table (OBT) | Precomputed, fully denormalized fact+dimension warehouse table |
| Schema-on-write / schema-on-read | Structure enforced at write time, vs. assumed only when reading |
| Data locality | Storing related data contiguously so it's fetched together in one read |
| Hydrating IDs | Resolving stored IDs into human-readable content, a join done in application code |
| Graph (vertices/edges) | Nodes plus the relationships (edges) connecting them |
| Property graph | Vertices/edges each with a label and key-value properties (Neo4j/Cypher model) |
| Triple store / RDF | Data as (subject, predicate, object) triples; the Semantic Web's data model |
| Cypher | Declarative property-graph query language, arrow-pattern syntax |
| SPARQL | Declarative query language for RDF triple stores, predates and inspired Cypher |
| Datalog | Rule-based, recursive relational query language; rules can invoke themselves |
| GraphQL | Restrictive, client-driven JSON query language for OLTP frontends, any backing DB |
| Event sourcing | Treating an immutable, append-only event log as the actual source of truth |
| CQRS | Deriving separate, read-optimized materialized views from a write-optimized log |
| Crypto-shredding | Deleting encrypted personal data by destroying its decryption key |
| DataFrame | Tabular, incrementally-manipulated data structure used for data science/ML prep |
| One-hot encoding | Representing a category as one all-zero-except-one-1 column per possible value |

## Explain it simply (the Feynman test)

Think of three ways to organize your family's recipe collection. **Relational (tables)**: one binder of recipe cards, one binder of ingredient info, one binder of nutrition facts, each card cross-references the others by a recipe number. Looking up a full recipe means flipping between binders, slower, but you only ever write each ingredient's info once. **Document (JSON)**: each recipe is its own single sheet with everything about it written directly on that one sheet, ingredients, nutrition, steps, all together. Reading one recipe is instant, grab one sheet. But if a nutrition fact changes, you have to find and fix it on every sheet that mentions it. **Graph**: imagine instead you care mostly about connections, "which recipes use this ingredient," "which recipes did Grandma teach Mom," you'd draw a web of recipe-cards connected by strings to ingredient-cards and person-cards, and following strings (even long chains of them) is what this format is built for, in a way flipping through binders never could be.

**Event sourcing**, simply: instead of keeping one "current" whiteboard that you erase and rewrite every time something changes, you keep a diary, you only ever add a new entry ("today Sam canceled his seat"), never erase an old one. If you want to know "what's the current state," you read the whole diary from the start and tally it up, and if your tallying method had a bug, you can just re-read the same diary with corrected math, nothing was ever lost by erasing.

**GraphQL**, simply: it's like ordering at a sandwich counter where you list exactly the ingredients you want, no more, no less, and the sandwich comes back built exactly to that list. A plain API endpoint is more like a fixed combo meal, you get everything on it whether you wanted the pickles or not.

## First-principles breakdown

**Claim: "No single data model is universally best, the right choice depends on your data's actual relationship shape."** Decompose this to fundamentals: a data model is, underneath, a physical storage layout decision, and physical layouts trade off locality against flexibility. A document's storage layout (one contiguous blob) is optimal when the thing you usually need is "everything about this one entity, all at once", a graph's layout (explicit, independently-addressable connections) is optimal when the thing you usually need is "an arbitrary-depth chain of relationships, direction and depth unknown in advance." These are genuinely different retrieval shapes, no single physical layout minimizes the cost of both simultaneously, which is precisely what the book's own 4-line-Cypher-vs-31-line-SQL comparison demonstrates empirically, not just asserts. The hidden boundary condition: this claim is about *retrieval shape*, not about team familiarity or tooling maturity, in practice, a team's existing SQL expertise is a completely legitimate reason to accept a worse-fitting model for a given problem, the first-principles claim only tells you which model is a *structural* fit, not which model is the pragmatically correct business decision given your team's constraints.

**Claim: "Schema-on-read and schema-on-write are both valid, neither one 'wins.'"** The underlying mechanism: a schema check happening at write time catches a structural mistake at the moment you have the most context to fix it (the exact request that caused it), while a schema check (implicitly) happening at read time defers that cost to every future reader, who must handle every structural variant that has *ever* been written. This is a straightforward cost-shifting trade, write-time enforcement front-loads cost onto the write path and every future schema-change migration; read-time enforcement front-loads cost onto every read path, forever, for every historical shape that ever existed. The ground truth this depends on: whether your data's "true" shape is genuinely stable and uniform (write-time enforcement is then nearly free and valuable) or genuinely heterogeneous/externally-dictated (write-time enforcement would then just be rejecting or warping legitimately-different-shaped data). Neither approach eliminates the underlying heterogeneity of real-world data, it only decides which part of your system's lifetime absorbs the cost of handling it.

## Visual representation

![Figure 3-1 from the book: Using a relational schema to represent a LinkedIn profile](Images/Ch3-Figure-3-1-relational-linkedin-profile.png)
*Figure 3-1 (the book's own diagram, cropped from the source PDF): a résumé split across users/positions/education/contact_info/regions tables, each row needing a join back to the user.*

```mermaid
flowchart TD
    U[users table\nid, first_name, last_name, region_id] --> P[positions table\nuser_id FK, job_title, organization]
    U --> E[education table\nuser_id FK, school_name, start, end]
    U --> C[contact_info table\nuser_id FK, type, url]
    U --> R[regions table\nid, region_name]
```

![Figure 3-5 from the book: A star schema for a data warehouse](Images/Ch3-Figure-3-5-star-schema.png)
*Figure 3-5 (the book's own diagram): fact_sales at the center, surrounded by dim_product, dim_store, dim_customer, dim_date, dim_promotion.*

```mermaid
flowchart TD
    F[(fact_sales\none row per purchase event)]
    F --- P[dim_product]
    F --- S[dim_store]
    F --- C[dim_customer]
    F --- D[dim_date]
    F --- PR[dim_promotion]
```

![Figure 3-6 from the book: Graph-structured data, the chapter's running example](Images/Ch3-Figure-3-6-graph-structured-data.png)
*Figure 3-6 (the book's own diagram): Lucy (born Idaho, USA) and Alain (born Saint-Lô, France), married, living in London, with nested location hierarchies per country.*

```mermaid
flowchart LR
    Lucy((Lucy: Person)) -->|born_in| Idaho[Idaho: state]
    Idaho -->|within| USA[United States: country]
    USA -->|within| NAmerica[North America: continent]
    Lucy -->|lives_in| London[London: city]
    Alain((Alain: Person)) -->|born_in| SaintLo[Saint-Lo: city]
    SaintLo -->|within| Manche[Manche: departement]
    Manche -->|within| Normandy[Normandie: region]
    Normandy -->|within| France[France: country]
    France -->|within| Europe[Europe: continent]
    Alain -->|lives_in| London
    Lucy ---|married| Alain
    London -->|within| England[England: country]
    England -->|within| UK[United Kingdom: country]
    UK -->|within| Europe
```

![Figure 3-9 from the book: Transforming a relational table of movie ratings into a matrix](Images/Ch3-Figure-3-9-matrix-transformation.png)
*Figure 3-9 (the book's own diagram): user_id/movie_id/rating rows pivoted into a sparse users-by-movies matrix, the shape ML algorithms expect.*

```mermaid
flowchart TD
    Start([Choose a data model]) --> Q1{Mostly one-to-many,\nwhole tree read at once?}
    Q1 -->|Yes| Doc[Document model]
    Q1 -->|No| Q2{Many-to-many relationships\nare pervasive, variable-depth traversal?}
    Q2 -->|Yes| Graph[Graph model: property graph / triple store]
    Q2 -->|No| Q3{Need arbitrary ad hoc joins,\nstrong consistency, analytics?}
    Q3 -->|Yes| Rel[Relational model]
    Q3 -->|No| Q4{Feeding an ML algorithm\nor doing numeric analysis?}
    Q4 -->|Yes| DF[DataFrame / matrix]
    Q4 -->|No| Event[Consider event sourcing + CQRS\nif write/read needs genuinely differ]
```

## Worked example - built directly in your vault

See [[Examples/Chapter 3 - One-Hot Encoding|Chapter 3 - One-Hot Encoding]] for a small, verified Python snippet turning a categorical "genre" column into one-hot encoded matrix columns, the exact transformation Figure 3-9's surrounding text describes for feeding relational data into ML algorithms.

## Real-world implementation guide

Next time you're designing a new feature's data storage:

1. **Draw your data's actual relationships first**, before picking a database. Is it mostly one-to-many trees read as a whole (lean document)? Mostly many-to-many, arbitrary-depth connections (lean graph)? Mostly tabular with ad hoc analytical joins (lean relational)?
2. **Decide normalization per-field, not per-database.** The chapter's own lesson from the timeline case study: you can normalize some fields and denormalize others in the same system, base it on how often each field changes and how it's read.
3. **If you're building a public-facing API for a frontend app**, consider whether a GraphQL-style client-driven query shape would reduce frontend-backend coordination overhead, specifically for OLTP read patterns, not for ad hoc analytics.
4. **If your system has a genuinely complex business domain with many types of state change** (bookings, cancellations, refunds), consider whether an event-sourced design would make the history and intent clearer than in-place row updates, but budget for its two real costs: external mutable data (snapshot it into the event) and personal-data deletion requirements (plan for crypto-shredding or per-user log partitioning up front, not after the fact).

This week's checklist:
- [ ] For your current project's main entity, write down: one-to-many, many-to-many, or deeply graph-like?
- [ ] Pick one field in your schema and decide, explicitly, whether it should be normalized or denormalized, and why.
- [ ] If you have a complex workflow with many state transitions, sketch what an event log for it would look like, even if you don't build it.

## What the book doesn't tell you - community perspective (2024-2025)

- Independent chapter write-ups (DEV Community, GitHub note repos covering the 2nd edition) consistently flag this chapter as one of the most "reference-shaped" in the book, useful to revisit whenever you're actually choosing a database for a new project, rather than something to internalize once and move past.
- GraphQL-specific practitioner commentary (cited directly in the book's own references, Matt Bessey's "Why, After 6 Years, I'm Over GraphQL") raises real operational friction the chapter's brief treatment doesn't dwell on: N+1-style performance problems can resurface *inside* GraphQL resolvers themselves if each nested field triggers its own backend call, and authorization/rate-limiting genuinely is harder to reason about than with fixed REST endpoints, exactly the "additional concerns" the chapter flags in passing deserve real engineering investment before shipping GraphQL at scale.
- The GQL ISO standard (2024) the chapter mentions is still, as of the book's own writing and current community discussion, in an early adoption phase, worth checking current driver/database support before assuming a given graph database already implements it, rather than Cypher or openCypher specifically.

## Deeper commentary - how this applies to your setup specifically

For a personal project, the honest default is still a relational database (PostgreSQL/SQLite) unless you already know your data is tree-shaped (then document) or densely graph-like (then a graph database). The chapter's event-sourcing section is the one part of this chapter most likely to feel over-engineered for a small project right now, it's genuinely valuable, but mainly once you have a complex, audit-sensitive, multi-step business process to model, not for a simple CRUD app.

## In your own words (fill this in yourself)

Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique across every source on learning from technical books, stronger than re-reading or highlighting.

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] Before your next project, write one sentence describing your main entity's relationship shape (tree / many-to-many / graph-like), and let that drive the database choice, not popularity or familiarity alone.
- [ ] If you use an ORM, specifically check for N+1 query problems in your most-used read paths.
- [ ] If you store any field as a plain string that could instead reference a standardized ID, weigh the normalization trade-off explicitly instead of defaulting to whichever is less code right now.
- [ ] If you're building a frontend-facing API, consider whether GraphQL's client-driven query shape fits better than a fixed REST shape for your actual read patterns.

## Questions / things to decide for your own vault

- Once Chapter 4 (Storage and Retrieval) is done, should this chapter's "data locality" discussion get a forward cross-link, since Chapter 4 explains the storage-engine mechanics behind why locality helps?
- Should the "Where Does This Go" quick-reference note (Step 5) be built once this book has more classification-heavy chapters (e.g. Chapter 7's sharding), covering both DDIA's and System Design Interview's overlapping terminology?

## Glossary (chapter-specific, beginner-oriented)

- **Tuple** - the relational-model term for a single row in a table.
- **Shredding** - splitting a document-like, tree-shaped structure across multiple relational tables.
- **Associative table / join table** - a relational table that exists purely to represent a many-to-many relationship between two other tables.
- **Adjacency list / adjacency matrix** - two ways to represent a graph's edges: a per-vertex neighbor list (good for traversal), or a 2D vertex-by-vertex grid of 0/1 values (good for linear algebra).
- **Hypergraph** - a graph where a single edge can connect more than two vertices at once.
- **Turtle** - a compact, human-readable text format for encoding RDF triples.

## Practice

- Exercises: [[Chapter 3 - Exercises]] - Answers: [[Chapter 3 - Exercises - Answers]]
- Quiz: [[Chapter 3 - Quiz]] - Answers: [[Chapter 3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 3 - First-Principles Assignments]] - Answers: [[Chapter 3 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/ddia/ch3`, see [[Designing Data-Intensive Applications - Flashcards]]

## Video

"Neo4j Live: Graph Data Processing with Cypher", an official Neo4j video on the Cypher query language covered directly in this chapter. [Watch on YouTube](https://www.youtube.com/watch?v=X9izvIMlvk0)

## Sources (external, beyond the book)

- [Designing Data-Intensive Applications Chapter 2/3 notes - DEV Community](https://dev.to/saksham_malhotra_27/designing-data-intensive-applications-chapter-2-graph-like-data-models-and-query-languages--28e1)
- [Book notes: Designing Data-Intensive Applications - DEV Community](https://dev.to/danlebrero/book-notes-designing-data-intensive-applications-2bp2)
- [Neo4j Live: Graph Data Processing with Cypher (YouTube)](https://www.youtube.com/watch?v=X9izvIMlvk0)

## Footnotes

[^4]: Edgar F. Codd. "A Relational Model of Data for Large Shared Data Banks." Communications of the ACM, volume 13, issue 6, pages 377-387, June 1970. doi:10.1145/362384.362685
[^8]: Vlad Mihalcea. "N+1 Query Problem with JPA and Hibernate." vladmihalcea.com, January 2023. Archived at perma.cc/79EV-TZKB
[^40]: Nadime Francis, Alastair Green, Paolo Guagliardo, Leonid Libkin, Tobias Lindaaker, Victor Marsault, Stefan Plantikow, Mats Rydberg, Petra Selmer, and Andres Taylor. "Cypher: An Evolving Query Language for Property Graphs." At International Conference on Management of Data (SIGMOD), May 2018. doi:10.1145/3183713.3190657
[^46]: Philip Rathle and Brad Bebee. "GQL: The ISO Standard for Graphs Has Arrived." aws.amazon.com, April 2024. Archived at perma.cc/5TEU-N2Y8
[^64]: Matt Bessey. "Why, After 6 Years, I'm over GraphQL." bessey.dev, May 2024. Archived at perma.cc/2PAU-JYRA
[^65]: Dominic Betts, Julian Dominguez, Grigori Melnik, Fernando Simonazzi, and Mani Subramanian. Exploring CQRS and Event Sourcing. Microsoft Patterns & Practices, 2012. ISBN: 9781621140164. Archived at perma.cc/7A39-3NM8
[^68]: Brent Robinson. "Crypto Shredding: How It Can Solve Modern Data Retention Challenges." medium.com, January 2019. Archived at perma.cc/4LFK-S6XE

*(The book's Chapter 3 contains 73 numbered references in full; the ones above are the most load-bearing for quotes and claims used in this note. The complete reference list is preserved in the chapter's raw extracted text for this vault's own archival purposes.)*

## Claude's pick - what I'd flag as most important

- The 4-line-Cypher-vs-31-line-SQL comparison is the single most concrete, memorable demonstration in the chapter that data-model choice is not a stylistic preference, it's a real difference in how expressible certain questions are.
- "Schemaless" document databases are not actually schemaless, they just move the schema from the database (enforced) to the application code (assumed). This reframing (schema-on-read vs. schema-on-write) is worth internalizing precisely because the word "schemaless" actively misleads people into thinking they've opted out of structure entirely.
- Event sourcing's real payoff isn't storage efficiency, it's reversibility and debuggability: being able to delete and recompute a materialized view from scratch after fixing a bug is a qualitatively different (and better) position than trying to patch already-corrupted derived state in place.

## Related

- Previous: [[Chapter 2 - Defining Nonfunctional Requirements]]
- Next: [[Chapter 4 - Storage and Retrieval]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Cheat Sheet: [[Designing Data-Intensive Applications - Cheat Sheet]]
