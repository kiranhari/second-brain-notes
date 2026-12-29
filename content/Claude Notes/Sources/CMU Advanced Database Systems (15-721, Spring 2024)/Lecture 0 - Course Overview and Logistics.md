---
title: "Lecture 0 — Course Overview and Logistics"
book: "[[CMU Advanced Database Systems (15-721, Spring 2024) - MOC|CMU Advanced Database Systems (15-721, Spring 2024)]]"
chapter: 0
tags: [book-notes, database-systems, course-notes, logistics]
status: done
---

# Lecture 0 — Course Overview and Logistics

> [!cite] Source reference
> *CMU Advanced Database Systems (15-721, Spring 2024)*, Lecture S2024 #00: "Course Overview & Logistics." Instructor: Andy Pavlo, Carnegie Mellon University ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)). Video: [S2024 #00 - Course Overview & Logistics](https://www.youtube.com/watch?v=NLycrsJ1jI8), CMU Database Group channel, published 2024, 49k+ views. Slides: [00-introduction.pdf](https://15721.courses.cs.cmu.edu/spring2024/slides/00-introduction.pdf). Course site: [15721.courses.cs.cmu.edu/spring2024](https://15721.courses.cs.cmu.edu/spring2024/). Fetched (full transcript extracted) 2026-12-28.

> [!summary] One-line takeaway
> This is a project-driven graduate course: the semester's real deliverable is a from-scratch Rust analytical database component built in a group of three, and the lectures exist to supply the state-of-the-art techniques (data formats, vectorized/compiled execution, scheduling, joins, optimization, and real production systems) those components need.

## Why this matters
This lecture carries no database-systems technical content of its own — it is the course's logistics briefing, not a technical lecture, unlike every lecture that follows it in this series. It matters anyway because it sets the shape of everything that follows: the semester is organized as five competing/collaborating group projects (scheduler, execution engine, catalog service, I/O service, query optimizer) built in Rust toward one shared system, and the technical lectures (S2024 #01 onward) are explicitly positioned as the research literature those projects should draw on, not independent topics to learn for their own sake. Skipping this note loses no database technique, but loses the frame for why the rest of the course is organized the way it is.

## Direct quotes from the source
> [!quote] On the scope of the semester
> "this semester we're specifically going to talk about analytical workloads. So, we're not going to really talk about transactions or doing write heavy workloads. It's really about how do I have large data sets and run queries on them quickly to extract new information and new knowledge from the databases."

> [!quote] On why the course looks at research papers over a textbook
> "we're really focusing here on state-of-the-art topics. We're not going to be sort of rehashing stuff that we covered in the intro class or going through the textbook... it's really about looking at the latest research paper and the latest literature on building a modern system and then seeing how we can apply that to our own."

> [!quote] On the semester-long project's real goal
> "the idea is we basically want to start building a new database management system here at Carnegie Mellon... the course is going to basically be the starting point for fleshing out some of these components we need in this larger system."

> [!quote] On the grading philosophy behind lecture notes
> "think of this as a longer version of the synopsis... you watch the lecture and summarize the slides and the key things that we're talking about into notes... you're allowed to use ChatGPT or whatever you want... but in the end you, as the student, are ultimately responsible for what the lecture notes are going to say."

## The chapter in full (so you never need to go back to the source)

### 1. Why take this course (0:00–3:00)
Pavlo frames the course around three claims: database systems remain in high demand and are "super complicated to build, super complicated to maintain and optimize"; there are genuinely unsolved problems in query processing and analytics; and the underlying skill — writing performance-aware code that accounts for data shape, workload, and hardware — transfers to any performance-sensitive software, not just databases. He notes alumni of the course have gone on to database-systems roles at well-known companies (Databricks hiring disproportionately many recent graduates), offered as social proof rather than a guarantee.

