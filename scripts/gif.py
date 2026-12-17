"""Render one animated frame of the case page into a GIF for Behance.

python gif.py <case url> <anim> <slice> <lang> <out.gif> [colors] [dither]

The page must define window.__anim(name, t) (sets the state at second t) and window.__animLen[name]
(loop length in seconds); the animated frame is the element with data-slice="<slice>".
Frames are captured at 1400x1050, 15 fps. ffmpeg drops repeated frames (mpdecimate) and keeps
variable frame timing, so holds cost almost nothing. Keep the result under 10 MB.
colors: 64 for flat drawings, 256 for photos (default 128). dither: none (default) or bayer.
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

url, anim, sl, lang, out = sys.argv[1:6]
colors = int(sys.argv[6]) if len(sys.argv) > 6 else 128
dither = sys.argv[7] if len(sys.argv) > 7 else "none"
BLOCK = re.compile(r"mc\.yandex|metrika|google-analytics|googletagmanager|doubleclick")
tmp = Path(tempfile.mkdtemp(prefix="gif-"))
sep = "&" if "?" in url else "?"

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1400, "height": 1050})
    pg.route("**/*", lambda r: r.abort() if BLOCK.search(r.request.url) else r.continue_())
    pg.goto(f"{url}{sep}lang={lang}&slice=1", wait_until="networkidle")
    pg.wait_for_timeout(500)
    el = pg.query_selector(f'[data-slice="{sl}"]')
    n = int(pg.evaluate(f'__animLen["{anim}"]') * 15)
    for i in range(n):
        pg.evaluate(f'__anim("{anim}", {i / 15})')
        el.screenshot(path=str(tmp / f"f{i:04d}.png"))
    b.close()

use = "paletteuse=dither=none" if dither == "none" else "paletteuse=dither=bayer:bayer_scale=3"
vf = (f"mpdecimate=hi=64*4:lo=64:frac=0.1,split[a][b];"
      f"[a]palettegen=max_colors={colors}:stats_mode=full[p];[b][p]{use}:diff_mode=rectangle")
Path(out).parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "15", "-i", str(tmp / "f%04d.png"),
                "-vf", vf, "-fps_mode", "vfr", "-loop", "0", out], check=True)
shutil.rmtree(tmp, ignore_errors=True)
size = Path(out).stat().st_size
print(out, f"{size / 1e6:.1f} MB", f"{n} frames", "TOO BIG for one upload call" if size > 10e6 else "")
