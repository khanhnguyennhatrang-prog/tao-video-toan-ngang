"""Bài 1 Mệnh đề (Toán 10 KNTT), dựng theo 21 slide PowerPoint.

Mỗi slide là một đoạn trong loi_doc_menh_de_toan10.md; giọng ở giong_menh_de/.
Mỗi phần tử trên màn hình gắn với một cụm từ trong lời đọc: đọc tới đâu thì hiện tới đó.
Toạ độ viết theo khung 1280 x 720 (gốc ở góc trái trên) cho giống slide.
"""

import json
import os
import re
from pathlib import Path

from manim import *
from PIL import ImageFont

config.background_color = "#F8FAFC"

FONT = "DejaVu Sans"
THU_MUC = "giong_menh_de"
MOC = json.load(open(f"{THU_MUC}/moc.json"))
LOI = re.split(r"\n\s*\n", Path("loi_doc_menh_de_toan10.md").read_text(encoding="utf-8").strip())

MUC, XANH, NGOC, CAM, TIM, DO, LUC, VIEN = (
    "#1F2937", "#1D4ED8", "#0D9488", "#C2410C", "#7C3AED", "#DC2626", "#059669", "#CBD5E1")
NEN = {XANH: "#EFF6FF", NGOC: "#F0FDFA", CAM: "#FFFBEB", TIM: "#F5F3FF", DO: "#FEF2F2", LUC: "#ECFDF5"}
TO = {"r": DO, "g": LUC, "b": XANH, "o": CAM, "n": NGOC, "t": TIM}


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
    for phan in re.split(r"(\{\w:[^{}]*\})", s):
        m = re.fullmatch(r"\{(\w):([^{}]*)\}", phan)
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
        day = np.median([g.get_bottom()[1] for g in t])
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


def the(x, y, w, h, ten, mau, muc, co=26):
    """Thẻ có nhãn. muc = [(chữ, cụm từ trong lời đọc)]. Tự giảm cỡ chữ cho vừa thẻ."""
    rong = w - 44
    while True:
        cac = [khoi(s, co, rong) for s, _ in muc]
        tong = sum(k.cao for k in cac) + 6 * (len(cac) - 1)
        if tong <= h - 58 or co <= 16:
            break
        co -= 1
    khung = VGroup(hop(x, y, w, h, mau, NEN[mau]), nhan(ten, x + 14, y + 10, mau))
    ra, yy = [], y + 50 + max(0, (h - 58 - tong) / 2)
    for k, (_, cum) in zip(cac, muc):
        ra.append((cum, dat(k, x + 18, yy)))
        yy += k.cao + 6
    ra[0] = (ra[0][0], VGroup(khung, ra[0][1]))
    return ra


def bang(x, y, cot, dau, hang, mau, co=23):
    """Bảng. hang = [(ô1, ô2, ...), cụm cho cột 1, cụm cho các cột sau]."""
    def mot_hang(o, yy, la_dau, nen):
        cac = [khoi(s, co, w - 24, WHITE if la_dau else MUC, la_dau, la_dau or i > 0)
               for i, (s, w) in enumerate(zip(o, cot))]
        h = max(k.cao for k in cac) + 14
        oo, chu_, xx = VGroup(), [], x
        for k, w in zip(cac, cot):
            oo.add(hop(xx, yy, w, h, VIEN, nen, 1, 1.5))
            chu_.append(dat(k, xx + 12, yy + (h - k.cao) / 2))
            xx += w
        return oo, chu_, h

    ra = []
    oo, chu_, h = mot_hang(dau, y, True, mau)
    dau_bang = VGroup(oo, *chu_)
    yy = y + h
    for i, (o, cum1, cum2) in enumerate(hang):
        oo, chu_, h = mot_hang(o, yy, False, WHITE if i % 2 == 0 else NEN[mau])
        trai = VGroup(oo, chu_[0])
        ra.append((cum1, VGroup(dau_bang, trai) if i == 0 else trai))
        ra.append((cum2, VGroup(*chu_[1:])))
        yy += h
    return ra


def anh(tep, x, y, w, h):
    m = ImageMobject(f"hinh_menh_de/{tep}")
    m.scale(min(D(w) / m.width, D(h) / m.height))
    return m.move_to(P(x + w / 2, y + h / 2))


def nhan_diem(s, x, y):
    return Text(s, font=FONT, font_size=96, color=MUC, slant=ITALIC).scale(24 / 96).move_to(P(x, y))


def tieu_de(hoat_dong, ten, mau):
    g = VGroup(Rectangle(width=D(1000), height=D(8), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(500, 4)),
               Rectangle(width=D(280), height=D(8), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(1140, 4)))
    if hoat_dong:
        g.add(nhan(hoat_dong, 40, 24, mau))
    if ten:
        co = 38
        while rong_px(ten, co, True) > 1030:
            co -= 1
        g.add(dat(khoi(ten, co, 1100, XANH, True), 40, 68))
    return g