### 2. What the course actually covers (3:00–5:08)
The course teaches the modern practices of building a database management system and the systems-programming methods to implement them, scoped specifically to **analytical** (read-heavy, OLAP-style) workloads for this semester — transactional/write-heavy systems are explicitly out of scope. Beyond the techniques themselves, students are expected to produce high-performance *and* correct code, with documentation and test plans, light code review, and — because the semester-long project accumulates — experience working in a progressively larger shared codebase. The course deliberately skips material already covered in the intro DB course, favoring current research literature over a textbook.

### 3. Syllabus shape: the five topic areas (5:08–6:47)
The semester's technical content is organized into five areas, each building on the last:
1. **Data formats, encoding, and compression** — how data should be laid out to speed up access and shrink footprint.
2. **Query processing acceleration** — vectorized execution and JIT/compiled query execution, i.e., how to take a physical query plan and run it efficiently on real hardware.
3. **System-level concerns** — scheduling within and across queries, join algorithms, and network protocols between nodes and between nodes and clients.
4. **Query optimization** — emphasized as pointless to skip: "doesn't matter how fast we build our database system, if our query plan is suboptimal... all the stuff we're going to do before then doesn't actually matter."
5. **Real-world systems** — roughly a quarter of the semester reading papers from industry and startups, building a taxonomy of what techniques each real system (Snowflake, Yellowbrick, etc.) actually uses.

### 4. Prerequisites and assumed background (6:47–7:34)
The course assumes completion of CMU's intro database course (15-445/645) or an equivalent undergraduate background. Relational algebra, storage models, basic memory management, and buffer pools are assumed knowledge and will not be re-taught; classic algorithms (e.g., hash join) are revisited only through the lens of how to make them fast on modern hardware (cache-conscious, parallel), not from first principles.

### 5. Academic integrity and office hours (7:34–9:14)
Standard plagiarism/cheating policy, enforced via referral to the university's disciplinary process if violated. Office hours run twice weekly immediately after class; students with scheduling conflicts can email to arrange alternatives. Office hours cover project status, paper questions, topics beyond the lecture scope, and career/industry discussion about database jobs.

### 6. Course staff and communication channels (9:14–10:37)
One teaching assistant this semester (a PhD student who took the course as an undergraduate). Piazza is the channel for technical/project questions so the whole class benefits from answers; personal or non-project logistics go by direct email to the instructor.

### 7. Grading structure: four components (10:37–11:04)
Grading has four parts, with the semester-long project as the largest component (explicitly why the course satisfies a "software systems elective" requirement for some programs): reading synopses, lecture notes, a final exam, and the project itself.

### 8. Reading synopses (11:04–13:37)
Each class (except project-update sessions) has an assigned "primary" reading, marked in the schedule, plus optional secondary readings. Before each class, students submit a short synopsis via a Google Form covering: (1) ~3 sentences on the paper's main idea and key findings, (2) one sentence on what system the evaluation actually uses (sometimes the paper's own system, sometimes an existing system like Postgres or DuckDB that was modified), and (3) the workloads/benchmarks used in evaluation — explicitly useful later because students will need to choose a benchmark for their own project evaluation. Each student gets three penalty-free skips across the semester. Using an LLM to answer the synopsis directly, rather than to think through the paper, is explicitly discouraged as self-defeating rather than merely against the rules; copying summaries found online or from classmates is treated as plagiarism.

### 9. Lecture notes assignment (14:11–16:36)
Separate from synopses, each student is assigned (once per semester, load-balanced via a spreadsheet, swappable between students without instructor permission) to write a longer set of lecture notes covering the slides and in-class discussion — explicitly *not* tangents or ad hoc remarks the instructor makes beyond the slide content. These notes are published on GitHub and the course website for both current and future students. Using an LLM (e.g., feeding it the lecture transcript to draft a summary, then editing) is explicitly permitted and encouraged as a drafting aid, but the student remains fully responsible for factual accuracy — Pavlo cites a real past instance of an LLM inserting an incorrect technical claim ("embedded column store") that a student let stand, which was penalized.

### 10. Final exam (16:36–16:48)
A take-home, long-form final exam, questions distributed on the last day of class, due during final presentations in finals week. Explicitly not paper-recall trivia — it is designed to test synthesis: combining ideas from across the semester's readings into a new theoretical system, testing whether students understand how techniques fit together as a system, not just in isolation.

