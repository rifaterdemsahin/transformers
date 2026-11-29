"""Scene markup + reveal cues for "The Remix Engine" (draft v2: core message = build with AI, fix it; emojis where they help).

anims: (selector inside scene, kind, fraction of the scene's VO, extra)
  kinds: rise | riseX | pop | fade | grow | growX | drain | draw(extra=seconds)
         count(extra=[to, prefix, suffix, decimals, from?]) | to(extra={gsap vars}) | ride(extra=[path selector, seconds])
  "sel@n" picks the n-th match (0-based).
rule: which of the four rules the scene belongs to (drives the bottom tracker); 0 = none, 5 = all (recap)
Word cues live in WORD_CUES at the bottom: reveal a thing on the word that names it.
"""
import pathlib as _pl
import random

PLANE = '<path d="M32 2 Q35 2 36 8 L37 24 L61 38 L61 44 L37 37 L36 53 L44 58 L44 62 L32 59 L20 62 L20 58 L28 53 L27 37 L3 44 L3 38 L27 24 L28 8 Q29 2 32 2 Z" fill="currentColor"/>'


def rule_banner(n, title):
    return f'<div class="rule-banner"><span class="rn">RULE {n}</span><span class="rt">{title}</span></div>'


def dots(seed, n, x0, y0, w, h, avoid=None):
    """Deterministic scatter of 'existing work' dots; keeps a clear hole around `avoid` (x, y, r)."""
    r = random.Random(seed)
    out = []
    while len(out) < n:
        x, y = r.randint(x0, x0 + w), r.randint(y0, y0 + h)
        if avoid and (x - avoid[0]) ** 2 + (y - avoid[1]) ** 2 < avoid[2] ** 2:
            continue
        out.append(f'<circle cx="{x}" cy="{y}" r="{r.choice([8, 10, 12])}" fill="#0E1626" opacity="{r.choice([.18, .28, .4])}"/>')
    return "".join(out)


S = []

# 01 ── HOOK: an actor called it ────────────────────────────────────────────
S.append(dict(id="s01", dark=False, rule=0, kick="NOV 2024 → DEC 2025", html="""
<div class="h">An actor called it, <strong>13 months</strong> early.</div>
<div class="card q1" style="left:96px;top:360px;width:740px;height:470px">
  <div class="mono gr" style="font-size:28px">🎙️ NOV 2024 · BEN AFFLECK</div>
  <h3 style="margin-top:34px;font-size:64px">“You're going to buy your Iron Man pack.”</h3>
  <p>🦾 on CNBC, about AI video</p></div>
<svg width="248" height="120" viewBox="0 0 248 120" style="position:absolute;left:836px;top:540px">
  <path class="arr" pathLength="1" d="M20 70 L216 70 M190 46 L216 70 L190 94" fill="none" stroke="#08897C" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <text class="m13" x="124" y="30" text-anchor="middle" font-family="JetBrains Mono" font-weight="600" font-size="28" fill="#08897C">13 MO</text>
</svg>
<div class="card q2" style="left:1084px;top:360px;width:740px;height:470px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px">🤝 DEC 2025 · DISNEY × OPENAI</div>
  <div class="num tl c1" style="font-size:190px;margin-top:30px">200+</div>
  <p>characters licensed to Sora, Iron Man included</p></div>
""", anims=[(".q1", "rise", 0.05, None), (".arr", "draw", 0.4, 1.2), (".m13", "fade", 0.4, .6),
            (".q2", "rise", 0.45, None), (".c1", "count", 0.55, [200, "", "+", 0])]))

# 02 ── REFRAME: the wrong question (dark) ─────────────────────────────────
S.append(dict(id="s02", dark=True, rule=0, kick="THE WRONG QUESTION", media={"kind": "bg"}, html="""
<div class="bgshade"></div>
<div class="h">Stop asking the <em>wrong question</em>.</div>
<div class="oldq">Will AI replace Hollywood?<div class="sbar"></div></div>
<div class="newq">What gets <strong>cheap</strong>, and what stays good?</div>
<div class="sub bar" style="top:860px;max-width:1240px;font-size:44px;font-weight:700;color:#EAF2F5">📈 The bar rises: <span class="tl">🛠️ build with AI · 🔧 fix it when it fails</span></div>
<div class="promise" style="border:3px solid #0BB5A4"><span class="num tl">4</span><span>RULES</span></div>
""", anims=[(".oldq", "rise", 0.04, None), (".sbar", "growX", 0.16, None), (".newq", "rise", 0.45, None), (".bar", "rise", 0.7, None), (".promise", "pop", 0.9, None)]))

