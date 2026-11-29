# 📐 SPEC: The Remix Engine: What Ben Affleck Got Right About AI (Final)

> Style, pipeline and rules: see [MASTER_SPEC.md](MASTER_SPEC.md). This file holds only what is specific to this video.

**Phase:** Phase 2, stage 3 (paid build). **Spend gate passed 2026-11-29**: fal.ai cap **$4**, go-ahead from the creator in chat. Spend so far and every call: [/cost.html](https://transformers.fly.dev/cost.html). Drafts v1–v2 were free (Kokoro `bm_george`).

## 0. Versions

The review tool is the site's home page (https://transformers.fly.dev/). Its version picker reads [versions.json](versions.json), and each version keeps its own MP4, scene map and script under `renders/`, so notes on an older draft still line up. Notes are stored per version. The 🗺️ **Stages** button explains the expected stages of updates (draft rounds → spend gate → paid build → polish → delivery → private YouTube).

| Version | Date | Runtime | What changed |
|---|---|---|---|
| **final** | 2026-11-29 | 5:37 (336.7 s) | Delivery render of draft-v3 (polish round had no notes: $0); captions; free thumbnail; **YouTube private, scheduled public 2026-12-01 19:00 UTC**: https://youtu.be/ClPn5a1IfP8 |
| draft-v3 | 2026-11-29 | 5:37 (336.7 s) | First paid build: ElevenLabs George voice with exact word cues, one CassetteAI music track, hero media on s02 (soundstage), s13 (TV room) and s15 (cockpit, reused); recap rules 3–4 "Prepare for it" / "Start one" |
| draft-v2 | 2026-11-29 | 5:28 (328.4 s) | Core message throughout (AI raises the bar: build with it, fix it); emojis where they help; s06 told as a story without the interviewer; s08 = the *Midnight Express* cut; recap rules 1–2 reworded; tracker BUILD · FIX · VOLUME · RIGHTS |
| draft-v1 | 2026-11-29 | 5:19 (319.5 s) | First draft, 16 scenes |

When you add a version: copy `scenes.json` and `scripts/vo.json` to `renders/<version>.scenes.json` / `.vo.json`, add an entry at the top of `versions.json`, set `current`, and bump `stage` when a stage is passed.

## 1. Source

| | |
|---|---|
| **URL** | https://youtu.be/TnDs2NgqKvk |
| **Title** | "Ben Affleck explained AI better than the experts do. 🧠" |
| **Channel** | Hyperbolic AI (a repost; uploaded 2026-11-25) |
| **Length** | 2:07 |
| **Language** | English (en-US) |
| **Original** | Ben Affleck in conversation with David Faber (CNBC *Squawk on the Street*) at **CNBC Delivering Alpha 2024**, November 2024 |
| **Transcript** | `transcripts/TnDs2NgqKvk.{txt,srt,vtt,json,tsv}` (whisper `small`, `--language en`; mp3 git-ignored) |

**Core thesis (the source):** today's AI is "a library of vectors of meaning and transformers that interpret the context". It cross-pollinates what already exists and lacks taste ("art is knowing when to stop"), so it will hit visual effects (what's expensive gets cheap) but won't replace people making films. It could mean more shows for the same spend, and, with negotiated rights, a new revenue stream (custom episodes, character packs) to replace DVD.

**Core message (channel, MASTER_SPEC §0):** rapid AI raises skill expectations, so we need to **build with AI and learn to fix it**. It's said in s02 (the reframe), carried by rules 1 and 2, repeated in the recap and the CTA.

**Our thesis (the explainer):** AI changes *what is cheap*, not *what is good*. Four rules follow: **1 Know the machine, build with it** (a remix engine of meaning) · **2 Taste is the moat, fix what breaks** · **3 When cost falls, volume rises** (and so do expectations) · **4 Rights are the business**. The hook is that Affleck's "Iron Man pack" prediction was followed 13 months later by Disney licensing 200+ characters to Sora.

