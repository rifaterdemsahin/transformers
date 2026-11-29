"""Time every pipeline step and write perf/perf.json (read by performance.html).

Usage: python3 scripts/benchmark.py [--skip-render]
TTS is timed into a temp dir so assets/ is not touched.
"""
import json, os, pathlib, platform, subprocess, sys, tempfile, time, datetime

root = pathlib.Path(__file__).resolve().parent.parent
cli = os.path.expanduser("~/.claude/skills/hyperframes/scripts/plugin-cli.mjs")
env = dict(os.environ, HYPERFRAMES_PYTHON=os.path.expanduser("~/.venvs/kokoro/bin/python"))
scenes = json.load(open(root / "scenes.json"))
vo = json.load(open(root / "scripts/vo.json"))
video_s = scenes["total"]

def run(cmd, **kw):
    t = time.perf_counter()
    r = subprocess.run(cmd, cwd=root, env=env, capture_output=True, text=True, **kw)
    return round(time.perf_counter() - t, 2), r.returncode

steps = []
def step(name, what, cmd, media_s=None):
    secs, rc = run(cmd)
    s = {"step": name, "what": what, "seconds": secs, "ok": rc == 0}
    if media_s:
        s["media_seconds"] = media_s
        s["realtime_factor"] = round(secs / media_s, 3)
    steps.append(s)
    print(f"{name:<22} {secs:>8.1f}s  rc={rc}", flush=True)

tmp = pathlib.Path(tempfile.mkdtemp())
t0 = time.perf_counter()
for s in vo:
    subprocess.run(["node", cli, "tts", s["text"], "-v", "bm_george", "-o", str(tmp / f"{s['id']}.wav"), "--json"],
                   cwd=root, env=env, capture_output=True, text=True)
vo_s = sum(json.load(open(root / "assets/vo.durations.json")).values())
steps.append({"step": "Voiceover (Kokoro TTS)", "what": f"{len(vo)} lines, {sum(len(v['text'].split()) for v in vo)} words, local CPU",
              "seconds": round(time.perf_counter() - t0, 2), "ok": True, "media_seconds": round(vo_s, 1),
              "realtime_factor": round((time.perf_counter() - t0) / vo_s, 3)})
print(f"{'Voiceover':<22} {steps[-1]['seconds']:>8.1f}s", flush=True)

step("Build composition", "scenes.py + durations → index.html, player.html", [sys.executable, "scripts/build_composition.py"])
step("Final script", "vo.json → FINAL_SCRIPT.md", [sys.executable, "scripts/make_final_script.py"])
step("HyperFrames check", "lint + runtime + layout + motion + contrast", ["node", cli, "check"])
step("Snapshot (16 frames)", "one PNG per scene + contact sheets",
     ["node", cli, "snapshot", "--at", ",".join(str(round(s["start"] + 3, 1)) for s in scenes["scenes"])])
if "--skip-render" not in sys.argv:
    out = tmp / "bench.mp4"
    step("Render MP4 (draft)", "1920×1080 · 30 fps · H.264 + AAC", ["node", cli, "render", "-q", "draft", "-o", str(out), "--quiet"], media_s=video_s)
    if out.exists():
        steps[-1]["output_mb"] = round(out.stat().st_size / 1e6, 1)
        steps[-1]["frames"] = int(video_s * 30)
        steps[-1]["fps_rendered"] = round(steps[-1]["frames"] / steps[-1]["seconds"], 1)

data = {
    "measured_at": datetime.datetime.now().isoformat(timespec="seconds"),
    "machine": {"cpu": subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True).stdout.strip(),
                "cores": os.cpu_count(), "ram_gb": round(int(subprocess.run(["sysctl", "-n", "hw.memsize"], capture_output=True, text=True).stdout) / 2**30),
                "os": platform.platform()},
    "video": {"version": "draft-v2", "seconds": video_s, "scenes": len(scenes["scenes"]), "frames": int(video_s * 30)},
    "steps": steps,
    "historical": [
        {"step": "Download audio (yt-dlp)", "seconds": 5, "note": "14.5 MB at ~15 MB/s (from the yt-dlp log)"},
        {"step": "Transcribe Turkish (Whisper small, CPU)", "seconds": 630, "media_seconds": 933.6, "note": "≈10.5 min for 15.6 min of audio (approx., from the session log)"},
        {"step": "Render draft-v1 (5:42)", "seconds": None, "note": "not timed"},
    ],
}
(root / "perf").mkdir(exist_ok=True)
(root / "perf/perf.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
print("wrote perf/perf.json")