# 02i ── creator intro (friendly) ──────────────────────────────────────────
_photo = next((p for p in ["assets/me.jpg", "assets/me.png"] if (_pl.Path(__file__).resolve().parent.parent / p).exists()), None)
_avatar = (f'<div class="avatar photo" style="background-image:url({_photo})"></div>' if _photo else
           '<div class="avatar"><span>RES</span></div>')
S.append(dict(id="s02i", dark=False, rule=0, kick="QUICK INTRO", html=f"""
<div class="intro-card">
  {_avatar}
  <div class="intro-text">
    <div class="hi">Hi, I'm <span class="tl">Rifat</span> <span class="wave">👋</span></div>
    <div class="fullname">Rifat Erdem Sahin · 📍 United Kingdom</div>
    <div class="worked mono">I'VE WORKED FOR</div>
    <div class="cos">
      <div class="co k1">IBM</div><div class="co k2">Microsoft</div><div class="co k3">Goldman Sachs</div>
      <div class="co k4">Accenture</div><div class="co k5">Capgemini</div><div class="co more">+ more</div>
    </div>
    <div class="ichip c3">🛠️ Now I help people build &amp; fix AI systems</div>
  </div>
</div>
<div class="mission">So you can <strong>adapt to the new economy</strong>.</div>
<div class="own-views mono">VIEWS ARE MY OWN</div>
""", anims=[(".intro-card", "rise", 0.02, None), (".avatar", "pop", 0.06, None),
            (".wave", "to", 0.1, {"rotation": 18, "transformOrigin": "70% 80%", "duration": .25, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}),
            (".fullname", "fade", 0.12, .6), (".worked", "fade", 0.3, .5),
            (".k1", "pop", 0.32, None), (".k2", "pop", 0.36, None), (".k3", "pop", 0.4, None), (".k4", "pop", 0.44, None), (".k5", "pop", 0.48, None),
            (".more", "pop", 0.52, None), (".c3", "riseX", 0.65, None), (".mission", "rise", 0.75, None), (".own-views", "fade", 0.9, .6)]))

# 03 ── RULE 1 · vectors of meaning ────────────────────────────────────────
S.append(dict(id="s03", dark=False, rule=1, kick="MEANING AS NUMBERS", html=rule_banner(1, "Know the machine. Build with it. 🧠") + f"""
<svg class="space" width="1060" height="600" viewBox="0 0 1060 600" style="position:absolute;left:96px;top:330px">
  <line x1="30" y1="10" x2="30" y2="580" stroke="#5F6A7D" stroke-width="3"/>
  <line x1="30" y1="580" x2="1040" y2="580" stroke="#5F6A7D" stroke-width="3"/>
  <g class="fdots">{dots(3, 26, 70, 40, 940, 500, avoid=(560, 330, 330))}</g>
  <path class="a1" pathLength="1" d="M240 470 L320 230" fill="none" stroke="#0E1626" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 0"/>
  <path class="a2" pathLength="1" d="M720 420 L800 180" fill="none" stroke="#08897C" stroke-width="7" stroke-linecap="round"/>
  <g class="p-man"><circle cx="240" cy="470" r="16" fill="#0E1626"/><text x="270" y="510" font-family="JetBrains Mono" font-weight="600" font-size="30" fill="#0E1626">MAN</text></g>
  <g class="p-woman"><circle cx="320" cy="230" r="16" fill="#0E1626"/><text x="350" y="216" font-family="JetBrains Mono" font-weight="600" font-size="30" fill="#0E1626">WOMAN</text></g>
  <g class="p-king"><circle cx="720" cy="420" r="16" fill="#0E1626"/><text x="750" y="460" font-family="JetBrains Mono" font-weight="600" font-size="30" fill="#0E1626">KING</text></g>
  <g class="p-queen"><circle cx="800" cy="180" r="22" fill="#08897C"/><text x="836" y="166" font-family="JetBrains Mono" font-weight="600" font-size="34" fill="#08897C">👑 QUEEN</text></g>
</svg>
<div class="card vec" style="left:1220px;top:360px;width:604px;height:300px">
  <div class="mono gr" style="font-size:28px">EVERY WORD =</div>
  <div class="mono" style="font-size:34px;margin-top:26px;white-space:nowrap">[0.21, −0.84, 1.37, …]</div>
  <p>a long list of numbers (illustrative)</p></div>
<div class="card eq" style="left:1220px;top:690px;width:604px;height:230px;border-color:#08897C">
  <div class="mono" style="font-size:28px">KING − MAN + WOMAN ≈</div>
  <div class="num tl" style="font-size:90px;margin-top:22px">QUEEN</div></div>
""", anims=[(".fdots", "fade", 0.3, 1), (".vec", "riseX", 0.25, None), (".p-king", "pop", 0.7, None), (".p-man", "pop", 0.75, None),
            (".p-woman", "pop", 0.8, None), (".a1", "draw", 0.8, 1), (".a2", "draw", 0.85, 1), (".p-queen", "pop", 0.92, None), (".eq", "riseX", 0.92, None)]))

