"""Khung dùng chung cho video dựng theo PowerPoint bài giảng (bản khung Kết nối tri thức).

Bài mới chỉ cần: gọi cai_dat(), viết các hàm slide, rồi kế thừa BaiGiang (xem tap_hop.py).
Toạ độ: khung 1280 x 720, bằng điểm (pt) trong PowerPoint nhân 4/3.
"""

import json
import os
import re
from itertools import count
from pathlib import Path

from manim import *
from PIL import ImageFont

config.background_color = "#F8FAFC"
# Bộ đệm của Manim bỏ luôn âm thanh thêm ngay sau một cảnh lấy từ đệm: phải tắt, nếu không mất giọng
config.disable_caching = True

# PowerPoint dùng Arial và Cambria Math; hai font dưới đây miễn phí, cùng bề rộng chữ.
# Cần gói fonts-liberation, fonts-crosextra-caladea.
FONT = "Liberation Sans"
FONT_TOAN = "Caladea"
# Riêng tiêu đề chính của slide: PowerPoint dùng Segoe UI (có bản quyền); Open Sans có nét gần nhất, đủ dấu tiếng Việt.
# Selawik (bản mở của Segoe UI) thiếu dấu tiếng Việt, đừng dùng. Cần gói fonts-open-sans.
FONT_TIEU_DE = "Open Sans"
_SO_THE = count()
BAI = {}  # thông tin của bài, đặt bằng cai_dat()


def cai_dat(ten_chay, chan, so_trang, hinh):
    """ten_chay: chữ góc trên phải; chan: chân trang; hinh: thư mục ảnh."""
    BAI.update(ten_chay=ten_chay, chan=chan, so_trang=so_trang, hinh=hinh)


MUC, XANH, NGOC, CAM, TIM, DO, LUC, VIEN = (
    "#1F2937", "#1D4ED8", "#0D9488", "#C2410C", "#7C3AED", "#DC2626", "#059669", "#CBD5E1")
NEN = {XANH: "#EFF6FF", NGOC: "#F0FDFA", CAM: "#FFFBEB", TIM: "#F5F3FF", DO: "#FEF2F2", LUC: "#ECFDF5"}
TO = {"r": DO, "g": LUC, "b": XANH, "o": CAM, "n": NGOC, "t": TIM}
VANG, XAM = "#F59E0B", "#64748B"


def _khong_ngat(lop):
    def tao(*a, **k):
        with tempconfig({"pixel_width": 20000, "pixel_height": 12000}):
            return lop(*a, **k)
    return tao


Text = _khong_ngat(Text)


def P(x, y):
    """Điểm ảnh 1280 x 720 -> toạ độ Manim."""
    return np.array([(x - 640) / 90, (360 - y) / 90, 0])


def D(px):
    return px / 90


# ---------- Chữ ----------
_FONT_DO = ImageFont.truetype("LiberationSans-Regular.ttf", 100)
_FONT_DAM = ImageFont.truetype("LiberationSans-Bold.ttf", 100)
_FONT_TD = ImageFont.truetype("OpenSans-Bold.ttf", 100)
_HE_SO = {}


def rong_px(s, co, dam=False):
    """Bề rộng (px) của một chuỗi khi vẽ bằng Manim, ước lượng bằng PIL."""
    s = re.sub(r"⟨([^⟩]*)⟩", lambda m: m[1].replace("_", ""), s)
    s = s.replace("⟨", "").replace("⟩", "")
    if dam not in _HE_SO:
        mau = "Mệnh đề là câu khẳng định đúng hoặc sai"
        t = Text(mau, font=FONT, font_size=96, weight=BOLD if dam else NORMAL)
        _HE_SO[dam] = t.width * 90 / 96 / ((_FONT_DAM if dam else _FONT_DO).getlength(mau) / 100)
    return (_FONT_DAM if dam else _FONT_DO).getlength(s) / 100 * co * _HE_SO[dam]


def tu_cua(s):
    """'Mệnh đề {r:sai}.' -> [[(mảnh, màu)], ...] theo từng từ."""
    tu, hien = [], []
    for phan in re.split(r"(\{\w:(?:[^{}]|\{[^{}]*\})*\})", s):
        m = re.fullmatch(r"\{(\w):(.*)\}", phan)
        mau, chu_ = (TO[m[1]], m[2]) if m else (None, phan)
        for k, w in enumerate(chu_.split(" ")):
            if k and hien:
                tu.append(hien)
                hien = []
            if w:
                hien.append((w, mau))
    if hien:
        tu.append(hien)
    return tu


