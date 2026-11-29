# transformers · The Remix Engine: What Ben Affleck Got Right About AI

| | |
|---|---|
| 📝 **Review + versions (home page)** | https://transformers.fly.dev/ |
| ▶️ Player | https://transformers.fly.dev/player.html |
| 🎬 **Draft MP4** | https://transformers.fly.dev/renders/draft-v3.mp4 (older versions in the review tool's picker) |
| 💸 Cost | https://transformers.fly.dev/cost.html |
| 📐 Spec (this video) | [SPEC.md](SPEC.md) · 🎙️ [FINAL_SCRIPT.md](FINAL_SCRIPT.md) · 📝 [FEEDBACK.md](FEEDBACK.md) |
| 🔁 How draft-v1 was made | [docs/PIPELINE.md](docs/PIPELINE.md) (sequence diagram) |
| 🧭 Style + process | [MASTER_SPEC.md](MASTER_SPEC.md) (from november-2026-last-video) |

**Status:** draft-v3, first paid build (stage 3): ElevenLabs voice, one music track, 3 hero clips, $1.39 of the $4 cap ([cost page](https://transformers.fly.dev/cost.html)). Waiting for review. Versions and the expected stages live in [versions.json](versions.json) and on the review page.

Rebuild: `python3 scripts/make_vo.py && python3 scripts/build_composition.py && python3 scripts/make_final_script.py`, then check, render, ship (MASTER_SPEC §1.1).

---

## Original brief
Reverse engineer : https://youtu.be/TnDs2NgqKvk

Use this master spec : https://github.com/rifaterdemsahin/november-2026-last-video/blob/main/MASTER_SPEC.md

Goal : 
# GOAL: Reverse-engineer TnDs2NgqKvk into a MASTER_SPEC explainer, ship it to Fly.io

## Objective
Turn the YouTube video https://youtu.be/TnDs2NgqKvk into an English, voice-led
"chart-paper / dark-cockpit" data explainer. Follow MASTER_SPEC.md in
github.com/rifaterdemsahin/november-2026-last-video exactly. Commit, push and
deploy the result to Fly.io.

## Authority
- MASTER_SPEC.md is the process and style law. If this goal conflicts with it, the spec wins.
- Write a new SPEC.md for this video. It records only what is specific to this video.

## Scope: Phase 1 only (free drafts)
Stop at the spend gate. Do NOT use fal.ai or ElevenLabs, and do not run any
script with `--paid`, until I explicitly approve and give you a budget and API key.

## Steps
1. **Ingest**: download the audio with yt-dlp, then transcribe it with whisper into
   `transcripts/`. Record the video's title, channel, length, language and core
   thesis in SPEC.md.
2. **Reverse-engineer**: pull out the one thesis, every claim, and every number.
   Check each figure against a primary source and list the sources in SPEC.md.
   Drop anything you can't verify and note the removal. Fix speech-recognition
   errors and list each fix. Keep the source's own caveats.
3. **Script**: write `scripts/vo.json` with one scene per voice line of 35–60 words.
   It needs a hook within 12 s, a reframe in s02, a creator intro after the hook,
   signposted rules, a pattern interrupt about every 60 s, a centred recap, and a
   CTA scene last. Numbers are spelled as words. Total length 4–18 minutes.
   Mirror the script in `FINAL_SCRIPT.md`.
4. **Voice**: generate `assets/vo-NN.wav` with Kokoro in its dedicated venv.
   Measure the durations and derive timing:
   `start[i+1] = start[i] + 0.4 + vo[i] + 1.0`, with a 0.7 s overlap and a 3 s final hold.
5. **Compose**: build the scenes in `scripts/scenes.py`, then run
   `build_composition.py` on the `composition.css` design system. Use HyperFrames,
   pinned, through the skill launcher. Paper for data, cockpit for turning points
   and the close. Orange means decline, teal means growth. One accent idea per
   scene, and reveals are cued to the word that names them. No banned styles.
6. **B-roll**: follow the ladder only (headless recording → Cloudflare Browser
   Rendering → stills with Ken Burns motion → labelled placeholder). Public pages
   only, no logins, no faked product UI.
7. **QA gate**: every item must pass before you ship.
   - `hyperframes check` reports 0 errors.
   - Snapshots at 90% of each scene show no collisions, nothing off-frame, and readable numbers.
   - `ffprobe` shows H.264 + AAC at the expected duration, and mean loudness is about −22 dB.
8. **Render**: produce `renders/draft-vN.mp4`. Regenerate `index.html` and
   `player.html` from the templates and never hand-edit them.
9. **Ship**: `git add`, commit with a clear message, `git push`, then `fly deploy`
   (nginx:alpine, port 8080, region lhr, auto-stop machines).
10. **Live check**: `/`, `/review.html`, the MP4 (`video/mp4`) and one WAV
    (`audio/wav`) all return HTTP 200.
11. **Report back** with the live URL, the draft version, runtime, scene count,
    the claims you dropped or fixed, and open questions. Then wait for my review
    on `/review.html`. Repeat steps 3–10 for each round of feedback until I approve.

## Rules
- Commit, push and deploy after every change. Never leave work only on your machine.
- Load secrets from Azure Key Vault into a session-only env file. Keys never go
  into git, docs, logs or chat.
- Run long jobs with `set -o pipefail`.
- Never upload to YouTube in this goal. Publishing is a separate, approved step.

## Done when
A draft MP4 that passes the QA gate is live on Fly.io. SPEC.md, FINAL_SCRIPT.md
and vo.json are committed and pushed. You've sent the live URL and are waiting at
the spend gate for my approval.