# ---------- 21 slide ----------
def s1():
    ev = [("Chào các em", tieu_de(None, None, XANH))]
    ev.append(("Chương một", nhan("CHƯƠNG I: MỆNH ĐỀ VÀ TẬP HỢP", 60, 100, NGOC, 20)))
    ev.append(("bài một", VGroup(dat(khoi("BÀI 1", 38, 300, CAM, True), 60, 160),
                                 dat(khoi("MỆNH ĐỀ", 78, 700, XANH, True), 60, 220))))
    ev.append(("Toán mười", dat(khoi("Môn Toán 10 – Bộ sách Kết nối tri thức với cuộc sống\nNguồn: SGK Toán 10 Tập 1, trang 5 – 11",
                                     21, 700), 60, 370)))
    o = VGroup(hop(800, 110, 420, 360))
    for s, x, y, w, h, mau in [("P ⇒ Q", 830, 150, 175, 90, XANH), ("P ⇔ Q", 1020, 210, 170, 90, NGOC),
                               ("∀x, ∃y", 830, 280, 175, 90, CAM), ("P\u0305", 1030, 340, 150, 90, TIM),
                               ("ĐÚNG", 1025, 140, 75, 46, LUC), ("SAI", 1115, 140, 75, 46, DO)]:
        o.add(hop(x, y, w, h, mau, NEN.get(mau, WHITE)),
              dat(khoi(s, 17 if h < 60 else 30, w, mau, True, True), x, y + h / 2 - (13 if h < 60 else 23)))
    ev.append(("Học xong", o))
    for i, (s, mau, cum) in enumerate([
            ("Nhận biết mệnh đề, mệnh đề chứa biến, mệnh đề phủ định.", XANH, "nhận biết được"),
            ("Phát biểu mệnh đề kéo theo, đảo, tương đương.", NGOC, "phát biểu được"),
            ("Dùng kí hiệu ∀, ∃ để viết mệnh đề.", CAM, "biết dùng kí hiệu"),
            ("Xác định tính đúng sai của mệnh đề đơn giản.", LUC, "xác định được tính")]):
        ev += the(60 + i * 292, 510, 276, 180, f"MỤC TIÊU {i + 1}", mau, [(s, cum)], 23)
    return ev


def s2():
    ev = [("Hoạt động", tieu_de("HOẠT ĐỘNG 1: MỞ ĐẦU", "Có bao nhiêu con vật trong hình?", XANH))]
    ev.append(("Có bao nhiêu", Group(hop(40, 135, 470, 565), anh("con_vat.png", 55, 165, 440, 470),
                                     dat(khoi("Tranh ẩn: nhiều con vật lồng vào nhau", 17, 470, "#64748B", giua=True), 40, 660))))
    ev += the(530, 135, 710, 195, "TÌNH HUỐNG", XANH, [
        ("Hỏi: “Có bao nhiêu con vật xuất hiện trong hình vẽ?”", "Có bao nhiêu"),
        ("{b:An:} “Có 5 con vật xuất hiện trong hình vẽ.”", "Bạn An"),
        ("{b:Khoa:} “Có 6 con vật xuất hiện trong hình vẽ.”", "Bạn Khoa")])
    ev += the(530, 345, 710, 160, "HĐ1. SUY NGHĨ", NGOC, [
        ("a) Câu nào là câu khẳng định có thể xét đúng, sai?", "câu nào là câu khẳng định"),
        ("b) Câu nào không xác định được tính đúng sai?", "Câu nào không xác định")])
    ev += the(530, 520, 710, 180, "TRẢ LỜI", LUC, [
        ("Câu của An và Khoa là khẳng định, {g:đúng hoặc sai}.", "Câu trả lời là"),
        ("Câu hỏi thì {g:không đúng, không sai}.", "Còn câu hỏi")])
    return ev


def s3():
    ev = [("Phần một", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "1. Mệnh đề, mệnh đề chứa biến", NGOC))]
    ev += the(40, 135, 590, 280, "MỆNH ĐỀ", XANH, [
        ("Mệnh đề là câu khẳng định có tính {b:đúng} hoặc {b:sai}.", "Mệnh đề là"),
        ("• Mỗi mệnh đề phải hoặc đúng hoặc sai.", "Mỗi mệnh đề"),
        ("• Một mệnh đề {r:không thể vừa đúng vừa sai}.", "Một mệnh đề không thể")])
    ev += the(650, 135, 590, 280, "CHÚ Ý", CAM, [
        ("• Câu hỏi, câu cảm thán, câu cầu khiến thường {o:không phải} mệnh đề.", "Chú ý"),
        ("• Kí hiệu mệnh đề: P, Q, R, …", "Người ta kí hiệu"),
        ("• Mệnh đề liên quan đến toán học gọi là {o:mệnh đề toán học}.", "Mệnh đề liên quan")])
    ev += the(40, 430, 1200, 270, "MỆNH ĐỀ CHỨA BIẾN", NGOC, [
        ("Xét câu “n chia hết cho 2” (với n là số tự nhiên): chưa khẳng định được đúng hay sai.", "Bây giờ xét câu"),
        ("• Với n = 5: “5 chia hết cho 2” là mệnh đề {r:sai}.", "Với n bằng năm"),
        ("• Với n = 10: “10 chia hết cho 2” là mệnh đề {g:đúng}.", "Với n bằng mười"),
        ("Ta nói “n chia hết cho 2” là một {n:mệnh đề chứa biến}.", "Ta nói")])
    return ev


def s4():
    ev = [("Ví dụ một", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "Ví dụ 1. Câu nào là mệnh đề?", NGOC))]
    ev += the(40, 135, 1200, 100, "ĐỀ BÀI", XANH, [
        ("Trong các câu sau, câu nào là mệnh đề? Câu nào không phải là mệnh đề?", "trong các câu sau")], 24)
    ev += bang(40, 255, [560, 310, 330], ("Câu", "Là mệnh đề?", "Giải thích"), [
        (("a) Phương trình 3x² − 5x + 2 = 0 có nghiệm nguyên", "{r:Mệnh đề đúng}", "Có nghiệm x = 1"), "Câu a", "Đây là mệnh đề đúng"),
        (("b) 5 < 7 − 3", "{r:Mệnh đề sai}", "7 − 3 = 4 < 5"), "Câu b", "Đây là mệnh đề sai"),
        (("c) Có bao nhiêu dấu hiệu nhận biết hai tam giác đồng dạng?", "{r:Không phải mệnh đề}", "Là câu hỏi"), "Câu c", "Đây là câu hỏi"),
        (("d) Đấy là cách xử lí khôn ngoan!", "{r:Không phải mệnh đề}", "Là câu cảm thán"), "Câu d", "Đây là câu cảm thán")], XANH)
    return ev


