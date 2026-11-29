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

## Draft v1: your notes
_(waiting for review)_
