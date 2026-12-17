"""Resize sliced frames for upload: 1920 px wide JPEG, quality 92, no chroma subsampling.

python resize_for_upload.py <in dir> <out dir>
"""
import sys
from pathlib import Path
from PIL import Image

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
for f in sorted(src.glob("*.jpg")):
    im = Image.open(f).convert("RGB")
    h = round(im.height * 1920 / im.width)
    im.resize((1920, h), Image.LANCZOS).save(dst / f.name, quality=92, subsampling=0, optimize=True)
    print(f.name, (1920, h))