# 04 ── transformers interpret context ─────────────────────────────────────
_W = 'font-family="JetBrains Mono" font-weight="600" font-size="46"'
S.append(dict(id="s04", dark=False, rule=1, kick="TRANSFORMERS · 2017", html=f"""
<div class="h">Every word <strong>looks at</strong> every other word.</div>
<div class="card paper" style="left:96px;top:360px;width:600px;height:330px">
  <div class="mono gr" style="font-size:28px">2017 · GOOGLE</div>
  <h3 style="margin-top:24px">Attention Is All You Need</h3>
  <p>8 researchers, one paper</p></div>
<svg width="1044" height="520" viewBox="0 0 1044 520" style="position:absolute;left:780px;top:360px">
  <g class="r1">
    <text x="0" y="140" {_W} fill="#0E1626">sat on the</text>
    <text x="330" y="140" {_W} fill="#0E1626">river</text>
    <rect x="512" y="92" width="140" height="66" rx="12" fill="none" stroke="#08897C" stroke-width="4"/>
    <text x="522" y="140" {_W} fill="#08897C">bank</text>
  </g>
  <path class="arc1" pathLength="1" d="M582 86 Q482 10 395 98" fill="none" stroke="#08897C" stroke-width="6" stroke-linecap="round"/>
  <text class="lb1" x="512" y="210" font-family="JetBrains Mono" font-weight="600" font-size="30" fill="#08897C">= RIVERSIDE</text>
  <g class="r2">
    <text x="0" y="400" {_W} fill="#0E1626">the</text>
    <rect x="102" y="352" width="140" height="66" rx="12" fill="none" stroke="#08897C" stroke-width="4"/>
    <text x="112" y="400" {_W} fill="#08897C">bank</text>
    <text x="270" y="400" {_W} fill="#0E1626">approved the</text>
    <text x="630" y="400" {_W} fill="#0E1626">loan</text>
  </g>
  <path class="arc2" pathLength="1" d="M172 346 Q420 230 685 358" fill="none" stroke="#08897C" stroke-width="6" stroke-linecap="round"/>
  <text class="lb2" x="102" y="470" font-family="JetBrains Mono" font-weight="600" font-size="30" fill="#08897C">= MONEY</text>
</svg>
""", anims=[(".paper", "rise", 0.25, None), (".r1", "fade", 0.55, .8), (".arc1", "draw", 0.8, 1.2), (".lb1", "fade", 0.84, .6),
            (".r2", "fade", 0.86, .8), (".arc2", "draw", 0.92, 1.2), (".lb2", "fade", 0.95, .6)]))

# 05 ── pattern interrupt: the size of the library (dark) ──────────────────
S.append(dict(id="s05", dark=True, rule=1, kick="GPT-3 · 2020", html="""
<div class="h">The library is <strong>enormous</strong>.</div>
<div class="stats" style="top:370px;width:1500px">
  <div class="st"><div class="num c1">175B</div><p>parameters</p></div>
  <div class="st"><div class="num c2">12,288</div><p>numbers per word</p></div>
  <div class="st"><div class="num c3">96</div><p>layers</p></div>
</div>
<div class="sub one" style="top:720px;max-width:1700px;font-size:48px;color:#EAF2F5;font-weight:700">Remember one thing: <span class="tl">it's all learned from what already exists.</span></div>
""", anims=[(".st@0", "rise", 0.2, None), (".c1", "count", 0.2, [175, "", "B", 0]),
            (".st@1", "rise", 0.45, None), (".c2", "count", 0.45, [12288, "", "", 0]),
            (".st@2", "rise", 0.62, None), (".c3", "count", 0.62, [96, "", "", 0]), (".one", "rise", 0.8, None)]))

