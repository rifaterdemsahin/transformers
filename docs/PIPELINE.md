# 🔁 How draft-v1 was made (sequence)

How the first output of **The Remix Engine** went from the pasted goal to a live, QA-passing draft on Fly.io. Phase 1 only: free tools, no fal.ai or ElevenLabs, no `--paid`, no YouTube upload.

```mermaid
sequenceDiagram
    autonumber
    actor U as Rifat
    participant C as Claude Code
    participant K as november-2026-last-video<br/>(kit + MASTER_SPEC)
    participant G as GitHub<br/>rifaterdemsahin/transformers
    participant Y as yt-dlp + whisper
    participant W as Primary sources<br/>(arXiv, OpenAI, Runway, trade press)
    participant V as Kokoro TTS<br/>(bm_george, local)
    participant B as scenes.py +<br/>build_composition.py
    participant H as HyperFrames CLI<br/>(pinned 0.9.104)
    participant F as ffprobe / ffmpeg
    participant FL as Fly.io (lhr)

    U->>C: git pull + GOAL (reverse-engineer TnDs2NgqKvk, Phase 1, stop at spend gate)
    C->>G: attach to the existing repo (fetch, reset to origin/main, keep the brief README)
    C->>K: copy MASTER_SPEC, scripts/, templates, nginx, Dockerfile, fly.toml
    Note over C,K: drop the previous video's performance and thumbnails pages, rename the app to transformers

    rect rgba(160,160,160,0.12)
    Note over C,Y: Step 1 · Ingest
    C->>Y: download audio, transcribe (whisper small, en)
    Y-->>C: transcripts/TnDs2NgqKvk.{txt,srt,vtt,json,tsv}
    C->>C: record title, channel, 2:07, en-US, thesis in SPEC.md
    end

    rect rgba(160,160,160,0.12)
    Note over C,W: Step 2 · Reverse-engineer and verify
    C->>W: identify the original (CNBC Delivering Alpha 2024, David Faber)
    C->>W: check every claim and number against a primary source
    W-->>C: Disney x OpenAI Dec 2025, Lionsgate x Runway, Vaswani 2017, GPT-3 Table 2.1, Technicolor, HotD dates
    C->>C: 10 ASR fixes, drop unverifiable claims, keep caveats (DVD estimate, Technicolor, not yet)
    end

    rect rgba(160,160,160,0.12)
    Note over C,V: Steps 3-4 · Script and voice
    C->>C: write scripts/vo.json (16 scenes, 41-56 words, numbers as words, 4 rules)
    C->>C: make_final_script.py writes FINAL_SCRIPT.md
    C->>V: make_vo.py (Kokoro, loudnorm I=-18)
    V-->>C: assets/vo-NN.wav + vo.durations.json
    end

    rect rgba(160,160,160,0.12)
    Note over C,H: Step 5 · Compose
    C->>B: write 16 scenes + WORD_CUES (rule banners, meaning space, attention arcs, receipt)
    B->>B: timing: start[i+1] = start[i] + 0.4 + vo[i] + 1.0, overlap 0.7, hold 3.0
    B-->>C: index.html + scenes.json (319.5 s)
    end

    rect rgba(160,160,160,0.12)
    Note over C,F: Step 7 · QA gate
    loop until 0 errors and the frames look right
        C->>H: check --json
        H-->>C: errors and warnings (text occluded at 124 s, kicker below 28 px)
        C->>H: snapshot at 90% of every scene (+ early frames)
        H-->>C: PNG frames
        C->>B: fix (narrow s05 stats, kicker 28 px, remove old CTA CSS, pop fades from opacity 0)
    end
    C->>H: render -q draft
    H-->>C: renders/draft-v1.mp4
    C->>F: ffprobe codecs + duration, volumedetect
    F-->>C: H.264 + AAC, 319.53 s, mean -18.9 dB
    C->>B: VO_VOL 0.63, rebuild and re-render
    F-->>C: mean -22.0 dB ✓
    end

    rect rgba(160,160,160,0.12)
    Note over C,FL: Steps 8-10 · Ship
    C->>C: regenerate player.html + index.html from templates, secret scan
    C->>G: commit + push (SPEC.md, FINAL_SCRIPT.md, vo.json, render)
    C->>FL: fly deploy (nginx:alpine, port 8080, auto-stop)
    C->>FL: live check: /, /review.html, MP4 (video/mp4), WAV (audio/wav)
    FL-->>C: all 200
    end

    C->>U: report live URL, draft-v1, 5:19.5, 16 scenes, dropped/fixed claims, open questions
    Note over U,C: 💳 Spend gate: wait for review on /review.html, then repeat steps 3-10 per round
    U->>C: yes, update upstream
    C->>K: add lessons log to MASTER_SPEC, push, deploy both apps
```

## What each step produced

| Step | Output |
|---|---|
| Ingest | `transcripts/TnDs2NgqKvk.*`, SPEC.md §1 |
| Verify | SPEC.md §4 (ASR fixes), §5 (sources), "Left out of v1" |
| Script | `scripts/vo.json`, `FINAL_SCRIPT.md` |
| Voice | `assets/vo-NN.wav`, `assets/vo.durations.json` |
| Compose | `scripts/scenes.py`, `index.html`, `scenes.json` |
| QA + render | `renders/draft-v1.mp4` (H.264 + AAC, 319.53 s, −22.0 dB) |
| Ship | https://transformers.fly.dev/ · [review](https://transformers.fly.dev/review.html) |