def s5():
    ev = [("Luyện tập một", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "Luyện tập 1 và câu hỏi về mệnh đề chứa biến", NGOC))]
    ev += bang(40, 135, [600, 220, 200, 180], ("Câu", "Không phải mệnh đề", "Mệnh đề đúng", "Mệnh đề sai"), [
        (("13 là số nguyên tố.", " ", "{r:✕}", " "), "Mười ba", "đây là mệnh đề đúng"),
        (("Tổng độ dài hai cạnh bất kì của một tam giác nhỏ hơn độ dài cạnh còn lại.", " ", " ", "{r:✕}"), "Tổng độ dài", "đây là mệnh đề sai"),
        (("Bạn đã làm bài tập chưa?", "{r:✕}", " ", " "), "Bạn đã làm", "Không phải mệnh đề"),
        (("Thời tiết hôm nay thật đẹp!", "{r:✕}", " ", " "), "Thời tiết", "Cũng không phải")], NGOC, 22)
    ev += the(40, 490, 590, 210, "CÂU HỎI", XANH, [
        ("Xét câu “x > 5”. Tìm hai giá trị thực của x để được một mệnh đề đúng và một mệnh đề sai.", "Câu hỏi thêm")])
    ev += the(650, 490, 590, 210, "TRẢ LỜI", LUC, [
        ("• x = 7: “7 > 5” là mệnh đề {g:đúng}.", "Chẳng hạn"),
        ("• x = 2: “2 > 5” là mệnh đề {r:sai}.", "Còn x bằng hai")])
    return ev


def s6():
    ev = [("Phần hai", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "2. Mệnh đề phủ định", NGOC))]
    ev.append(("Quan sát", Group(hop(810, 135, 430, 565), anh("bien_bao.png", 820, 200, 410, 420),
                                 dat(khoi("Biển báo giao thông", 18, 430, "#64748B", giua=True), 810, 650))))
    ev += the(40, 135, 750, 255, "HĐ2. BIỂN BÁO", XANH, [
        ("{b:Khoa:} “Đây là biển báo đường dành cho người đi bộ.”", "Khoa nói"),
        ("An không đồng ý với Khoa. Hãy phát biểu ý kiến của An.", "An không đồng ý"),
        ("{b:An:} “Đây {r:không phải} là biển báo đường dành cho người đi bộ.”", "Ý kiến của An")])
    ev += the(40, 405, 750, 295, "GHI NHỚ", CAM, [
        ("• Để phủ định P, thêm (hoặc bớt) từ “không”, “không phải” vào trước vị ngữ. Kí hiệu: P\u0305.", "Ghi nhớ"),
        ("• P và P\u0305 là hai phát biểu {o:trái ngược nhau}.", "là hai phát biểu trái"),
        ("• P đúng thì P\u0305 sai; P sai thì P\u0305 đúng.", "P đúng thì")])
    return ev


def s7():
    ev = [("Ví dụ hai", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "Ví dụ 2 và Luyện tập 2: Phủ định một mệnh đề", NGOC))]
    ev += the(40, 135, 590, 260, "VÍ DỤ 2", XANH, [
        ("Phát biểu mệnh đề phủ định:", "Ví dụ hai"),
        ("P: “17 là số chính phương”;", "P: mười bảy"),
        ("Q: “Hình hộp không phải là hình lăng trụ”.", "Q: hình hộp")])
    ev += the(40, 415, 590, 285, "LỜI GIẢI", LUC, [
        ("P\u0305: “17 {g:không phải} là số chính phương”.", "Phủ định của P là"),
        ("Q\u0305: “Hình hộp {g:là} hình lăng trụ”.", "Phủ định của Q là")])
    ev += the(650, 135, 590, 260, "LUYỆN TẬP 2", NGOC, [
        ("Phát biểu phủ định và xét tính đúng sai:", "Luyện tập hai"),
        ("P: “2 022 chia hết cho 5”;", "P: hai nghìn"),
        ("Q: “Bất phương trình 2x + 1 > 0 có nghiệm”.", "Q: bất phương trình")])
    a = LOI[6].index("Luyện tập hai")
    ev += the(650, 415, 590, 285, "LỜI GIẢI", LUC, [
        ("P\u0305: “2 022 không chia hết cho 5”: mệnh đề {g:đúng}.", ("Phủ định của P là", a)),
        ("Q\u0305: “Bất phương trình 2x + 1 > 0 vô nghiệm”: mệnh đề {r:sai}.", ("Phủ định của Q là", a))])
    return ev