# 06 ── nothing new is created… not yet ────────────────────────────────────
S.append(dict(id="s06", dark=False, rule=1, kick="CROSS-POLLINATION", html=f"""
<div class="h">“Nothing new is created.” <em>Not yet.</em></div>
<svg width="1000" height="580" viewBox="0 0 1000 580" style="position:absolute;left:96px;top:340px">
  <g class="exist">{dots(6, 70, 20, 20, 960, 470, avoid=(500, 250, 110))}</g>
  <g class="nd"><circle cx="500" cy="250" r="34" fill="#F3F0E8" stroke="#E5470E" stroke-width="8"/><circle cx="500" cy="250" r="10" fill="#E5470E"/></g>
  <text class="ndl" x="500" y="560" text-anchor="middle" font-family="JetBrains Mono" font-weight="600" font-size="28" fill="#0E1626">A REMIX LANDS BETWEEN WHAT EXISTS</text>
</svg>
<div class="card qc" style="left:1180px;top:360px;width:644px;height:380px">
  <div class="mono gr" style="font-size:28px">🕰️ HIS OWN CAVEAT</div>
  <div class="num org" style="font-size:100px;margin-top:40px;white-space:nowrap">“Not yet.”</div>
  <p>two words, and the honest part</p></div>
<div class="chip cav" style="left:1180px;top:800px">🤯 Remixing at scale can still surprise us.</div>
""", anims=[(".exist", "fade", 0.08, 1.2), (".nd", "pop", 0.2, None), (".ndl", "fade", 0.22, .8), (".qc", "riseX", 0.32, None), (".cav", "rise", 0.62, None)]))

# 07 ── RULE 2 · taste (dark) ──────────────────────────────────────────────
S.append(dict(id="s07", dark=True, rule=2, kick="CNBC · NOVEMBER 2024", html=rule_banner(2, "Taste is the moat. Fix what breaks. 🎨") + """
<div class="quote q1" style="top:340px">🛠️ “Craftsman is knowing how to work.</div>
<div class="quote q2" style="top:440px">🎨 Art is knowing <strong>when to stop</strong>.”</div>
<div class="mono att" style="position:absolute;left:96px;top:560px;font-size:28px;color:#9FB3BD">— BEN AFFLECK</div>
<div class="mono gl" style="position:absolute;left:96px;top:690px;font-size:28px;color:#9FB3BD">AND THREE MORE GAPS</div>
<div class="chip gap g1" style="left:96px;top:750px">🔁 CONSISTENCY</div>
<div class="chip gap g2" style="left:536px;top:750px">🎛️ CONTROL</div>
<div class="chip gap g3" style="left:916px;top:750px">💎 QUALITY</div>
<div class="sub fixl" style="top:860px;font-size:44px;font-weight:700;color:#EAF2F5">🔧 Taste tells you <span class="tl">what to fix</span>.</div>
""", anims=[(".q1", "rise", 0.2, None), (".q2", "rise", 0.32, None), (".att", "fade", 0.36, .6), (".fixl", "rise", 0.7, None), (".gl", "fade", 0.75, .6),
            (".g1", "pop", 0.85, None), (".g2", "pop", 0.9, None), (".g3", "pop", 0.95, None)]))

