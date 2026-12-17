"""Check that everything the skill needs is installed, and say how to fix what is missing.

Usage: python scripts/check_setup.py

Checks Python 3.10+, Pillow, Playwright, the Chromium browser for Playwright and ffmpeg.
Exits with code 0 when everything needed for frames and covers is ready, 1 otherwise.
ffmpeg is reported but optional: only GIFs need it.
"""
import importlib.util
import shutil
import subprocess
import sys

OK, MISS, WARN = "ok  ", "MISS", "warn"
problems = 0


def line(status, what, hint=""):
    print(f"[{status}] {what}" + (f"\n       -> {hint}" if hint else ""))


# Python
v = sys.version_info
if v >= (3, 10):
    line(OK, f"Python {v.major}.{v.minor}.{v.micro}")
else:
    problems += 1
    line(MISS, f"Python {v.major}.{v.minor} is too old", "install Python 3.10 or newer")

# Pillow
if importlib.util.find_spec("PIL"):
    import PIL
    line(OK, f"Pillow {PIL.__version__}")
else:
    problems += 1
    line(MISS, "Pillow", f"{sys.executable} -m pip install pillow")

# Playwright and its Chromium
if importlib.util.find_spec("playwright"):
    line(OK, "Playwright (Python package)")
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            page = b.new_page()
            page.set_content("<p>ok</p>")
            b.close()
        line(OK, "Chromium for Playwright starts")
    except Exception as e:  # browser not downloaded, or a missing system library
        problems += 1
        first = str(e).strip().splitlines()[0] if str(e).strip() else type(e).__name__
        line(MISS, f"Chromium for Playwright does not start: {first[:160]}",
             f"{sys.executable} -m playwright install chromium")
else:
    problems += 1
    line(MISS, "Playwright", f"{sys.executable} -m pip install playwright && "
                             f"{sys.executable} -m playwright install chromium")

# ffmpeg (GIFs only)
ff = shutil.which("ffmpeg")
if ff:
    try:
        out = subprocess.run([ff, "-version"], capture_output=True, text=True, timeout=20).stdout
        line(OK, (out.splitlines() or ["ffmpeg"])[0][:80])
    except Exception:
        line(WARN, f"ffmpeg found at {ff} but did not run", "reinstall ffmpeg if GIFs fail")
else:
    line(WARN, "ffmpeg not found (needed only for GIFs)",
         "Windows: winget install ffmpeg · macOS: brew install ffmpeg · Linux: apt install ffmpeg")

print()
if problems:
    print(f"{problems} thing(s) to install before building frames and covers.")
    sys.exit(1)
print("Ready: frames, slicing and covers will work." + ("" if ff else " Install ffmpeg for GIFs."))
