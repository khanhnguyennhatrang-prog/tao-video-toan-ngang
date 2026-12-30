"""Vẽ lại đồ thị mà bản cắt từ PPT bị chồng nhãn (h4a, h4b) và bản đề không lộ đáp án (h12_de).

Chạy trong thư mục hinh_tam_thuc (sau cat_hinh.py, từ bản cắt gốc).
"""
from PIL import Image, ImageDraw, ImageFont

TRUC, CAM, LUOI, CHU = "#475569", "#C2410C", "#E2E8F0", "#0F172A"


def phong(co, ten="LiberationSans-Regular.ttf"):
    return ImageFont.truetype(ten, co)


def do_thi(ra, f, ox, dv_x, dv_y, x_tu, x_den, nhan, chu_thich, gach=()):
    """Vẽ gấp đôi rồi thu nhỏ; toạ độ theo ảnh 640 x 440."""
    K = 2
    im = Image.new("RGB", (640 * K, 440 * K), "white")
    d = ImageDraw.Draw(im)
    P = lambda x, y: ((ox + x * dv_x) * K, (230 - y * dv_y) * K)
    for i in range(-3, 6):
        px = ox + i * dv_x
        if 100 <= px <= 540:
            d.line([(px * K, 12 * K), (px * K, 362 * K)], LUOI, 3)
    for j in range(-3, 5):
        py = 230 - j * dv_y
        if 12 <= py <= 362:
            d.line([(100 * K, py * K), (540 * K, py * K)], LUOI, 3)
    for net in gach:
        (x1, y1), (x2, y2) = P(*net[0]), P(*net[1])
        for s in range(0, 10, 2):
            d.line([(x1 + (x2 - x1) * s / 10, y1 + (y2 - y1) * s / 10),
                    (x1 + (x2 - x1) * (s + 1) / 10, y1 + (y2 - y1) * (s + 1) / 10)], TRUC, 4)
    d.line([(95 * K, 230 * K), (550 * K, 230 * K)], TRUC, 7)
    d.polygon([(568 * K, 230 * K), (548 * K, 221 * K), (548 * K, 239 * K)], TRUC)
    d.line([(ox * K, 366 * K), (ox * K, 24 * K)], TRUC, 7)
    d.polygon([(ox * K, 4 * K), ((ox - 9) * K, 26 * K), ((ox + 9) * K, 26 * K)], TRUC)
    diem = [P(x_tu + (x_den - x_tu) * i / 200, f(x_tu + (x_den - x_tu) * i / 200)) for i in range(201)]
    d.line(diem, CAM, 10, joint="curve")
    nghieng = phong(34 * K, "LiberationSans-Italic.ttf")
    for chu, x, y in nhan:
        d.text((x * K, y * K), chu, CHU, nghieng if chu in "Oxy" else phong(31 * K), anchor="mm")
    d.text((320 * K, 405 * K), chu_thich, "#334155", phong(30 * K), anchor="mm")
    im.resize((640, 440), Image.LANCZOS).save(ra)


# f(x) = x² − 4x + 3: đỉnh (2; −1)
do_thi("h4a.png", lambda x: x * x - 4 * x + 3, 220, 70, 48, -0.02, 4.1,
       [("3", 195, 86), ("y", 248, 24), ("O", 198, 254), ("1", 306, 208), ("2", 360, 208), ("3", 414, 208),
        ("−1", 190, 290), ("x", 562, 262)], "Hình 6.17.  f(x) = x² − 4x + 3",
       gach=[((2, 0), (2, -1)), ((0, -1), (2, -1))])
# g(x) = −2x² + x + 3: nghiệm −1 và 3/2
do_thi("h4b.png", lambda x: -2 * x * x + x + 3, 300, 90, 48, -1.52, 2.02,
       [("3", 262, 74), ("y", 335, 24), ("O", 322, 256), ("−1", 180, 204), ("3/2", 480, 204), ("x", 562, 262)],
       "Hình 6.18.  g(x) = −2x² + x + 3")

# Quả bóng: bỏ hai điểm cắt, nét đứt và 0,21; 3,87
im = Image.open("h12.png").convert("RGB")
goc = im.copy()
d = ImageDraw.Draw(im)
d.rectangle([112, 858, 1000, 1030], fill="white")       # nét đứt (giữa trục tung và nhánh phải)
d.rectangle([108, 1064, 990, 1120], fill="white")       # nhãn 0,21 và 3,87
d.rectangle([112, 815, 1040, 866], fill="white")        # đường y = 5 và hai điểm
d.line([(108, 841), (1018, 841)], "#1D4ED8", 8)
for x0, x1 in ((112, 205), (810, 925)):                 # vẽ lại hai nhánh parabol qua vùng vừa xoá
    d.rectangle([x0, 866, x1, 1046], fill="white")


def qua_bong(t):
    return -4.9 * t * t + 20 * t + 1


# quy đổi toạ độ theo ảnh gốc: t = 0 ở x = 111, h = 0 ở y = 1052, đỉnh (504; 143)
t_dinh = 20 / 9.8
kx, ky = (504 - 111) / t_dinh, (1052 - 143) / qua_bong(t_dinh)
t_cuoi = (20 + (400 + 19.6) ** 0.5) / 9.8
lon = Image.new("L", (im.width * 2, im.height * 2), 0)
ImageDraw.Draw(lon).line([((111 + kx * t) * 2, (1052 - ky * qua_bong(t)) * 2)
                          for t in (t_cuoi * i / 400 for i in range(401))], 255, 16, joint="curve")
d.rectangle([14, 1048, 100, 1050], fill="white")
im.paste(Image.new("RGB", im.size, CAM), (0, 0), lon.resize(im.size, Image.LANCZOS))
d.rectangle([135, 1038, 170, 1075], fill="white")
d.rectangle([840, 1038, 875, 1075], fill="white")
d.line([(14, 1052), (1040, 1052)], TRUC, 5)
d.line([(110, 1056), (110, 1196)], TRUC, 5)
im.save("h12_de.png")
