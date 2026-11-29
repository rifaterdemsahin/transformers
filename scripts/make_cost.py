"""Cost page: every fal.ai call this video made, priced, against the approved cap and the previous video.

  python3 scripts/make_cost.py        # perf/fal_calls.jsonl → cost.json + cost.html (generated; never hand-edit)

Prices are fal's live unit prices (GET https://api.fal.ai/v1/models/pricing?endpoint_id=…, checked 2026-11-29).
Costs are computed from the logged units (characters, seconds, images); reconcile with the fal.ai usage dashboard.
"""
import datetime, html, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
CAP = 4.00                    # approved by the creator for the paid build (stage 3)
VERSION = json.load(open(root / "versions.json"))["current"]
PRICE = {  # endpoint: (unit price USD, unit, short name, step)
    "fal-ai/elevenlabs/tts/multilingual-v2": (0.10, "1k characters", "ElevenLabs voice", "Voice"),
    "fal-ai/nano-banana-2": (0.08, "image", "Nano Banana 2 stills", "Stills"),
    "fal-ai/nano-banana-2/edit": (0.08, "image", "Nano Banana 2 edits", "Stills"),
    "fal-ai/kling-video/v2.5-turbo/pro/image-to-video": (0.07, "second", "Kling 2.5 turbo pro video", "Video"),
    "cassetteai/music-generator": (0.02, "minute", "CassetteAI music", "Music"),
    "fal-ai/elevenlabs/sound-effects/v2": (0.002, "second", "ElevenLabs SFX", "SFX"),
}
# Previous video (november-2026-last-video, 2026-11-28 UTC): approximate, read off the creator's fal.ai usage chart
# (its own call log started late, so the dashboard is the better source).
PREVIOUS = {"Video": 2.08, "Stills": 0.52, "Voice": 0.51, "Music + other": 0.37}
SAVINGS = [
    ("Reused the cockpit clip", "The CTA's “see you in the cockpit” shot is the Kling clip already paid for in the previous video.", 0.70),
    ("Kling on 2 scenes, 5 s each", "Only the opening soundstage and the TV room move; the rest are diagrams. A 10 s clip on 3 scenes would cost $2.10.", 1.40),
    ("Keyframes locked before video", "Both stills were checked before any Kling call: 0 video retries.", 0.00),
    ("One music track, looped", "One 180 s track crossfaded to the edit length instead of four act cues plus eight sound effects (≈ $0.14).", 0.08),
    ("Script locked before the voice", "One ElevenLabs pass over 4,740 characters, numbers as words, no re-voicing.", 0.00),
]

def units(c, unit):
    if unit == "1k characters":
        return (c.get("chars") or 0) / 1000
    if unit == "minute":
        return float(c.get("duration") or 0) / 60
    if unit == "second":
        return float(c.get("duration") or 0)
    return 1.0

calls = []
logf = root / "perf/fal_calls.jsonl"
for line in (logf.read_text().splitlines() if logf.exists() else []):
    c = json.loads(line)
    p, unit, name, step = PRICE.get(c["endpoint"], (0, "call", c["endpoint"], "Other"))
    u = units(c, unit)
    calls.append({"at": c["at"], "endpoint": c["endpoint"], "name": name, "step": step, "units": round(u, 3), "unit": unit,
                  "unit_price": p, "cost": round(u * p, 4), "seconds": c.get("seconds")})

by_step = {}
for c in calls:
    s = by_step.setdefault(c["step"], {"step": c["step"], "name": c["name"], "calls": 0, "units": 0.0, "unit": c["unit"], "unit_price": c["unit_price"], "cost": 0.0})
    s["calls"] += 1; s["units"] += c["units"]; s["cost"] += c["cost"]
steps = sorted(by_step.values(), key=lambda s: -s["cost"])
total = round(sum(c["cost"] for c in calls), 2)
runtime = json.load(open(root / "scenes.json"))["total"]
data = {"version": VERSION, "cap": CAP, "total": total, "calls": len(calls), "per_minute": round(total / (runtime / 60), 3),
        "runtime_s": runtime, "steps": steps, "previous": PREVIOUS, "previous_total": round(sum(PREVIOUS.values()), 2),
        "savings": SAVINGS, "log": calls, "generated": datetime.date.today().isoformat()}
(root / "cost.json").write_text(json.dumps(data, indent=1))