def s8():
    ev = [("Phần ba", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "3. Mệnh đề kéo theo", NGOC))]
    A, B, C = P(920, 345), P(920, 175), P(1180, 345)
    tg = Polygon(A, B, C, color=XANH, stroke_width=4, fill_color="#DBEAFE", fill_opacity=1)
    goc = VMobject(color=DO, stroke_width=3).set_points_as_corners([P(920, 325), P(940, 325), P(940, 345)])
    ev.append(("Cho P", VGroup(hop(880, 135, 360, 255), tg, goc, nhan_diem("A", 902, 366),
                               nhan_diem("B", 902, 172), nhan_diem("C", 1204, 366))))
    ev += the(40, 135, 820, 255, "HĐ4. HÌNH THÀNH", XANH, [
        ("P: “Tam giác ABC là tam giác vuông tại A”;", "Cho P"),
        ("Q: “Tam giác ABC có AB² + AC² = BC²”.", "Q: tam giác"),
        ("Câu ghép: “{b:Nếu} tam giác ABC vuông tại A {b:thì} AB² + AC² = BC²”.", "Ghép lại")])
    ev += the(40, 405, 590, 295, "KHÁI NIỆM", NGOC, [
        ("Mệnh đề “Nếu P thì Q” gọi là {n:mệnh đề kéo theo}.", "Mệnh đề nếu P"),
        ("Kí hiệu: P ⇒ Q", "kí hiệu P suy ra Q")])
    ev += the(650, 405, 590, 295, "ĐIỀU KIỆN CẦN, ĐIỀU KIỆN ĐỦ", CAM, [
        ("Khi định lí P ⇒ Q đúng:", "Khi định lí"),
        ("• P là {o:giả thiết}, Q là {o:kết luận};", "P là giả thiết"),
        ("• P là {o:điều kiện đủ} để có Q;", "P là điều kiện đủ"),
        ("• Q là {o:điều kiện cần} để có P.", "Q là điều kiện cần")])
    return ev


def s9():
    ev = [("Ví dụ ba", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "Ví dụ 3. Phát biểu mệnh đề kéo theo", NGOC))]
    tam, R = (1040, 440), 165

    def tren(do):
        return (tam[0] + R * np.cos(do * DEGREES), tam[1] - R * np.sin(do * DEGREES))

    dinh = [("A", tren(147)), ("B", tren(75)), ("C", tren(-22)), ("D", tren(202))]
    tron = DashedVMobject(Circle(radius=D(R), color="#94A3B8", stroke_width=3).move_to(P(*tam)), num_dashes=50)
    tg = Polygon(*[P(*q) for _, q in dinh], color=NGOC, stroke_width=4, fill_color="#CCFBF1", fill_opacity=1)
    hinh = VGroup(hop(830, 135, 410, 565), tron, tg)
    for ten, (x, y) in dinh:
        hinh.add(Dot(P(x, y), radius=D(6), color=DO),
                 nhan_diem(ten, x + (x - tam[0]) * 0.14, y + (y - tam[1]) * 0.14))
    ev.append(("Cho tứ giác", hinh))
    ev += the(40, 135, 770, 290, "ĐỀ BÀI", XANH, [
        ("Cho tứ giác ABCD, xét hai câu:", "Cho tứ giác"),
        ("P: “Tứ giác ABCD có tổng số đo hai góc đối diện bằng 180°”;", "P: tứ giác"),
        ("Q: “ABCD là tứ giác nội tiếp đường tròn”.", "Q: A B C D"),
        ("Phát biểu P ⇒ Q và cho biết tính đúng sai.", "Mệnh đề P suy ra Q")])
    ev += the(40, 440, 770, 260, "LỜI GIẢI", LUC, [
        ("P ⇒ Q: “{g:Nếu} tứ giác ABCD có tổng số đo hai góc đối diện bằng 180° {g:thì} ABCD là tứ giác nội tiếp đường tròn”.", "nếu tứ giác"),
        ("Đây là mệnh đề {g:đúng}.", "Đây là mệnh đề đúng")])
    return ev


def s10():
    ev = [("Mệnh đề đảo", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "Mệnh đề đảo", NGOC))]
    ev += the(40, 135, 590, 355, "HĐ5", XANH, [
        ("P: “ax² + bx + c = 0 có hai nghiệm phân biệt”;", "P: phương trình"),
        ("Q: “Δ = b² − 4ac > 0” (phương trình bậc hai).", "Q: đen ta"),
        ("P ⇒ Q: “Nếu phương trình có hai nghiệm phân biệt thì Δ > 0”.", "P suy ra Q:"),
        ("Q ⇒ P: “Nếu Δ > 0 thì phương trình có hai nghiệm phân biệt”.", "Q suy ra P:")], 24)
    ev += the(650, 135, 590, 355, "KHÁI NIỆM", NGOC, [
        ("Mệnh đề Q ⇒ P gọi là {n:mệnh đề đảo} của mệnh đề P ⇒ Q.", "Mệnh đề Q suy ra P gọi"),
        ("{r:Nhận xét:} Mệnh đề đảo của một mệnh đề đúng {n:không nhất thiết} là đúng.", "không nhất thiết")])
    ev += the(40, 505, 590, 195, "VÍ DỤ 4", XANH, [
        ("Phát biểu mệnh đề đảo của: “Nếu tam giác ABC đều thì tam giác ABC cân” và xét tính đúng sai.", "Ví dụ bốn")], 24)
    ev += the(650, 505, 590, 195, "LỜI GIẢI", LUC, [
        ("Mệnh đề đảo: “Nếu tam giác ABC cân thì tam giác ABC đều”.", "Mệnh đề đảo là"),
        ("Mệnh đề đảo này {r:sai}.", "Mệnh đề đảo này sai")], 24)
    return ev


