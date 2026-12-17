"""Shoot Behance covers from HTML at exactly 2134x1669 (Behance stores covers at this size, ratio 808:632).
Each cover is a <section class="cv" id="X"> sized 2134x1669.

python covers_shot.py <covers.html> <out dir> [A,B,C or -] [grid-screenshot.png x y w h]
  the last block pastes each cover into a screenshot of the portfolio grid (a card at x,y sized w x h)."""
import sys
import time
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

html, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
ids = sys.argv[3].split(",") if len(sys.argv) > 3 and sys.argv[3] != "-" else None
grid = sys.argv[4:9] if len(sys.argv) > 8 else None

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 2200, "height": 1700}, device_scale_factor=1)
    page.goto(html.as_uri(), wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    time.sleep(1)
    ids = ids or page.eval_on_selector_all("section.cv[id]", "els => els.map(e => e.id)")
    for cid in ids:
        png = out / f"cover-{cid}-2134x1669.png"
        page.query_selector(f"#{cid}").screenshot(path=str(png))
        img = Image.open(png).convert("RGB")
        img.save(png.with_suffix(".jpg"), quality=93, subsampling=0)
        # a copy at feed-card size: check that the mark still reads
        img.resize((394, 308), Image.LANCZOS).save(out / f"card-{cid}.png")
        if grid:
            g = Image.open(grid[0]).convert("RGB")
            x, y, w, h = map(int, grid[1:])
            g.paste(img.resize((w, h), Image.LANCZOS), (x, y))
            g.save(out / f"grid-{cid}.jpg", quality=90)
        print(png.with_suffix(".jpg").name)
    b.close()
