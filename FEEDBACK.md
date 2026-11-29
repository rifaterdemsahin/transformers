# 📝 FEEDBACK: The Remix Engine (review log)

Review on **/review.html** (press **N** at a moment → type + priority → note → **⌘+Enter** → **📋 Copy for Claude** → paste in chat). Notes are logged here and acted on per MASTER_SPEC §10.

## Carried-over rules (from earlier videos)
- One thesis, one idea per scene; reveal each thing on the word that names it.
- Sources live in SPEC.md §5 and the description, never as on-screen lower-thirds.
- Creator intro right after the hook; CTA gets its own last scene.
- Phase 1 is free (Kokoro). Nothing paid until the spend gate (MASTER_SPEC §1.2).

## Draft v1 (2026-11-29): QA fixes before shipping
- `#s15` rendered on paper: a leftover kit rule (`#s09.scene,#s15.scene{background:transparent}`) → removed.
- Popped elements were visible before their cue: the 3% scene push tweens `scale` on every direct child and overrode `pop`'s scale-from-0 → `pop` now also fades from opacity 0.
- Mean loudness −18.9 dB → voice track gain 0.9 → 0.63 (−3.1 dB) for the ≈ −22 dB target.
- Kicker 26 → 28 px (reading floor).

## Draft v1: your notes (2026-11-29) → draft-v2

Chat notes:
- **Emojis wherever they make sense** → added across headlines, banners, labels, chips and the recap (§3.5b in MASTER_SPEC now says so).
- **Core message throughout: rapid AI raises skill expectations, we need to build with AI and learn to fix it** → said in s02, carried by rules 1–2 (build / fix), in s09 ("and so do expectations"), the recap and the CTA; tracker now BUILD · FIX · VOLUME · RIGHTS. Added to MASTER_SPEC §0 and §4.
- **02:18 remove the interviewer, tell it as a story** → s06 voice and card no longer mention Faber: "Then he conceded two words: not yet." MASTER_SPEC §4 rule 11.
- **Open in the review tool by default; mention versions there** → `/` now serves the review tool; version picker from `versions.json` (v1 still viewable, notes per version); SPEC §0 Versions.
- **Stages of updates, button + modal** → 🗺️ Stages button in the review header opens a modal (draft rounds → spend gate → paid build → polish → delivery → private YouTube) with "you are here"; also opens once on first visit.

Review-tool notes:
1. **[02:41.9] S07 · visual · SHOULD**: use emojis → 🛠️ / 🎨 on the quote lines, 🔁 🎛️ 💎 on the gap chips, 🎨 in the banner.
2. **[03:00.3] S08 · visual · SHOULD**: Midnight Express, cut in half (Oliver Stone) → s08 rewritten as "the cut that won an Oscar": Alan Parker dropped the last ten pages of Stone's script (a chase to the border); Stone still won the Oscar. **"Cut in half" not found in any source**: used Parker's own account instead (SPEC open question 5).
3. **[04:57.8] S14 · visual · SHOULD**: 1 Know the machine, build the AI · 2 Taste is the moat, fix when needed → recap rows "🧠 Know the machine. Build with it." / "🎨 Taste is the moat. Fix what breaks." (voice: "so you can build with it" / "so you know what to fix"); rule banners 1 and 2 match.

QA fixes before shipping v2: recap rows wrapping (nowrap), recap overlap with the new "AI moves fast" line (check error), s08 strike line placement, s06 "Not yet." overflowing its card.

## Draft v2: your notes
_(waiting for review)_
