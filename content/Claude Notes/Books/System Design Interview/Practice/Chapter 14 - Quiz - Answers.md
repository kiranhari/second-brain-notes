---
title: "Chapter 14 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 14 quiz — answers

Quiz: [[Chapter 14 - Quiz]].

## Medium

1. **B.** The book gives two reasons: limited interview time rewards choosing the right existing technology over explaining internals, and building scalable CDN/blob storage from scratch is genuinely hard even for Netflix or Facebook. (A) overstates it as an absolute. (C) and (D) are fabricated.

2. **B.** Container (the file format holding video/audio/metadata, e.g. .mp4) and codec (the compression algorithm, e.g. H.264). (A), (C), and (D) name real concepts from the chapter but are not the two-part split the book describes.

3. **B.** Transcoding converts video into compatible bitrates/formats for different devices and bandwidths. (A) is the opposite of the goal (transcoding generally reduces size). (C) and (D) are unrelated to transcoding's purpose.

4. **B.** Group of Pictures, an independently playable chunk a few seconds long. (A), (C), and (D) are fabricated expansions.

5. **B.** A pre-signed URL grants a client temporary, scoped permission to upload to the correct location, ensuring only authorized clients can write there. (A), (C), and (D) describe unrelated functions.

## Hard

6. **B.** Different creators need different processing (watermarks, custom thumbnails, different source quality), and the DAG model supports that variability while keeping independent tasks parallelizable. (A), (C), and (D) are false or irrelevant claims.

7. **C.** The running queue tracks current task-to-worker bindings while a job is in flight. (A) describes the task queue. (B) describes part of the worker queue's role, but not with this specificity, and not the running queue's role. (D) describes the final output, unrelated to any queue.

8. **B.** Short, rarely watched videos should have their less common resolutions encoded on demand rather than pre-generated, directly following the long-tail cost-saving logic. (A) contradicts the chapter's explicit recommendation. (C) overstates it; they are still generated, just on demand. (D) is not the rule the book states; popularity, not just region, is the driver.

9. **B.** The server performs GOP splitting on behalf of clients too old to do it themselves. (A), (C), and (D) are not described in the book's error/compatibility handling.

10. **B.** Decoupling via a message queue means a downstream stage no longer waits synchronously on an upstream stage's exact output timing; it can process whatever is already queued, in parallel. (A) overstates the benefit to individual task speed, which is unaffected. (C) and (D) are false; the queue complements, not replaces, these components.

## Very Hard

11. **A.** This directly contradicts the long-tail finding: most videos get little or no traffic, so pre-generating every resolution for every video wastes compute and storage on content that will largely never be watched at most of those resolutions. (B), (C), and (D) ignore the chapter's explicit cost argument.

12. **B.** These two optimizations operate at different layers: one decides which videos even incur CDN's premium pricing (by routing unpopular videos to cheaper storage instead), while the other (an owned CDN, partnering with ISPs) attacks the underlying per-byte cost of delivery itself, which only makes sense at the largest scale. (A), (C), and (D) mismatch the book's actual optimization-to-purpose pairings.

13. **B.** Per the upload flow, the client is only told the video is ready once both parallel sub-flows complete: CDN distribution AND the completion-queue-to-metadata-update chain. If the completion message is lost, that update path stalls, so the client is never notified, even if the video is technically already sitting in the CDN. (A) ignores that the notification flow is what the chapter actually describes as gating the "ready to stream" signal. (C) and (D) are not consequences described in the book's design.

14. **B.** The book is explicit that choosing the right technology for a commodity problem (CDN, blob storage) matters more in interview time than explaining how it works internally, while the transcoding pipeline is the genuinely novel, problem-specific piece worth real design depth. (A) is factually false, both are used. (C) and (D) are fabricated or unsupported claims.

15. **B.** Per-title (or per-shot) encoding is the same long-tail/differential-treatment principle this chapter applies to CDN-vs-storage-server routing, just applied one level deeper, to bitrate itself, rather than to which storage tier serves a video; it is reported to cut bitrate meaningfully at equivalent quality, not merely a cosmetic tweak. (A), (C), and (D) misstate or overstate the actual claim.