def xuong_dong(s, co, rong, dam=False):
    dong = []
    for doan in s.split("\n"):
        hien = []
        for w in tu_cua(doan):
            # chữ được tô màu là chữ đậm, rộng hơn chữ thường
            thu = sum(rong_px(a, co, dam or bool(c)) for x in hien + [w] for a, c in x)
            if hien and thu + rong_px(" ", co, dam) * len(hien) > rong:
                dong.append(hien)
                hien = [w]
            else:
                hien.append(w)
        dong.append(hien)
    return dong


# Biến số (một chữ cái) và tên điểm (1-4 chữ hoa) in nghiêng như công thức trong PowerPoint
_BIEN = re.compile(r"(?<![^\W\d_])(?<!/)(?:kt|[abcdkptquvxyz]|[A-Z]{1,4})(?:′)?(?![^\W\d_]|/)")
_KHONG_NGHIENG = {"SGK", "II", "III", "IV", "VI"}


def khoang_nghieng(s):
    ra = []
    for m in _BIEN.finditer(s):
        a, b = m.span()
        if m[0] in _KHONG_NGHIENG:
            continue
        if s[b:b + 1] == ")":
            mo = 0  # số ngoặc đang mở trước chữ này
            for c in s[:a]:
                mo = mo + 1 if c == "(" else max(0, mo - 1) if c == ")" else mo
            if not mo:
                continue  # nhãn ý "a)", "b)"
        if m[0] in ("N", "m") and re.search(r"\d\s$", s[:a]):
            continue  # đơn vị
        if m[0] == "A" and s[b:b + 2] == ", " and "Chọn" in s[:a]:
            continue
        ra.append((a, b))
    return ra


_DAU_TOAN = set("=+−≠≤≥<>⇔⇒√|·×÷≈⊥∈′°")


def khoang_toan(s):
    """Các đoạn là công thức (viết bằng font toán): cụm từ liền nhau chỉ gồm biến, số, dấu, có ít nhất một biến hay dấu."""
    bien = khoang_nghieng(s)
    cum, hien = [], []
    for m in re.finditer(r"\S+", s):
        a, b = m.span()
        con = "".join(" " if any(x <= i < y for x, y in bien) else s[i] for i in range(a, b))
        if re.search(r"[^\W\d_]", con):  # còn chữ cái ngoài biến: là lời văn
            cum.append(hien)
            hien = []
        else:
            hien.append((a, b))
            if s[b - 1] in ".;,:?" :
                cum.append(hien)
                hien = []
    cum.append(hien)
    ra = []
    for c in filter(None, cum):
        a, b = c[0][0], c[-1][1]
        while b > a and s[b - 1] in ".;,:?":
            b -= 1
        if any(x < b and y > a for x, y in bien) or _DAU_TOAN & set(s[a:b]):
            ra.append((a, b))
    return ra


def tach_vec(s, vec):
    """Áp dụng khoang_nghieng, khoang_toan khi có vectơ: ngắt tại hai đầu vectơ để "k⟨a⟩", "3⟨MB⟩" vẫn là công thức."""
    moc = sorted({k for ab in vec for k in ab})
    moi, vi_tri_cu = "", []
    for i, c in enumerate(s):
        if i in moc:
            moi += "\u2009"  # khoảng trắng mảnh, chỉ dùng để dò, không vẽ
            vi_tri_cu.append(i)
        moi += c
        vi_tri_cu.append(i)
    vi_tri_cu.append(len(s))
    doi = lambda ds: [(vi_tri_cu[a], vi_tri_cu[b]) for a, b in ds]
    return doi(khoang_nghieng(moi)), doi(khoang_toan(moi))