def s11():
    ev = [("Luyện tập ba", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "Luyện tập 3. Định lí và mệnh đề đảo", NGOC))]
    ev += the(40, 135, 1200, 210, "ĐỀ BÀI", NGOC, [
        ("Cho P: “a và b chia hết cho c”; Q: “a + b chia hết cho c”.", "Cho P"),
        ("a) Phát biểu định lí P ⇒ Q; nêu giả thiết, kết luận; phát biểu dạng điều kiện cần, điều kiện đủ.\nb) Phát biểu mệnh đề đảo của P ⇒ Q và xét tính đúng sai.", "Câu a.")], 24)
    ev += the(40, 360, 590, 340, "LỜI GIẢI CÂU a", LUC, [
        ("“Nếu a và b chia hết cho c thì a + b chia hết cho c”.", "Định lí P suy ra Q:"),
        ("• “a và b chia hết cho c” là {g:điều kiện đủ} để a + b chia hết cho c.", "Điều kiện đủ:"),
        ("• “a + b chia hết cho c” là {g:điều kiện cần} để a và b chia hết cho c.", "Điều kiện cần:")])
    ev += the(650, 360, 590, 340, "LỜI GIẢI CÂU b", LUC, [
        ("“Nếu a + b chia hết cho c thì a và b chia hết cho c”.", "Mệnh đề đảo:"),
        ("Mệnh đề {r:sai}.", "Mệnh đề này sai"),
        ("Chẳng hạn a = 1, b = 2, c = 3: a + b = 3 chia hết cho 3 nhưng 1 và 2 không chia hết cho 3.", "Chẳng hạn")])
    return ev


def s12():
    ev = [("Phần bốn", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "4. Mệnh đề tương đương", NGOC))]
    ev += the(40, 135, 590, 230, "HĐ6", XANH, [
        ("“Một số tự nhiên chia hết cho 5 nếu số đó có chữ số tận cùng bằng 0 hoặc 5 và ngược lại”", "Một số tự nhiên"),
        ("là mệnh đề {b:đúng}.", "Đây là mệnh đề đúng")])
    ev += the(650, 135, 590, 230, "KHÁI NIỆM", NGOC, [
        ("“P {n:nếu và chỉ nếu} Q” là {n:mệnh đề tương đương}, kí hiệu P ⇔ Q.", "Mệnh đề P nếu"),
        ("Nếu P ⇒ Q và Q ⇒ P đều đúng thì P ⇔ Q đúng.", "Nếu P suy ra Q"),
        ("Ta nói P là {n:điều kiện cần và đủ} để có Q.", "Ta nói P")])
    ev += the(40, 380, 590, 220, "VÍ DỤ 5", XANH, [
        ("P: “Tứ giác ABCD là hình vuông”;", "P: tứ giác"),
        ("Q: “ABCD là hình chữ nhật có hai đường chéo vuông góc”.", "Q: A B C D"),
        ("Phát biểu P ⇔ Q.", "Ta phát biểu")])
    ev += the(650, 380, 590, 220, "LỜI GIẢI", LUC, [
        ("“Tứ giác ABCD là hình vuông {g:khi và chỉ khi} ABCD là hình chữ nhật có hai đường chéo vuông góc với nhau”.", "tứ giác A B C D là hình vuông khi"),
        ("Mệnh đề {g:đúng} vì P ⇒ Q và Q ⇒ P đều đúng.", "Mệnh đề này đúng")])
    ev += the(40, 615, 1200, 90, "LUYỆN TẬP 4", CAM, [
        ("n chia hết cho 2 {o:khi và chỉ khi} n có chữ số tận cùng là một trong các số 0; 2; 4; 6; 8.", "Luyện tập bốn")], 23)
    return ev


def s13():
    ev = [("Phần năm", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "5. Mệnh đề có chứa kí hiệu ∀, ∃", NGOC))]
    ev += the(40, 135, 590, 280, "KÍ HIỆU “VỚI MỌI”", XANH, [
        ("“Mọi số thực đều có bình phương không âm”", "Câu: mọi số thực"),
        ("P: ∀x ∈ ℝ, x² ≥ 0", "Ta viết"),
        ("Mệnh đề {b:đúng}.", "Mệnh đề này đúng")])
    ev += the(650, 135, 590, 280, "KÍ HIỆU “TỒN TẠI”", NGOC, [
        ("“Có một số hữu tỉ mà bình phương của nó bằng 2”", "Câu: có một"),
        ("Q: ∃x ∈ ℚ, x² = 2", "Ta viết: tồn tại"),
        ("Mệnh đề {r:sai} vì x² = 2 chỉ khi x = ±√2, là các số vô tỉ.", "Mệnh đề này sai")])
    ev += the(40, 430, 590, 270, "LUYỆN TẬP 5", TIM, [
        ("Phát biểu bằng lời và xét tính đúng sai:", "Luyện tập năm"),
        ("∀x ∈ ℝ, x² + 1 ≤ 0", "với mọi x thuộc tập số thực, x bình phương cộng")])
    a = LOI[12].index("Phát biểu bằng lời")
    ev += the(650, 430, 590, 270, "LỜI GIẢI", LUC, [
        ("“Mọi số thực đều có bình phương cộng với 1 nhỏ hơn hoặc bằng 0”.", ("Phát biểu bằng lời", a)),
        ("Mệnh đề {r:sai}, vì x = 0 thì 0² + 1 = 1 > 0.", ("Mệnh đề này sai", a))])
    return ev


