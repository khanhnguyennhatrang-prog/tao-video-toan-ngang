"""Thumbnail YouTube 1280×720 theo mẫu "Toán Thầy Nguyên" người dùng chọn (29/12/2026).

Bố cục: logo góc trên trái, dải lớp và bộ sách, chương và bài, tên bài hai dòng cỡ lớn (vàng, trắng),
hai nút, dải ruy băng, khẩu hiệu; bên phải là bảng có hình minh hoạ của bài. Không ghi số phần.

python3 github/thumbnail.py --chuong "CHƯƠNG V • BÀI 15" --ten "CÁC SỐ ĐẶC TRƯNG|ĐO ĐỘ PHÂN TÁN" \
    --hinh bai_hoc/hinh_phan_tan/h1.png --ra bai_hoc/thumbnail/phan_tan.png
"""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

LOGO = Path(__file__).parent.parent / "bai_hoc/logo/logo_thay_khanh.png"
W, H, K = 1280, 720, 2  # vẽ gấp đôi rồi thu nhỏ cho mịn

p = argparse.ArgumentParser()
p.add_argument("--chuong", required=True, help='ví dụ "CHƯƠNG V • BÀI 15"')
p.add_argument("--ten", required=True, help="tên bài, 1–2 dòng ngăn bằng |")
p.add_argument("--hinh", required=True, help="hình minh hoạ của bài (hiện trong bảng bên phải)")
p.add_argument("--lop", default="TOÁN 10 • KẾT NỐI TRI THỨC")
p.add_argument("--ra", required=True)
a = p.parse_args()


def font(co, ten="OpenSans-Bold.ttf"):
    return ImageFont.truetype(ten, int(co * K))


def vua(chu, rong, co, ten="OpenSans-Bold.ttf"):
    while font(co, ten).getlength(chu) > rong * K:
        co -= 1
    return font(co, ten)


def S(*v):
    return [int(x * K) for x in v]


def chuyen_sac(w, h, tren, duoi):
    g = Image.new("RGBA", (1, 2))
    g.putdata([tren, duoi])
    return g.resize((int(w * K), int(h * K)), Image.BILINEAR)


# nền: xanh đậm bên trái, sáng dần sang phải, lưới mờ, kí hiệu toán
nen = Image.new("RGB", (3, 2))
nen.putdata([(6, 30, 74), (16, 72, 132), (120, 170, 196), (5, 24, 62), (14, 62, 112), (86, 122, 150)])
im = nen.resize((W * K, H * K), Image.BICUBIC).convert("RGBA")
lop = Image.new("RGBA", im.size, (0, 0, 0, 0))
d = ImageDraw.Draw(lop)
for x in range(0, W, 46):
    d.line(S(x, 0, x, H), fill=(190, 230, 255, 22), width=K)
for y in range(0, H, 46):
    d.line(S(0, y, W, y), fill=(190, 230, 255, 22), width=K)
for chu, x, y, co in [("x", 880, 115, 74), ("y", 958, 78, 64), ("+", 1022, 118, 40), ("+", 1243, 152, 44),
                      ("≥", 1228, 268, 66), ("+", 696, 222, 36), ("x", 780, 478, 74), ("≥", 866, 482, 66),
                      ("+", 1022, 466, 36)]:
    d.text(S(x, y), chu, font=font(co, "Caladea-Italic.ttf" if chu in "xy" else "DejaVuSans.ttf"),
           fill=(190, 235, 255, 210), anchor="mm")
im.alpha_composite(lop)
d = ImageDraw.Draw(im)


def khoi(o, tren, duoi, vien, day=3, bo=22, bong=True):
    """Hộp bo tròn chuyển sắc, viền, bóng đổ."""
    x0, y0, x1, y1 = o
    if bong:
        b = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(b).rounded_rectangle(S(x0, y0 + 6, x1, y1 + 8), bo * K, fill=(0, 10, 30, 130))
        im.alpha_composite(b.filter(ImageFilter.GaussianBlur(5 * K)))
    g = chuyen_sac(x1 - x0, y1 - y0, tren, duoi)
    mat = Image.new("L", g.size, 0)
    ImageDraw.Draw(mat).rounded_rectangle((0, 0, g.width - 1, g.height - 1), bo * K, fill=255)
    im.paste(g, (int(x0 * K), int(y0 * K)), mat)
    ImageDraw.Draw(im).rounded_rectangle(S(*o), bo * K, outline=vien, width=day * K)


def chu(x, y, s, f, mau, vien=0, mau_vien=None, neo="mm"):
    d.text(S(x, y), s, font=f, fill=mau, anchor=neo, stroke_width=int(vien * K), stroke_fill=mau_vien)


# dải lớp, nhãn "bài giảng điện tử"
khoi((600, 66, 750, 120), (255, 247, 225, 255), (250, 232, 190, 255), "#E7B960", 2, 14)
chu(682, 83, "BÀI GIẢNG", font(17), "#0B2559")
chu(682, 104, "ĐIỆN TỬ", font(17), "#0B2559")
khoi((174, 62, 620, 124), (24, 80, 150, 255), (9, 40, 92, 255), "#F5C45E", 4, 20)
chu(397, 93, a.lop, vua(a.lop, 410, 31), "#FDEBB8")

# chương, bài
for x0, x1 in ((110, 222), (558, 680)):
    d.line(S(x0, 200, x1, 200), fill="#D9A24B", width=3 * K)