def ve_dong(dong, co, mau, dam, font=FONT):
    chuoi, t2c, t2w = "", {}, {}
    for w in dong:
        if chuoi:
            chuoi += " "
        for a, c in w:
            if c:
                khoang = f"[{len(chuoi)}:{len(chuoi) + len(a)}]"
                t2c[khoang], t2w[khoang] = c, BOLD
            chuoi += a
    # ⟨AB⟩: vectơ, vẽ mũi tên phía trên; bỏ dấu ngoặc và dời các khoảng tô màu theo
    vec, sach, moi, mo, duoi, trong = [], "", [], 0, [], False
    for ky_tu in chuoi:
        moi.append(len(sach))
        if ky_tu == "⟨":
            mo, trong = len(sach), True
        elif ky_tu == "⟩":
            vec.append((mo, len(sach)))
            trong = False
        elif ky_tu == "_" and trong:  # ⟨v_a⟩: chữ sau "_" là chỉ số dưới
            duoi.append(len(sach))
        else:
            sach += ky_tu
    moi.append(len(sach))
    doi = lambda k: "[%d:%d]" % tuple(moi[int(v)] for v in k[1:-1].split(":"))
    t2c, t2w = {doi(k): v for k, v in t2c.items()}, {doi(k): v for k, v in t2w.items()}
    nghieng, toan = ([], []) if dam else tach_vec(sach, vec)
    t = Text(sach, font=font, font_size=96, color=mau, weight=BOLD if dam else NORMAL,
             t2c=t2c, t2w=t2w, t2s={f"[{a}:{b}]": ITALIC for a, b in nghieng},
             t2f={f"[{a}:{b}]": FONT_TOAN for a, b in toan},
             disable_ligatures=bool(vec)).scale(co / 96)
    t.vec = []
    for k in duoi:
        if len(t) != len(sach):
            k = len(sach[:k].replace(" ", ""))
        g = t[k]
        g.scale(0.75, about_edge=DL).shift(DOWN * D(co * 0.16))
    for a, b in vec:
        if len(t) != len(sach):  # Manim bỏ khoảng trắng khỏi danh sách nét chữ
            a, b = (len(sach[:k].replace(" ", "")) for k in (a, b))
        t.vec.append(list(t)[a:b])
    return t


def mui_ten(cac, co):
    """Mũi tên trên đầu một cụm chữ (kí hiệu vectơ)."""
    trai = min(g.get_left()[0] for g in cac)
    phai = max(g.get_right()[0] for g in cac) + D(co * 0.06)
    y = max(g.get_top()[1] for g in cac) + D(co * 0.17)
    mau, day = cac[0].get_color(), max(1.2, co * 0.09)
    dau = D(co * 0.2)
    return VGroup(Line([trai, y, 0], [phai, y, 0], color=mau, stroke_width=day),
                  VMobject(color=mau, stroke_width=day).set_points_as_corners(
                      [[phai - dau, y + dau * 0.6, 0], [phai, y, 0], [phai - dau, y - dau * 0.6, 0]]))


def khoi(s, co, rong, mau=MUC, dam=False, giua=False, font=FONT):
    """Một đoạn chữ tự xuống dòng, góc trái trên ở (0, 0)."""
    nhom, y = VGroup(), 0
    for dong in xuong_dong(s, co, rong, dam):
        if not dong:  # ô trống trong bảng
            y += co * 1.5
            continue
        t = ve_dong(dong, co, mau, dam, font)
        day = np.percentile([g.get_bottom()[1] for g in t], 70)  # đường chân chữ, bỏ dấu nặng
        t.shift(UP * (-D(y + co) - day))
        x = D(rong / 2) - t.width / 2 if giua else 0
        t.shift(RIGHT * (x - t.get_left()[0]))
        nhom.add(t)
        for chu_vec in t.vec:
            nhom.add(mui_ten(chu_vec, co))
        y += co * 1.5
    nhom.cao = y + co * 0.15
    return nhom


def dat(m, x, y):
    """Đặt khối chữ (gốc 0,0) vào điểm ảnh (x, y)."""
    return m.shift(P(x, y))


def hop(x, y, w, h, vien=VIEN, nen=WHITE, bo=12, day=2):
    return RoundedRectangle(width=D(w), height=D(h), corner_radius=D(bo), color=vien, stroke_width=day,
                            fill_color=nen, fill_opacity=1).move_to(P(x + w / 2, y + h / 2))


def nhan(chu_, x, y, mau, co=17):
    """Nhãn bo tròn chữ trắng."""
    w = rong_px(chu_, co, True) + 30
    t = Text(chu_, font=FONT, font_size=96, weight=BOLD, color=WHITE).scale(co / 96)
    t.move_to(P(x + w / 2, y + 15))
    return VGroup(hop(x, y, w, 30, mau, mau, 14), t)


def anh(tep, x, y, w, h):
    m = ImageMobject(f"{BAI['hinh']}/{tep}")
    m.scale(min(D(w) / m.width, D(h) / m.height))
    return m.move_to(P(x + w / 2, y + h / 2))


def vi_tri(van, cum):
    """Vị trí ký tự của cụm từ trong đoạn lời đọc (không phân biệt hoa thường).

    "A|B": lấy A, đoạn không có A thì lấy B.
    """
    tu = 0
    if isinstance(cum, tuple):
        cum, tu = cum
    i = -1
    for c in cum.split("|"):
        i = van.lower().find(c.lower(), tu)
        if i >= 0:
            break
    if i < 0:
        raise ValueError(f"Không thấy cụm '{cum}' trong đoạn: {van[:60]}")
    return i



