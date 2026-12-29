"""Thumbnail YouTube 1280×720 cho một bài (bài chia hai video dùng chung, không ghi số phần).

python3 github/thumbnail.py --lop "TOÁN 10" --bai "BÀI 15" --ten "CÁC SỐ ĐẶC TRƯNG|ĐO ĐỘ PHÂN TÁN" \
    --ra bai_hoc/thumbnail/phan_tan.png [--anh chân_dung.jpg]
"""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

LOGO = Path(__file__).parent.parent / "bai_hoc/logo/logo_thay_khanh.png"
W, H, K = 1280, 720, 2  # vẽ gấp đôi rồi thu nhỏ cho mịn


def font(co):
    return ImageFont.truetype("OpenSans-Bold.ttf", co * K)


def vua(chu, rong, co):
    while font(co).getlength(chu) > rong * K:
        co -= 2
    return font(co)


def S(*v):
    return [x * K for x in v]


p = argparse.ArgumentParser()
p.add_argument("--lop", required=True)
p.add_argument("--bai", required=True)
p.add_argument("--ten", required=True, help="1–3 dòng, ngăn bằng |")
p.add_argument("--ra", required=True)
p.add_argument("--anh", help="ảnh chân dung (không bắt buộc)")
a = p.parse_args()

# nền xanh đậm chuyển sắc, có lưới mờ
nen = Image.new("RGB", (2, 2))
nen.putdata([(7, 29, 73), (21, 78, 160), (10, 40, 96), (13, 110, 150)])
im = nen.resize((W * K, H * K), Image.BILINEAR)
d = ImageDraw.Draw(im, "RGBA")
for x in range(0, W, 48):
    d.line(S(x, 0, x, H), fill=(255, 255, 255, 14), width=K)
for y in range(0, H, 48):
    d.line(S(0, y, W, y), fill=(255, 255, 255, 14), width=K)


def nhan(x, y, chu, co, nen_, mau):
    f = font(co)
    w = f.getlength(chu) / K + 52
    d.rounded_rectangle(S(x, y, x + w, y + co * 1.7), 18 * K, fill=nen_)
    d.text(S(x + w / 2, y + co * 0.85), chu, font=f, fill=mau, anchor="mm")
    return x + w


x = nhan(48, 42, a.lop, 50, "#FACC15", "#0B2559")
nhan(x + 20, 42, a.bai, 50, "#EA580C", "white")

# tên bài: chiếm gần trọn chiều ngang bên trái
dong = a.ten.split("|")
rong = 850
co = min(122, int(400 / len(dong) / 1.25))
f = min((vua(t, rong, co) for t in dong), key=lambda f: f.size)
cao = f.size / K * 1.34
y = 385 - cao * len(dong) / 2
for i, t in enumerate(dong):
    d.text(S(48, y + cao * (i + 0.5)), t, font=f, fill="#FDE047" if i % 2 == 0 else "white",
           anchor="lm", stroke_width=6 * K, stroke_fill="#061A45")

# tên thầy
nhan(48, 610, "Thầy Khánh Nguyên", 46, "white", "#1D4ED8")

logo = Image.open(LOGO).convert("RGBA")


def tron(anh, cx, cy, r, vien):
    d.ellipse(S(cx - r - 9, cy - r - 9, cx + r + 9, cy + r + 9), fill=vien)
    canh = min(anh.size)
    o = anh.crop(((anh.width - canh) // 2, 0, (anh.width + canh) // 2, canh)).resize((2 * r * K,) * 2, Image.LANCZOS)
    mat = Image.new("L", o.size, 0)
    ImageDraw.Draw(mat).ellipse((0, 0, *o.size), fill=255)
    im.paste(o, ((cx - r) * K, (cy - r) * K), mat)


def dat_logo(cx, cy, r):
    d.ellipse(S(cx - r, cy - r, cx + r, cy + r), fill="white", outline="#FACC15", width=7 * K)
    lg = logo.copy()
    lg.thumbnail((int(r * 1.5) * K, int(r * 1.66) * K), Image.LANCZOS)
    im.paste(lg, (cx * K - lg.width // 2, cy * K - lg.height // 2), lg)


if a.anh:
    tron(Image.open(a.anh).convert("RGB"), 1087, 395, 165, "#FACC15")
    dat_logo(1170, 115, 85)
else:
    dat_logo(1085, 385, 170)

Path(a.ra).parent.mkdir(parents=True, exist_ok=True)
im.resize((W, H), Image.LANCZOS).save(a.ra)
print(a.ra)
