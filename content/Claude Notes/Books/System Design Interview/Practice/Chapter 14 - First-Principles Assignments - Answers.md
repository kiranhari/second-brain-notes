---
title: "Chapter 14 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 14 first-principles assignments — answers

Assignments: [[Chapter 14 - First-Principles Assignments]].

## Assignment 1: the DAG model

1. **Restated claim:** Letting each upload's own settings decide which processing steps run, instead of running the exact same fixed steps for every upload, produces a better system.
2. **Assumption:** Different uploads genuinely need meaningfully different processing often enough that a fixed, one-size-fits-all pipeline would waste resources on steps many uploads don't need, or fail to support steps some uploads do need.
3. **Ground truths needed:** Processing steps (watermarking, encoding, thumbnailing) can be represented as independent, composable units of work; a scheduler can read a declarative description of which steps to run and correctly sequence or parallelize them; and the cost of interpreting that description is small relative to the cost of the processing itself.
4. **Rebuilt argument:** If the actual work differs meaningfully from job to job, and you can describe "which steps, in what order" as data rather than baking it into code, then one flexible system can serve every job correctly, running only what each specific job actually needs, including running independent pieces of different jobs at the same time.
5. **Boundary:** If every single upload genuinely needed the identical fixed set of steps, with zero legitimate variation (for example, a system that only ever accepts one fixed video format for one fixed output format, with no customer-specific options at all), a hardcoded pipeline would be simpler to build, test, and reason about, with no real cost from the lost flexibility, since that flexibility would never actually get used.

## Assignment 2: the long-tail cost argument

1. **Restated claim:** Serving the small number of very popular videos from fast, expensive infrastructure, and the large number of unpopular videos from cheap, slower infrastructure, costs less overall than serving everything the same expensive way.
2. **Assumption:** View counts across all videos are genuinely skewed, a small fraction of videos account for most views, rather than being roughly uniform across all videos.
3. **Ground truths needed:** CDN/edge delivery costs meaningfully more per byte than bulk storage-server delivery; the skew in popularity is large enough that the "unpopular" bucket, served cheaply, represents the overwhelming majority of total video count; and the operational cost of maintaining two serving tiers is smaller than the savings that differentiation produces.
4. **Rebuilt argument:** If a small fraction of your catalog gets almost all the attention, paying a premium price to deliver that small fraction fast makes sense, because it is a small fraction; paying that same premium for everything else, which almost nobody watches, is money spent for essentially no benefit, since the cheaper option would have served those rare requests almost as well.
5. **Boundary:** A hypothetical platform where every video gets roughly the same number of views (a genuinely flat, non-skewed distribution, for example an internal training-video library where every employee is required to watch every video exactly once) would gain little from this strategy, since there would be no small "hot" subset to specially promote and no large "cold" subset to specially demote; nearly everything would deserve the same treatment, and the added complexity of two tiers would not pay for itself.

## Assignment 3: pre-signed upload URLs

1. **Restated claim:** Giving a client a temporary, scoped permission slip to upload directly to storage is safer than making every upload byte pass through the API server first.
2. **Assumption:** The scoped permission (the pre-signed URL) can be generated in a way that restricts exactly what it is good for, specifically where the file goes and for how long the permission lasts, and cannot be reused or escalated beyond that scope.
3. **Ground truths needed:** The API server, which the client has already authenticated with, can generate this scoped permission without needing to proxy the (potentially large) file itself; the storage system is capable of validating and enforcing that permission at the point of upload; and the permission expires or is single-use, so it cannot be captured and reused indefinitely by someone else.
4. **Rebuilt argument:** Instead of routing every uploaded byte through a server that has to stay busy for the whole transfer, the server does a small, cheap task upfront (checking who you are, then handing you a temporary, narrowly scoped permission slip), and the heavy lifting (the actual file transfer) happens directly between the client and storage, which only accepts uploads that show a valid slip.
5. **Boundary:** This pattern does not protect against a client that is authorized but malicious or compromised, uploading genuinely harmful or malformed content using its own legitimately issued permission slip; the slip only restricts where and how long an upload is valid, not what the uploaded content actually contains. That is exactly why the chapter still needs separate content inspection and validation steps inside the transcoding pipeline itself, this one safety mechanism alone is not sufficient.
