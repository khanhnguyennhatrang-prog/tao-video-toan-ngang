"""Phụ đề hiện từng từ theo giọng đọc, từ đang đọc nền vàng, đặt ở dải riêng dưới slide.

Dùng (trong bai_hoc, sau khi manim dựng xong): python ../github/phu_de.py video.mp4 [phu_de.json]
phu_de.json do khung_ppt ghi: [[mốc bắt đầu đoạn, [[giây đầu, giây cuối, chữ], ...]], ...]
Slide thu còn 5/6 để phụ đề không che hình, công thức, logo.
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RONG, DAI = 1280, 120          # dải phụ đề (px ở 720p)
CO, DONG = 30, 42              # cỡ chữ, chiều cao dòng
TOI_DA = 1150                  # bề rộng dòng chữ
NEN_SLIDE = "#F8FAFC"


DAM = ImageFont.truetype("LiberationSans-Bold.ttf", CO)
CACH = DAM.getlength(" ")


def xep(tu):
    """Xếp chữ thành dòng; trả [[chỉ số từ]]. Bề rộng tính theo chữ đậm để chữ không nhảy."""
    dong, rong = [[]], 0
    for i, t in enumerate(tu):
        w = DAM.getlength(t[2])
        if dong[-1] and rong + CACH + w > TOI_DA:
            dong.append([])
            rong = 0
        rong += (CACH if dong[-1] else 0) + w
        dong[-1].append(i)
    return dong


def chia_khung(tu):
    """Mỗi khung tối đa 2 dòng; ngắt ở cuối câu hoặc chỗ nghỉ dài."""
    khung = []
    for t in tu:
        if khung:
            cu = khung[-1]
            het_cau = cu[-1][2].rstrip("”\"").endswith((".", "?", "!")) and len(cu) >= 6
            if het_cau or t[0] - cu[-1][1] > 1.2 or len(xep(cu + [t])) > 2:
                khung.append([t])
            else:
                cu.append(t)
        else:
            khung.append([t])
    return khung


def ve(tu, so_hien, dang_doc):
    """Ảnh dải phụ đề: so_hien từ đầu đã đọc, từ thứ dang_doc (hoặc None) được tô vàng."""
    anh = Image.new("RGBA", (RONG, DAI), (0, 0, 0, 0))
    if not tu:
        return anh
    d = ImageDraw.Draw(anh)
    dong = xep(tu)
    rong = [sum(DAM.getlength(tu[i][2]) for i in h) + CACH * (len(h) - 1) for h in dong]
    w, h = max(rong) + 44, DONG * len(dong) + 16
    tren = (DAI - h) / 2
    d.rounded_rectangle([(RONG - w) / 2, tren, (RONG + w) / 2, tren + h], 14,
                        fill=(11, 37, 89, 225), outline=(250, 204, 21, 255), width=3)
    for so, (hang, rg) in enumerate(zip(dong, rong)):
        x, y = (RONG - rg) / 2, tren + 8 + so * DONG + DONG / 2
        for i in hang:
            chu, o = tu[i][2], DAM.getlength(tu[i][2])
            if i == dang_doc:
                d.rounded_rectangle([x - 4, y - DONG / 2 + 2, x + o + 4, y + DONG / 2 - 2], 8, fill="#FACC15")
                d.text((x + o / 2, y), chu, font=DAM, fill="#0F172A", anchor="mm")
            elif i < so_hien:
                d.text((x + o / 2, y), chu, font=DAM, fill="white", anchor="mm")
            x += o + CACH
    return anh


def trang_thai(cac_doan):
    """[(giây bắt đầu, khung, số từ hiện, từ đang đọc)] theo thứ tự thời gian."""
    ra = [(0.0, [], 0, None)]
    for t0, tu in cac_doan:
        for khung in chia_khung([[t0 + a, t0 + b, c] for a, b, c in tu]):
            for i, t in enumerate(khung):
                ra.append((t[0], khung, i + 1, i))
            ra.append((khung[-1][1], khung, len(khung), None))  # đọc xong: bỏ nền vàng
            ra.append((khung[-1][1] + 0.8, [], 0, None))
    # trạng thái sau đè trạng thái trước nếu bắt đầu sớm hơn
    sach = []
    for tt in ra:
        while sach and sach[-1][0] >= tt[0]:
            sach.pop()
        sach.append(tt)
    return sach


def main():
    video = Path(sys.argv[1])
    cac_doan = json.loads(Path(sys.argv[2] if len(sys.argv) > 2 else "phu_de.json").read_text(encoding="utf-8"))
    if not any(tu for _, tu in cac_doan):
        print("::warning::Không có mốc từng từ (giọng thu âm, có sẵn): bỏ qua phụ đề.")
        return
    rong, cao, giay = subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration",
         "-of", "default=nw=1:nk=1", str(video)], text=True).split()
    rong, cao, giay = int(rong), int(cao), float(giay)
    k = cao / 720
    with tempfile.TemporaryDirectory() as tam:
        tam = Path(tam)
        ds, da_ve = [], {}
        cac = trang_thai(cac_doan)
        for j, (t, khung, n, i) in enumerate(cac):
            sau = cac[j + 1][0] if j + 1 < len(cac) else max(giay, t + 0.1)
            khoa = (tuple(map(tuple, khung)), n, i)
            if khoa not in da_ve:
                da_ve[khoa] = tam / f"{len(da_ve):05d}.png"
                ve(khung, n, i).save(da_ve[khoa], compress_level=1)
            ds.append(f"file '{da_ve[khoa]}'\nduration {sau - t:.3f}\n")
        ds.append(f"file '{da_ve[khoa]}'\n")
        (tam / "ds.txt").write_text("".join(ds))
        w, h = round(rong * 5 / 6 / 2) * 2, round(cao * 5 / 6 / 2) * 2
        loc = (f"[0:v]scale={w}:{h},pad={rong}:{cao}:{(rong - w) // 2}:0:color={NEN_SLIDE}[v];"
               f"[1:v]fps=30,scale={rong}:{round(DAI * k)}[p];[v][p]overlay=0:{h}:eof_action=repeat[ra]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-f", "concat", "-safe", "0",
                        "-i", str(tam / "ds.txt"), "-filter_complex", loc, "-map", "[ra]", "-map", "0:a?",
                        "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                        "-c:a", "copy", "-t", f"{giay:.3f}", str(tam / "ra.mp4")], check=True)
        video.write_bytes((tam / "ra.mp4").read_bytes())
    print(f"Đã thêm phụ đề vào {video}: {len(da_ve)} trạng thái")


if __name__ == "__main__":
    main()