**Why it's longer than the source:** a 2-minute clip can't carry a 4–18 min explainer on its own. Every added scene is a verified fact that explains or tests one of Affleck's claims (how vectors and transformers work, GPT-3's scale, Technicolor, House of the Dragon cadence, the Disney and Lionsgate deals).

## 2. The film

```text
GOAL:    A viewer leaves knowing what an LLM is in one sentence (vectors + transformers = a remix engine)
         and the four rules that follow for anyone whose work AI touches.
OUTPUT:  HyperFrames 1920×1080, 30 fps. Draft v3 = 336.7 s (5:37), 16 scenes, ElevenLabs George voice, one music bed, no SFX, 3 hero clips.
LOOK:    MASTER_SPEC §3 unchanged. Paper for data; dark cockpit for the reframe (s02), the scale interrupt (s05),
         the taste principle (s07), the Disney hero case (s12), the recap (s14) and the CTA (s15).
         Orange = what declines or is missing (the old question, effects costs, DVD, "not yet", gaps).
         Teal = what grows or wins (200+, queen, the keeper, more shows, paid rights holders).
OBJECTS: 13-month arrow; struck question; a 2D meaning space (king − man + woman ≈ queen); attention arcs on
         "bank"; GPT-3 stats strip; a remix dot landing between existing dots; a script with its last ten pages struck out next to an Oscar card;
         falling step line; season timeline with ghost seasons; a DVD disc; a receipt for a $30 episode.
TRACKER: 1 BUILD · 2 FIX · 3 VOLUME · 4 RIGHTS (v1: REMIX · TASTE · VOLUME · RIGHTS)
EMOJIS:  one per headline, label or chip where it adds meaning (🧠 🎨 📈 ⚖️ ✂️ 🏆 🐉 🤝 🧾 …), never decoration on numbers
BANNED:  as MASTER_SPEC §11. No faces (no Affleck image), no fake product UI, no on-screen source lines.
```

