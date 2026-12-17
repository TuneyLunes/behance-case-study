"""Slice a case page into Behance frames, or check it.

python slice.py <case url> <out dir>          -> <out>/<lang>/<data-slice>.jpg, 2800 px wide, for every language
python slice.py <case url> <out dir> check    -> full-page screenshots at 1400 and 390 px, console errors, horizontal scroll

Languages are read from the page: every distinct lang="xx" on a <span>. Analytics requests are blocked,
so automated checks do not show up as visits.
"""
import io, re, sys, time
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

URL, OUT = sys.argv[1], Path(sys.argv[2])
CHECK = len(sys.argv) > 3 and sys.argv[3] == "check"
OUT.mkdir(parents=True, exist_ok=True)
BLOCK = re.compile(r"mc\.yandex|metrika|google-analytics|googletagmanager|doubleclick")
sep = "&" if "?" in URL else "?"


def block(route):
    return route.abort() if BLOCK.search(route.request.url) else route.continue_()


with sync_playwright() as p:
    b = p.chromium.launch()
    if CHECK:
        for name, vw, mob in [("check-desktop", 1400, False), ("check-mobile", 390, True)]:
            ctx = b.new_context(viewport={"width": vw, "height": 900}, is_mobile=mob)
            ctx.route("**/*", block)
            page = ctx.new_page()
            errs = []
            page.on("console", lambda m: m.type == "error" and errs.append(m.text))
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.goto(URL, wait_until="networkidle")
            h = page.evaluate("document.body.scrollHeight")
            for y in range(0, h, 600):  # let lazy images load
                page.evaluate(f"scrollTo(0,{y})"); time.sleep(.08)
            page.evaluate("scrollTo(0,0)"); time.sleep(1)
            sw = page.evaluate("[document.documentElement.scrollWidth, innerWidth]")
            page.screenshot(path=str(OUT / f"{name}.png"), full_page=True)
            print(name, "scrollWidth/innerWidth", sw, "errors", errs or "none")
            ctx.close()
    else:
        ctx = b.new_context(viewport={"width": 1400, "height": 1000}, device_scale_factor=2)
        ctx.route("**/*", block)
        page = ctx.new_page()
        page.goto(URL, wait_until="networkidle")
        langs = page.evaluate("[...new Set([...document.querySelectorAll('span[lang]')].map(e => e.lang))]") or ["xx"]
        for lang in langs:
            page.goto(f"{URL}{sep}lang={lang}&slice=1", wait_until="networkidle")
            for img in page.query_selector_all("img"):
                img.scroll_into_view_if_needed()
            page.wait_for_function("[...document.images].every(i => i.complete)")
            time.sleep(1.5)
            d = OUT / lang
            d.mkdir(exist_ok=True)
            for el in page.query_selector_all("[data-slice]"):
                name = el.get_attribute("data-slice")
                el.scroll_into_view_if_needed(); time.sleep(.4)
                png = el.screenshot()
                Image.open(io.BytesIO(png)).convert("RGB").save(d / f"{name}.jpg", quality=95, subsampling=0, optimize=True)
                print(lang, name)
        ctx.close()
    b.close()