E = html.escape
usd = lambda v: f"${v:,.2f}"
pct = min(total / CAP * 100, 100)
mx = max([s["cost"] for s in steps] + [1e-9])
step_rows = "".join(
    f'<div class="brow" title="{E(s["name"])}: {s["calls"]} calls, {s["units"]:.2f} {E(s["unit"])} × {usd(s["unit_price"])} = {usd(s["cost"])}">'
    f'<span class="lab">{E(s["step"])}<small>{E(s["name"])}</small></span><span class="track"><span class="bar a" style="width:{s["cost"] / mx * 100:.1f}%"></span></span>'
    f'<span class="val">{usd(s["cost"])}</span></div>' for s in steps)
cats = ["Video", "Stills", "Voice", "Music + other"]
now = {k: by_step.get(k, {}).get("cost", 0.0) for k in ["Video", "Stills", "Voice"]}
now["Music + other"] = sum(s["cost"] for k, s in by_step.items() if k not in ("Video", "Stills", "Voice"))
cmx = max(list(now.values()) + list(PREVIOUS.values()))
cmp_rows = "".join(
    f'<div class="cgroup"><div class="clab">{E(k)}</div>'
    f'<div class="brow tight" title="This video · {E(k)}: {usd(now[k])}"><span class="track"><span class="bar a" style="width:{now[k] / cmx * 100:.1f}%"></span></span><span class="val">{usd(now[k])}</span></div>'
    f'<div class="brow tight" title="Previous video · {E(k)}: about {usd(PREVIOUS[k])}"><span class="track"><span class="bar b" style="width:{PREVIOUS[k] / cmx * 100:.1f}%"></span></span><span class="val muted">≈ {usd(PREVIOUS[k])}</span></div></div>'
    for k in cats)
sav_rows = "".join(f'<li><b>{E(t)}</b>{f" <span class=tag>saved ≈ {usd(v)}</span>" if v else ""}<br><span>{E(d)}</span></li>' for t, d, v in SAVINGS)
log_rows = "".join(f'<tr><td>{E(c["at"].replace("T", " "))}</td><td>{E(c["name"])}</td><td class="num">{c["units"]:.2f} {E(c["unit"])}</td><td class="num">{usd(c["unit_price"])}</td><td class="num">{usd(c["cost"])}</td></tr>' for c in calls)
tbl_rows = "".join(f'<tr><td>{E(s["step"])}</td><td>{E(s["name"])}</td><td class="num">{s["calls"]}</td><td class="num">{s["units"]:.2f} {E(s["unit"])}</td><td class="num">{usd(s["unit_price"])}</td><td class="num">{usd(s["cost"])}</td></tr>' for s in steps)

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>💸 Cost · The Remix Engine · {E(VERSION)}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#070b14;--panel:#0e1626;--line:rgba(255,255,255,.1);--ink:#eaf2f5;--muted:#8fa3b0;--a:#14A394;--b:#8A7FD6;--border:rgba(11,181,164,.25)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;line-height:1.45}}
header{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 20px;background:rgba(14,22,38,.92);border-bottom:1px solid var(--border);flex-wrap:wrap}}
.brand{{font:800 16px Outfit,sans-serif}}
.links{{display:flex;gap:8px;flex-wrap:wrap}}
.links a{{color:var(--ink);text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:6px 12px;border-radius:8px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04)}}
main{{max-width:1080px;margin:0 auto;padding:24px 20px 60px;display:flex;flex-direction:column;gap:20px}}
h1{{font:800 30px Outfit,sans-serif}} h2{{font:700 18px Outfit,sans-serif;margin-bottom:12px}}
.lead{{color:var(--muted);font-size:15px}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}
.tile .k{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted);letter-spacing:.08em}}
.tile .v{{font:800 34px Outfit,sans-serif;margin-top:4px}}
.tile .s{{font-size:13px;color:var(--muted)}}
.capbar{{height:10px;border-radius:5px;background:rgba(255,255,255,.08);margin-top:10px;overflow:hidden}}
.capbar span{{display:block;height:100%;background:var(--a);border-radius:5px}}
.brow{{display:grid;grid-template-columns:220px 1fr 80px;align-items:center;gap:12px;padding:6px 0}}
.brow.tight{{grid-template-columns:1fr 80px;padding:2px 0}}
.lab{{font-weight:600;font-size:14px}} .lab small{{display:block;font-weight:400;color:var(--muted);font-size:12px}}
.track{{height:18px;position:relative}}
.bar{{position:absolute;left:0;top:0;bottom:0;border-radius:0 4px 4px 0;min-width:2px}}
.bar.a{{background:var(--a)}} .bar.b{{background:var(--b)}}
.brow:hover .bar{{filter:brightness(1.2)}}
.val{{font:600 13px 'JetBrains Mono',monospace;text-align:right}} .muted{{color:var(--muted)}}
.cgroup{{display:grid;grid-template-columns:140px 1fr;column-gap:12px;align-items:center;padding:6px 0;border-bottom:1px solid var(--line)}}
.cgroup .clab{{grid-row:span 2;font-weight:600;font-size:14px}}
.legend{{display:flex;gap:18px;font-size:13px;color:var(--muted);margin-bottom:8px}}
.legend i{{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}}
ul.sav{{list-style:none;display:flex;flex-direction:column;gap:10px}} ul.sav li span{{color:var(--muted);font-size:14px}}
.tag{{font:600 11px 'JetBrains Mono',monospace;color:#070b14;background:var(--a);border-radius:999px;padding:1px 8px;margin-left:6px}}
table{{width:100%;border-collapse:collapse;font-size:13px}} th,td{{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line)}}
th{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted);letter-spacing:.06em}} td.num,th.num{{text-align:right;font-family:'JetBrains Mono',monospace}}
details summary{{cursor:pointer;font:700 16px Outfit,sans-serif}}
.note{{font-size:12px;color:var(--muted)}}
@media (max-width:640px){{.brow{{grid-template-columns:110px 1fr 64px}}}}
</style></head><body>
<header><div class="brand">💸 Cost · The Remix Engine · {E(VERSION)}</div>
<div class="links"><a href="/">📝 Review</a><a href="/player.html">▶️ Player</a><a href="/SPEC.md" target="_blank">📐 Spec</a><a href="/cost.json" target="_blank">🧾 cost.json</a></div></header>
<main>
<div><h1>What this video cost on fal.ai</h1>
<p class="lead">Drafts v1–v2 used the free local voice ($0). The paid build ({E(VERSION)}) ran inside an approved cap of {usd(CAP)}. Each call is priced from the logged characters, seconds or images at fal's live unit prices.</p></div>
<div class="tiles">
 <div class="card tile"><div class="k">SPENT / CAP</div><div class="v">{usd(total)}</div><div class="s">of {usd(CAP)} · {pct:.0f}% used · {usd(CAP - total)} left</div><div class="capbar" title="{usd(total)} of {usd(CAP)}"><span style="width:{pct:.1f}%"></span></div></div>
 <div class="card tile"><div class="k">FAL CALLS</div><div class="v">{len(calls)}</div><div class="s">0 video retries</div></div>
 <div class="card tile"><div class="k">PER FINISHED MINUTE</div><div class="v">{usd(total / (runtime / 60))}</div><div class="s">{runtime / 60:.1f} min video</div></div>
 <div class="card tile"><div class="k">VS PREVIOUS VIDEO</div><div class="v">−{(1 - total / data['previous_total']) * 100:.0f}%</div><div class="s">≈ {usd(data['previous_total'])} on 11/28</div></div>