# ---------- Khối dùng chung ----------
def pt(*a):
    """Điểm trong PowerPoint -> điểm ảnh 1280 x 720."""
    return [v * 4 / 3 for v in a]


def the(o, ten, mau, muc, co=22):
    """Thẻ tại ô o = (x, y, rộng, cao) tính bằng pt của slide.

    muc = [(đoạn, cụm, chữ)]. Khung hiện cùng dòng đầu; cỡ chữ tự giảm cho vừa.
    """
    x, y, w, h = pt(*o)
    rong = w - 32
    while True:
        cac = [khoi(s, co, rong) for _, _, s in muc]
        tong = sum(k.cao for k in cac) + 4 * (len(cac) - 1)
        if tong <= h - 46 or co <= 13:
            break
        co -= 0.5
    if tong > h - 44:
        print(f"TRÀN thẻ {ten}: {tong:.0f} > {h - 46:.0f}")
    khung = VGroup(hop(x, y, w, h, mau, NEN[mau]))
    if ten:
        khung.add(nhan(ten, x + 12, y + 7, mau, 15))
    ra, yy = [], y + 46  # chữ sát nhãn thẻ, như PowerPoint
    for k, (d, cum, _) in zip(cac, muc):
        ra.append((d, cum, dat(k, x + 16, yy)))
        yy += k.cao + 4
    d, cum, m = ra[0]
    ra[0] = (d, cum, VGroup(khung, m))
    so_the = next(_SO_THE)
    for i, e in enumerate(ra):
        e[2].dong_the = (so_the, i, ten)  # để kiểm tra thứ tự hiện
    return ra


def bang(x, y, cot, dau, hang, co=20, cao=None, mau=XANH):
    """Bảng. Trả về (dòng tiêu đề, [các ô của mỗi dòng]); mỗi ô gồm nền và chữ."""
    def mot_hang(o, yy, la_dau, nen, h_min):
        cac = [khoi(s, co, w - 20, WHITE if la_dau else MUC, la_dau) for s, w in zip(o, cot)]
        h = max([k.cao + 8 for k in cac] + [h_min])
        ra, xx = [], x
        for k, w in zip(cac, cot):
            ra.append((hop(xx, yy, w, h, VIEN, nen, 1, 1.5), dat(k, xx + 10, yy + (h - k.cao) / 2)))
            xx += w
        return ra, h

    o, h = mot_hang(dau, y, True, mau, 38)
    tieu = VGroup(*[VGroup(*c) for c in o])
    yy, ds = y + h, []
    for i, dong in enumerate(hang):
        o, h = mot_hang(dong, yy, False, WHITE if i % 2 == 0 else NEN[mau], cao or 0)
        ds.append(o)
        yy += h
    if yy > 676:
        print(f"TRÀN bảng: {yy:.0f}")
    return tieu, ds


def bang_giai(d, o, dau, hang, so_cot_de, co=19, mau=XANH, cao=40):
    """Bảng tại (x, y, các cột) tính bằng pt. Đề hiện ở đoạn d, các ô đáp án hiện ở đoạn d + 1.

    hang = [(cụm đề, cụm giải, [chữ các ô])].
    """
    x, y, cot = o
    tieu, ds = bang(*pt(x, y), pt(*cot), dau, [h[2] for h in hang], co, cao, mau)
    ev = [(d, hang[0][0], tieu)]
    for (cum_de, cum_giai, _), o_hang in zip(hang, ds):
        nen = VGroup(*[VGroup(*c) for c in o_hang[:so_cot_de]], *[c[0] for c in o_hang[so_cot_de:]])
        ev.append((d, cum_de, nen))
        ev.append((d + 1, cum_giai, VGroup(*[c[1] for c in o_hang[so_cot_de:]])))
    return ev


def khung_hinh(o):
    return hop(*pt(*o))


def chu(s, x, y, co=18, mau=MUC, dam=False, nghieng=False):
    """Một dòng chữ có tâm tại (x, y) điểm ảnh."""
    return Text(s, font=FONT, font_size=96, color=mau, weight=BOLD if dam else NORMAL,
                slant=ITALIC if nghieng else NORMAL).scale(co / 96).move_to(P(x, y))


def tron(x, y, r, mau, nen=None, mo=1.0):
    c = Circle(radius=D(r), color=mau, stroke_width=4).move_to(P(x, y))
    if nen:
        c.set_fill(nen, mo)
    return c


def bau_duc(x, y, w, h, vien, nen):
    return Ellipse(width=D(w), height=D(h), color=vien, stroke_width=3, fill_color=nen,
                   fill_opacity=1).move_to(P(x, y))


def to_mau(hinh, mau):
    return hinh.set_fill(mau, 1).set_stroke(width=0)


