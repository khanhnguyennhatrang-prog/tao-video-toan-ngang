"""Cắt mọi ô hình tên "Khung hình..." trong PPTX thành ảnh PNG.

python3 cat_hinh.py bai.pptx bai_hoc/hinh_<bai>
Tên ảnh: h<slide>.png; slide có nhiều hình thì h<slide>a.png, h<slide>b.png... (trái sang phải).
In ra ô (x, y, rộng, cao) tính bằng pt để dùng cho hinh(ten, o). Cần LibreOffice, pdftoppm, python-pptx, Pillow.
"""

import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image
from pptx import Presentation

tep, ra = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
ra.mkdir(parents=True, exist_ok=True)
prs = Presentation(tep)
with tempfile.TemporaryDirectory() as tam:
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tam, str(tep)],
                   check=True, capture_output=True)
    pdf = next(Path(tam).glob("*.pdf"))
    for so, slide in enumerate(prs.slides, 1):
        o = sorted(([v / 12700 for v in (s.left, s.top, s.width, s.height)]
                    for s in slide.shapes if s.name.startswith("Khung hình")), key=lambda b: (b[1], b[0]))
        if not o:
            continue
        # 216 dpi: 1 pt = 3 px
        subprocess.run(["pdftoppm", "-r", "216", "-png", "-f", str(so), "-l", str(so), "-singlefile",
                        str(pdf), f"{tam}/trang"], check=True, capture_output=True)
        anh = Image.open(f"{tam}/trang.png")
        for i, (x, y, w, h) in enumerate(o):
            ten = f"h{so}" + ("abcdefgh"[i] if len(o) > 1 else "")
            anh.crop(tuple(round(v * 3) for v in (x, y, x + w, y + h))).save(ra / f"{ten}.png", optimize=True)
            print(ten, tuple(round(v) for v in (x, y, w, h)))
