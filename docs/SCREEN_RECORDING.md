# 🎥 Screen recordings for B-roll: how they're made

Scenes with a `.broll` placeholder get a **real** screen recording of the product the narration talks about. The film never uses generated or mocked-up UIs of real products, and never shows fake posts by real people.

| Scene | Time | Shot | Status | How |
|---|---|---|---|---|
| s13 | ~3:53 | Lovable: prompt box → community projects | ⛔ **needs you** | lovable.dev shows a Cloudflare "Verify you are human" check to automated browsers. We stop there and never try to get past it → **Option B** |
| s14 | ~4:11 | Base44: prompt box → apps built with Base44 | ✅ automated | **Option A**, `record_broll.py base44` |

---

## Option A: automated, repeatable (`scripts/record_broll.py`)

```bash
~/.local/pipx/venvs/playwright/bin/python -I scripts/record_broll.py base44
```

What it does, step by step:

1. **Browser:** Playwright (Python, from the existing pipx install) drives the installed **Google Chrome** (`channel="chrome"`), headless, with a 1920×1080 viewport, `en-GB` locale and light mode.
2. **Load:** opens the public homepage and waits for network idle plus 2 s.
3. **Bot-check guard:** if the page title or body looks like a bot check ("Just a moment", "security verification", "verify you are human", CAPTCHA…), it **stops immediately** and tells you to use Option B. It never clicks, solves or works around a check.
4. **Cookies:** if a banner offers it, clicks the **privacy-preserving** choice (reject / necessary only).
5. **Cosmetics (optional, per shot):** `hide_text` hides one small element containing that text. Used for Base44 to hide a **time-limited "Black Friday · BASE30" promo bar** that would date the video and read as an ad. Recorded in the provenance file.
6. **Recording:** starts Chrome's **DevTools screencast** (`Page.startScreencast`, JPEG q92). Each frame arrives with its timestamp and is acknowledged. This avoids Playwright's own recorder, which needs an extra ffmpeg download.
7. **Action (the shot):**
   - pause 1.2 s on the hero;
   - click the prompt box and **type a demo prompt** at 38 ms per key, **never submitted** (no Enter, no button);
   - pause 1.3 s, then **ease-in-out scroll** (170 steps × 30 ms) to the first heading below the fold that matches the shot's `scroll_to` pattern (the community / showcase section);
   - hold until the shot length is reached.
8. **Assembly:** frames are written with their **real durations** to an `ffconcat` list (the last frame is held to the full shot length). The system **ffmpeg** turns them into **1920×1080, 30 fps, H.264, CRF 18, no audio**. Headless Chrome's screencast is 1920×993, so it's letterboxed with the scene's navy (`#0A1020`), which disappears inside a dark scene.
9. **Provenance:** `assets/media/<scene>.recording.json` records the URL, method, frame count, the typed (unsubmitted) prompt, the cookie choice, any hidden element and a timestamp.

Wire it into a scene in `scripts/scenes.py`:

```python
media={"kind": "frame", "fit": "contain", "rect": [x, y, w, h]}   # w:h must be 16:9
```

- `fit: "contain"` shrinks the **whole** recording into the rect (CSS transform with rounded corners): use this for screen recordings.
- Without it, `frame` shows a full-frame clip through a rounded window (`clip-path`): use that for abstract footage such as the server rack in s06.

The generator places media at the **root** of the composition (HyperFrames doesn't allow `<video>` inside a timed scene) and adds a last-frame hold if the clip is shorter than the scene.

Add a new shot: add an entry to `SHOTS` in `record_broll.py` (`scene`, `url`, `seconds`, `prompt`, `scroll_to`, optional `hide_text`).

---

## Option B: you record it (Lovable, or anything behind a login or bot check)

1. In **your** Chrome, open https://lovable.dev (log in if you like: your account, your choice).
2. Make the window large: **View → Enter Full Screen** or a 1920×1080 window. Close other tabs and notifications. Use light mode.
3. Press **⌘⇧5** → **Record Selected Portion** → drag over the browser content area → **Record**.
4. Do the action slowly (~15 s):
   - pause 1 s on the hero;
   - type: *"Build a disposable-camera app for weddings: guests snap photos, the couple sees them the next morning"* (don't submit, or submit if you're happy to show your own project being built);
   - pause, then scroll slowly to the community / projects gallery and hold 2 s.
5. Stop (⌘⌃⎋ or the menu-bar stop button). The `.mov` lands on your Desktop.
6. Tell me the file path. I'll convert it (`ffmpeg … scale=1920:1080:force_original_aspect_ratio=decrease,pad…,fps=30`), save it as `assets/media/s13.mp4`, wire `media={"kind":"frame","fit":"contain","rect":[96,380,900,506]}` into s13, re-render and deploy.

## Option C: build-in-public posts (s14 alternative)

The original idea for s14 was the founder's LinkedIn / X posts. Those feeds need a logged-in browser, so they're Option B only: record them yourself the same way, or take screenshots of public posts, and I'll animate them as a scrolling stack. Note: posts are other people's content, so keep them short and credited.