def ven(cx, cy, r, ten1, ten2, kieu=None, mau=NGOC, lech=None):
    """Biểu đồ Ven hai hình tròn, tâm chung (cx, cy). kieu: giao, hop, hieu."""
    lech = lech or r * 0.6
    a, b = tron(cx - lech, cy, r, XANH), tron(cx + lech, cy, r, mau)
    g = VGroup()
    if kieu == "giao":
        g.add(to_mau(Intersection(a, b), VANG))
    elif kieu == "hop":
        g.add(to_mau(a.copy(), "#A7F3D0"), to_mau(b.copy(), "#A7F3D0"))
    elif kieu == "hieu":
        g.add(to_mau(Difference(a, b), "#93C5FD"))
    g.add(a, b)
    if ten1:
        g.add(chu(ten1, cx - lech - r * 0.45, cy, 22, XANH, nghieng=True),
              chu(ten2, cx + lech + r * 0.45, cy, 22, mau, nghieng=True))
    return g


def truc(x0, x1, y, moc, gach=(), to=(), ten=None):
    """Trục số. moc = [(x, dấu ngoặc, nhãn)]; gach = phần bị loại; to = phần được lấy."""
    g = VGroup()
    for a, b in gach:
        x = a + 2
        while x + 7 < b:
            g.add(Line(P(x, y + 9), P(x + 7, y - 9), color=XAM, stroke_width=1.5))
            x += 9
    g.add(Arrow(P(x0, y), P(x1, y), buff=0, color=MUC, stroke_width=2.5, tip_length=0.12))
    for a, b in to:
        g.add(Line(P(a, y), P(b, y), color="#EA580C", stroke_width=6))
    for x, dau, nh in moc:
        g.add(chu(dau, x, y, 28, XANH, True))
        if nh:
            g.add(chu(nh, x, y + 27, 17, DO, nghieng=True))
    if ten:
        g.add(dat(khoi(ten, 17, 200), x0 - 112, y - 13))
    return g


def khung(so, nhan_hd, ten, mau):
    """Khung của slide: vạch màu, nhãn hoạt động, tên bài chạy, tiêu đề, chân trang."""
    g = VGroup(Rectangle(width=D(960), height=D(10), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(480, 5)),
               Rectangle(width=D(320), height=D(10), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(1120, 5)))
    g.add(nhan(nhan_hd, 53, 19, mau, 14))
    chay = BAI["ten_chay"]
    t = chu(chay, 0, 33, 13, XAM)
    g.add(t.shift(RIGHT * (P(1227, 0)[0] - t.get_right()[0])))
    co = 30
    while _FONT_TD.getlength(ten) / 100 * co > 1000:  # một dòng, không chạm logo
        co -= 1
    g.add(dat(khoi(ten, co, 1180, XANH, True, font=FONT_TIEU_DE), 53, 63))
    g.add(Line(P(53, 680), P(1227, 680), color=VIEN, stroke_width=1.5))
    g.add(dat(khoi(BAI["chan"], 13, 700, XAM), 53, 688))
    t = chu(f"Trang {so} / {BAI['so_trang']}", 0, 699, 13, XANH, True)
    g.add(t.shift(RIGHT * (P(1227, 0)[0] - t.get_right()[0])))
    return g


# ---------- Khối ghép sẵn ----------
GY = "{o:Gợi ý:} "


def hinh(tep, o):
    """Ảnh hinh/<tep>.png đặt vào ô o (pt)."""
    return anh(tep + ".png", *pt(*o))


def hinh_o(d, cum, tep, o):
    """Khung trắng và ảnh hinh/<tep>.png trong ô o (pt), hiện ở đoạn d khi đọc tới cụm."""
    x, y, w, h = o
    return (d, cum, Group(khung_hinh(o), hinh(tep, (x + 3, y + 3, w - 6, h - 6))))


def so_do(goc, cot, cum_goc, d=0, co=21):
    """Sơ đồ tổng kết: ô gốc và 3-4 thẻ có mũi tên. cot = [(cụm, tên, màu, [dòng])]."""
    n = len(cot)
    w_goc = max(rong_px(goc, 18, True) * 3 / 4 + 45, 300)  # pt; ô hẹp quá thì mũi tên ngoài bị hở
    ev = [(d, cum_goc, VGroup(hop(*pt(480 - w_goc / 2, 94, w_goc, 43), "#0F172A", "#0F172A"),
                              chu(goc, 640, 154, 18, WHITE, True)))]
    w = (881 - 12 * (n - 1)) / n
    for i, (cum, ten, mau, dong) in enumerate(cot):
        o = (40 + i * (w + 12), 166, w, 335)
        cac = the(o, ten, mau, [(d, cum, s) for s in dong], co)
        mui = Arrow(P(640 + (i - (n - 1) / 2) * 510 / n, 183), P(pt(o[0] + w / 2)[0], 219), buff=0, color=mau,
                    stroke_width=3, tip_length=0.14, max_tip_length_to_length_ratio=0.5)
        ev.append((d, cum, VGroup(mui, *[m for _, _, m in cac])))
    return ev


