---
title: "Chapter 1 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 1
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 1 - Exercises - Answers

Detailed answers to [[Chapter 1 - Exercises]]. Try each question yourself first.

## 1. Expense tracker: OLTP or OLAP?

This is OLTP-shaped: all the reads and writes are point operations (add one expense, edit one expense, look up this month's expenses by date range), the data volume is tiny (megabytes, not terabytes), and there's a single user with no separation between "the person entering data" and "the person analyzing it." A data warehouse exists to let analysts query a read-only copy without disturbing the operational system or combining data across many separate operational systems, neither of which applies here: there's one dataset, one user, and no concurrent load to protect against. Even if you later wanted a "spending by category over time" report, that's a modest aggregate query your single OLTP database can run directly. The chapter's own rule applies literally: if your data volume is small enough, you can keep it in a spreadsheet.

## 2. One database serving both the live app and the nightly report

Two concrete problems, each tied to a mechanism from the chapter:
- **Performance interference.** The nightly revenue report is an analytical query: it scans a large number of rows to compute an aggregate. Running that scan against the same database that's serving live user requests competes for the same CPU, memory, and disk I/O, so users can see slower response times while the report runs, exactly the "analytical queries can be quite expensive, and running them on an OLTP database would impact the performance for other users" problem the chapter names.
- **Schema tension.** OLTP schemas are optimized for fast point lookups and writes (normalized, indexed by primary key); analytical queries want layouts suited to scanning and aggregating (the chapter points ahead to star/snowflake schemas in Chapter 3). As the report's queries get more sophisticated, the team will likely find the live schema awkward to query efficiently, pressuring someone to either denormalize the live schema (hurting write performance) or extract a copy, which is exactly how data warehouses come to exist in practice.

## 3. System of record vs. derived data, a new example

Take a company's HR system: the employee's name, hire date, and salary as entered by HR is the **system of record** — it's the authoritative source, entered once, and if any other system disagrees with it, the HR system is correct by definition. A payroll report generated monthly from that HR data (showing total salary cost per department) is **derived data** — it's computed from the system of record, and if you lost the report entirely, you could regenerate it exactly by rerunning the computation against HR data. The key test from the chapter: losing the HR record is a real, unrecoverable loss of information; losing the derived report is just an inconvenience, since it's reconstructable.

## 4. Three questions before moving to a managed cloud database

1. **"Do we already know how to operate this ourselves, and is our load predictable?"** A "yes" to both implies self-hosting is likely cheaper, per the chapter's own framing — you already have the skill, and steady load means you're not paying for cloud elasticity you don't need. A "no" to either implies the cloud service's speed of adoption is probably worth its premium.
2. **"How much do we need to customize or tune this database for our specific workload?"** A "yes, heavily" implies self-hosting, since the chapter notes a vendor "would not likely be willing to make such customizations on your behalf." A "no, default configuration is fine" implies the cloud service is a safe choice.
3. **"How bad would it be if this vendor's pricing changed, or we needed to migrate away later?"** If the honest answer is "very bad, we have no realistic exit plan," that's a vendor lock-in risk the chapter explicitly warns about, and should weigh against the move, or at least push the team to check whether the service exposes a standard, portable API first.

## 5. A failed network call between two microservices

After the timeout, the client knows only that **no response arrived**. It does not know whether: the request never reached the server, the server received it but crashed before updating the database, the server updated the database but crashed before sending a response, or the response was sent but lost in transit back. All four of these look identical from the client's point of view: a timeout. This is exactly why "just retry it" isn't automatically safe: if the server actually did complete the update (the third or fourth case), a naive retry would apply the same update twice, for example double-charging a payment or double-decrementing inventory. Safely retrying requires the operation to be idempotent (safe to apply more than once with the same effect as applying it once), which the chapter flags as a real engineering problem, not an assumption you can make for free.

## 6. Two-person startup debating five microservices "to be ready to scale"

Against the split, using the chapter's own framing directly: the chapter states plainly that microservices are "primarily a technical solution to a people problem", they exist to let separate teams make progress independently without coordinating constantly. A two-person team has, by definition, no cross-team coordination problem to solve: there's no second team whose release schedule or API changes they need to decouple from. Meanwhile the costs are concrete and immediate: five services means five separate deployments, five sets of logs/monitoring/alerting to set up, and a live cross-service consistency problem (see "Trade-off 3" in the chapter) that a single monolith with one database simply doesn't have. The chapter's own conclusion for a small team is explicit: "implementing the application in the simplest way possible is preferable." Splitting now is adopting complexity for a problem (team coordination at scale) the team doesn't have yet, and the book is clear that you can and should move to microservices later, once an actual coordination problem shows up, rather than architecting for a hypothetical one now.