def s14():
    ev = [("Phủ định mệnh đề", tieu_de("HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC", "Phủ định mệnh đề chứa kí hiệu ∀, ∃", NGOC))]
    ev += the(40, 135, 590, 135, "PHỦ ĐỊNH “VỚI MỌI”", XANH, [
        ("P: ∀x ∈ X, P(x)", "Phủ định của mệnh đề: với"),
        ("P\u0305: ∃x ∈ X, không P(x)", "là: tồn tại")], 24)
    ev += the(650, 135, 590, 135, "PHỦ ĐỊNH “TỒN TẠI”", NGOC, [
        ("Q: ∃x ∈ X, Q(x)", "Phủ định của mệnh đề: tồn"),
        ("Q\u0305: ∀x ∈ X, không Q(x)", "là: với mọi x thuộc X, không Q")], 24)
    ev += the(40, 285, 590, 195, "VÍ DỤ 6", XANH, [
        ("Viết phủ định và xét tính đúng sai của:", "Ví dụ sáu"),
        ("P: ∃x ∈ ℝ, x² + 1 = 0", "P: tồn tại số thực")])
    ev += the(650, 285, 590, 195, "LỜI GIẢI", LUC, [
        ("P\u0305: ∀x ∈ ℝ, x² + 1 ≠ 0", "Phủ định của P là"),
        ("“Mọi số thực đều có bình phương cộng với 1 khác 0”: mệnh đề {g:đúng}.", "Đây là mệnh đề đúng")], 24)
    ev += the(40, 495, 590, 205, "LUYỆN TẬP 6", TIM, [
        ("Nam: “Mọi số thực đều có bình phương khác 1”.", "Nam nói"),
        ("Mai: “Có một số thực mà bình phương của nó bằng 1”. Ai đúng?", "Mai nói")], 24)
    ev += the(650, 495, 590, 205, "LỜI GIẢI", LUC, [
        ("Nam: ∀x ∈ ℝ, x² ≠ 1 ({r:sai}, vì 1² = 1).", "Nam sai"),
        ("Mai: ∃x ∈ ℝ, x² = 1 ({g:đúng}).", "Mai đúng")])
    return ev


def s15():
    ev = [("Bây giờ ta", tieu_de("HOẠT ĐỘNG 3: LUYỆN TẬP", "Bài tập 1.1 và 1.2 (SGK trang 11)", LUC))]
    ev += bang(40, 132, [820, 380], ("Bài 1.1. Câu nào là mệnh đề?", "Đáp án"), [
        (("a) Trung Quốc là nước đông dân nhất thế giới.", "{r:Là mệnh đề}"), "Bài một chấm một", "là mệnh đề. Câu b"),
        (("b) Bạn học trường nào?", "{r:Không là mệnh đề}"), "Câu b, c và d", "không là mệnh đề"),
        (("c) Không được làm việc riêng trong giờ học.", "{r:Không là mệnh đề}"), "Câu b, c và d", "không là mệnh đề"),
        (("d) Tôi sẽ sút bóng trúng xà ngang.", "{r:Không là mệnh đề}"), "Câu b, c và d", "không là mệnh đề")], XANH, 22)
    a = LOI[14].index("Bài một chấm hai")
    ev += bang(40, 420, [640, 560], ("Bài 1.2. Xác định tính đúng sai", "Đáp án"), [
        (("a) π < 10/3", "{r:Đúng (π ≈ 3,14; 10/3 ≈ 3,33)}"), ("Câu a", a), ("đúng, vì pi", a)),
        (("b) Phương trình 3x + 7 = 0 có nghiệm", "{r:Đúng (x = −7/3)}"), ("Câu b", a), ("đúng, nghiệm", a)),
        (("c) Có ít nhất một số cộng với chính nó bằng 0", "{r:Đúng (số 0)}"), ("Câu c", a), ("đúng, đó là", a)),
        (("d) 2 022 là hợp số", "{r:Đúng (chia hết cho 2)}"), ("Câu d", a), ("đúng, vì nó", a))], LUC, 22)
    return ev


def s16():
    ev = [("Bài một chấm ba", tieu_de("HOẠT ĐỘNG 3: LUYỆN TẬP", "Bài tập 1.3, 1.4 và 1.5 (SGK trang 11)", LUC))]
    ev += the(40, 135, 390, 285, "BÀI 1.3", XANH, [
        ("P: “Tam giác ABC vuông”;", "P: tam giác"),
        ("Q: “Tam giác ABC có một góc bằng tổng hai góc còn lại”.", "Q: tam giác"),
        ("Phát biểu P ⇔ Q.", "P tương đương Q:")], 23)
    ev += the(40, 435, 390, 265, "GIẢI", LUC, [
        ("“Tam giác ABC vuông khi và chỉ khi có một góc bằng tổng hai góc còn lại”.", "tam giác A B C vuông khi"),
        ("Mệnh đề {g:đúng}.", "Mệnh đề đúng")], 23)
    ev += the(445, 135, 390, 285, "BÀI 1.4", NGOC, [
        ("Phát biểu mệnh đề đảo:", "Bài một chấm bốn"),
        ("P: “Nếu n tận cùng là 5 thì n chia hết cho 5”.", "Đảo của P"),
        ("Q: “Nếu ABCD là hình chữ nhật thì có hai đường chéo bằng nhau”.", "Đảo của P")], 23)
    ev += the(445, 435, 390, 265, "GIẢI", LUC, [
        ("• “Nếu n chia hết cho 5 thì n tận cùng là 5”: {r:sai} (n = 10).", "nếu n chia hết"),
        ("• “Nếu ABCD có hai đường chéo bằng nhau thì là hình chữ nhật”: {r:sai} (hình thang cân).", "Đảo của Q")], 22)
    ev += the(850, 135, 390, 285, "BÀI 1.5", TIM, [
        ("P: “a² < b²”; Q: “0 < a < b”.", "Bài một chấm năm"),
        ("Phát biểu P ⇒ Q, mệnh đề đảo và xét tính đúng sai.", "Q: a lớn hơn")], 23)
    ev += the(850, 435, 390, 265, "GIẢI", LUC, [
        ("• “Nếu a² < b² thì 0 < a < b”: {r:sai} (a = 1, b = −2).", "Mệnh đề P suy ra Q sai"),
        ("• “Nếu 0 < a < b thì a² < b²”: {g:đúng}.", "Mệnh đề đảo Q suy ra P đúng")], 23)
    return ev


