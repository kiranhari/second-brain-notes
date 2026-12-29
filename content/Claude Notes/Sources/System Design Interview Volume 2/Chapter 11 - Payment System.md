---
title: "Chapter 11 - Payment System"
source: "System Design Interview, Volume 2"
author: "Alex Xu, Sahn Lam"
chapter: 11
tags: [system-design, sources/system-design-interview-vol2, chapter/11, payments, idempotency, consistency]
status: complete
---

> [!cite] Source
> Alex Xu & Sahn Lam, *System Design Interview: An Insider's Guide, Volume 2*, Chapter 11: "Design a Payment System," pages 406–440.

## One-line takeaway
Design an e-commerce payment backend (pay-in from buyers, pay-out to sellers, 1M transactions/day — deliberately low-throughput) where the entire engineering challenge is **correctness under failure**, not scale: guarantee exactly-once execution by combining retry (at-least-once) with an idempotency key (at-most-once), maintain a double-entry ledger as the system of record, and run asynchronous **reconciliation** against PSP settlement files as the last line of defense against the inconsistency that asynchronous, multi-party communication inevitably introduces.

## Why this matters
This chapter is the book's purest distillation of "exactly-once" as a composable pattern — it explicitly states the mathematical decomposition (`exactly-once = at-least-once (retry) AND at-most-once (idempotency)`) that [[Chapter 6 - Aggregate Ad Click Events|Chapter 6]]'s distributed-transaction solution achieves implicitly but never names this directly. It's also the book's clearest treatment of **reconciliation as a first-class system component** rather than an afterthought — explicitly required because asynchronous communication with external, untrusted third parties (PSPs, banks) makes eventual, periodic truth-checking unavoidable, not optional. The double-entry ledger, hosted-payment-page pattern (PCI compliance avoidance), and the idempotency-key-as-database-primary-key trick are all directly reusable patterns.

## Direct quotes
> "A small slip could potentially cause significant revenue loss and destroy credibility among users."

> "Mathematically, an operation is executed exactly-once if: 1. It is executed at-least-once. 2. At the same time, it is executed at-most-once."

> "Even if an external service supports idempotency API, reconciliation is still needed because we shouldn't assume the external system is always right."

## The chapter in full

### Step 1 — Requirements

