---
title: "Chapter 14 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 14 exercises

Applied, open-ended questions. No answers here, see [[Chapter 14 - Exercises - Answers]].

1. A content creator uploads a video with a custom watermark and a self-supplied thumbnail, while another creator uploads a plain video with neither. Walk through how the DAG for each upload would differ, and explain what component actually produces that difference.

2. A video goes from 100 views a day to 2 million views a day overnight (it went viral). Using this chapter's cost-saving logic, describe what should change about how this specific video is served, and why nothing needs to change about how an unrelated, unpopular video is served.

3. The resource manager's task scheduler pulls the highest-priority task from the task queue, but there is no available worker that can run it. What should happen, and which of the resource manager's three queues is relevant to answering this?

4. A team proposes transcoding every uploaded video into 15 different resolution/bitrate combinations immediately on upload, regardless of the video's eventual popularity. Using the chapter's own long-tail argument, explain what is wrong with this plan and what you would propose instead.

5. Trace what happens, end to end, when transcoding fails partway through for one video (say, the thumbnail generation step crashes, but video encoding already succeeded). Name every component involved and the specific recovery action each one takes, per the chapter's error-handling playbook.

6. Explain, in your own words, why the book treats live streaming as needing a different error-handling posture than on-demand video, even though both share the same uploading, encoding, and streaming building blocks.