**Design-system change in v1:** the kicker (`.kick`) is 28 px instead of 26 px, so it clears the 28 px reading floor that `hyperframes check` enforces. Removed the old `#s09/#s15 {background: transparent}` rule (it belonged to the previous video's background footage and made this CTA render on paper). `pop` also fades from opacity 0 (the scene push was overriding its scale, so popped items showed early). Voice gain `VO_VOL = 0.63` (was 0.9, which measured −18.9 dB mean) for the ≈ −22 dB target.

## 3. Structure (scene → idea)

| # | Scene | Rule | Mode | Idea |
|---|---|---|---|---|
| s01 | Hook: an actor called it | | paper | "Iron Man pack" (Nov 2024) → Disney licenses 200+ characters to Sora (Dec 2025); the number lands at 10.8 s |
| s02 | Reframe: wrong question | | dark | not "will AI replace Hollywood?" but "what gets cheap?"; **the bar rises: build with AI, fix it when it fails**; 4 rules promised |
| s02i | Hi, I'm Rifat | | paper | creator intro + "views are my own" |
| s03 | Know the machine, build with it: vectors | 1 | paper | words as numbers; king − man + woman ≈ queen |
| s04 | Transformers interpret context | 1 | paper | 2017, 8 Google researchers, attention; "bank" by a river vs by a loan |
| s05 | ⏸ Interrupt: the size of the library | 1 | dark | GPT-3: 175B parameters, 12,288 numbers per word, 96 layers; "all learned from what exists" |
| s06 | Nothing new is created… not yet | 1 | paper | remixing; told as a story: Affleck concedes "not yet" (no interviewer on screen or in the voice, v2); open loop → what can't it do today? |
| s07 | Taste is the moat, fix what breaks | 2 | dark | "Craftsman is knowing how to work. Art is knowing when to stop." Taste tells you what to fix; + consistency, control, quality |
| s08 | ⏸ Interrupt: the cut that won an Oscar | 2 | paper | Alan Parker cut the last ten pages of Oliver Stone's *Midnight Express* script (a chase to the border); Stone still won the Oscar. Knowing what to cut is the human job (v2; v1 was "a thousand takes, one keeper") |
| s09 | When cost falls, volume (and expectations) rise · the effects squeeze | 3 | paper | VFX "in trouble"; Technicolor (MPC, The Mill) collapses Feb 2025, caveat: it blamed post-pandemic finances |
| s10 | ⏸ Interrupt: two seasons a year? | 3 | paper | House of the Dragon 2022 / 2024 / 2026; Affleck's bet: 2 a year, same spend |
| s11 | Rights are the business · DVD | 4 | paper | DVD "15 to 20 percent" (his estimate, caveat); pay the people whose work is remixed |
| s12 | The deal Disney signed | 4 | dark | $1B in OpenAI, 3-year licence, 200+ characters, no likeness or voices; Lionsgate × Runway a year earlier |
| s13 | Your own episode, $30 | 4 | paper | the custom *Succession* episode: janky, but rights holders paid |
| s14 | Recap: which rule is yours? | all | dark | centred recap (1 Know the machine, build with it · 2 Taste is the moat, fix what breaks · 3 When cost falls, volume rises, prepare for it · 4 Rights are the business, start one) + "AI moves fast, the bar moves with it" + comment question |
| s15 | CTA | | dark | learn to build with AI and fix it when it breaks: Delivery Pilot on Skool, students free, link in the description |

Pattern interrupts land at about 1:42 (s05), 2:43 (s08), 3:23 (s10) and 4:25 (s13, "now picture…").

## 4. ASR fixes (whisper → what was said)

Checked against the published quotes in Fortune and MovieMaker (§5).

| Whisper | Fixed |
|---|---|
| "large video models, language models" | large video models, **large** language models |
| "transformers that interpret context" | transformers that interpret **the** context |
| "in order to do that look, craftsmen is knowing how to work" | in order to do that, look: **Craftsman** is knowing how to work |
| "oligopolys" | oligopolies |
| "Kendall gets to the company" | Kendall gets the company |
| "Stewie" | **Stewy** (Stewy Hosseini, a *Succession* character) |
| "That's the value and my view" | That's the value, in my view |
| "the economy of the making riches" | the economy of **filmmaking** |
| "it'll know they're sad to know those actors" | garbled → **left out** |
| "AI for this world of generative video is going to do key things more" | garbled → **left out** |

## 5. Sources (every figure in the script)

| Claim in the script | Source | Status |
|---|---|---|
| Affleck's remarks, venue (CNBC Delivering Alpha 2024), interviewer David Faber, the quotes used | Fortune, 2024-11-19, https://fortune.com/2024/11/19/ben-affleck-ai-hollywood-filmmaking/ · MovieMaker, 2024-11-18, https://moviemaker.com/ben-affleck-ai-explains | ✅ two independent write-ups agree. The CNBC session video itself was not checked (open question) |
| "Library of vectors of meaning and transformers…" | MovieMaker (above) | ✅ |
| "Not yet" (Faber) / "Not yet" (Affleck) | MovieMaker (above) | ✅ |
| Disney: $1B equity investment in OpenAI, 3-year licence, 200+ Disney/Marvel/Pixar/Star Wars characters in Sora, Iron Man included, no talent likeness or voices; announced 2025-12-11 | OpenAI, https://openai.com/index/disney-sora-agreement/ (primary) · Axios, https://www.axios.com/2025/12/11/openai-disney-sora | ✅ |
| "Thirteen months later" | Nov 2024 → Dec 2025 | ✅ arithmetic |
| Lionsgate × Runway custom model on its library, Sept 2024 | Runway, https://runwayml.com/news/runway-partners-with-lionsgate (primary) | ✅ |
| Transformer paper, 2017, 8 authors, Google (Brain + Research) | Vaswani et al., *Attention Is All You Need*, https://arxiv.org/abs/1706.03762 (primary) | ✅ |
| king − man + woman ≈ queen | Mikolov, Yih & Zweig, *Linguistic Regularities in Continuous Space Word Representations*, NAACL 2013, https://aclanthology.org/N13-1090/ (primary) | ✅ (on screen, the vector `[0.21, −0.84, 1.37, …]` is labelled illustrative) |
| GPT-3 (2020): 175B parameters, 12,288-dimension word vectors (d_model), 96 layers | Brown et al., *Language Models are Few-Shot Learners*, https://arxiv.org/abs/2005.14165, Table 2.1 (primary) | ✅ |
| Technicolor (owner of MPC and The Mill) collapsed into UK administration, Feb 2025; CEO memo blamed "post-covid recovery" | British Cinematographer, https://britishcinematographer.co.uk/technicolor-goes-into-administration-in-uk/ · NewscastStudio, https://www.newscaststudio.com/2025/02/24/technicolor-creative-studios-files-for-uk-administration-shutters-u-s-offices/ | ✅ trade press; caveat kept in the voice |
| House of the Dragon: S1 Aug 2022, S2 June 2024, S3 June 2026 | HBO, via TheWrap, https://www.thewrap.com/creative-content/tv-shows/house-of-the-dragon-season-3-premiere-date-hbo/ | ✅ |
| DVD "took 15 to 20 percent out of the economy of filmmaking" | Affleck's words (Fortune). No basis given. Published figures differ a lot (e.g. VSDA: home video was 47% of studios' worldwide filmed-entertainment revenue in 2004) | ⚠️ kept **as his estimate**, with the caveat "published figures vary widely" in voice and on screen |
| $30, 45-minute custom *Succession* episode, "a little janky" | MovieMaker (above); Fortune for "janky" | ✅ |
| *Midnight Express* (1978): Alan Parker directed Oliver Stone's script and dropped its last ten pages, a final act chasing across poppy fields to the (Maritsa river) border | Alan Parker's own account, https://alanparker.com/film/midnight-express/making ("The last ten pages of Stone's script had called for a final act") | ✅ primary (the director's site). Your note said Stone described the script as "cut in half": I found no source for that, so v2 says "the last ten pages" (open question 5) |
| Oliver Stone won the Oscar for Best Adapted Screenplay for *Midnight Express* (51st Academy Awards, 1979) | Academy Awards database, https://www.oscars.org/oscars/ceremonies/1979 | ✅ |

