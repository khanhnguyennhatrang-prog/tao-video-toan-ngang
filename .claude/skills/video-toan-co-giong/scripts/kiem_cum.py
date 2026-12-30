"""Kiểm mọi cụm mốc của các lớp bài cùng một lượt, không cần dựng (xem_thu.py dừng ở cụm thiếu đầu tiên).

Chạy trong thư mục bai_hoc:  python kiem_cum.py duong_tron DuongTron1 DuongTron2
Cần manim trong cùng môi trường Python. In "THIẾU màn-hình đoạn cụm"; không in gì là đủ.
"""

import importlib
import re
import sys
from pathlib import Path

sys.path[:0] = [".", str(Path.cwd().parent / "github")]
from khung_ppt import vi_tri

bai = importlib.import_module(sys.argv[1].removesuffix(".py"))
thieu = 0
for ten in sys.argv[2:]:
    lop = getattr(bai, ten)
    loi = re.split(r"\n\s*\n", Path(lop.loi_doc).read_text(encoding="utf-8").strip())
    loi = [re.sub(r"\[[^\[\]|]+\|([^\[\]|]+)\]", r"\1", v) for v in loi]
    assert len(loi) == sum(lop.so_doan), f"{ten}: lời đọc {len(loi)} đoạn, so_doan cộng {sum(lop.so_doan)}"
    dau = 0
    for ham, n in zip(lop.slide, lop.so_doan):
        for d, cum, _ in ham():
            try:
                vi_tri(loi[dau + d], cum)
            except ValueError:
                thieu += 1
                print(f"THIẾU {ten} {ham.__name__} đoạn {d}: {cum!r}")
        dau += n
sys.exit(1 if thieu else 0)