### 11. The semester-long project: context and constraints (16:48–19:01)
The project's real goal is building a new, from-scratch database management system at CMU (a joint effort with another CMU professor, Jignesh Patel), with this course's project work as the starting point for its components. The overarching design theme is **adaptivity** — whether the system can adjust a running query, or itself, based on observed data characteristics or hardware, incrementally over time. The implementation language is **Rust**, chosen despite neither the instructor nor most students knowing it beforehand — it is picked up during the semester rather than taught directly. The system has no name yet at the time of this lecture.

### 12. Project structure: groups and the five components (19:01–22:48)
Roughly 30 students form ten groups of three. Four of the five components are each assigned to *two* competing groups, who must first collaborate on a shared API specification, then independently build and compete on implementation quality/performance, with a class vote deciding the "winner" that is carried forward into future research. The fifth component, the query optimizer, is treated differently: it is judged too hard to produce a working prototype solo in one semester, so instead of two competing teams, the optimizer group collaborates on a single shared codebase (building on an existing in-house prototype, OPD, a fork of DataFusion's query-plan format without using DataFusion's own join-ordering).

The five components:
1. **Scheduler** — breaks incoming queries into tasks, distributes them across nodes, and keeps feeding tasks to nodes to keep them saturated as execution proceeds.
2. **Execution engine** — takes query-plan tasks and actually processes data; scoped to single-node execution for this course to simplify.
3. **Catalog service** — tracks database files and schema, feeding that information to the optimizer and scheduler so they can generate physical plans.
4. **I/O service** — retrieves data blocks from disk or an object store, distributes them to nodes, and maintains a local ephemeral cache to avoid repeated expensive object-store calls.
5. **Query optimizer** — combines rule-based heuristics and cost-based search to pick a physical plan for an incoming SQL query; the one component built collaboratively rather than competitively, for the capacity reasons above.