def s17():
    ev = [("Bài một chấm sáu", tieu_de("HOẠT ĐỘNG 3: LUYỆN TẬP", "Bài tập 1.6 và 1.7 (SGK trang 11)", LUC))]
    ev += the(40, 135, 590, 270, "BÀI 1.6", XANH, [
        ("Xét tính đúng sai và tìm phủ định của:", "Bài một chấm sáu"),
        ("Q: “∃n ∈ ℕ, n chia hết cho n + 1”.", "Q: tồn tại")])
    ev += the(40, 420, 590, 280, "LỜI GIẢI", LUC, [
        ("Mệnh đề Q {g:đúng} vì với n = 0 thì 0 chia hết cho 1.", "Mệnh đề Q đúng"),
        ("Q\u0305: “∀n ∈ ℕ, n không chia hết cho n + 1”.", "Phủ định của Q")])
    ev += the(650, 135, 590, 270, "BÀI 1.7", NGOC, [
        ("Dùng kí hiệu ∀, ∃ để viết:", "Bài một chấm bảy"),
        ("P: “Mọi số tự nhiên đều có bình phương lớn hơn hoặc bằng chính nó”;", "P: mọi số"),
        ("Q: “Có một số thực cộng với chính nó bằng 0”.", "P: mọi số")])
    ev += the(650, 420, 590, 280, "LỜI GIẢI", LUC, [
        ("P: ∀n ∈ ℕ, n² ≥ n", "Ta viết: với mọi"),
        ("Q: ∃x ∈ ℝ, x + x = 0", "Ta viết: tồn tại")])
    return ev