def de_giai(d, o_de, ten, de, o_giai, giai, mau=XANH, ten_giai="LỜI GIẢI", co=22):
    """Thẻ đề (đoạn d) và thẻ lời giải (đoạn d + 1). de, giai = [(cụm, chữ)]."""
    return (the(o_de, ten, mau, [(d, c, s) for c, s in de], co)
            + the(o_giai, ten_giai, LUC, [(d + 1, c, s) for c, s in giai], co))


def buoc(y, cao, muc, d=0, co=19):
    """Ba thẻ BƯỚC nằm ngang có mũi tên. muc = [(cụm, chữ)] * 3."""
    ev = []
    for i, ((cum, s), mau) in enumerate(zip(muc, [XANH, NGOC, CAM])):
        x = 40 + i * 303.7
        ra = the((x, y, 273, cao), f"BƯỚC {i + 1}", mau, [(d, cum, s)], co)
        if i:
            a, b = pt(x - 27, y + cao / 2), pt(x - 4, y + cao / 2)
            ra[0] = (d, cum, VGroup(Arrow(P(*a), P(*b), buff=0, color=XAM, stroke_width=6,
                                          max_tip_length_to_length_ratio=0.5), ra[0][2]))
        ev += ra
    return ev


def _phuong_an(s, rong):
    """Chữ một phương án: thu nhỏ cho tới khi nằm trên một dòng."""
    co = 23
    while (m := khoi(s, co, rong)).cao > co * 2 and co > 14:
        co -= 1
    return m


def trac_nghiem(cac):
    """Hai câu trắc nghiệm. Mỗi câu: (đề, gợi ý, [4 phương án], số thứ tự đáp án 0-3,
    lời giải, cụm đọc đề, cụm đọc lời giải). Câu 1 dùng đoạn 0, 1; câu 2 dùng đoạn 2, 3.

    Lời đọc: đoạn đề có "Gợi ý" và "A, "; đoạn đáp án mở đầu "Đáp án" (nên viết "Đáp án. Chọn ...").
    """
    ev = []
    for j, (de, gy, lua, dung, giai, cum_de, cum_giai) in enumerate(cac):
        k, y, mau = 2 * j, [94, 303][j], [XANH, NGOC][j]
        x, yy, w, h = pt(40, y, 881, 82)
        cau = khoi(f"{{b:Câu {j + 1}.}} {de}", 21, w - 30)
        dai = cau.cao > 21 * 2  # đề dài hai dòng: thu chữ, đẩy gợi ý xuống
        if dai:
            cau = khoi(f"{{b:Câu {j + 1}.}} {de}", 19, w - 30)
        ev.append((k, cum_de, VGroup(hop(x, yy, w, h, mau, NEN[mau]),
                                     dat(cau, x + 16, yy + (10 if dai else 18)))))
        ev.append((k, "Gợi ý", dat(khoi(GY + gy, 17 if dai else 19, w - 30), x + 16, yy + (78 if dai else 66))))
        o, vt = VGroup(), []
        for i, s in enumerate(lua):
            bx, by, bw, bh = pt(50 + i * 217.7, y + 90, 207, 41)
            vt.append((bx, by, bw, bh))
            o.add(hop(bx, by, bw, bh), Dot(P(bx + 28, by + bh / 2), radius=D(15), color=mau),
                  chu("ABCD"[i], bx + 28, by + bh / 2, 17, WHITE, True),
                  dat(_phuong_an(s, bw - 60), bx + 54, by + 10))
        ev.append((k, "A, ", o))
        bx, by, bw, bh = vt[dung]
        ev.append((k + 1, "Chọn|Đáp án", VGroup(hop(bx, by, bw, bh, LUC, "#6EE7B7", day=4),
            Dot(P(bx + 28, by + bh / 2), radius=D(15), color=LUC), chu("✓", bx + 28, by + bh / 2, 20, WHITE, True),
            dat(_phuong_an(lua[dung], bw - 60), bx + 54, by + 10))))
        x, yy, w, h = pt(40, y + 141, 881, 50)
        ev.append((k + 1, cum_giai, VGroup(hop(x, yy, w, h, LUC, NEN[LUC]),
                                           dat(khoi("{g:Giải.} " + giai, 21, w - 30), x + 16, yy + 17))))
    return ev


