# 📐 SPEC: The Remix Engine: What Ben Affleck Got Right About AI (Draft v1)

> Style, pipeline and rules: see [MASTER_SPEC.md](MASTER_SPEC.md). This file holds only what is specific to this video.

**Phase:** Phase 1 (free drafts, Kokoro `bm_george`). **Spend gate not passed**: no fal.ai, no ElevenLabs, nothing run with `--paid`.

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

**Our thesis (the explainer):** AI changes *what is cheap*, not *what is good*. Four rules follow: **1 Know the machine** (a remix engine of meaning) · **2 Taste is the moat** · **3 When cost falls, volume rises** · **4 Rights are the business**. The hook is that Affleck's "Iron Man pack" prediction was followed 13 months later by Disney licensing 200+ characters to Sora.

**Why it's longer than the source:** a 2-minute clip can't carry a 4–18 min explainer on its own. Every added scene is a verified fact that explains or tests one of Affleck's claims (how vectors and transformers work, GPT-3's scale, Technicolor, House of the Dragon cadence, the Disney and Lionsgate deals).

## 2. The film

```text
GOAL:    A viewer leaves knowing what an LLM is in one sentence (vectors + transformers = a remix engine)
         and the four rules that follow for anyone whose work AI touches.
OUTPUT:  HyperFrames 1920×1080, 30 fps. Draft v1 = 319.5 s (5:19.5), 16 scenes, Kokoro voice, no music/SFX.
LOOK:    MASTER_SPEC §3 unchanged. Paper for data; dark cockpit for the reframe (s02), the scale interrupt (s05),
         the taste principle (s07), the Disney hero case (s12), the recap (s14) and the CTA (s15).
         Orange = what declines or is missing (the old question, effects costs, DVD, "not yet", gaps).
         Teal = what grows or wins (200+, queen, the keeper, more shows, paid rights holders).
OBJECTS: 13-month arrow; struck question; a 2D meaning space (king − man + woman ≈ queen); attention arcs on
         "bank"; GPT-3 stats strip; a remix dot landing between existing dots; 1,000-dot grid with one keeper;
         falling step line; season timeline with ghost seasons; a DVD disc; a receipt for a $30 episode.
TRACKER: 1 REMIX · 2 TASTE · 3 VOLUME · 4 RIGHTS
BANNED:  as MASTER_SPEC §11. No faces (no Affleck image), no fake product UI, no on-screen source lines.
```

**Design-system change in v1:** the kicker (`.kick`) is 28 px instead of 26 px, so it clears the 28 px reading floor that `hyperframes check` enforces. Removed the old `#s09/#s15 {background: transparent}` rule (it belonged to the previous video's background footage and made this CTA render on paper). `pop` also fades from opacity 0 (the scene push was overriding its scale, so popped items showed early). Voice gain `VO_VOL = 0.63` (was 0.9, which measured −18.9 dB mean) for the ≈ −22 dB target.

## 3. Structure (scene → idea)

| # | Scene | Rule | Mode | Idea |
|---|---|---|---|---|
| s01 | Hook: an actor called it | | paper | "Iron Man pack" (Nov 2024) → Disney licenses 200+ characters to Sora (Dec 2025); the number lands at 10.8 s |
| s02 | Reframe: wrong question | | dark | not "will AI replace Hollywood?" but "what gets cheap?"; 4 rules promised |
| s02i | Hi, I'm Rifat | | paper | creator intro + "views are my own" |
| s03 | Know the machine: vectors | 1 | paper | words as numbers; king − man + woman ≈ queen |
| s04 | Transformers interpret context | 1 | paper | 2017, 8 Google researchers, attention; "bank" by a river vs by a loan |
| s05 | ⏸ Interrupt: the size of the library | 1 | dark | GPT-3: 175B parameters, 12,288 numbers per word, 96 layers; "all learned from what exists" |
| s06 | Nothing new is created… not yet | 1 | paper | remixing; Faber "not yet", Affleck agrees (the honesty beat); open loop → what can't it do? |
| s07 | Taste is the moat | 2 | dark | "Craftsman is knowing how to work. Art is knowing when to stop." + consistency, control, quality |
| s08 | ⏸ Interrupt: a thousand takes, one keeper | 2 | paper | choosing is the human job |
| s09 | When cost falls · the effects squeeze | 3 | paper | VFX "in trouble"; Technicolor (MPC, The Mill) collapses Feb 2025, caveat: it blamed post-pandemic finances |
| s10 | ⏸ Interrupt: two seasons a year? | 3 | paper | House of the Dragon 2022 / 2024 / 2026; Affleck's bet: 2 a year, same spend |
| s11 | Rights are the business · DVD | 4 | paper | DVD "15 to 20 percent" (his estimate, caveat); pay the people whose work is remixed |
| s12 | The deal Disney signed | 4 | dark | $1B in OpenAI, 3-year licence, 200+ characters, no likeness or voices; Lionsgate × Runway a year earlier |
| s13 | Your own episode, $30 | 4 | paper | the custom *Succession* episode: janky, but rights holders paid |
| s14 | Recap: which rule is yours? | all | dark | centred recap + comment question |
| s15 | CTA | | dark | Delivery Pilot on Skool, students free, link in the description |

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

**Left out of v1:**
- "maybe it shouldn't take a thousand people to render something": an opinion with no checkable number; the scene paraphrases the VFX point without it.
- Technicolor's "4,500 staff": a consultant's estimate quoted in the trade press, not a primary figure.
- The oligopoly/macroeconomics argument: simplified to "same demand, same spend, more shows".
- The two garbled lines in §4, and the "five-minute, 30-second TikTok" aside.

## 6. B-roll

v1 has **no `.broll` slots**: every scene is a diagram, a number or a quote, so the ladder (MASTER_SPEC §10b) wasn't needed. Candidate for Phase 2 if you want real footage: a rung-1 headless recording of the public OpenAI × Disney announcement page for s12. No Affleck footage or face (rights + MASTER_SPEC "never fake a real person").

## 7. Open questions for review

1. **Title:** working title "The Remix Engine: What Ben Affleck Got Right About AI". Alternatives: "Ben Affleck Explained AI in One Sentence" · "AI Makes Things Cheap, Not Good".
2. **Rights:** the source is a third-party repost of a CNBC interview. The explainer quotes short lines as commentary and credits CNBC/Affleck in the description (not on screen). OK, or do you want the CNBC original linked as the primary source?
3. **Hook wording:** "star in your own Marvel video" paraphrases Affleck's "you and your buddies are going to look like Iron Man". The Disney deal is for short Sora videos with characters, no talent likeness. Keep, or soften?
4. **Repo visibility:** `rifaterdemsahin/transformers` is public and now holds the source transcript. Fine?