def s18():
    ev = [("Trắc nghiệm", tieu_de("TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))]
    for cau, y, mau, de, lua, dung, giai, cum_de, cum_lua, cum_dung, cum_giai in [
            ("Câu 1.", 132, XANH, "Mệnh đề phủ định của “∀x ∈ ℝ, x² − x + 1 > 0” là",
             ["∀x ∈ ℝ, x² − x + 1 ≤ 0", "∃x ∈ ℝ, x² − x + 1 ≤ 0", "∃x ∈ ℝ, x² − x + 1 < 0", "∃x ∈ ℝ, x² − x + 1 > 0"], 1,
             "{g:Giải.} Phủ định của ∀ là ∃; phủ định của “ > ” là “ ≤ ”.",
             "Câu một", "Các em hãy tạm dừng", "Đáp án đúng là B", "Phủ định của với mọi"),
            ("Câu 2.", 425, NGOC, "Cho định lí P ⇒ Q. Phát biểu nào sau đây đúng?",
             ["P là điều kiện cần để có Q", "Q là điều kiện đủ để có P", "P là điều kiện đủ để có Q",
              "P là điều kiện cần và đủ để có Q"], 2,
             "{g:Giải.} Giả thiết là điều kiện đủ, kết luận là điều kiện cần.",
             "Câu hai", "Các em hãy suy nghĩ", "Đáp án đúng là C", "Giả thiết là")]:
        ev.append((cum_de, VGroup(hop(40, y, 1200, 46, mau, NEN[mau]),
                                  dat(khoi(f"{{b:{cau}}} {de}", 22, 1180), 58, y + 8))))
        o = VGroup()
        vi_tri = [(60, y + 58), (650, y + 58), (60, y + 118), (650, y + 118)]
        for i, (s, (x, yy)) in enumerate(zip(lua, vi_tri)):
            o.add(hop(x, yy, 570, 48), Dot(P(x + 26, yy + 24), radius=D(15), color=mau),
                  Text("ABCD"[i], font=FONT, font_size=96, weight=BOLD, color=WHITE).scale(17 / 96).move_to(P(x + 26, yy + 24)),
                  dat(khoi(s, 22, 520), x + 54, yy + 8))
        ev.append((cum_lua, o))
        x, yy = vi_tri[dung]
        ev.append((cum_dung, VGroup(hop(x, yy, 570, 48, LUC, "#6EE7B7", day=4),
                                    Dot(P(x + 26, yy + 24), radius=D(15), color=LUC),
                                    Text("✓", font=FONT, font_size=96, weight=BOLD, color=WHITE).scale(20 / 96).move_to(P(x + 26, yy + 24)),
                                    dat(khoi(lua[dung], 22, 520), x + 54, yy + 8))))
        ev.append((cum_giai, VGroup(hop(40, y + 180, 1200, 46, LUC, NEN[LUC]),
                                    dat(khoi(giai, 21, 1180), 58, y + 188))))
    return ev


def s19():
    ev = [("Vận dụng", tieu_de("HOẠT ĐỘNG 4: VẬN DỤNG", "Vận dụng và Em có biết?", CAM))]
    ev += the(40, 135, 590, 275, "VẬN DỤNG", CAM, [
        ("Q: “Châu Á là châu lục có diện tích lớn nhất trên thế giới”.", "Q: châu Á"),
        ("Phát biểu Q\u0305 và xét tính đúng sai của Q, Q\u0305.", "Phủ định của Q là")])
    ev += the(40, 425, 590, 275, "LỜI GIẢI", LUC, [
        ("Q\u0305: “Châu Á {g:không phải} là châu lục có diện tích lớn nhất trên thế giới”.", "châu Á không phải"),
        ("Q {g:đúng}, Q\u0305 {r:sai}.", "Q đúng, còn")])
    ev += the(650, 135, 590, 275, "EM CÓ BIẾT?", TIM, [
        ("Lôgic mệnh đề lần đầu được nhà triết học Hy Lạp {t:Aristotle} phát triển có hệ thống hơn 2 300 năm trước,", "Em có biết"),
        ("và được nhà toán học Anh {t:George Boole} thảo luận năm 1854 trong “The Laws of Thought”.", "và được nhà toán học")], 23)
    ev.append(("Aristotle", Group(hop(650, 425, 590, 275), anh("aristotle_boole.png", 665, 435, 560, 255))))
    return ev


def s20():
    ev = [("Tổng kết", tieu_de("TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    giua = VGroup(hop(540, 390, 200, 50, "#0F172A", "#0F172A"),
                  dat(khoi("MỆNH ĐỀ", 23, 200, WHITE, True, True), 540, 397))
    ev.append(("Tổng kết", giua))
    nhanh = [("MỆNH ĐỀ", XANH, ["• Câu khẳng định {b:đúng} hoặc {b:sai}.", "• Không vừa đúng vừa sai."], "Mệnh đề là câu"),
             ("PHỦ ĐỊNH", NGOC, ["• Kí hiệu P\u0305.", "• P và P\u0305 trái ngược nhau."], "Mệnh đề phủ định"),
             ("KÉO THEO", CAM, ["• “Nếu P thì Q”: P ⇒ Q.", "• P: đk đủ; Q: đk cần."], "Mệnh đề kéo theo"),
             ("MỆNH ĐỀ ĐẢO", TIM, ["• Đảo của P ⇒ Q là Q ⇒ P.", "• Không nhất thiết đúng."], "Mệnh đề đảo"),
             ("TƯƠNG ĐƯƠNG", NGOC, ["• P ⇔ Q: “P khi và chỉ khi Q”.", "• Điều kiện cần và đủ."], "Mệnh đề tương đương"),
             ("KÍ HIỆU ∀, ∃", DO, ["• Phủ định ∀ là ∃.", "• Phủ định ∃ là ∀."], "Phủ định của với mọi")]
    for i, (ten, mau, dong, cum) in enumerate(nhanh):
        x, tren = 40 + (i % 3) * 405, i < 3
        y = 135 if tren else 475
        cac = the(x, y, 390, 210 if tren else 225, ten, mau, [(s, cum) for s in dong], 23)
        mui = Arrow(P(640 + (i % 3 - 1) * 70, 390 if tren else 440), P(x + 195, 345 if tren else 475),
                    buff=0, color=mau, stroke_width=4, max_tip_length_to_length_ratio=0.12)
        ev.append((cum, VGroup(mui, *[m for _, m in cac])))
    return ev


def s21():
    ev = [("Dặn dò", tieu_de(None, None, XANH))]
    ev += the(140, 135, 1000, 320, "DẶN DÒ VỀ NHÀ", CAM, [
        ("1. Học thuộc các khái niệm: mệnh đề, phủ định, kéo theo, đảo, tương đương.", "Một:"),
        ("2. Hoàn thành các bài tập 1.1 đến 1.7 (SGK trang 11).", "Hai:"),
        ("3. Tìm 3 định lí Hình học đã học, phát biểu dưới dạng điều kiện cần, điều kiện đủ.", "Ba:"),
        ("{o:Chuẩn bị bài sau:} Bài 2. Tập hợp và các phép toán trên tập hợp.", "Chuẩn bị")], 27)
    ev.append(("Cảm ơn", VGroup(hop(140, 475, 1000, 130, XANH), dat(khoi("CẢM ƠN CÁC EM ĐÃ CHÚ Ý LẮNG NGHE!", 32, 980, XANH, True, True), 150, 495),
                                dat(khoi("Chúc các em học tốt môn Toán 10!", 23, 980, MUC, False, True), 150, 555))))
    ev.append(("Hãy theo dõi", dat(khoi("Theo dõi kênh Thầy Khánh Nguyên", 28, 1000, CAM, True, True), 140, 640)))
    return ev


SLIDE = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def vi_tri(van, cum):
    """Vị trí ký tự của cụm từ trong đoạn lời đọc (không phân biệt hoa thường)."""
    tu = 0
    if isinstance(cum, tuple):
        cum, tu = cum
    i = van.lower().find(cum.lower(), tu)
    if i < 0:
        raise ValueError(f"Không thấy cụm '{cum}' trong đoạn: {van[:60]}")
    return i


class MenhDe(Scene):
    def cho_toi(self, giay):
        con = giay - self.time
        if con > 1 / config.frame_rate:
            self.wait(con)

    def construct(self):
        logo = ImageMobject("logo/logo_thay_khanh.png").scale_to_fit_height(D(72)).move_to(P(1185, 58))
        ten = Text("Thầy Khánh Nguyên", font=FONT, font_size=96, color=XANH).scale(14 / 96).move_to(P(1185, 108))
        logo_nhom = Group(logo, ten)
        self.add(logo_nhom)
        moc_khung = []
        chon = [int(x) for x in os.environ.get("SLIDE", "").split(",") if x]
        for so, tao in enumerate(SLIDE, 1):
            if chon and so not in chon:
                continue
            van, tt = LOI[so - 1], MOC[so - 1]
            ev = sorted(((vi_tri(van, c), k, m) for k, (c, m) in enumerate(tao())), key=lambda e: e[:2])
            t0 = self.time
            self.add_sound(f"{THU_MUC}/{so:02d}.wav")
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
            self.cho_toi(t0 + tt["dai"] + 0.8)
            moc_khung.append(round(self.time, 2))
            Path("khung.json").write_text(json.dumps(moc_khung))
            cu = [m for m in self.mobjects if m is not logo_nhom]
            self.play(*[FadeOut(m) for m in cu], run_time=0.4)