**Left out of v1:**
- "maybe it shouldn't take a thousand people to render something": an opinion with no checkable number; the scene paraphrases the VFX point without it.
- Technicolor's "4,500 staff": a consultant's estimate quoted in the trade press, not a primary figure.
- The oligopoly/macroeconomics argument: simplified to "same demand, same spend, more shows".
- The two garbled lines in §4, and the "five-minute, 30-second TikTok" aside.

## 5b. Spend (stage 3, generated from perf/fal_calls.jsonl; live page: /cost.html)

| Step | Model | Calls | Units | Unit price | Cost |
|---|---|---|---|---|---|
| Video | Kling 2.5 turbo pro video | 2 | 10.00 second | $0.07 | $0.70 |
| Voice | ElevenLabs voice | 16 | 4.74 1k characters | $0.10 | $0.47 |
| Stills | Nano Banana 2 stills | 2 | 2.00 image | $0.08 | $0.16 |
| Music | CassetteAI music | 1 | 3.00 minute | $0.02 | $0.06 |
| **Total** | | **21** | | | **$1.39 of $4.00** |

The previous video came to ≈ $3.48 on 11/28 (read off the fal.ai usage chart), mostly Kling.

## 5c. Claims check before upload (2026-11-29)

| # | Claim | Result | Source checked |
|---|---|---|---|
| 1 | Disney $1B in OpenAI, 3-year licence, 200+ characters incl. Iron Man, no likenesses or voices, 11 Dec 2025 | ✅ supported | openai.com (Axios blocked, 403) |
| 2 | Lionsgate × Runway custom model, Sep 2024 | ✅ supported ("catalog") | runway.com |
| 3 | Attention Is All You Need, 2017, 8 researchers at Google | ✅ (one author's affiliation is Toronto, with "work performed while at Google Brain") | arxiv.org |
| 4 | GPT-3: 175B parameters, 12,288 per word, 96 layers | ✅ supported (Table 2.1) | arxiv.org |
| 5 | Technicolor (MPC, The Mill) into UK administration, Feb 2025; blamed post-pandemic finances | ✅ supported; trade-press links blocked (403), so the administrator's own notice was added | interpath.com, screendaily.com |
| 6 | House of the Dragon 2022 / 2024 / 2026 | ✅ supported (the video names only the years) | thewrap.com, tvguide.com |
| 7 | Affleck quotes (Iron Man pack, craftsman/art, VFX, DVD 15–20%, $30 janky episode, "not yet") | ✅ supported. "Interpret the context" is a light clean-up of "interpret it the context", so the YouTube description paraphrases it instead of quoting. "Conceded… not yet": he answered Faber's "not yet" with "Not yet" and kept his point | fortune.com, moviemaker.com |
| 8 | Parker dropped the last ten pages of Stone's Midnight Express script | ✅ supported | alanparker.com |
| 9 | Stone won the Oscar for that screenplay (1979) | ✅ supported (official category: Writing, Screenplay Based on Material from Another Medium) | oscars.org |
| 10 | king − man + woman ≈ queen (Mikolov et al. 2013) | ✅ paper confirmed; the example is from the paper's text (not on the abstract page) | aclanthology.org |

## 5d. YouTube release

- **Video:** https://youtu.be/ClPn5a1IfP8 · Studio: https://studio.youtube.com/video/ClPn5a1IfP8/edit
- **Status:** private, **scheduled public 2026-12-01 19:00 UTC** (the channel's last release, "The 4 New Rules of the AI Economy", went public 2026-11-28 22:30 UTC).
- **Uploaded with:** `renders/final.mp4` (delivery render), `captions/en.srt` (serving), `renders/thumb.png` (free, from the s02 keyframe), 14 chapters, 15 tags, sources + credits + AI disclosure in the description (`youtube.json`).
- **Left for you in Studio:** tick "Altered or synthetic content" (the API doesn't confirm it), and change the release time if you want.

## 6. Hero media (v3) and B-roll

| Scene | How | Model | Prompt (short) | Cost |
|---|---|---|---|---|
| s02 (dark, full frame under a shade) | still → 5 s clip → free slow-zoom extension | nano-banana-2 → Kling v2.5 turbo pro | empty film soundstage at night, one cinema camera on a dolly under a warm spotlight, haze; slow push-in | $0.08 + $0.35 |
| s13 (framed, right of the receipt) | still → 5 s clip → extension | nano-banana-2 → Kling v2.5 turbo pro | living room at night, TV glowing with an abstract teal/amber scene, popcorn; slow push toward the TV | $0.08 + $0.35 |
| s15 (CTA, full frame under a shade) | **reused** | Kling v2.1 standard (paid in november-2026-last-video) | cockpit above clouds at dusk | $0 |

No people, faces, logos, text or studio IP in any image. Prompts and URLs: `scripts/media.json`, `assets/media/manifest.json`.


v1 has **no `.broll` slots**: every scene is a diagram, a number or a quote, so the ladder (MASTER_SPEC §10b) wasn't needed. Candidate for Phase 2 if you want real footage: a rung-1 headless recording of the public OpenAI × Disney announcement page for s12. No Affleck footage or face (rights + MASTER_SPEC "never fake a real person").

## 7. Open questions for review

1. **Title:** working title "The Remix Engine: What Ben Affleck Got Right About AI". Alternatives: "Ben Affleck Explained AI in One Sentence" · "AI Makes Things Cheap, Not Good".
2. **Rights:** the source is a third-party repost of a CNBC interview. The explainer quotes short lines as commentary and credits CNBC/Affleck in the description (not on screen). OK, or do you want the CNBC original linked as the primary source?
3. **Hook wording:** "star in your own Marvel video" paraphrases Affleck's "you and your buddies are going to look like Iron Man". The Disney deal is for short Sora videos with characters, no talent likeness. Keep, or soften?
4. **Repo visibility:** `rifaterdemsahin/transformers` is public and now holds the source transcript. Fine?
5. **Midnight Express "cut in half":** I couldn't find Oliver Stone saying the script was cut in half. Parker's own making-of says he dropped the script's last ten pages (a whole final act). v2 uses that. If you have the Stone interview, send the link and I'll use his words.
