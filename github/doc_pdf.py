"""Đọc tệp .pdf: mỗi trang là một đoạn video, lời đọc lấy từ tệp .txt cùng tên.

Đoạn thứ n trong .txt đọc cho trang n. Đoạn chỉ có dấu - thì bỏ qua trang đó.
"""

import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageOps


def doc_pdf(tep, thu_muc):
    tep = Path(tep).resolve()
    loi_tep = tep.with_suffix(".txt")
    if not loi_tep.is_file():
        sys.exit(f"Thiếu lời đọc: tải thêm tệp {loi_tep.name} vào dau_vao (mỗi trang một đoạn).")
    van = loi_tep.read_text(encoding="utf-8-sig").replace("\r\n", "\n").strip()
    if van.startswith("# "):
        van = van.partition("\n")[2].strip()
    loi = [" ".join(k.split()) for k in re.split(r"\n\s*\n", van) if k.strip()]
    subprocess.run(["pdftoppm", "-png", "-r", "160", tep, thu_muc / "trang"], check=True)
    anh = sorted(thu_muc.glob("trang-*.png"))
    if len(loi) != len(anh):
        sys.exit(f"PDF có {len(anh)} trang nhưng {loi_tep.name} có {len(loi)} đoạn. "
                 "Mỗi trang một đoạn, cách nhau dòng trống; trang không đọc thì ghi dấu -")
    doan = []
    for van, a in zip(loi, anh):
        if van == "-":
            continue
        hinh = Image.open(a).convert("RGB")
        if hinh.height > hinh.width:  # trang dọc: cắt lề trắng để chữ to hơn
            hop = ImageOps.invert(hinh).getbbox()
            if hop:
                ImageOps.expand(hinh.crop(hop), border=40, fill="white").save(a)
        doan.append({"loi": van, "hien": [("anh", str(a))]})
    if not doan:
        sys.exit("Không có trang nào có lời đọc.")
    return "", doan
