"""Tạo video từ một tệp trong dau_vao/.

Dùng: python github/video_tu_tep.py <tệp> <video ra.mp4> [giọng edge-tts]

Định dạng tệp: xem dau_vao/HUONG_DAN.md.
"""

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from doc_pdf import doc_pdf
from doc_tex import doc_tex

GOC = Path(__file__).resolve().parent


def doc_tep(tep):
    """Trả về tiêu đề và các đoạn; mỗi đoạn gồm lời đọc và các dòng hiện trên màn hình."""
    van = Path(tep).read_text(encoding="utf-8-sig").replace("\r\n", "\n").strip()
    tieu_de = Path(tep).stem.replace("_", " ")
    if van.startswith("# "):
        dau, _, van = van.partition("\n")
        tieu_de = dau[2:].strip()
    doan = []
    for khoi in re.split(r"\n\s*\n", van.strip()):
        loi, hien = [], []
        for dong in (d.strip() for d in khoi.split("\n")):
            if len(dong) > 2 and dong.startswith("$") and dong.endswith("$"):
                hien.append(("ct", dong.strip("$").strip()))
            elif dong.startswith(">"):
                hien.append(("chu", dong[1:].strip()))
            elif dong:
                loi.append(dong)
        if not loi:
            sys.exit(f"Đoạn {len(doan) + 1} không có lời đọc: {khoi[:60]!r}")
        loi = " ".join(loi)
        # không ghi gì để hiện thì hiện chính lời đọc
        doan.append({"loi": loi, "hien": [h for h in hien if h[1]] or [("chu", loi)]})
    return tieu_de, doan


def dung_truoc_loi_giai(doan):
    """Đoạn đứng ngay trước lời giải (đề bài) được nghỉ 2 giây."""
    for truoc, sau in zip(doan, doan[1:]):
        if re.match(r"(Lời giải|Đáp án|Đáp số)\b", sau["loi"], re.I):
            truoc["nghi"] = 2


def main():
    tep, ra = sys.argv[1], Path(sys.argv[2]).resolve()
    giong = sys.argv[3] if len(sys.argv) > 3 else "vi-VN-HoaiMyNeural"
    dung = Path("media/tu_dong").resolve()
    shutil.rmtree(dung, ignore_errors=True)
    dung.mkdir(parents=True)
    duoi = Path(tep).suffix.lower()
    if duoi == ".tex":
        tieu_de, doan = doc_tex(tep, dung)
    elif duoi == ".pdf":
        tieu_de, doan = doc_pdf(tep, dung)
    else:
        tieu_de, doan = doc_tep(tep)
    dung_truoc_loi_giai(doan)
    (dung / "bai.json").write_text(json.dumps({"tieu_de": tieu_de, "doan": doan}), encoding="utf-8")
    (dung / "loi.md").write_text("\n\n".join(d["loi"] for d in doan), encoding="utf-8")
    subprocess.run([sys.executable, GOC / "tao_giong_ai.py", dung / "loi.md", dung / "giong", giong], check=True)
    subprocess.run(["manim", "-qm", "--disable_caching", "--media_dir", dung / "manim", "-o", "ket_qua",
                    GOC / "canh_tu_dong.py", "TuDong"],
                   check=True, env={**os.environ, "THU_MUC_DUNG": str(dung)})
    shutil.copy(next((dung / "manim" / "videos").rglob("ket_qua.mp4")), ra)
    subprocess.run([sys.executable, GOC / "nhac_nen.py", ra], check=True)


if __name__ == "__main__":
    main()