def nen_trang(ket=False):
    """Nền trang bìa (ket=False) hoặc trang cảm ơn (ket=True)."""
    g = VGroup(Circle(radius=D(345), stroke_width=0, fill_color="#DBEAFE", fill_opacity=0.6).move_to(P(1225, 140)))
    if ket:
        g.add(Circle(radius=D(230), stroke_width=0, fill_color="#CCFBF1", fill_opacity=0.6).move_to(P(1250, 690)),
              Rectangle(width=D(1280), height=D(16), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(640, 8)),
              Rectangle(width=D(1280), height=D(16), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(640, 712)))
    else:
        g.add(Rectangle(width=D(27), height=D(720), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(13, 360)),
              Rectangle(width=D(9), height=D(720), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(31, 360)))
    return g


def trang_bia(chuong, so_bai, ten, nguon, muc_tieu, anh_bia, cum_chuong, cum_bai, cum_mon="môn Toán",
              bo_sach="Môn Toán 10 – Bộ sách Kết nối tri thức với cuộc sống", cum_muc_tieu=None):
    """muc_tieu = 4 chuỗi; anh_bia = tên ảnh trong thư mục hình."""
    ev = [(0, "Chào các em", nen_trang()),
          (0, cum_chuong, nhan(chuong, 91, 82, NGOC, 14)),
          (0, cum_bai, VGroup(dat(khoi(so_bai, 32, 500, CAM, True), 91, 140),
                              dat(khoi(ten, 40, 690, XANH, True), 91, 200))),
          (0, cum_mon, VGroup(
              Rectangle(width=D(115), height=D(5), stroke_width=0, fill_color=VANG, fill_opacity=1).move_to(P(148, 415)),
              dat(khoi(bo_sach, 18, 700, MUC, True), 91, 428),
              dat(khoi(nguon, 17, 690, XAM), 91, 466))),
          (0, cum_mon, Group(khung_hinh((590, 65, 324, 295)), hinh(anh_bia, (592, 67, 320, 291))))]
    for i, (s, mau, so) in enumerate(zip(muc_tieu, [XANH, NGOC, CAM, LUC], ["một", "hai", "ba", "bốn"])):
        ev += the((68 + i * 216.3, 392, 203, 118), f"MỤC TIÊU {i + 1}", mau, [(0, cum_muc_tieu[i] if cum_muc_tieu else f"Mục tiêu {so}", s)], 20)
    return ev


def trang_ket(dan_do, loi_chuc="Chúc các em học tốt môn Toán 10!"):
    """dan_do = [(cụm, chữ)]. Lời đọc bắt đầu "Dặn dò", có "Cảm ơn" và "Chúc các em"."""
    ev = [(0, "Dặn dò", nen_trang(True))]
    ev += the((115, 216, 729, 229), "DẶN DÒ VỀ NHÀ", CAM, [(0, c, s) for c, s in dan_do], 23)
    ev.append((0, "Cảm ơn", VGroup(hop(*pt(115, 68, 729, 126), XANH),
                                   chu("CẢM ƠN CÁC EM ĐÃ CHÚ Ý LẮNG NGHE!", 640, 145, 34, XANH, True),
                                   chu(loi_chuc, 640, 215, 22))))
    ev.append((0, "Chúc các em", chu("Theo dõi kênh Thầy Khánh Nguyên", 640, 650, 27, CAM, True)))
    return ev


# Đoạn đứng trước lời giải thì nghỉ 2 giây
LA_GIAI = ("Lời giải", "Đáp án", "Đáp số")


def kiem_thu_tu(so, ev):
    """Trong một thẻ, dòng sau không được hiện trước dòng trước (cụm từ khớp nhầm chỗ)."""
    truoc = {}
    for pos, _, m in sorted(ev, key=lambda e: e[1]):
        if hasattr(m, "dong_the"):
            the_, i, ten = m.dong_the
            if the_ in truoc and pos < truoc[the_]:
                print(f"SAI THỨ TỰ slide {so}, thẻ {ten}: dòng {i + 1} hiện trước dòng trên, xem lại cụm từ")
            truoc[the_] = pos