# 08 ── pattern interrupt: the cut that won an Oscar (Midnight Express) ───
_scr_lines = "".join(f'<rect x="0" y="{20 + k * 34}" width="{[700, 640, 690, 560, 670, 610][k % 6]}" height="12" rx="6" fill="#5F6A7D" opacity=".3"/>' for k in range(7))
S.append(dict(id="s08", dark=False, rule=2, kick="QUICK STORY · MIDNIGHT EXPRESS (1978)", html=f"""
<div class="h">The best edit is a <strong>cut</strong>. ✂️</div>
<div class="card scr" style="left:96px;top:330px;width:840px;height:590px">
  <div class="mono gr" style="font-size:28px">📄 SCRIPT BY OLIVER STONE</div>
  <svg width="740" height="260" viewBox="0 0 740 260" style="display:block;margin-top:24px">{_scr_lines}</svg>
  <div class="endp" style="position:relative;margin-top:10px;padding:18px 24px;border:3px dashed #E5470E;border-radius:16px">
    <div class="mono org" style="font-size:28px">LAST 10 PAGES</div>
    <div style="position:relative;display:inline-block;font:600 34px/1.25 Inter,sans-serif;margin-top:8px">a chase across poppy fields to the border
      <div class="cutbar" style="position:absolute;left:-8px;right:-8px;top:46%;height:8px;background:#E5470E;border-radius:4px"></div></div>
  </div></div>
<div class="card osc" style="left:1000px;top:330px;width:824px;height:330px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px">🏆 OSCAR · 1979</div>
  <h3 style="margin-top:30px;font-size:64px">Best Adapted Screenplay</h3>
  <p>Oliver Stone, for that script</p></div>
<div class="sub job" style="left:1000px;top:720px;max-width:824px">🤖 A model shoots every page. <b class="tl">You choose what to cut.</b></div>
""", anims=[(".scr", "rise", 0.1, None), (".endp", "pop", 0.25, None), (".cutbar", "growX", 0.32, None),
            (".osc", "riseX", 0.5, None), (".job", "rise", 0.75, None)]))

# 09 ── RULE 3 · cost falls, the effects squeeze ───────────────────────────
S.append(dict(id="s09", dark=False, rule=3, kick="VISUAL EFFECTS", html=rule_banner(3, "When cost falls, volume rises. 📈") + """
<svg width="900" height="540" viewBox="0 0 900 540" style="position:absolute;left:96px;top:350px">
  <line x1="0" y1="520" x2="900" y2="520" stroke="#0E1626" stroke-width="3"/>
  <text x="0" y="24" font-family="JetBrains Mono" font-weight="600" font-size="28" fill="#5F6A7D">COST OF A SHOT</text>
  <path class="ln" pathLength="1" d="M0 80 L200 80 L200 200 L400 200 L400 310 L600 310 L600 400 L880 400" fill="none" stroke="#E5470E" stroke-width="12" stroke-linejoin="round"/>
  <text x="880" y="490" text-anchor="end" font-family="JetBrains Mono" font-weight="600" font-size="28" fill="#5F6A7D">TIME →</text>
</svg>
<div class="card tc" style="left:1080px;top:360px;width:744px;height:360px;border-color:#E5470E">
  <div class="mono org" style="font-size:28px">🎞️ FEB 2025 · ADMINISTRATION</div>
  <h3 style="margin-top:30px;font-size:72px">Technicolor</h3>
  <p>owner of effects houses MPC and The Mill</p></div>
<div class="chip cav" style="left:1080px;top:780px">⚠️ It blamed post-pandemic finances, not AI.</div>
""", anims=[(".ln", "draw", 0.32, 3), (".tc", "riseX", 0.6, None), (".cav", "rise", 0.85, None)]))

# 10 ── pattern interrupt: two seasons a year? ─────────────────────────────
_yx = {y: 140 + (y - 2022) * 370 for y in range(2022, 2027)}
_ghost = "".join(f'<circle cx="{_yx[2022] + 370 * k + d}" cy="200" r="20" fill="#08897C"/>' for k in range(4) for d in (110, 260))
_ticks = "".join(f'<line x1="{x}" y1="186" x2="{x}" y2="214" stroke="#0E1626" stroke-width="3"/><text x="{x}" y="270" text-anchor="middle" font-family="JetBrains Mono" font-weight="600" font-size="30" fill="#5F6A7D">{y}</text>' for y, x in _yx.items())
def _season(cls, y, label):
    x = _yx[y]
    return f'<g class="{cls}"><circle cx="{x}" cy="200" r="30" fill="#0E1626"/><text x="{x}" y="140" text-anchor="middle" font-family="JetBrains Mono" font-weight="600" font-size="30" fill="#0E1626">{label}</text></g>'
