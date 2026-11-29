# 🧪 A/B test kit: thumbnails and titles

Part of the master spec ([MASTER_SPEC.md §9b](../MASTER_SPEC.md)). Status on the [pipeline page](https://transformers.fly.dev/pipeline.html#ab).
Video: **The Remix Engine: What Ben Affleck Got Right About AI**: private, **scheduled public 2026-12-01 19:00 UTC**
- Watch: https://youtu.be/ClPn5a1IfP8 · Studio: https://studio.youtube.com/video/ClPn5a1IfP8/edit

## Status (checked 2026-11-29 08:47 UTC, read-only in Studio · `python3 -I scripts/check_ab.py`)

| Item | Studio shows | OK? |
|---|---|---|
| Thumbnail test | 3 images (A, B, C) · **Ineligible: "Your video is not public"** → starts when it goes public on 1 Dec 19:00 | ✅ |
| Title test | 3 titles · Ineligible (same reason) | ⚠️ **title 3 is wrong**: Studio has "“Build it. Fix it. Ship it.” over the cockpit" (thumbnail C's description); planned **"AI Makes Things Cheap, Not Good: 4 Rules to Build and Fix It"** |
| AI use | **Yes** (label added) | ✅ |
| Saved | no unsaved changes | ✅ |

Fixing title 3: Studio → A/B testing (titles) → it asks "Start a new experiment? This deletes your current experiment" → Continue → enter the 3 titles again → Save. Not done automatically: it deletes the current experiment, so it needs your go-ahead.

> ⚠️ **Test & Compare is a manual Studio step** (the YouTube Data API can't start or read it). The pipeline prepares the variants; you upload them.

## Thumbnails (1280×720 JPG, under 2 MB, free: built on keyframes already paid for)

| | File | Angle | Hypothesis |
|---|---|---|---|
| **A** (default) | `renders/ab/thumb-A.jpg` | Idea / contrast: “AI makes it CHEAP. Not GOOD.” over the soundstage | The thesis in four words; strongest for curious, skeptical viewers |
| **B** | `renders/ab/thumb-B.jpg` | Prediction / number: “He called it 13 MONTHS early.” over the TV room | Celebrity + a proven prediction; the curiosity-gap click |
| **C** | `renders/ab/thumb-C.jpg` | Identity / benefit: “Build it. Fix it. Ship it.” over the cockpit | The core message and the Delivery Pilot identity; best for builders |

Download: https://transformers.fly.dev/renders/ab/thumb-A.jpg (B, C likewise). Rebuild: `thumbnail.html?v=A|B|C` → headless Chrome (MASTER_SPEC §9b).

## Alternative titles

1. ⭐ **The Remix Engine: What Ben Affleck Got Right About AI** (current)
2. **Ben Affleck Called AI's Next Move 13 Months Early**
3. **AI Makes Things Cheap, Not Good: 4 Rules to Build and Fix It**

Pairings: Title 1 + thumbnail B (the title names the idea, the thumbnail the proof) · Title 2 + thumbnail A (the title has the number, the thumbnail the thesis) · Title 3 + thumbnail C (both about building).

## Run the test

1. Studio → **Content** → the video → **Details**.
2. **Thumbnail → Test & Compare** → upload `thumb-A.jpg`, `thumb-B.jpg`, `thumb-C.jpg` (and the titles, if Title test is offered) → **Done**. It runs once the video is public (1 Dec 19:00).
3. **Altered or synthetic content → Yes**.
4. YouTube picks the winner by watch-time share (days to ~2 weeks). Then set `ab_test_started` / `ab_winner_applied` to true in `perf/pipeline_status.json`, log the winner in `FEEDBACK.md`, rebuild.