**Scope, clarified via Q&A:** an e-commerce payment backend (like Amazon's), supporting credit card payment via **third-party Payment Service Providers (PSPs)** like Stripe/Braintree/Square — the system never processes card networks directly, and explicitly **never stores raw card numbers** (PCI DSS compliance is sidestepped by relying on the PSP for sensitive data). Single currency assumed for simplicity, despite a globally-distributed user base. **1 million transactions/day.** Must support the **pay-out flow** (paying sellers, e.g., monthly). Explicitly, **reconciliation** between internal and external systems is called out as a requirement up front by the interviewer, not left as a deep-dive bonus — a signal of how central it is to this domain.

**Functional requirements:** **pay-in flow** (receive money from buyers) and **pay-out flow** (send money to sellers).

**Non-functional requirements:** reliability/fault tolerance (failed payments must be carefully handled, never silently lost or duplicated); a reconciliation process between internal services (payment, accounting) and external services (PSPs) to asynchronously catch and fix inconsistencies.

**Back-of-the-envelope:** 1M transactions/day ÷ 10^5 seconds/day ≈ **10 TPS** — trivially low for any database. The chapter is explicit about what this means: **the interview's focus is correctness, not throughput.** This is the chapter's framing thesis, mirrored structurally by [[Chapter 7 - Hotel Reservation System|Chapter 7]]'s similarly low-TPS, correctness-first problem.

### Step 2 — High-level design

**The pay-in/pay-out split models money's actual physical path.** When a buyer pays, money first lands in the e-commerce platform's own bank account (**pay-in**) — the platform acts as a temporary **custodian**, not the money's owner, taking only a fee. Only later, once a pay-out condition is met (e.g., delivery confirmed), does the seller's share move from the platform's account to the seller's account (**pay-out**).

**Pay-in flow components:**
- **Payment service** — accepts payment events, orchestrates the flow; first runs a **risk check** (AML/CFT compliance, fraud/money-laundering signals), usually via a specialized third-party provider, and only proceeds if the check passes.
- **Payment executor** — executes one specific **payment order** via a PSP (one payment *event* — e.g., one checkout — may fan out into multiple payment *orders*, e.g., one per seller in a multi-seller cart).
- **PSP** — moves money from the buyer's card account toward the platform's account.
- **Card schemes** (Visa, MasterCard, etc.) — the underlying networks PSPs connect to; a deliberately complex ecosystem this design never touches directly.
- **Ledger** — the permanent financial record (double-entry, detailed below); critical for revenue analysis/forecasting.
- **Wallet** — tracks live account balances (how much a merchant currently holds).

**Pay-in sequence:** checkout → payment event stored → fan out to payment executor(s) per order → payment order stored → PSP call executes the actual card charge → on success, wallet is updated (seller's balance) → wallet update persisted → ledger is updated → ledger entry appended.

**API design.** `POST /v1/payments` (one event, possibly multiple `payment_orders`) and `GET /v1/payments/{id}` (status lookup). Two deliberate, non-obvious API choices:
- **`amount` is a string, never a float/double.** Floating-point numeric precision varies across protocols/languages/hardware, risking silent rounding errors — unacceptable for money. Amounts can also be extremely large (e.g., national GDP figures) or extremely small (e.g., one satoshi = 10⁻⁸ BTC), both awkward for fixed-precision binary floats. **Numbers are kept as strings end-to-end and only parsed for display/calculation** — a small, easy-to-miss detail with outsized correctness implications.
- **`payment_order_id` doubles as the PSP's idempotency/deduplication key.** This single globally-unique ID, generated once per order, is reused as the dedup key when calling the external PSP — directly foreshadowing the exactly-once mechanism developed later.

**Data model.** Two tables: `payment_event` (checkout_id PK, buyer/seller info, card info, `is_payment_done`) and `payment_order` (payment_order_id PK, buyer_account, amount, currency, checkout_id FK, `payment_order_status` enum, `ledger_updated`, `wallet_updated`). **`payment_order_status`** moves `NOT_STARTED → EXECUTING → SUCCESS/FAILED`, and downstream wallet/ledger updates only fire once status is `SUCCESS` — each step flips its own boolean flag so a scheduled job can detect and alert on orders stuck mid-flight past a time threshold. **Database choice:** explicitly **not** chosen for performance (10 TPS makes that a non-issue) — instead chosen for **proven stability** (years of track record at financial firms), **mature supporting tooling** (monitoring/investigation), and **DBA talent-market depth**. The conclusion: a **traditional ACID-compliant relational database**, favored over NoSQL/NewSQL specifically for this domain's correctness-over-performance priority — the same underlying logic as [[Chapter 7 - Hotel Reservation System|Chapter 7]]'s relational choice, but justified here with an explicitly non-technical criterion (hiring market, operational maturity) the book rarely states this plainly elsewhere.

**Double-entry ledger — the chapter's foundational accounting principle.** Every transaction is recorded as **two equal, opposite entries**: one account debited, another credited, by the identical amount (e.g., buyer debited $1, seller credited $1). The invariant: **the sum of all entries across the whole system must always equal zero** — a cent never simply "appears" or "vanishes"; every gain is matched by an equal loss somewhere. This gives end-to-end traceability and is the mechanism that makes reconciliation possible at all (a nonzero system-wide sum is itself a detectable error signal).

**Hosted payment page — the real-world PCI-avoidance mechanism.** Rather than the company's own servers ever touching raw card data, the **PSP hosts the actual payment form** (an iframe/widget on web, an SDK-provided page on mobile). Card details go **directly to the PSP**, never through the company's own payment service — this is the concrete mechanism by which "we don't store card numbers" (stated as a requirement in Step 1) is actually achieved in practice, not just a verbal commitment.

**Pay-out flow** mirrors pay-in structurally, but moves money from the platform's own bank account to the seller's, typically via a dedicated **third-party payables provider** (e.g., Tipalti) rather than a standard PSP — payables/payouts carry their own distinct bookkeeping and regulatory surface.

### Step 3 — Deep dive

**PSP integration — two real-world patterns.** (1) A company stores sensitive card data itself and integrates with the PSP via API — rare, reserved for companies that can justify the massive compliance burden. (2) **Hosted payment page** (the common path, and the one this chapter designs around) — the PSP collects and stores card data; the company's system only ever sees opaque tokens.

**Hosted payment page flow, in detail:** checkout → payment service sends a **registration request** to the PSP, including a **nonce** (a UUID ensuring exactly-once *registration*, usually = the payment_order_id) → PSP returns a **token** (its own UUID uniquely identifying this registration) → payment service persists the token *before* rendering anything → client displays the PSP-hosted page (e.g., Stripe's JS widget), which needs only the token (to fetch amount/details from the PSP's own backend) and a **redirect URL** (where the browser lands post-payment, distinct from the webhook) → user enters card details directly into the PSP's UI (never touching the company's servers) → PSP processes payment, returns status, redirects the browser → **asynchronously**, the PSP also calls a pre-registered **webhook** with the final payment status, which is what actually updates `payment_order_status` in the database (the redirect is for the user's browser; the webhook is the authoritative, server-to-server status update — these are explicitly two different mechanisms serving two different purposes).

**Reconciliation — described as "the last line of defense."** Because async, multi-party communication offers no delivery guarantee, something must periodically verify agreement across systems rather than assume it. Mechanically: PSPs/banks send nightly **settlement files** (account balance + every transaction for the day); a reconciliation system parses these and diffs them against the internal ledger. Reconciliation also catches **purely internal** drift (ledger vs. wallet disagreeing) — it isn't only an external-system check. Mismatches found are triaged into three tiers: (1) classifiable **and** auto-fixable (engineers automate both detection and correction); (2) classifiable but not cost-effectively automatable (routed to a job queue for the finance team to fix manually); (3) unclassifiable (routed to a separate investigation queue for manual root-causing). This triage structure is a reusable template for *any* "periodic audit against ground truth" system, not just payments.

**Handling payment processing delays.** Some payments genuinely take hours/days (manual risk review, 3D Secure authentication requiring extra cardholder verification) — not every payment resolves in-request. The PSP returns a **pending** status; the client shows this and offers a status-check page; the PSP later notifies via the same webhook mechanism (or, for PSPs that don't support webhooks, the payment service must instead **poll** the PSP). Because three independent parties (client, payment service, PSP) are now coordinating over an unbounded time window, **all communication must be idempotent**, and reconciliation remains necessary regardless.

**Communication patterns — synchronous vs. asynchronous, revisited specifically for payments.** Synchronous (HTTP chains) has four compounding weaknesses at scale: low performance (a slow link anywhere stalls the whole chain), poor failure isolation (one dependency's outage blocks the entire request), tight coupling (sender must know the recipient), and poor elasticity (no natural buffer against traffic spikes). Asynchronous communication splits into **single-receiver** (a shared queue; once consumed, the message is gone — fits exactly one consumer per logical message) and **multiple-receiver** (Kafka-style; many independent consumers can each process the same message without consuming it away from others — fits a payment event that must simultaneously trigger push notifications, financial reporting, *and* analytics, echoing [[Chapter 6 - Aggregate Ad Click Events|Chapter 6]]'s multi-consumer Kafka reasoning). The chapter's conclusion for a large-scale payment system with many third-party dependencies: **asynchronous wins**, trading some design simplicity/immediate consistency for scalability and failure resilience.

**Handling failed payments — retry queue and dead letter queue.** A failure is first classified: **retryable** (transient — network blip, timeout) goes to a retry queue; **non-retryable** (invalid input) is stored directly as a terminal failure. Retries that keep failing but stay under a threshold re-enter the retry queue; once the threshold is exceeded, the message moves to a **dead letter queue** — explicitly for debugging/isolating persistently-failing messages, not for eventual silent disposal.

**Exactly-once delivery — the chapter's central formal claim.** Stated directly as a decomposition: **exactly-once ⟺ at-least-once AND at-most-once.** **At-least-once is achieved via retry** (with a choice of strategy: immediate, fixed-interval, incremental-interval, **exponential backoff** — doubling the wait after each failure, recommended specifically when the underlying issue is unlikely to resolve quickly — or outright cancellation when failure looks permanent). A `Retry-After` header is good practice so clients don't retry blindly. **At-most-once is achieved via idempotency** — this is the harder, more interesting half, because retry alone risks double-charging.

**Idempotency, mechanically.** An idempotency key (typically a client-generated UUID, with a defined expiry) lets a repeated call with the same key return the *same* result rather than re-executing. Two concrete double-payment scenarios and their fixes:
1. **Double-click** (user clicks "pay" twice quickly) — the idempotency key (often the shopping-cart ID) is recognized as already-seen, so the second request is treated purely as a status-check on the first, not a new charge. Concurrent duplicate requests specifically return **`429 Too Many Requests`**. Implementation: the idempotency key doubles as a **database unique/primary-key constraint** — a second `INSERT` with the same key simply fails at the database level, with zero extra application logic needed to detect the duplicate.
2. **Network failure after PSP success** (PSP processed the charge, but the success response never reached the payment service; user retries) — solved because the **token issued in the hosted-payment-page flow already uniquely maps to the payment order**, so a retried request reuses the same token, and the PSP itself (which already supports idempotency on its side) recognizes it and returns the prior execution's status rather than charging again.

**Consistency across five different stateful parties** (payment service, ledger, wallet, PSP, and any database replicas): internal-service consistency relies on the exactly-once mechanism above; consistency with the **external** PSP relies on idempotency **plus** reconciliation — explicitly, **even when the PSP itself supports idempotency, reconciliation is still required**, because an external system's own idempotency guarantee should never be blindly trusted as ground truth. **Replica lag** (primary vs. read replicas) is handled by one of two strategies: (1) serve all reads and writes from the primary only — simple, but wastes replica capacity and doesn't scale reads; or (2) keep replicas synchronously in sync via a **consensus protocol** (Paxos/Raft) or a consensus-based distributed database (YugabyteDB, CockroachDB) — more complex, but lets replicas actually serve traffic.

**Payment security (Table 6 in the book, a concise reference checklist):**

| Threat | Mitigation |
|---|---|
| Request/response eavesdropping | HTTPS |
| Data tampering | Encryption + integrity monitoring |
| Man-in-the-middle | SSL with certificate pinning |
| Password storage | Salted hashing |
| Data loss | Multi-region replication + snapshots |
| DDoS | Rate limiting + firewall |
| Card theft | **Tokenization** — store/use tokens, never real card numbers |
| PCI compliance | PCI DSS — the security standard governing anyone handling branded card data |
| Fraud | Address verification, CVV checks, user-behavior analysis |

## Core concepts

| Concept | What it is | Why it's here |
|---|---|---|
| Pay-in / pay-out split | Money lands in the platform's account first (custodian), then flows to sellers later | Models the real physical/legal path of money |
| Risk check (AML/CFT) | Compliance/fraud screen before any payment proceeds | Usually outsourced to a specialized third party |
| `amount` as string, never float | Avoids cross-platform floating-point rounding errors | A small but critical correctness detail |
| Double-entry ledger | Every transaction = one debit + one equal credit; system-wide sum = 0 | Foundational accounting invariant; enables reconciliation |
| Hosted payment page | PSP collects card data directly; company never sees it | The real mechanism behind "we don't store card numbers" |
| Nonce / token (PSP registration) | Nonce ensures exactly-once registration; token uniquely maps to it | The idempotency anchor for the PSP-hosted flow |
| Webhook vs. redirect URL | Webhook = authoritative async server-to-server status; redirect = browser UX only | Two distinct mechanisms, easy to conflate |
| Reconciliation | Periodic diff against PSP settlement files + internal cross-checks | The "last line of defense" against async-communication drift |
| Retry queue / dead letter queue | Transient failures retry; persistent failures get isolated for investigation | Standard graceful-failure-handling pattern |
| Exactly-once = at-least-once + at-most-once | The formal decomposition this chapter states explicitly | Retry gives the first half; idempotency gives the second |
| Idempotency key as DB primary key | A duplicate insert fails at the database level, no app logic needed | Cheapest possible at-most-once enforcement |
| "Don't trust even an idempotent external system" | Reconciliation required regardless of PSP's own idempotency support | External systems are never assumed correct by default |
| Consensus-based replica sync (Paxos/Raft) | Alternative to "primary-only reads" for keeping replicas current | Trade-off between read scalability and sync complexity |

## Explain it simply (Feynman)
Think of a payment system like a very careful, very paranoid bank teller who never trusts their own memory. Every single transaction gets written down twice — once as "money leaves here," once as "money arrives there" — so if the books ever don't balance to exactly zero, the teller knows immediately that something went wrong somewhere. To make sure the teller never accidentally hands out the same $10 bill twice (even if the customer asks for it twice by mistake, or the first receipt gets lost in the mail), every request for money carries a one-time ticket stub — the first time a stub is used, the teller does the work and keeps a copy of exactly what happened; every time afterward, seeing the same stub, the teller just hands back a copy of what already happened instead of doing the work again. And because the teller deals with outside banks they don't fully trust, every single night they compare their own books against statements those outside banks send over, specifically looking for any place the numbers don't line up.

## First-principles breakdown
**Why does "exactly-once" decompose cleanly into "at-least-once AND at-most-once," and why is this decomposition actually useful rather than just restating the problem?** "Exactly-once" as a single target is hard to engineer directly because it conflates two genuinely separate failure modes that need genuinely separate mechanisms: *losing* work (solved by retrying until success — at-least-once) and *duplicating* work (solved by recognizing and discarding a repeat — at-most-once). Retrying alone risks duplication; refusing to retry (to avoid duplication) risks loss. The decomposition is useful precisely because each half has a clean, independent, off-the-shelf mechanism — a retry loop with backoff for the first, an idempotency key enforced via a uniqueness constraint for the second — and because the two mechanisms don't interfere with each other: retrying safely is only possible *because* the idempotency key guarantees a retried request is harmless, which in turn is only valuable *because* retries are what make at-least-once possible in the first place. Compare this to [[Chapter 6 - Aggregate Ad Click Events|Chapter 6]]'s distributed-transaction mechanism — that design achieves the same exactly-once guarantee, but by making the whole retry-and-commit sequence a single atomic unit rather than composing two separately-reasoned-about halves; this chapter's version is simpler to implement (no distributed transaction coordinator needed) specifically because payment retries are less frequent and lower-throughput than Chapter 6's high-volume event stream, so a database uniqueness constraint alone is cheap enough to bear the full correctness burden.

**Why is "even if the PSP supports idempotency, you still need reconciliation" not redundant?** Idempotency guarantees that *repeating the same request* produces a consistent result — but it says nothing about whether the *first* result the PSP returned was itself accurate, complete, or ever actually delivered. A webhook can be lost entirely (not just duplicated), a settlement file can reflect a transaction the payment service never learned happened, or the PSP's own internal state could simply be wrong due to a bug on their end. Idempotency protects against *one specific failure mode* (duplicate processing of a request you know about); reconciliation protects against the much larger, structurally different category of *silent divergence* — cases where one side's state is simply out of step with the other's, with no failed request to even point to. This is the same underlying principle as [[Chapter 9 - S3-like Object Storage|Chapter 9]]'s checksum verification: a mechanism that prevents one specific kind of error (duplicate delivery, or corrupted bytes) is never a substitute for an independent, periodic ground-truth check that catches everything else that mechanism wasn't designed to catch.

## Visual representation

### Pay-in flow
![[Ch11-Fig2-PayInFlow.png]]

```mermaid
flowchart LR
    User --> PayService[Payment Service]
    PayService -->|risk check| RiskCheck[Risk Check - AML/CFT]
    PayService --> PayExec[Payment Executor]
    PayExec --> PSP[Payment Service Provider]
    PSP --> CardSchemes[Card Schemes - Visa/Mastercard]
    PayExec -->|on success| Wallet[(Wallet)]
    PayExec -->|on success| Ledger[(Ledger - double-entry)]
```

### Hosted payment page flow
![[Ch11-Fig4-HostedPaymentFlow.png]]

```mermaid
sequenceDiagram
    participant C as Client
    participant P as Payment Service
    participant PSP as PSP
    C->>P: checkout (payment order info)
    P->>PSP: register payment (nonce = payment_order_id)
    PSP-->>P: token
    P->>P: persist token
    P->>C: show PSP-hosted payment page (token, redirect URL)
    C->>PSP: enter card details, pay (direct to PSP, never to P)
    PSP-->>C: redirect with payResult
    PSP->>P: webhook: authoritative payment status
    P->>P: update payment_order_status
```

### Reconciliation
![[Ch11-Fig6-Reconciliation.png]]

```mermaid
flowchart LR
    PSP[PSP / Bank] -->|nightly settlement file| Recon[Reconciliation System]
    Ledger[(Internal Ledger)] --> Recon
    Wallet[(Internal Wallet)] --> Recon
    Recon -->|classifiable, automatable| AutoFix[Automated adjustment]
    Recon -->|classifiable, not automatable| FinanceQueue[Finance team job queue]
    Recon -->|unclassifiable| InvestigationQueue[Investigation queue]
```

### Asynchronous multi-receiver communication (Kafka)
![[Ch11-Fig9-MultipleReceivers.png]]

```mermaid
flowchart LR
    Event[Payment Event] --> Kafka[(Kafka)]
    Kafka --> PaySvc[Payment System]
    Kafka --> Analytics[Analytics Service]
    Kafka --> Billing[Billing Service]
```

### Handling failed payments
![[Ch11-Fig10-HandleFailedPayments.png]]

```mermaid
flowchart TB
    Fail[Payment failure] --> Retryable{Retryable?}
    Retryable -->|No| DB[(Store as terminal failure)]
    Retryable -->|Yes| RetryQ[(Retry Queue)]
    RetryQ --> Attempt[Payment system retries]
    Attempt -->|succeeds| Done[Success]
    Attempt -->|fails, under threshold| RetryQ
    Attempt -->|fails, threshold exceeded| DLQ[(Dead Letter Queue)]
```

### Idempotency via unique key constraint
![[Ch11-Fig12-Idempotency.png]]

```mermaid
sequenceDiagram
    participant C as Client
    participant P as Payment Service
    participant DB as Database
    C->>P: pay (idempotency-key: K)
    P->>DB: INSERT (PK = K)
    DB-->>P: success -- process payment
    C->>P: pay again (idempotency-key: K, duplicate click)
    P->>DB: INSERT (PK = K)
    DB-->>P: unique constraint violation -- return prior result, no re-charge
```

## Worked example
Trace a buyer paying $50 for an order from two different sellers:
1. The checkout creates one **payment event** (`checkout_id`) containing two **payment orders** (one per seller).
2. The risk check passes. The payment service calls the payment executor once per order; each order is persisted with status `NOT_STARTED`.
3. For order 1, the payment executor sends a registration request to the PSP with a nonce = `payment_order_id_1`. The PSP returns token T1. This is persisted, and status flips to `EXECUTING`.
4. The hosted payment page (using token T1) collects the buyer's card details directly — the payment service never sees the card number.
5. The PSP processes the charge and calls the registered webhook with a success status. The payment service updates `payment_order_status = SUCCESS` for order 1, then updates the wallet (seller 1's balance increases) and the ledger (debit buyer $X, credit seller 1 $X).
6. Suppose the webhook call for order 2 is lost due to a network blip. The payment service's scheduled monitoring job notices order 2 has been `EXECUTING` past a threshold and alerts engineers — but because the design used a **nonce/token pair**, if the buyer or client retries, the same token is reused, so the PSP recognizes it as the same request and returns its actual prior status rather than double-charging.
7. That night, the PSP's settlement file arrives. The reconciliation system compares it against the ledger: order 1 matches cleanly. Order 2's charge *did* succeed on the PSP's side (per the settlement file) even though the webhook was lost — a mismatch the reconciliation system flags, classifies as "classifiable and automatable" (a known failure pattern: successful PSP charge, lost webhook), and an automated job updates the stuck `payment_order_status` to `SUCCESS` and triggers the wallet/ledger updates that never fired.
8. A month later, the pay-out flow transfers each seller's accumulated, delivery-confirmed balance from the platform's account to their own bank account via a payables provider like Tipalti — generating its own double-entry ledger records.

## Real-world implementation guide
- Stripe's actual idempotency-key implementation (cited directly in the chapter's references) is a good concrete reference for production behavior: keys expire after 24 hours, and Stripe explicitly documents what happens if the same key is reused with *different* request parameters (an error, rather than silently reusing the old result) — a subtlety this chapter doesn't dwell on but matters in practice.
- A real system would likely implement the "classifiable and automatable" reconciliation tier as its own small rules engine, versioned and tested independently, since getting an automated financial adjustment wrong is exactly the kind of "small slip" the chapter opens by warning about.
- Uber's real-world payment system (cited in the chapter's references) uses Kafka explicitly for the retry/dead-letter-queue pattern described here — worth reading as a production-scale validation of this chapter's simplified design.

## What the source doesn't tell you (community research)
- **Square's "Books" immutable double-entry accounting database** (cited directly in the chapter) is a real, documented production implementation of the double-entry ledger principle described here, including how they enforce immutability (append-only, no updates/deletes) at the storage layer.
- **Stripe's and PayPal's own idempotency-key documentation** go into more implementation depth than the chapter — including concurrent-request handling nuances (the `429` behavior mentioned) and exact key-expiry semantics.
- **3D Secure (3DS) authentication**, mentioned briefly as a source of processing delay, has evolved significantly (3DS2) since this book's writing, with substantially different friction/fraud trade-offs than the original 3DS — worth checking current documentation if implementing this for real.

## Deeper commentary
This chapter is the book's strongest argument that **"low throughput" and "simple system" are not the same thing**. At only 10 TPS, this is by far the lowest-traffic system in the entire book — yet it's arguably the most operationally demanding, because the cost of a single mistake (a double charge, a lost payment, an unreconciled discrepancy) is so much higher than almost anywhere else in the book. The lesson generalizes: system design difficulty should be measured by the **cost of being wrong**, not by QPS — a theme that recurs explicitly across [[Chapter 7 - Hotel Reservation System|Chapter 7]]'s concurrency correctness and [[Chapter 8 - Distributed Email Service|Chapter 8]]'s single-primary-per-mailbox trade-off, but is stated most directly and consequentially here.

## In your own words
*(Use this space to restate, in your own words, why reconciliation is necessary even when every individual mechanism — retries, idempotency keys, webhooks — is working exactly as designed.)*

## Practical takeaways
- [ ] Store monetary amounts as strings (or fixed-precision decimal types), never as floating-point numbers, to avoid cross-platform rounding errors.
- [ ] Decompose "exactly-once" into its two separable halves — retry for at-least-once, an idempotency key enforced via a uniqueness constraint for at-most-once — rather than trying to engineer a single unified mechanism.
- [ ] Never store sensitive data (card numbers, etc.) directly if a hosted-page/tokenization pattern from a specialized third party can avoid the compliance burden entirely.
- [ ] Build reconciliation as a first-class system component for any system that communicates asynchronously with external parties — never assume an external system's "success" response is the final word.
- [ ] Choose a database for a correctness-critical system based on operational maturity (tooling, hiring market, track record), not just technical performance characteristics.

## Questions / things to decide for your own vault
- Still-open across the book: build a runnable `Examples/` artifact — this chapter's natural candidate is a small simulator of the double-entry ledger invariant (every transaction posts a matched debit/credit pair; a corrupted entry breaks the system-wide zero-sum check).
- Worth a dedicated cross-chapter note comparing this chapter's "retry + idempotency key" exactly-once mechanism against Chapter 6's "distributed transaction" exactly-once mechanism, as two different-cost solutions to the same formal guarantee, chosen based on throughput and existing infrastructure?

## Practice
- [[Chapter 11 - Exercises]] / [[Chapter 11 - Exercises - Answers]]
- [[Chapter 11 - Quiz]] / [[Chapter 11 - Quiz - Answers]]
- [[Chapter 11 - First-Principles Assignments]] / [[Chapter 11 - First-Principles Assignments - Answers]]

## Video
- (Search: "payment system design idempotency" / "double-entry ledger engineering" / "Stripe hosted checkout flow" for supplementary walkthroughs — none embedded here.)

## Sources
See [[System Design Interview Volume 2 - Links]] for all external links collected across chapters.

## Footnotes
Book's own numbered references for this chapter (as printed in the chapter's endnotes), mapped where identifiable:
1. Payment system (Wikipedia)
2. AML/CFT (money laundering)
3. Card scheme
4. ISO 4217 (currency codes)
5. Stripe API reference
6. Double-entry bookkeeping
7. Square — "Books," an immutable double-entry accounting database service
8. PCI DSS
9. Tipalti
10. Cryptographic nonce
11. Stripe webhooks
12. Stripe custom success page
13. 3D Secure
14. Kafka Connect — error handling and dead letter queues
15. Uber — reliable processing in a streaming payment system
16. Chain services with exactly-once guarantees
17. Exponential backoff
18. Idempotence (Wikipedia)
19–20. Stripe/PayPal idempotent request documentation
21–22. Paxos, Raft
23–24. YugabyteDB, CockroachDB

*(Exact citation text/URLs preserved in [[System Design Interview Volume 2 - Links]] rather than duplicated here.)*

## Claude's pick
The explicit "exactly-once = at-least-once AND at-most-once" decomposition is the standout — it's the single most reusable formal insight in the chapter, cleanly separating a famously intimidating distributed-systems problem into two independently solvable halves with well-known, simple mechanisms.

## Related
- [[Chapter 6 - Aggregate Ad Click Events]] — achieves the same exactly-once guarantee via a distributed transaction rather than retry+idempotency, a heavier mechanism justified by much higher throughput.
- [[Chapter 7 - Hotel Reservation System]] — the other low-TPS, correctness-over-throughput chapter, making a parallel case for relational databases and idempotency keys.
- [[System Design Interview Volume 2 - Cheat Sheet]]
