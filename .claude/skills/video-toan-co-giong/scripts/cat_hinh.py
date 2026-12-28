"""Cắt mọi ô hình tên "Khung hình..." hoặc "Khung <số>" trong PPTX thành ảnh PNG, bỏ lề trắng.

python3 cat_hinh.py bai.pptx bai_hoc/hinh_<bai> [--giu-le]
Tên ảnh: h<slide>.png; slide có nhiều hình thì h<slide>a.png, h<slide>b.png... (trái sang phải).
In ra ô (x, y, rộng, cao) tính bằng pt để dùng cho hinh(ten, o). Cần LibreOffice, pdftoppm, python-pptx, Pillow.
"""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops
from pptx import Presentation

def bo_le(anh, mep=15, chua=12):
    """Cắt phần nền trắng quanh hình. Viền khung nhạt bị tẩy trắng; chữ, nét đậm sát viền được giữ."""
    anh = anh.convert("RGB")
    if min(anh.size) <= 2 * mep:
        return anh
    khac = ImageChops.difference(anh, Image.new("RGB", anh.size, "white")).convert("L")
    dam = khac.point(lambda v: 255 if v > 70 else 0)  # viền khung màu nhạt nằm dưới ngưỡng này
    vanh = Image.new("L", anh.size, 255)
    vanh.paste(0, (mep, mep, anh.width - mep, anh.height - mep))
    anh.paste("white", mask=ImageChops.multiply(vanh, ImageChops.invert(dam)))
    o = ImageChops.difference(anh, Image.new("RGB", anh.size, "white")).convert("L").point(
        lambda v: 255 if v > 20 else 0).getbbox()
    if not o:
        return anh
    return anh.crop((max(0, o[0] - chua), max(0, o[1] - chua),
                     min(anh.width, o[2] + chua), min(anh.height, o[3] + chua)))


tep, ra = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
ra.mkdir(parents=True, exist_ok=True)
prs = Presentation(tep)
with tempfile.TemporaryDirectory() as tam:
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tam, str(tep)],
                   check=True, capture_output=True)
    pdf = next(Path(tam).glob("*.pdf"))
    for so, slide in enumerate(prs.slides, 1):
        o = sorted(([v / 12700 for v in (s.left, s.top, s.width, s.height)]
                    for s in slide.shapes if re.match(r"Khung (hình|\d+$)", s.name)), key=lambda b: (b[1], b[0]))
        if not o:
            continue
        # 216 dpi: 1 pt = 3 px
        subprocess.run(["pdftoppm", "-r", "216", "-png", "-f", str(so), "-l", str(so), "-singlefile",
                        str(pdf), f"{tam}/trang"], check=True, capture_output=True)
        anh = Image.open(f"{tam}/trang.png")
        for i, (x, y, w, h) in enumerate(o):
            ten = f"h{so}" + ("abcdefgh"[i] if len(o) > 1 else "")
            manh = anh.crop(tuple(round(v * 3) for v in (x, y, x + w, y + h)))
            (manh if "--giu-le" in sys.argv else bo_le(manh)).save(ra / f"{ten}.png", optimize=True)
            print(ten, tuple(round(v) for v in (x, y, w, h)))