khoi((222, 176, 558, 226), (255, 249, 232, 255), (249, 226, 176, 255), "#F0A93C", 3, 16)
chu(390, 201, a.chuong, vua(a.chuong, 308, 29), "#8A3F0C")


# tên bài: chữ nổi, dòng 1 vàng cam, dòng 2 trắng xanh
def chu_noi(s, cy, tren, duoi, canh, rong=704):
    f = vua(s, rong, 66)
    tam, cy_ = 392, cy
    for lui in range(7, 0, -1):  # khối nổi
        d.text(S(tam, cy_ + lui), s, font=f, fill=canh, anchor="mm", stroke_width=3 * K, stroke_fill=canh)
    d.text(S(tam, cy_), s, font=f, fill="#06204E", anchor="mm", stroke_width=3 * K, stroke_fill="#FFF6D8")
    mat = Image.new("L", im.size, 0)
    ImageDraw.Draw(mat).text(S(tam, cy_), s, font=f, fill=255, anchor="mm")
    hop = mat.getbbox()
    g = Image.new("RGBA", (1, 2))
    g.putdata([tren, duoi])
    o = g.resize((hop[2] - hop[0], hop[3] - hop[1]), Image.BILINEAR)
    im.paste(o, hop[:2], mat.crop(hop))


dong = a.ten.split("|")
if len(dong) == 1:
    chu_noi(dong[0], 320, (255, 240, 120, 255), (255, 160, 20, 255), "#A8500C")
else:
    chu_noi(dong[0], 282, (255, 240, 120, 255), (255, 160, 20, 255), "#A8500C")
    chu_noi(dong[1], 372, (255, 255, 255, 255), (168, 214, 245, 255), "#12688F")
d = ImageDraw.Draw(im)

# hai nút
for o, tren, duoi, vien, hai in [((104, 446, 382, 546), (34, 176, 216, 255), (8, 96, 150, 255), "#8BE9FF",
                                  ("LÝ THUYẾT", "TRỌNG TÂM")),
                                 ((412, 446, 690, 546), (255, 150, 40, 255), (214, 80, 12, 255), "#FFD58A",
                                  ("GIẢI CHI TIẾT", "BÀI TẬP SGK"))]:
    khoi(o, tren, duoi, vien, 4, 26)
    for i, s in enumerate(hai):
        chu((o[0] + o[2]) / 2, o[1] + 33 + i * 35, s, font(26), "white", 1, "#08305C")

# ruy băng
for x, m in ((100, 1), (696, -1)):
    d.polygon([tuple(S(x + m * u, v)) for u, v in [(0, 594), (50, 594), (50, 650), (0, 650), (18, 622)]],
              fill="#D9A24B")
khoi((124, 580, 672, 640), (255, 244, 214, 255), (246, 215, 148, 255), "#E7B960", 2, 6)
chu(398, 610, "TRỌN BỘ LÝ THUYẾT & BÀI TẬP TRONG SGK", vua("TRỌN BỘ LÝ THUYẾT & BÀI TẬP TRONG SGK", 516, 24),
    "#0B2559")

# khẩu hiệu
for x0, x1 in ((180, 222), (574, 616)):
    d.line(S(x0, 672, x1, 672), fill="#F5C45E", width=3 * K)
chu(398, 672, "Học thực chất – Trọn niềm vui", font(24, "LiberationSans-Italic.ttf"), "#FFE3A3")

# bảng bên phải có hình minh hoạ
for x0, y0, x1, y1 in ((730, 154, 800, 154), (730, 154, 730, 240), (730, 440, 806, 440), (1090, 462, 1212, 462),
                       (1212, 462, 1212, 380)):
    d.line(S(x0, y0, x1, y1), fill="#A8E4FF", width=2 * K)
    d.ellipse(S(x1 - 4, y1 - 4, x1 + 4, y1 + 4), fill="#DDF5FF")
khoi((752, 172, 1190, 428), (44, 52, 66, 255), (20, 26, 38, 255), "#8FD8FF", 2, 20)
d = ImageDraw.Draw(im)
d.rounded_rectangle(S(766, 186, 1176, 414), 8 * K, fill="white")
hinh = Image.open(a.hinh).convert("RGBA")
tl = min(396 * K / hinh.width, 214 * K / hinh.height)
hinh = hinh.resize((int(hinh.width * tl), int(hinh.height * tl)), Image.LANCZOS)
im.alpha_composite(hinh, (971 * K - hinh.width // 2, 300 * K - hinh.height // 2))

# thẻ tên
d.line(S(996, 428, 996, 520), fill="#A8E4FF", width=2 * K)
khoi((930, 518, 1216, 592), (240, 248, 255, 255), (205, 225, 240, 255), "#FFFFFF", 2, 10)
d = ImageDraw.Draw(im)
chu(1073, 543, "TOÁN THẦY KHÁNH NGUYÊN", vua("TOÁN THẦY KHÁNH NGUYÊN", 262, 19), "#0B2559")
chu(1073, 571, "BÀI GIẢNG ĐIỆN TỬ", font(15), "#0B2559")

# logo góc trên trái
d.ellipse(S(22, 24, 156, 158), fill="white", outline="#1D5FD0", width=5 * K)
lg = Image.open(LOGO).convert("RGBA")
lg.thumbnail((112 * K, 116 * K), Image.LANCZOS)
im.alpha_composite(lg, (89 * K - lg.width // 2, 91 * K - lg.height // 2))

Path(a.ra).parent.mkdir(parents=True, exist_ok=True)
im.convert("RGB").resize((W, H), Image.LANCZOS).save(a.ra)
print(a.ra)
