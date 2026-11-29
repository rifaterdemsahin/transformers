"""Hero media via fal.ai: image (Nano Banana) → image-to-video (Kling). Needs FAL_KEY.

  python3 scripts/make_media.py [--force] [--only s09]
Outputs assets/media/<id>.png, assets/media/<id>.mp4 and assets/media/manifest.json (models, prompts, urls).
"""
import json, pathlib, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "scripts"))

if "--paid" not in sys.argv and "--remix" not in sys.argv:
    sys.exit("This step spends fal.ai credits. Pass --paid after the spend gate (MASTER_SPEC §1.2).")
from fal_client import run, download, first_url

args = sys.argv[1:]
force = "--force" in args
only = args[args.index("--only") + 1] if "--only" in args else None
out = root / "assets/media"
out.mkdir(parents=True, exist_ok=True)
manf = out / "manifest.json"
manifest = json.load(open(manf)) if manf.exists() else {}

def make(m):
    mid = m["id"]
    mp4 = out / f"{mid}.mp4"
    if mp4.exists() and not force:
        return mid, manifest.get(mid)
    img = run(m["model_image"], {"prompt": m["image_prompt"], "aspect_ratio": "16:9", "num_images": 1, "output_format": "png"})
    img_url = first_url(img, "images", "image")
    download(img_url, str(out / f"{mid}.png"))
    vid = run(m["model_video"], {"prompt": m["video_prompt"], "image_url": img_url, "duration": m["seconds"],
                                 "negative_prompt": "text, watermark, logo, distortion, blur, people"}, timeout=1800)
    raw = out / f"{mid}.raw.mp4"
    download(first_url(vid, "video"), str(raw))
    # normalise: 1920x1080, 30 fps, H.264, no audio
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30",
                    "-an", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", str(mp4)], check=True)
    raw.unlink()
    return mid, {"image_model": m["model_image"], "video_model": m["model_video"], "image_prompt": m["image_prompt"],
                 "video_prompt": m["video_prompt"], "image_url": img_url}

todo = [m for m in json.load(open(root / "scripts/media.json")) if not only or m["id"] == only]
with ThreadPoolExecutor(3) as ex:
    for mid, info in ex.map(make, todo):
        manifest[mid] = info
        print(mid, "ok", flush=True)
manf.write_text(json.dumps(manifest, indent=1))
