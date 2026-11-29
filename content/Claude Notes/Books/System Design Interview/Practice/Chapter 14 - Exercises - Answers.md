---
title: "Chapter 14 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 14 exercises — answers

Questions: [[Chapter 14 - Exercises]].

## 1. Different DAGs for different uploads

The creator with a watermark and custom thumbnail gets a DAG with extra nodes: a watermarking task applied to the video track, and a task that simply stores the supplied thumbnail rather than generating one. The plain-video creator's DAG skips both of those nodes entirely, going straight from video encoding to the final output with an auto-generated thumbnail instead. The component that actually produces this difference is the preprocessor, specifically its DAG-generation job, which builds the DAG from each creator's own configuration file rather than from one fixed, hardcoded template shared by everyone.

## 2. Viral video versus an unrelated unpopular video

Per the long-tail logic, the now-viral video should be promoted into the CDN (if it was not already there) so its now-enormous read traffic is served from fast edge servers rather than the slower, high-capacity storage servers. The unrelated unpopular video needs no change at all, because the cost-saving logic treats each video's serving strategy based on its own individual popularity, not on some global policy change triggered by one other video's traffic spike. This is the direct payoff of differential treatment: the system's response to a popularity change is local to the video that changed, not global.

## 3. No available worker for the highest-priority task

The task scheduler cannot immediately dispatch that task, so it should leave it at the front of the task queue and check the worker queue again shortly, or route to the next-best worker as capacity frees up, rather than blocking the whole pipeline. The worker queue is the relevant one here: it tracks worker utilization, so the scheduler consults it to find (or wait for) an available worker, independent of the task queue's own priority ordering.

## 4. Why transcode-everything-immediately is wrong

This plan ignores the book's central cost-saving insight: video popularity follows a long-tail distribution, so most uploaded videos will get few or no views. Pre-generating all 15 resolution/bitrate combinations for every single upload wastes enormous compute and storage on videos nobody will ever watch at most of those resolutions. The proposed alternative, directly from the chapter: encode a smaller, safe default set immediately (or even just one resolution), and generate the remaining resolutions on demand only once a specific video's traffic actually justifies the cost, informed by real, measured view data rather than a uniform policy applied to everything.

## 5. Tracing a partial transcoding failure

Video encoding succeeded, so that output already exists in temporary storage. Thumbnail generation crashed; per the error-handling playbook, this is treated as a transcoding error, so the system retries that specific task. The task worker that was assigned retries the thumbnail job (potentially on a different worker, per the "task worker down" entry, if the original worker is now unhealthy), while the already-completed video-encoding output is preserved rather than redone, because the preprocessor cached the segmented video and metadata in temporary storage specifically to support exactly this kind of partial retry. If the thumbnail task continues to fail and is judged unrecoverable, the system would stop that specific task and return an appropriate error, without discarding the encoding work that did succeed.

## 6. Why live streaming needs different error handling

On-demand video has comparatively relaxed time pressure: a failed task can retry, requeue, or even wait for a human to notice, because the user is not watching the output in real time while it processes. Live streaming has no such slack. The chapter is explicit that any error-recovery step taking too long is simply unacceptable for a live broadcast, since the audience is watching in real time and a multi-second recovery delay is directly visible to them as a stall or dropped stream. This is the same tradeoff the book makes elsewhere (for example, fast-but-approximate versus slow-but-exact techniques): live streaming trades some of on-demand video's robustness and retry patience for speed, because the two systems are optimizing for genuinely different things, correctness eventually versus correctness right now.