S.append(dict(id="s10", dark=False, rule=3, kick="QUICK QUIZ · HOUSE OF THE DRAGON", html=f"""
<div class="h">🐉 One season every <em>two years</em>.</div>
<svg width="1728" height="400" viewBox="0 0 1728 400" style="position:absolute;left:96px;top:380px">
  <line x1="40" y1="200" x2="1700" y2="200" stroke="#0E1626" stroke-width="4"/>
  {_ticks}
  <g class="ghost">{_ghost}</g>
  {_season("d22", 2022, "S1")}{_season("d24", 2024, "S2")}{_season("d26", 2026, "S3")}
  <text class="gl" x="1700" y="360" text-anchor="end" font-family="JetBrains Mono" font-weight="600" font-size="32" fill="#08897C">AFFLECK'S BET: 2 SEASONS A YEAR?</text>
</svg>
<div class="sub same" style="top:830px">Same demand. Same spend. <b class="tl">More shows.</b></div>
""", anims=[(".d22", "pop", 0.3, None), (".d24", "pop", 0.38, None), (".d26", "pop", 0.45, None),
            (".ghost", "fade", 0.7, .8), (".gl", "fade", 0.7, .8), (".same", "rise", 0.85, None)]))

# 11 ── RULE 4 · rights are the business · DVD ─────────────────────────────
S.append(dict(id="s11", dark=False, rule=4, kick="THE DVD YEARS", html=rule_banner(4, "Rights are the business. ⚖️") + """
<svg class="disc" width="420" height="420" viewBox="-210 -210 420 420" style="position:absolute;left:96px;top:380px">
  <circle r="200" fill="#FFFFFF" stroke="#0E1626" stroke-width="4"/>
  <circle r="150" fill="none" stroke="#E5470E" stroke-width="16" opacity=".85"/>
  <circle r="100" fill="none" stroke="rgba(14,22,38,.12)" stroke-width="3"/>
  <circle r="40" fill="#F3F0E8" stroke="#0E1626" stroke-width="4"/>
  <text y="-168" text-anchor="middle" font-family="JetBrains Mono" font-weight="600" font-size="28" fill="#0E1626">DVD</text>
</svg>
<div class="num org pct" style="position:absolute;left:580px;top:370px;font-size:150px">15–20%</div>
<div class="mono pl" style="position:absolute;left:580px;top:540px;font-size:28px;color:#5F6A7D">OF THE ECONOMY OF FILMMAKING (HIS ESTIMATE)</div>
<div class="card nx" style="left:580px;top:620px;width:1244px;height:210px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px">💸 NEXT: AI LICENSING</div>
  <h3 style="margin-top:22px">Pay the people whose work gets remixed.</h3></div>
<div class="chip cav" style="left:580px;top:870px">His estimate. Published figures vary widely.</div>
""", anims=[(".disc", "pop", 0.25, None), (".pct", "pop", 0.38, None), (".pl", "fade", 0.42, .6), (".cav", "rise", 0.62, None), (".nx", "riseX", 0.85, None)]))

# 12 ── the deal Disney signed (dark hero case) ────────────────────────────
S.append(dict(id="s12", dark=True, rule=4, kick="DISNEY × OPENAI · DEC 2025", html="""
<div class="h">Negotiated rights, <strong>signed</strong>. 🤝</div>
<div class="card k1" style="left:96px;top:330px;width:540px;height:370px"><div class="mono tl" style="font-size:28px">INVESTMENT</div><div class="num" style="font-size:140px;margin-top:40px">$1B</div><p>in OpenAI</p></div>
<div class="card k2" style="left:690px;top:330px;width:540px;height:370px"><div class="mono tl" style="font-size:28px">LICENCE</div><div class="num" style="font-size:140px;margin-top:40px">3 yrs</div><p>for Sora</p></div>
<div class="card k3" style="left:1284px;top:330px;width:540px;height:370px;border-color:#0BB5A4"><div class="mono tl" style="font-size:28px">CHARACTERS</div><div class="num tl c3" style="font-size:140px;margin-top:40px">200+</div><p>Disney · Marvel · Pixar · Star Wars</p></div>
<div class="chip gap x1" style="left:96px;top:760px">🚫 NO ACTOR LIKENESS</div>
<div class="chip gap x2" style="left:600px;top:760px">🔇 NO VOICES</div>
<div class="card lg" style="left:1060px;top:740px;width:764px;height:190px"><div class="mono tl" style="font-size:28px">A YEAR EARLIER · SEP 2024</div><h3 style="margin-top:20px">Lionsgate × Runway</h3></div>
""", anims=[(".k1", "rise", 0.1, None), (".k2", "rise", 0.22, None), (".k3", "rise", 0.3, None), (".c3", "count", 0.3, [200, "", "+", 0]),
            (".x1", "pop", 0.6, None), (".x2", "pop", 0.66, None), (".lg", "riseX", 0.8, None)]))

