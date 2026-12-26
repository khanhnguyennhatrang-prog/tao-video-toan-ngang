"""Khung dùng chung cho video dựng theo PowerPoint bài giảng (bản khung Kết nối tri thức).

Bài mới chỉ cần: gọi cai_dat(), viết các hàm slide, rồi kế thừa BaiGiang (xem tap_hop.py).
Toạ độ: khung 1280 x 720, bằng điểm (pt) trong PowerPoint nhân 4/3.
"""

import json
import os
import re
from pathlib import Path

from manim import *
from PIL import ImageFont

config.background_color = "#F8FAFC"
# Bộ đệm của Manim bỏ luôn âm thanh thêm ngay sau một cảnh lấy từ đệm: phải tắt, nếu không mất giọng
config.disable_caching = True

FONT = "DejaVu Sans"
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
_FONT_DO = ImageFont.truetype("DejaVuSans.ttf", 100)
_FONT_DAM = ImageFont.truetype("DejaVuSans-Bold.ttf", 100)
_HE_SO = {}


def rong_px(s, co, dam=False):
    """Bề rộng (px) của một chuỗi khi vẽ bằng Manim, ước lượng bằng PIL."""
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


def ve_dong(dong, co, mau, dam):
    chuoi, t2c, t2w = "", {}, {}
    for w in dong:
        if chuoi:
            chuoi += " "
        for a, c in w:
            if c:
                khoang = f"[{len(chuoi)}:{len(chuoi) + len(a)}]"
                t2c[khoang], t2w[khoang] = c, BOLD
            chuoi += a
    return Text(chuoi, font=FONT, font_size=96, color=mau, weight=BOLD if dam else NORMAL,
                t2c=t2c, t2w=t2w).scale(co / 96)


def khoi(s, co, rong, mau=MUC, dam=False, giua=False):
    """Một đoạn chữ tự xuống dòng, góc trái trên ở (0, 0)."""
    nhom, y = VGroup(), 0
    for dong in xuong_dong(s, co, rong, dam):
        if not dong:  # ô trống trong bảng
            y += co * 1.5
            continue
        t = ve_dong(dong, co, mau, dam)
        day = np.percentile([g.get_bottom()[1] for g in t], 70)  # đường chân chữ, bỏ dấu nặng
        t.shift(UP * (-D(y + co) - day))
        x = D(rong / 2) - t.width / 2 if giua else 0
        t.shift(RIGHT * (x - t.get_left()[0]))
        nhom.add(t)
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
    """Vị trí ký tự của cụm từ trong đoạn lời đọc (không phân biệt hoa thường)."""
    tu = 0
    if isinstance(cum, tuple):
        cum, tu = cum
    i = van.lower().find(cum.lower(), tu)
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
    ra, yy = [], y + 41 + max(0, (h - 46 - tong) / 2)
    for k, (d, cum, _) in zip(cac, muc):
        ra.append((d, cum, dat(k, x + 16, yy)))
        yy += k.cao + 4
    d, cum, m = ra[0]
    ra[0] = (d, cum, VGroup(khung, m))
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
    while rong_px(ten, co, True) > 1060:
        co -= 1
    g.add(dat(khoi(ten, co, 1120, XANH, True), 53, 63))
    g.add(Line(P(53, 680), P(1227, 680), color=VIEN, stroke_width=1.5))
    g.add(dat(khoi(BAI["chan"], 13, 700, XAM), 53, 688))
    t = chu(f"Trang {so} / {BAI['so_trang']}", 0, 699, 13, XANH, True)
    g.add(t.shift(RIGHT * (P(1227, 0)[0] - t.get_right()[0])))
    return g


# Đoạn đứng trước lời giải thì nghỉ 2 giây
LA_GIAI = ("Lời giải", "Đáp án", "Đáp số")


class BaiGiang(Scene):
    """Bài con đặt: slide (các hàm), so_doan (số đoạn lời mỗi slide), loi_doc, giong.

    Mỗi hàm slide trả về [(đoạn trong slide, cụm từ trong lời đọc, phần tử)].
    """
    slide, so_doan, loi_doc, giong = [], [], "", ""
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
            x, y = (690, 62) if so == 1 else (1195, 62) if so == BAI["so_trang"] else (1195, 72)
            logo.move_to(P(x, y))
            ten.move_to(P(x - (8 if so > 1 else 0), y + 37))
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