Other components may be built "from scratch" but with explicit permission to take heavy inspiration from open-source references (DataFusion for execution-engine ideas; Meta's Velox, in C++, as another reference) as long as borrowed code is not passed off as original work.

### 13. Project milestones across the semester (22:48–24:15)
Four milestones: a project proposal (due January 31 in this offering), two monthly status updates, a final presentation during finals week, and a mandatory final code drop on GitHub. The explicit purpose of the incremental milestones is to avoid a "disappear until May" failure mode — regular visibility means problems surface early and the class collectively tracks how every group's component is progressing.

### 14. The project proposal and the API specification (24:15–28:10)
The proposal (due in two weeks in this offering) has three parts: a 1–2 page markdown implementation plan, a 5-minute in-class presentation covering the high-level approach *and* the testing plan for correctness, and a separate API specification for the student's component. The API-specification requirement exists because the five components interoperate like microservices — e.g., the execution engine needs physical plans from the optimizer/scheduler in a format it can consume — so the interface must be agreed on up front. An API spec should define exposed operations, input/output encodings (e.g., Parquet or another format for data blocks), and status/error-code handling; authentication and security are explicitly out of scope since this is a research prototype.

Groups building the *same* component must agree on one shared API (coordinated through a designated "liaison" per group) so that whichever implementation eventually wins can be swapped in without breaking the rest of the system, and so the two competing groups can reuse the same end-to-end test infrastructure. Rather than designing APIs from scratch, groups are pushed toward reusing existing real-world API shapes — e.g., the catalog service should expose something close to the Apache Iceberg API; the optimizer group could look at Calcite; the execution engine could follow DataFusion's conventions.

### 15. Status updates, design docs, and the final drop (28:10–30:42)
The two in-semester status updates are 5-minute presentations covering progress, plan changes, surprises (what was harder or easier than expected), test-coverage numbers, and any live demos. Each update is paired with a continuously-maintained design document, so the end-of-semester writeup is a cumulative update rather than something written from scratch under deadline pressure. Liaisons between competing-group pairs also coordinate benchmark/test design in advance so a true apples-to-apples performance and correctness comparison is possible at the end, run on dedicated CMU machines that the liaison is responsible for scheduling. No project is considered complete without the final code drop: all GitHub review comments addressed, full test coverage, and documentation clean enough that a future class (or a student continuing the work as a thesis/capstone) could pick it up without the original author present.

### 16. Integrity in code reuse, and wrap-up (30:42–32:19)
The same academic-integrity expectation extends to code: looking at open-source projects like DataFusion for high-level design ideas is fine, but the provenance ("lineage") of any code incorporated into the project must be known and attributed — wholesale copying passed off as original work is not acceptable. The lecture closes by previewing the next class (the first technical lecture, on modern analytical/OLAP systems, reading from the "Databricks guys"), reminding students the first reading synopsis is due before that class, and pointing students without a group yet to Piazza.

## Core concepts (quick-scan version)

| Concept | What it is |
|---|---|
| Analytical (OLAP) workload scope | This semester's course covers read-heavy, large-scale query workloads, not transactional/write-heavy systems. |
| Reading synopsis | Short pre-class form: paper's main idea/findings, system actually evaluated, benchmarks used. Due before every class with a primary reading; 3 free skips. |
| Lecture notes assignment | Once-per-student assignment to write up a lecture's slide content (not instructor tangents); LLM-assisted drafting allowed, but the student owns factual accuracy. |
| Final exam | Take-home, synthesis-focused — combining ideas across the semester into a new system design, not paper recall. |
| Semester project | Group-of-three build, in Rust, of one of five components of a new CMU database system; the course's largest graded component. |
| Five project components | Scheduler, execution engine (single-node), catalog service, I/O service, query optimizer. |
| Competing vs. collaborative components | Scheduler/execution engine/catalog/I-O: two groups build the same component competitively, sharing one API. Query optimizer: one collaborative codebase, because it's too hard to prototype solo in a semester. |
| Liaison role | One student per group coordinating API agreement and benchmark design with the paired competing group. |
| API specification | Defines operations, data encodings, and error handling between components; modeled on real APIs (Iceberg, Calcite, DataFusion) rather than designed from scratch. |
| Milestones | Proposal → two status updates → final presentation → mandatory final code drop (full tests, docs, GitHub issues resolved). |
| Adaptivity | The semester's overarching system-design theme: can the system or a running query adjust itself based on observed data/hardware, incrementally over time? |

## Explain it simply (the Feynman test)
Imagine a cooking class where, instead of a textbook of recipes, the teacher hands out this week's restaurant reviews and says "figure out how these chefs actually cook, then go cook something yourself." That is this course: instead of a database textbook, you read the papers real database companies publish about how they actually built their systems, and in parallel, you and two classmates build one real piece (not a toy) of a brand-new database, in a programming language (Rust) nobody in the room already knows. Two teams build the same piece and compare whose works better, like two teams building the same part of a car and racing them at the end.

## First-principles breakdown
**Claim**: focusing the course on current research papers and a from-scratch group project, instead of a textbook and solo homework, is the right way to teach "how to build a modern database system."

**Decomposition into more basic truths**: (1) database engineering knowledge that matters for performance work changes faster than a textbook's multi-year revision cycle — the paper is often the first public description of a technique still in production use; (2) understanding a system well enough to extend or compare it requires having built something with equivalent structural pressures (concurrency, correctness under test, API design with another team depending on your interface) — reading about these pressures is not equivalent to experiencing them; (3) comparative evaluation (two groups, same component, one winner) produces a selection pressure toward genuinely better designs that grading a single submission in isolation cannot replicate, mirroring how production systems get real competitive comparisons (Snowflake vs. Redshift, etc.) rather than being graded against a rubric.

**What's empirically grounded vs. anecdotal**: the claim that this approach produces strong outcomes rests here only on anecdote — a short, cherry-picked list of alumni destinations the instructor says he can "remember off the top of my head." That is not evidence the *pedagogical structure* (as opposed to the population of students who self-select into an elective systems course at a research university) caused those outcomes. The course's design choices (synthesis-based final exam, group competition, continuously-updated design docs) are defensible as reasonable approximations of real engineering practice, but no controlled comparison against a textbook-based version of the course is offered or implied.

**Where the rebuild reveals a boundary condition**: the "two groups compete, one wins" structure for four of five components works because a single semester is long enough to get a minimally working prototype for those pieces. The lecture explicitly carves out the query optimizer as a case where this assumption breaks down — optimizer development is judged too large for a semester-scoped solo-group prototype, so the format switches to single-codebase collaboration. This is itself a first-principles judgment the instructor makes about relative problem difficulty, not a fixed rule — it is the one place in the lecture where the course's own structure concedes that "build it yourself in one semester" has limits.

## Visual representation
```mermaid
flowchart TD
    A[Semester] --> B[5 Project Components]
    B --> C[Scheduler — 2 competing groups]
    B --> D[Execution Engine — 2 competing groups, single-node]
    B --> E[Catalog Service — 2 competing groups]
    B --> F[I/O Service — 2 competing groups]
    B --> G[Query Optimizer — 1 collaborative group]
    C & D & E & F --> H{Liaisons agree shared API}
    H --> I[Independent builds]
    I --> J[Class vote: winning implementation]
    J --> K[Carried into future CMU DB research]
    A --> L[Technical Lectures: data formats, execution,\nscheduling, joins, optimization, real systems]
    L -.supplies techniques for.-> B
```

## Worked example — built directly in your vault
Not applicable — this lecture is pure logistics with no algorithm, data structure, or technique to implement as a runnable example. The `Examples/` folder for this course will be populated starting with Lecture 1, where technical content begins.

## Real-world implementation guide
This lecture describes a course process rather than a technique you would deploy, so "implementation" here means how you personally get value out of following this course's notes as a self-study track (you are not enrolled, so none of the graded deliverables — synopses, the group project, the exam — apply to you):
1. Treat each following lecture's "assigned reading" framing as a cue: where this skill's notes cite the real paper or system a lecture is based on, read that primary source if you want the depth a 70-minute lecture cannot fully capture.
2. Use the "two groups, one API, one winner" structure as a mental model when comparing real systems later in the course (BigQuery vs. Snowflake vs. DuckDB, etc.) — ask the same comparative question the course asks of its students: given the same interface/problem, which design choice wins and why?
3. Skip the checklist below — there is no "this week" action implied by a logistics lecture for a self-study reader.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] None — this lecture has no technical content to act on; its only lasting effect on these notes is the five-component project frame referenced in later lectures' "Why this matters" sections.