# 13 ── your own episode, thirty dollars ───────────────────────────────────
S.append(dict(id="s13", dark=False, rule=4, kick="THE END POINT", media={"kind": "frame", "fit": "contain", "rect": [1060, 330, 764, 430]}, html="""
<div class="h">Your own episode, <strong>made to order</strong>.</div>
<div class="receipt rc" style="left:96px;top:320px;width:900px">
  <div class="mono gr" style="font-size:28px;margin-bottom:16px">🧾 ORDER · SUCCESSION (CUSTOM EPISODE)</div>
  <div class="line l1"><span>Custom episode · 45 min</span><b>$30</b></div>
  <div class="line l2"><span>Plot twist</span><b>your call</b></div>
  <div class="line l3"><span>Quality</span><b class="org">a little janky</b></div>
  <div class="line l4"><span>Rights holders</span><b class="tl">paid ✅</b></div>
</div>
""", anims=[(".rc", "rise", 0.1, None), (".l1", "riseX", 0.2, None), (".l2", "riseX", 0.42, None), (".l3", "riseX", 0.6, None), (".l4", "riseX", 0.9, None)]))

# 14 ── recap + question (dark, centred) ───────────────────────────────────
S.append(dict(id="s14", dark=True, rule=5, kick="THE FOUR RULES", html="""
<div class="h center">Which rule is <strong>yours</strong>?</div>
<div class="rules center" style="top:240px;gap:22px;white-space:nowrap">
  <div class="r"><span class="n">1</span><span>🧠 Know the machine. <span class="tl">Build with it.</span></span></div>
  <div class="r"><span class="n">2</span><span>🎨 Taste is the moat. <span class="tl">Fix what breaks.</span></span></div>
  <div class="r"><span class="n">3</span><span>📈 When cost falls, volume rises. <span class="tl">Prepare for it.</span></span></div>
  <div class="r"><span class="n">4</span><span>⚖️ Rights are the business. <span class="tl">Start one.</span></span></div>
</div>
<div class="sub barl" style="left:0;width:1920px;max-width:none;text-align:center;top:810px;color:#EAF2F5;font-weight:700">⚡ AI moves fast. <span class="tl">The bar moves with it.</span></div>
<div class="sub comments" style="left:0;width:1920px;max-width:none;text-align:center;top:880px">💬 Tell me in the comments.</div>
""", anims=[(".r@0", "rise", 0.1, None), (".r@1", "rise", 0.3, None), (".r@2", "rise", 0.42, None), (".r@3", "rise", 0.55, None), (".barl", "rise", 0.7, None),
            (".comments", "rise", 0.85, None)]))

# 15 ── CTA end card (centred) ─────────────────────────────────────────────
S.append(dict(id="s15", dark=True, rule=0, kick="JOIN THE COCKPIT", media={"kind": "bg"}, html=f"""
<div class="bgshade"></div>
<div class="cta">
  <div class="cta-kicker mono">FREE FOR STUDENTS</div>
  <div class="cta-title">Delivery Pilot<br><span class="tl">on Skool</span></div>
  <div class="cta-sub">🛠️ Learn to build with AI, and 🔧 fix it when it breaks.</div>
  <div class="cta-row">
    <div class="cta-pill">🎓 Eventbrite meetups</div>
    <div class="cta-pill">🧑‍✈️ Skool community</div>
  </div>
  <div class="cta-link mono">skool.com/delivery-pilot-8938 · link in the description</div>
</div>
<svg width="1920" height="200" viewBox="0 0 1920 200" style="position:absolute;left:0;top:860px">
<path class="ln route" id="s15route" pathLength="1" d="M-60 150 C500 40 1400 40 1980 120" fill="none" stroke="#0BB5A4" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 18"/>
</svg>
<svg class="plane" width="72" height="72" viewBox="0 0 64 64" style="position:absolute;left:0;top:0;color:#EAF2F5">{PLANE}</svg>
<div class="sub bye" style="left:0;width:1920px;max-width:none;text-align:center;top:1000px;color:#EAF2F5;font-weight:700">See you in the cockpit.</div>
""", anims=[(".cta", "pop", 0.02, None), (".cta-title", "rise", 0.1, None), (".cta-pill@0", "rise", 0.45, None), (".cta-pill@1", "rise", 0.62, None),
            (".cta-link", "fade", 0.75, .6), (".route", "draw", 0.82, 3), (".plane", "ride", 0.82, ["#s15route", 3, 90]), (".bye", "rise", 0.86, None)]))

