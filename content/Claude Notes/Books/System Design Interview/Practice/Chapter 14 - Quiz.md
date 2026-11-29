---
title: "Chapter 14 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 14 quiz

Multiple choice, no answers here — see [[Chapter 14 - Quiz - Answers]].

## Medium

1. Why does the chapter recommend leaning on existing cloud services like CDN and blob storage instead of building them from scratch?
   - A. Existing services are always technically superior to anything you could build
   - B. Interview time is limited, and building scalable infrastructure like this is genuinely difficult and costly, even for large companies
   - C. The interviewer will deduct points for naming any real product name
   - D. Custom infrastructure is illegal to describe in an interview

2. What are the two parts most encoding formats split into?
   - A. Resolution and frame rate
   - B. Container and codec
   - C. Upload and download
   - D. Bitrate and latency

3. What is the main purpose of video transcoding, per the chapter?
   - A. To make the video file larger for archival purposes
   - B. To convert source video into compatible formats and bitrates for different devices and bandwidths
   - C. To remove the need for a CDN entirely
   - D. To replace the need for a metadata database

4. What does GOP stand for in the chapter's preprocessor discussion?
   - A. General Output Protocol
   - B. Group of Pictures
   - C. Global Origin Point
   - D. Guaranteed Output Performance

5. What is a pre-signed upload URL used for?
   - A. Permanently storing a video's metadata
   - B. Letting only an authorized client upload to the correct storage location
   - C. Compressing a video before upload
   - D. Choosing which CDN edge server serves a video

## Hard

6. Why does the book use a DAG (directed acyclic graph) model for transcoding instead of one fixed, hardcoded processing sequence?
   - A. A DAG is required by law for video processing systems
   - B. Different creators need genuinely different processing steps (watermarks, custom thumbnails, different quality levels), and a DAG supports that variability while staying parallel
   - C. A DAG uses less storage than a fixed sequence
   - D. A DAG eliminates the need for a resource manager

7. In the resource manager, what is the role of the running queue specifically?
   - A. It holds tasks that have not yet been assigned a worker
   - B. It tracks worker CPU utilization percentages only
   - C. It tracks which task is currently bound to which worker while the job is in flight
   - D. It stores the final encoded video output

8. Per the chapter's cost-saving optimizations, what should happen to a short, rarely watched video's less common resolutions?
   - A. They should be pre-generated and stored exactly like a popular video's resolutions
   - B. They should be encoded on demand only when actually requested, rather than pre-generated
   - C. They should never be generated under any circumstances
   - D. They should be generated only in regions where the video is popular, regardless of demand elsewhere

9. What does the book say happens differently when a client cannot split a video into GOP-aligned chunks itself (an older client)?
   - A. The upload is rejected entirely
   - B. The server performs the GOP splitting instead
   - C. The video is transcoded at a permanently lower resolution
   - D. The CDN handles the splitting automatically

10. Why does introducing a message queue between pipeline stages (for example, between download and encoding) improve parallelism, per the chapter?
    - A. It makes each individual task run faster
    - B. The encoding module no longer has to wait synchronously on the download module's output; it can process queued events in parallel
    - C. It removes the need for a DAG scheduler
    - D. It eliminates the need for temporary storage

## Very Hard

11. A system pre-generates 10 resolutions for every uploaded video immediately, regardless of popularity. After reading this chapter's long-tail research, what is the most likely real-world consequence of this design choice?
    - A. Significant wasted compute and storage cost, since most videos will have few or no viewers at most resolutions
    - B. No consequence, since transcoding cost is fixed regardless of popularity
    - C. Faster playback for all videos with no tradeoff
    - D. Reduced CDN egress cost compared to on-demand encoding

12. Two optimizations in this chapter both reduce CDN cost, but target different layers of the problem. Which pairing correctly distinguishes them?
    - A. Pre-signed URLs reduce bandwidth; DRM reduces storage
    - B. Serving only popular videos from CDN (vs. high-capacity storage) addresses which videos pay the CDN's premium at all; building an owned CDN and partnering with ISPs addresses the underlying unit cost of that premium itself
    - C. Watermarking reduces egress cost; encryption reduces storage cost
    - D. GOP splitting reduces CDN cost; DAG scheduling reduces storage cost

13. A video's upload succeeds, but the completion queue message is lost due to a transient network issue, so the completion handler never updates the metadata database. Based on the chapter's described flow, what would the user most likely experience?
    - A. The video plays back immediately with no issue, since the CDN already has it
    - B. The client is never told the video is ready to stream, even though transcoding and CDN distribution may have completed, because that notification path depends on the completion-queue-to-metadata-update chain completing
    - C. The upload itself fails and must be retried from scratch
    - D. The video is automatically deleted from storage

14. Why does the book treat "which CDN or blob storage vendor to use" as a lower-priority discussion point than "how the transcoding pipeline is structured," given a fixed interview time budget?
    - A. CDN and blob storage are not actually used in this chapter's design
    - B. The transcoding pipeline is the chapter's genuinely novel, problem-specific engineering challenge, while CDN/blob storage selection is a commodity decision better handled by naming the right category of tool than by designing one from scratch
    - C. Vendor selection questions are considered off-limits in all system design interviews
    - D. CDN and blob storage are simpler to explain than database sharding

15. A team argues that per-title (or per-shot) adaptive bitrate encoding, mentioned in this chapter's community research, is just a cosmetic refinement of the book's fixed bitrate-ladder approach. What is the strongest counter-argument, grounded in the chapter's own cost-saving logic?
    - A. Per-title encoding is purely about visual quality and has no cost implication
    - B. Per-title encoding is a direct extension of the same principle behind the long-tail cost optimizations: tailoring treatment to the actual characteristics of the specific content (here, bitrate needs per title) instead of applying one uniform policy, reportedly cutting bitrate meaningfully at equivalent quality
    - C. Per-title encoding replaces the need for a CDN entirely
    - D. Per-title encoding is unrelated to any idea in this chapter