## Questions / things to decide for your own vault
- None specific to this lecture.

## Practice
No exercises, quiz, or first-principles assignments were built for this unit — it is a pure logistics/administrative lecture with no technical claims to test or derive. Practice material begins at [[Lecture 1 - Modern OLAP Database Systems]].

Flashcards for this course are in the source-wide deck, tagged `#flashcards/cmu-adb/lec0` — see [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]].

## Video
Not applicable — this unit is itself the video.

## Sources (external, beyond the original material)
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/)
- [Lecture 00 Slides (PDF)](https://15721.courses.cs.cmu.edu/spring2024/slides/00-introduction.pdf)

## Footnotes
No endnotes exist for this unit — the course site is the primary reference for all logistics described above.

## Claude's pick — what I'd flag as most important
- The scope boundary stated at the very start (analytical workloads only, no transactions) is the single most important fact for reading every later lecture correctly — a reader coming from an OLTP background should not expect transaction-processing content anywhere in this series.
- The "two groups, one API, one winner" project structure recurs as a comparative mental model worth carrying into every later lecture that profiles a real production system.

## Related
- Previous: none (first unit)
- Next: [[Lecture 1 - Modern OLAP Database Systems]]
- MOC: [[CMU Advanced Database Systems (15-721, Spring 2024) - MOC]] (to be built once all lectures are done)