</div>
<div class="card"><h2>Where the money went</h2>{step_rows}</div>
<div class="card"><h2>This video vs the previous one</h2>
<div class="legend"><span><i style="background:var(--a)"></i>This video ({E(VERSION)})</span><span><i style="background:var(--b)"></i>Previous video (≈, from the fal.ai usage chart, 11/28 UTC)</span></div>
{cmp_rows}
<p class="note" style="margin-top:10px">Previous-video figures are read off your fal.ai usage chart (its own call log started late), so treat them as approximate.</p></div>
<div class="card"><h2>What kept it down</h2><ul class="sav">{sav_rows}</ul></div>
<div class="card"><details open><summary>By model (table)</summary><table style="margin-top:10px"><tr><th>STEP</th><th>MODEL</th><th class="num">CALLS</th><th class="num">UNITS</th><th class="num">UNIT PRICE</th><th class="num">COST</th></tr>{tbl_rows}
<tr><td colspan="5"><b>Total</b></td><td class="num"><b>{usd(total)}</b></td></tr></table></details></div>
<div class="card"><details><summary>Every call ({len(calls)})</summary><table style="margin-top:10px"><tr><th>WHEN (LOCAL)</th><th>MODEL</th><th class="num">UNITS</th><th class="num">UNIT PRICE</th><th class="num">COST</th></tr>{log_rows}</table></details></div>
<p class="note">Generated {data['generated']} by scripts/make_cost.py from perf/fal_calls.jsonl. Prices: fal pricing API, 2026-11-29. Reconcile with the fal.ai dashboard (UTC days).</p>
</main></body></html>"""
(root / "cost.html").write_text(page)
print(f"cost.html · {len(calls)} calls · {usd(total)} of {usd(CAP)}")
