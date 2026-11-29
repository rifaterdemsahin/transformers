"""youtube.json (title, description with chapters, sources and credits, tags) from scenes.json. Edit TITLE / LINKS / CHAPTERS here."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
TITLE = "The Remix Engine: What Ben Affleck Got Right About AI"
LINKS = {"Delivery Pilot community on Skool (free for students)": "https://www.skool.com/delivery-pilot-8938", "Delivery Pilot": "https://deliverypilot.net"}
CHAPTERS = {  # scene id → chapter title (YouTube: first at 0:00, each ≥ 10 s)
    "s01": "An actor called it", "s02": "The wrong question", "s03": "Rule 1: Know the machine, build with it",
    "s05": "How big is the library?", "s06": "Nothing new is created… not yet", "s07": "Rule 2: Taste is the moat, fix what breaks",
    "s08": "The cut that won an Oscar", "s09": "Rule 3: When cost falls, volume rises", "s10": "Two seasons a year?",
    "s11": "Rule 4: Rights are the business", "s12": "The deal Disney signed", "s13": "Your own episode for $30",
    "s14": "The four rules", "s15": "Join the cockpit",
}
SOURCES = [
    ("Ben Affleck with David Faber, CNBC Delivering Alpha (Nov 2024), as reported by Fortune", "https://fortune.com/2024/11/19/ben-affleck-ai-hollywood-filmmaking/"),
    ("…and MovieMaker", "https://moviemaker.com/ben-affleck-ai-explains"),
    ("Disney × OpenAI Sora agreement (11 Dec 2025)", "https://openai.com/index/disney-sora-agreement/"),
    ("Runway × Lionsgate (Sep 2024)", "https://runwayml.com/news/runway-partners-with-lionsgate"),
    ("Vaswani et al., Attention Is All You Need (2017)", "https://arxiv.org/abs/1706.03762"),
    ("Mikolov, Yih & Zweig, Linguistic Regularities in Continuous Space Word Representations (2013)", "https://aclanthology.org/N13-1090/"),
    ("Brown et al., Language Models are Few-Shot Learners (GPT-3, 2020), Table 2.1", "https://arxiv.org/abs/2005.14165"),
    ("Technicolor Creative Studios UK: administrators appointed (Interpath, Feb 2025)", "https://interpath.com/media-hub/articles/administrators-appointed-to-technicolor-creative-studios-uk-limited"),
    ("House of the Dragon season 3 date (TheWrap)", "https://www.thewrap.com/creative-content/tv-shows/house-of-the-dragon-season-3-premiere-date-hbo/"),
    ("Alan Parker on making Midnight Express", "https://alanparker.com/film/midnight-express/making"),
    ("51st Academy Awards (1979)", "https://www.oscars.org/oscars/ceremonies/1979"),
]
sc = json.load(open(root / "scenes.json"))
mmss = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
ch = [f"{mmss(s['start'])} {CHAPTERS[s['id']]}" for s in sc["scenes"] if s["id"] in CHAPTERS]
ch[0] = "0:00 " + ch[0].split(" ", 1)[1]
desc = f"""In November 2024, Ben Affleck explained AI better than most experts: a library of vectors of meaning, plus transformers that interpret context. Thirteen months later, Disney licensed 200+ characters to OpenAI's Sora. AI changes what is cheap, not what is good, and as it moves fast, the bar rises for all of us: we need to build with AI and learn to fix it.

The 4 rules:
1️⃣ Know the machine, build with it
2️⃣ Taste is the moat, fix what breaks
3️⃣ When cost falls, volume rises. Prepare for it.
4️⃣ Rights are the business. Start one.

👋 I'm Rifat Erdem Sahin, based in the UK. I've worked for IBM, Microsoft, Goldman Sachs, Accenture, Capgemini and more, and now I help people build and fix AI systems so they can adapt to the new economy. The views here are my own.

🧑‍✈️ Train as a Delivery Pilot: join our community on Skool. Students are free at our Eventbrite meetups and in the community.
""" + "\n".join(f"👉 {k}: {v}" for k, v in LINKS.items()) + """

💬 Which rule matters most for your work? Tell me in the comments.

⏱️ Chapters
""" + "\n".join(ch) + """

📚 Sources
""" + "\n".join(f"• {t}: {u}" for t, u in SOURCES) + """
DVD's “15 to 20 percent” is Affleck's own estimate; published figures vary widely. Technicolor blamed post-pandemic finances, not AI.

🎬 Credit: commentary on Ben Affleck's conversation with David Faber at CNBC Delivering Alpha 2024 (via a clip reposted by Hyperbolic AI). Quotes are short excerpts used for commentary; no footage from the interview is used.

🤖 Made with AI: the narration voice (ElevenLabs), the music (CassetteAI) and some background footage (Nano Banana 2 + Kling) are AI-generated. Diagrams and animation are built in HyperFrames. No real person is depicted.
"""
tags = ["AI", "Ben Affleck", "AI in Hollywood", "how LLMs work", "transformers explained", "vectors of meaning", "Sora", "Disney OpenAI",
        "generative AI", "AI and jobs", "future of film", "AI skills", "build with AI", "Delivery Pilot", "Rifat Erdem Sahin"]
(root / "youtube.json").write_text(json.dumps({"title": TITLE, "description": desc, "tags": tags, "categoryId": "27",
    "thumbnail": "renders/thumb.png", "captions": "captions/en.srt"}, indent=1, ensure_ascii=False))
print("youtube.json", len(desc), "chars,", len(ch), "chapters")
