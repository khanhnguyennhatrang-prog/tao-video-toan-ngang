"""Dựng thử bằng giọng câm ngắn, ghép khung cuối của từng slide vào ảnh, in cảnh báo tràn và thẻ hiện sai thứ tự.

Chạy trong thư mục bai_hoc:  python xem_thu.py tap_hop.py TapHop loi_doc.md giong_x thu_muc_ra [1,8,14]
Cần manim trong cùng môi trường Python.
"""

import json
import re
import shutil
import subprocess
import sys
import os
from pathlib import Path

from PIL import Image

tep, lop, loi, giong, ra = sys.argv[1:6]
chon = sys.argv[6] if len(sys.argv) > 6 else ""
ra = Path(ra)
if ra.exists() and any(ra.iterdir()) and not (ra / ".xem_thu").exists():
    sys.exit(f"{ra} không trống và không phải thư mục xem thử")
shutil.rmtree(ra, ignore_errors=True)
shutil.copytree(".", ra, ignore=shutil.ignore_patterns("media", "giong*", "*.mp4", "__pycache__"))
(ra / ".xem_thu").touch()
(ra / giong).mkdir()
doan = re.split(r"\n\s*\n", Path(loi).read_text(encoding="utf-8").strip())
for i in range(1, len(doan) + 1):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "1",
                    str(ra / giong / f"{i:02d}.wav")], check=True)
(ra / giong / "moc.json").write_text(json.dumps([{"dai": 1.0, "cau": [0]}] * len(doan)))
# bản chép nằm ngoài kho: chỉ đường tới github/ cho chu_chay.py
moi = {**os.environ, "SLIDE": chon, "PYTHONPATH": str(Path.cwd().parent / "github")}
kq = subprocess.run([sys.executable, "-m", "manim", "-ql", "-v", "WARNING", "--progress_bar", "none", tep, lop],
                    cwd=ra, env=moi, capture_output=True, text=True)
for dong in kq.stdout.splitlines():
    if "TRÀN" in dong or "SAI THỨ TỰ" in dong or "GỘP" in dong:
        print(dong)
if kq.returncode:
    sys.exit(kq.stderr[-3000:])
video = next(p for p in ra.rglob(f"{lop}.mp4") if "partial" not in str(p))
anh = []
for so, t in json.loads((ra / "moc_slide.json").read_text()).items():
    f = ra / f"slide_{int(so):02d}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(video), "-frames:v", "1", str(f)], check=True)
    anh.append(Image.open(f).convert("RGB"))
w, h = anh[0].size
for g in range(0, len(anh), 10):
    nhom = anh[g:g + 10]
    luoi = Image.new("RGB", (w * 2, h * ((len(nhom) + 1) // 2)), "black")
    for k, im in enumerate(nhom):
        luoi.paste(im, ((k % 2) * w, (k // 2) * h))
    luoi.save(ra / f"luoi{g // 10}.png")
    print(ra / f"luoi{g // 10}.png")