# ── word cues: reveal on the spoken word. selector → cue (or a list for repeated selectors, in order).
WORD_CUES = {
 "s01": {".q1": "w:affleck", ".arr": "w:thirteen", ".m13": "w:thirteen", ".q2": "w:disney", ".c1": "w:two"},
 "s02": {".oldq": "w:argue", ".sbar": "w:wrong", ".newq": "w:cheap", ".bar": "w:bar", ".promise": "w:four"},
 "s02i": {".avatar": "w:im", ".wave": "w:im", ".fullname": "w:united", ".worked": "w:worked", ".k1": "w:ibm", ".k2": "w:microsoft", ".k3": "w:goldman",
          ".k4": "w:accenture", ".k5": "w:capgemini", ".more": "w:more", ".c3": "w:build", ".mission": "w:adapt", ".own-views": "w:views"},
 "s03": {".vec": "w:numbers", ".fdots": "w:space", ".p-king": "w:king", ".p-man": "w:subtract", ".p-woman": "w:woman",
         ".a1": "w:woman", ".a2": "w:land", ".p-queen": "w:next", ".eq": "w:next"},
 "s04": {".paper": "w:seventeen", ".r1": "w:trick", ".arc1": "w:river", ".lb1": "w:river", ".r2": "w:same", ".arc2": "w:bank#2", ".lb2": "w:loan"},
 "s05": {".st@0": "w:hundred", ".c1": "w:hundred", ".st@1": "w:twelve", ".c2": "w:twelve", ".st@2": "w:ninety", ".c3": "w:ninety", ".one": "w:remember"},
 "s06": {".exist": "w:exist", ".nd": "w:nothing", ".ndl": "w:nothing", ".qc": "w:conceded", ".cav": "w:surprise"},
 "s07": {".q1": "w:craftsman", ".q2": "w:art", ".att": "w:art", ".fixl": "w:broken", ".gl": "w:gaps", ".g1": "w:consistency", ".g2": "w:control", ".g3": "w:quality"},
 "s08": {".scr": "w:directed", ".endp": "w:last", ".cutbar": "w:border", ".osc": "w:oscar", ".job": "w:model"},
 "s09": {".ln": "w:costs", ".tc": "w:technicolor", ".cav": "w:fair"},
 "s10": {".d22": "w:two", ".d24": "w:four", ".d26": "w:six", ".ghost": "w:two#3", ".gl": "w:two#3", ".same": "w:same"},
 "s11": {".disc": "w:dvd", ".pct": "w:fifteen", ".pl": "w:fifteen", ".cav": "w:estimate", ".nx": "w:pay"},
 "s12": {".k1": "w:billion", ".k2": "w:licence", ".k3": "w:hundred", ".c3": "w:hundred", ".x1": "w:likenesses", ".x2": "w:voices", ".lg": "w:lionsgate"},
 "s13": {".rc": "w:pay", ".l1": "w:thirty", ".l2": "w:twist", ".l3": "w:janky", ".l4": "w:rights"},
 "s14": {".r@0": "w:know", ".r@1": "w:taste", ".r@2": "w:cost", ".r@3": "w:rights", ".barl": "w:moves", ".comments": "w:tell"},
 "s15": {".cta-title": "w:join", ".cta-pill@0": "w:eventbrite", ".cta-pill@1": "w:community#2", ".cta-link": "w:link", ".route": "w:see", ".plane": "w:see", ".bye": "w:see"},
}

for _sc in S:
    _map = WORD_CUES.get(_sc["id"], {})
    _seen = {}
    _new = []
    for sel, kind, cue, extra in _sc["anims"]:
        c = _map.get(sel)
        if isinstance(c, list):
            i = _seen.get(sel, 0)
            _seen[sel] = i + 1
            c = c[i] if i < len(c) else None
        _new.append((sel, kind, c or cue, extra))
    _sc["anims"] = _new
