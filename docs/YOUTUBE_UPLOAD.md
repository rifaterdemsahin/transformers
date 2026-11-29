# 📤 YouTube upload: how it works and how to reuse it

**This is part of the master spec** ([MASTER_SPEC.md §9b](../MASTER_SPEC.md)). Every future project in this style publishes the same way: copy the three scripts below and the commands work unchanged.

## TL;DR (after the one-time setup it's three commands)

```bash
python3 scripts/make_youtube_meta.py                        # title, description with chapters, tags → youtube.json
python3 -I scripts/publish_youtube.py check                 # read-only: which channel the token belongs to
python3 -I scripts/publish_youtube.py upload --go           # PRIVATE upload of the latest renders/draft-vN.mp4
```

Current upload: **draft-v7**: ✅ **PUBLISHED (public)**, https://youtu.be/mJn4_SS80xc (Studio: https://studio.youtube.com/video/mJn4_SS80xc/edit). Metadata A/B testing (Test & Compare) is a **manual Studio step** for the creator: see [AB_TEST.md](AB_TEST.md). The draft-v6 upload (tQmkZvLxY9U) was replaced and deleted under the §9b deletion rule.

---

## The parts

| Part | Where | What it is |
|---|---|---|
| OAuth desktop client | Key Vault `dp-kv-deliverypilot` → `youtube-client-secret` | The Google Cloud "installed app" client that mints channel tokens. Shared by all projects |
| Channel token | Key Vault → `youtube-token-rifaterdemsahin` | Refresh token for **Rifat Erdem Sahin \| Master AI and Build The Future** (`UCSJyG3bTM7lnjMIZcV8C4OQ`), scopes `youtube.upload`, `youtube.force-ssl`, `youtube.readonly` |
| `scripts/youtube_auth.py` | repo | **One-time** per channel: opens Google consent, checks the channel title, stores the token in the Key Vault |
| `scripts/make_youtube_meta.py` | repo | Builds `youtube.json`: title, description (hook, creator intro, CTA link, **chapters from `scenes.json`**, sources line, AI disclosure), tags |
| `scripts/publish_youtube.py` | repo | `check` / dry run / `upload --go`: private upload + thumbnail + captions + AI flag; logs to `perf/youtube_uploads.jsonl` |

Nothing YouTube-related is stored in the repo, in `~/.config` or in chat. Every credential is read from the Key Vault at run time (`az login` required) and never printed.

## One-time setup (already done for the rifaterdemsahin channel)

```bash
uv run --with google-auth-oauthlib python3 scripts/youtube_auth.py
```

1. The browser opens Google's consent page (client from `youtube-client-secret`).
2. Choose **info@pexabo.com**, then the brand channel **Rifat Erdem Sahin**.
3. Allow the YouTube permissions. The page says *"The authentication flow has completed. You may close this window."*
4. The script calls `channels.list(mine=true)` and **stores the token only if the channel title contains `rifaterdemsahin`**, as `youtube-token-rifaterdemsahin`.

Why it's needed: one Google login manages several brand channels, and a token is bound to **one** channel. The old `youtube-token` in the vault belongs to *Pexabo LTD Admin*, so the uploader correctly refused it.

## What an upload does (`publish_youtube.py upload --go`)

1. Reads `youtube-token-rifaterdemsahin` from the Key Vault → refreshes an access token.
2. **Channel guard:** `channels.list(mine=true)`; it refuses if the title doesn't contain `rifaterdemsahin`.
3. **Resumable upload** of the MP4 in 8 MB chunks (`videos.insert`, `uploadType=resumable`) with:
   - `privacyStatus: private` (always: you go public in Studio),
   - `selfDeclaredMadeForKids: false`, `containsSyntheticMedia: true` (AI voice, music, imagery),
   - title, description, tags, category 27 (Education), language `en`.
4. **Thumbnail:** `thumbnails.set` with `renders/thumb-a.png` (best-effort; needs a verified channel).
5. **Captions:** `captions.insert` with `captions/en.srt` (best-effort).
6. Logs `{video_id, file, privacy, channel}` to `perf/youtube_uploads.jsonl` and prints the Studio and watch links.

The dry run (`upload` without `--go`) prints exactly this payload and sends nothing.

## After the upload: metadata and A/B test

`publish_youtube.py update <id> --go` re-pushes metadata; `verify <id>` shows the live state. Thumbnail and title A/B kit and Studio steps: **[docs/AB_TEST.md](AB_TEST.md)**.

## Before you flip it to public (in YouTube Studio)

- [ ] Replace "📚 Sources: being verified…" with the checked sources (`SPEC.md §5`).
- [ ] Add your Eventbrite link next to the Delivery Pilot link.
- [ ] Check the thumbnail and captions arrived; pin a comment if you want one.
- [ ] Confirm the rights to the source idea (`TODO.md` #2).
- [ ] Visibility → Public (or schedule).

## Reusing it in a future project

1. Copy `scripts/make_youtube_meta.py`, `scripts/publish_youtube.py` and `scripts/youtube_auth.py`.
2. Edit `TITLE`, `LINKS`, `keep` (chapter scenes) and `tags` in `make_youtube_meta.py`.
3. Same channel: run the TL;DR commands; the token already exists.
4. Different channel: `YT_EXPECT_CHANNEL=<name> YT_TOKEN_SECRET=youtube-token-<name> uv run --with google-auth-oauthlib python3 scripts/youtube_auth.py` once, then export the same two variables for `publish_youtube.py`.

## Replacing a version and deleting the old upload

```bash
python3 -I scripts/publish_youtube.py upload --go --file renders/draft-v7.mp4   # 1. new version (private)
python3 -I scripts/publish_youtube.py verify <new id>                           # 2. processed? thumbnail? captions?
python3 -I scripts/publish_youtube.py delete <old id>                           # 3. dry run: shows exactly what would go
python3 -I scripts/publish_youtube.py delete <old id> --go                      # 4. permanent delete
```

**Rule (MASTER_SPEC §9b): we only delete a video we created this session.** It must be in our upload log, still private, on the expected channel and uploaded within the last 24 h (in practice, the one uploaded that day). The script refuses anything else.

## Troubleshooting

| Message | Meaning / fix |
|---|---|
| `missing secret youtube-token-<channel>` | Run `youtube_auth.py` once for that channel |
| `REFUSING to upload: token belongs to "<other>"` | Wrong brand account picked at consent; re-run `youtube_auth.py` and choose the right channel |
| `thumbnails.set → HTTP 403` | The channel isn't verified for custom thumbnails; verify the phone number in YouTube settings, or set it in Studio |
| `invalid_grant` on refresh | The token was revoked or expired (e.g. a password change, or the app still in Testing mode, where tokens expire after 7 days); re-run `youtube_auth.py` |
| `quotaExceeded` | The daily YouTube API quota (an upload costs ~1,600 units of 10,000); try tomorrow |