class BaiGiang(Scene):
    """Bài con đặt: slide (các hàm), so_doan (số đoạn lời mỗi slide), loi_doc, giong.

    Mỗi hàm slide trả về [(đoạn trong slide, cụm từ trong lời đọc, phần tử)].
    """
    slide, so_doan, loi_doc, giong = [], [], "", ""
    bia, ket = True, None  # bia=False: không có trang bìa; ket=True: slide cuối của lớp là trang cảm ơn
    hieu_ung = False  # âm thanh khi chuyển cảnh, chuyển câu (am_hieu_ung.py)
    trang_dau = 1  # số trang của slide đầu, dùng khi chia một bài thành nhiều video

    def cho_toi(self, giay):
        con = giay - self.time
        if con > 1 / config.frame_rate:
            self.wait(con)

    def construct(self):
        moc = json.load(open(f"{self.giong}/moc.json"))
        loi = re.split(r"\n\s*\n", Path(self.loi_doc).read_text(encoding="utf-8").strip())
        assert sum(self.so_doan) == len(loi) and len(self.so_doan) == len(self.slide), "Số đoạn lời đọc không khớp"
        logo = ImageMobject("logo/logo_thay_khanh.png").scale_to_fit_height(D(52))
        ten = Text("Thầy Khánh Nguyên", font=FONT, font_size=96, color=XANH).scale(13 / 96)
        logo_nhom = Group(logo, ten).set_z_index(10)
        moc_khung, moc_slide = [], {}
        self.so_tieng = 0

        def nghi_sau(i):
            return 2.0 if i + 1 < len(loi) and loi[i + 1].startswith(LA_GIAI) else 0.6
        chon = [int(x) for x in os.environ.get("SLIDE", "").split(",") if x]
        dau = 0
        for so, (tao, n) in enumerate(zip(self.slide, self.so_doan), self.trang_dau):
            doan, dau = range(dau, dau + n), dau + n
            if chon and so not in chon:
                continue
            # logo góc trên phải, dưới tên bài chạy; trang bìa để giữa
            dau_bai = so == 1 and self.bia
            cuoi_bai = so == BAI["so_trang"] if self.ket is None else self.ket and so == self.trang_dau + len(self.slide) - 1
            x, y = (708, 62) if dau_bai else (1195, 45) if cuoi_bai else (1195, 72)
            logo.move_to(P(x, y))
            ten.move_to(P(x - (0 if dau_bai else 8), y + 37))
            self.add(logo_nhom)
            su_kien = tao()
            if self.hieu_ung:
                import am_hieu_ung as am
                if moc_khung:
                    self.add_sound(am.CHUYEN_CANH)
                    self.wait(0.35)
            for k, i in enumerate(doan):
                van, tt = loi[i], moc[i]
                ev = sorted(((vi_tri(van, c), j, m) for j, (d, c, m) in enumerate(su_kien) if d == k),
                            key=lambda e: e[:2])
                t0 = self.time
                self.add_sound(f"{self.giong}/{i + 1:02d}.wav")
                kiem_thu_tu(so, ev)
                if self.hieu_ung:
                    if van.startswith(LA_GIAI):
                        self.add_sound(am.LOI_GIAI, time_offset=-0.45)
                    truoc = 0.0
                    for c in tt["cau"][1:]:
                        if c - truoc >= 2.5 and c < tt["dai"] - 0.8:  # không dồn dập
                            self.add_sound(am.CHUYEN_CAU[self.so_tieng % len(am.CHUYEN_CAU)],
                                           time_offset=max(0, c - 0.12))
                            self.so_tieng += 1
                            truoc = c
                    if nghi_sau(i) == 2.0:
                        self.add_sound(am.TICH_TAC, time_offset=tt["dai"] + 0.1)
                nhom = {}
                for pos, _, m in ev:
                    nhom.setdefault(pos, []).append(m)
                for pos, cac in nhom.items():
                    t = tt["dai"] * pos / len(van)  # ước lượng theo số ký tự
                    gan = min(tt["cau"], key=lambda c: abs(c - t))  # bám vào chỗ nghỉ gần nhất
                    if abs(gan - t) < 1.0:
                        t = gan
                    self.cho_toi(t0 + t - 0.15)
                    self.play(*[FadeIn(m) for m in cac], run_time=0.4)
                # có hiệu ứng thì chuông lời giải vang sau đủ 2 giây, không lấn vào khoảng nghỉ
                them = 0.45 if self.hieu_ung and nghi_sau(i) == 2.0 else 0
                self.cho_toi(t0 + tt["dai"] + nghi_sau(i) + them)
                moc_khung.append(round(self.time - 0.1, 2))
                Path("khung.json").write_text(json.dumps(moc_khung))
            moc_slide[so] = moc_khung[-1]
            Path("moc_slide.json").write_text(json.dumps(moc_slide))
            self.cho_toi(self.time + 0.4)
            cu = [m for m in self.mobjects if m is not logo_nhom]
            self.play(*[FadeOut(m) for m in cu], run_time=0.4)
