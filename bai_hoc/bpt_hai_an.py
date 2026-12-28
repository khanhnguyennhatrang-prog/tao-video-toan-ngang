"""Bài 3 Bất phương trình bậc nhất hai ẩn (Toán 10 KNTT), 14 slide, chia hai video."""

from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 3: Bất phương trình bậc nhất hai ẩn",
        chan="Bài giảng điện tử Toán 10  •  Chương II: Bất phương trình bậc nhất hai ẩn",
        so_trang=14, hinh="hinh_bpt")

H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
XANH_NHAT, VANG_NHAT = "#BAE6FD", "#FEF3C7"


# ---------- Hình toạ độ ----------
def cat(da_giac, a, b, c):
    """Phần của đa giác thoả a*x + b*y <= c."""
    ra = []
    for p, q in zip(da_giac, da_giac[1:] + da_giac[:1]):
        fp, fq = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if fp <= 0:
            ra.append(p)
        if fp * fq < 0:
            t = fp / (fp - fq)
            ra.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return ra


def mp(o, xlim, ylim, mien=(), duong=None, dut=False, xt=(), yt=(), diem=(), gach=True, mau_mien=()):
    """Mặt phẳng toạ độ trong ô o (pt). mien: các (a, b, c) giữ a x + b y <= c; phần còn lại bị gạch.

    duong = (a, b, c) là đường a x + b y = c. diem = [(x, y, tên, dx, dy)].
    """
    x, y, w, h = pt(*o)
    g = VGroup(hop(x, y, w, h))
    x, y, w, h = x + 10, y + 10, w - 20, h - 20

    def Q(u, v):
        return P(x + (u - xlim[0]) / (xlim[1] - xlim[0]) * w, y + h - (v - ylim[0]) / (ylim[1] - ylim[0]) * h)

    o_ = [(xlim[0], ylim[0]), (xlim[1], ylim[0]), (xlim[1], ylim[1]), (xlim[0], ylim[1])]

    def to(dg, mau):
        return Polygon(*[Q(*p) for p in dg], stroke_width=0, fill_color=mau, fill_opacity=1)

    if gach:
        g.add(to(o_, "#E2E8F0"))
        k = 12
        while k < w + h:
            a = (x + min(k, w), y + max(0, k - w))
            b = (x + max(0, k - h), y + min(k, h))
            g.add(Line(P(*a), P(*b), color="#94A3B8", stroke_width=1))
            k += 12
        dg = o_
        for a, b, c in mien:
            dg = cat(dg, a, b, c)
        if mien:
            g.add(to(dg, XANH_NHAT))
    for a, b, c, mau in mau_mien:
        g.add(to(cat(o_, a, b, c), mau))
    g.add(Arrow(Q(xlim[0], 0), Q(xlim[1], 0), buff=0, color=MUC, stroke_width=2, tip_length=0.1),
          Arrow(Q(0, ylim[0]), Q(0, ylim[1]), buff=0, color=MUC, stroke_width=2, tip_length=0.1))

    def ghi(s, u, v, dx=0, dy=0, mau=MUC, co=15):
        p = Q(u, v)
        t = chu(s, 0, 0, co, mau, nghieng=True).move_to(p + RIGHT * D(dx) + DOWN * D(dy))
        return VGroup(t)

    g.add(ghi("x", xlim[1], 0, -10, 14), ghi("y", 0, ylim[1], 16, 8), ghi("O", 0, 0, -13, 14))
    for u, s in xt:
        g.add(Line(Q(u, 0) + UP * D(4), Q(u, 0) - UP * D(4), color=MUC, stroke_width=2), ghi(s, u, 0, 0, 16))
    for v, s in yt:
        g.add(Line(Q(0, v) + LEFT * D(4), Q(0, v) - LEFT * D(4), color=MUC, stroke_width=2), ghi(s, 0, v, -22, 0))
    if duong:
        a, b, c = duong
        dg = cat(cat(o_, a, b, c), -a, -b, -c + 1e-9 * (abs(c) + 1))
        dau, cuoi = min(dg), max(dg)
        net = DashedLine if dut else Line
        g.add(net(Q(*dau), Q(*cuoi), color=DO, stroke_width=3.5))
    for u, v, s, dx, dy in diem:
        g.add(Dot(Q(u, v), radius=0.05, color=DO if gach else XANH))
        if s:
            g.add(ghi(s, u, v, dx, dy, co=17))
    return g


# ---------- 14 slide ----------
def s1():
    ev = []
    nen = VGroup(Circle(radius=D(345), stroke_width=0, fill_color="#DBEAFE", fill_opacity=0.6).move_to(P(1225, 140)),
                 Rectangle(width=D(27), height=D(720), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(13, 360)),
                 Rectangle(width=D(9), height=D(720), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(31, 360)))
    ev.append((0, "Chào các em", nen))
    ev.append((0, "Chương hai", VGroup(hop(91, 62, 500, 62, NGOC, NGOC, 14),
                                    dat(khoi("CHƯƠNG II: BẤT PHƯƠNG TRÌNH VÀ HỆ\nBẤT PHƯƠNG TRÌNH BẬC NHẤT HAI ẨN", 14, 480, WHITE, True), 104, 71))))
    ev.append((0, "Bài ba", VGroup(dat(khoi("BÀI 3", 34, 300, CAM, True), 91, 140),
                                  dat(khoi("BẤT PHƯƠNG TRÌNH\nBẬC NHẤT HAI ẨN", 42, 700, XANH, True), 91, 200))))
    ev.append((0, "môn Toán", VGroup(
        Rectangle(width=D(115), height=D(5), stroke_width=0, fill_color=VANG, fill_opacity=1).move_to(P(148, 415)),
        dat(khoi("Môn Toán 10 – Bộ sách Kết nối tri thức với cuộc sống", 18, 700, MUC, True), 91, 428),
        dat(khoi("Nguồn: SGK Toán 10 Tập 1, trang 22 – 25", 17, 690, XAM), 91, 466))))
    ev.append((0, "môn Toán", mp((590, 65, 324, 295), (-3, 5), (-3, 4), [(1, 2, 3)], (1, 2, 3))))
    for i, (s, mau, cum) in enumerate([
            ("Nhận biết bất phương trình bậc nhất hai ẩn.", XANH, "Mục tiêu một"),
            ("Kiểm tra một cặp số có là nghiệm hay không.", NGOC, "Mục tiêu hai"),
            ("Biểu diễn miền nghiệm trên mặt phẳng toạ độ.", CAM, "Mục tiêu ba"),
            ("Vận dụng vào bài toán thực tiễn.", LUC, "Mục tiêu bốn")]):
        ev += the((68 + i * 216.3, 392, 203, 108), f"MỤC TIÊU {i + 1}", mau, [(0, cum, s)], 20)
    return ev


def s2():
    ev = [(0, "Hoạt động một", khung(2, "HOẠT ĐỘNG 1: MỞ ĐẦU", "Rạp chiếu phim có phải bù lỗ không?", XANH))]
    ev += the((40, 94, 535, 272), "TÌNH HUỐNG", XANH, [
        (0, "Nhân ngày", "Nhân ngày Quốc tế Thiếu nhi 1-6, một rạp chiếu phim bán hai loại vé:"),
        (0, "Loại một", "• Loại 1 (trẻ từ 6 đến 13 tuổi): {b:50 000 đồng/vé};"),
        (0, "Loại hai", "• Loại 2 (người trên 13 tuổi): {b:100 000 đồng/vé}."),
        (0, "Để không", "Để không phải bù lỗ, tiền vé phải đạt tối thiểu {b:20 triệu đồng}.")])
    ev += the((40, 378, 535, 122), "CÂU HỎI", CAM, [
        (0, "Câu hỏi", "Số lượng vé bán được trong những trường hợp nào thì rạp {o:phải bù lỗ}?")])
    ev.append((0, "rạp chiếu phim bán", Group(khung_hinh((588, 94, 333, 272)), anh("rap.png", *pt(595, 100, 318, 232)),
                                              chu("Rạp chiếu phim", *pt(754, 350), 17, XAM))))
    ev += the((588, 378, 333, 122), "GỢI Ý", NGOC, [
        (0, "Gợi ý", "Gọi số vé mỗi loại là x, y rồi viết biểu thức tính tiền thu được.")])
    return ev


def s3():
    ev = [(0, "Phần một", khung(3, H2, "1. Bất phương trình bậc nhất hai ẩn", NGOC))]
    ev += the((40, 94, 434, 257), "HĐ1", XANH, [
        (0, "Hoạt động một", "Gọi x, y là số vé loại 1, loại 2 bán được."),
        (0, "Số tiền thu", "Số tiền thu được: 50x + 100y (nghìn đồng)."),
        (0, "Câu a", "a) Đạt tối thiểu 20 triệu: 50x + 100y ≥ 20 000."),
        (0, "Câu b", "b) Nhỏ hơn 20 triệu: 50x + 100y < 20 000.")])
    ev += the((486, 94, 434, 257), "KHÁI NIỆM", NGOC, [
        (0, "Khái niệm", "{n:Bất phương trình bậc nhất hai ẩn} x, y có dạng tổng quát:"),
        (0, "a x cộng b y nhỏ", "           ax + by ≤ c"),
        (0, "Ngoài ra", "(ax + by ≥ c, ax + by < c, ax + by > c)"),
        (0, "Trong đó", "trong đó a, b, c là các số thực đã cho, a và b không đồng thời bằng 0.")])
    ev += the((40, 364, 434, 137), "VÍ DỤ 1", TIM, [
        (1, "Ví dụ một", "Bất phương trình nào là bất phương trình bậc nhất hai ẩn?"),
        (1, "Thứ nhất", "     2x + 3y < 1;     2x² + 3y < 1"),
        (1, "Gợi ý", "{o:Gợi ý:} đối chiếu với dạng tổng quát, chú ý bậc của x, y.")])
    ev += the((486, 364, 434, 137), "LỜI GIẢI", LUC, [
        (2, "Lời giải", "• 2x + 3y < 1 {g:là} bất phương trình bậc nhất hai ẩn."),
        (2, ("Hai x bình", 0), "• 2x² + 3y < 1 {r:không phải} vì chứa x².")])
    return ev


def s4():
    ev = [(0, "Nghiệm của", khung(4, H2, "Nghiệm của bất phương trình bậc nhất hai ẩn", NGOC))]
    ev += the((40, 94, 881, 73), "KHÁI NIỆM", NGOC, [
        (0, "Cặp số", "Cặp số (x₀; y₀) gọi là một {n:nghiệm} của ax + by ≤ c nếu bất đẳng thức ax₀ + by₀ ≤ c đúng.")])
    ev += the((40, 179, 434, 154), "HĐ2", XANH, [
        (0, "Hoạt động hai", "(100; 100): 50·100 + 100·100 = 15 000 < 20 000:\nrạp {r:phải bù lỗ}."),
        (0, "một trăm năm mươi", "(150; 150): 50·150 + 100·150 = 22 500 > 20 000:\nrạp {b:không phải bù lỗ}.")])
    ev += the((486, 179, 434, 154), "VÍ DỤ 2", TIM, [
        (1, "Ví dụ hai", "Cho x + 2y > 5. Cặp số nào là nghiệm?"),
        (1, "Câu a", "a) (3; 4);   b) (0; −1)."),
        (1, "Gợi ý", "{o:Gợi ý:} thay vào vế trái rồi so sánh với 5."),
        (2, "Câu a", "a) 3 + 2·4 = 11 > 5: {t:là nghiệm}."),
        (2, "Câu b", "b) 0 + 2·(−1) = −2 < 5: {r:không là nghiệm}.")], 20)
    ev += the((40, 346, 434, 154), "LUYỆN TẬP 1", XANH, [
        (3, "Luyện tập một", "Cho bất phương trình x + 2y ≥ 0."),
        (3, "Câu a", "a) Chỉ ra ít nhất hai nghiệm."),
        (3, "Câu b", "b) Với y = 0, có bao nhiêu giá trị của x thoả mãn?"),
        (3, "Gợi ý", "{o:Gợi ý:} thử cặp số đơn giản; thay y = 0.")], 20)
    ev += the((486, 346, 434, 154), "LỜI GIẢI", LUC, [
        (4, "Lời giải", "a) Chẳng hạn (0; 1) và (2; 3)."),
        (4, "Câu b", "b) y = 0 thì x ≥ 0: có {g:vô số} giá trị của x."),
        (4, "Nhận xét", "{r:Nhận xét:} bất phương trình bậc nhất hai ẩn luôn có vô số nghiệm.")], 20)
    return ev


def s5():
    ev = [(0, "Phần hai", khung(5, H2, "2. Biểu diễn miền nghiệm: Khám phá", NGOC))]
    ev += the((40, 94, 521, 184), "HĐ3", XANH, [
        (0, "Hoạt động ba", "Đường thẳng d: 2x − y = 4 chia mặt phẳng toạ độ thành hai nửa mặt phẳng."),
        (0, "Câu a", "a) O(0; 0), A(−1; 3), B(−2; −2) có cùng nửa mặt phẳng bờ d không? Tính 2x − y rồi so sánh với 4."),
        (0, "Câu b", "b) Câu hỏi tương tự với C(3; 1), D(4; −1)."),
        (0, "Gợi ý", "{o:Gợi ý:} thay toạ độ từng điểm vào 2x − y.")], 19)
    tieu, hang = bang(53, 387, [170, 105, 105, 105, 105, 105], ("Điểm", "O", "A", "B", "C", "D"), [
        ("2x − y", "{r:0}", "{r:−5}", "{r:−2}", "{r:5}", "{r:9}"),
        ("So với 4", "{r:< 4}", "{r:< 4}", "{r:< 4}", "{r:> 4}", "{r:> 4}")], 19, 40)
    ev.append((0, "Gợi ý", VGroup(tieu, *[VGroup(*d[0]) for d in hang], *[o[0] for d in hang for o in d[1:]])))
    hinh = (573, 94, 347, 407)
    d = dict(o=hinh, xlim=(-3, 5), ylim=(-4.6, 4.4), gach=False, xt=[(-2, "−2"), (2, "2"), (4, "4")],
             yt=[(3, "3"), (-2, "−2"), (-4, "−4")], duong=(2, -1, 4))
    mau = [(2, -1, 4, "#DBEAFE"), (-2, 1, -4, VANG_NHAT)]
    ev.append((0, "Đường thẳng d", mp(mau_mien=mau, diem=[(0, 0, "", 0, 0), (-1, 3, "A", -14, -10),
        (-2, -2, "B", -14, 14), (3, 1, "C", 14, -10), (4, -1, "D", 14, 14)], **d)))
    for k, cum in enumerate(["Tại điểm O", "Tại A", "Tại B", "Tại C", "Tại D"], 1):
        ev.append((1, cum, VGroup(hang[0][k][1], hang[1][k][1])))
    ev += the((40, 402, 521, 98), "NHẬN XÉT", LUC, [
        (1, "Nhận xét", "Các điểm cùng nửa mặt phẳng bờ d cho giá trị 2x − y {g:cùng nhỏ hơn} hoặc {g:cùng lớn hơn} 4.")], 20)
    return ev


def s6():
    ev = [(0, "Miền nghiệm và", khung(6, H2, "Miền nghiệm và cách biểu diễn", NGOC))]
    ev += the((40, 94, 434, 138), "MIỀN NGHIỆM", XANH, [
        (0, "Tập hợp các", "Tập hợp các điểm có toạ độ là nghiệm của ax + by ≤ c gọi là {n:miền nghiệm} của bất phương trình đó.")])
    ev += the((486, 94, 434, 138), "TÍNH CHẤT", NGOC, [
        (0, "Tính chất", "Đường thẳng d: ax + by = c chia mặt phẳng thành hai nửa: một nửa thoả mãn ax + by > c, nửa còn lại thoả mãn ax + by < c (không kể bờ d).")], 20)
    ev += the((40, 244, 273, 147), "BƯỚC 1", XANH, [
        (0, "Bước một", "Vẽ đường thẳng d: ax + by = c trên mặt phẳng toạ độ Oxy.")], 20)
    ev += the((343, 244, 273, 147), "BƯỚC 2", NGOC, [
        (0, "Bước hai", "Lấy một điểm M₀(x₀; y₀) không thuộc d. Tính ax₀ + by₀ và so sánh với c.")], 20)
    ev += the((647, 244, 273, 147), "BƯỚC 3", CAM, [
        (0, "Bước ba", "• ax₀ + by₀ < c: miền nghiệm là nửa mặt phẳng {o:chứa} M₀."),
        (0, "Nếu lớn hơn", "• ax₀ + by₀ > c: nửa mặt phẳng {o:không chứa} M₀.")], 20)
    ev += the((40, 404, 881, 96), "MẸO CHỌN ĐIỂM", CAM, [
        (0, "Mẹo chọn", "• Nếu c ≠ 0: chọn M₀ là gốc toạ độ O.  Nếu c = 0: chọn (1; 0) hoặc (0; 1)."),
        (0, "Với dấu", "• Bất phương trình có dấu <, >: bỏ đường thẳng d, vẽ d bằng {o:nét đứt}.")], 20)
    return ev


def s7():
    ev = [(0, "Ví dụ ba", khung(7, H2, "Ví dụ 3 và Ví dụ 4: Biểu diễn miền nghiệm", NGOC))]
    ev += the((40, 94, 434, 210), "VÍ DỤ 3", XANH, [
        (0, "Biểu diễn", "Biểu diễn miền nghiệm của x + y ≥ 100."),
        (0, "Gợi ý", "{o:Gợi ý:} vẽ x + y = 100, thử với O."),
        (1, "Vẽ đường", "• Vẽ d: x + y = 100."),
        (1, "Lấy điểm O", "• O(0; 0): 0 + 0 < 100 nên O không thuộc miền nghiệm."),
        (1, "Vậy miền", "• Miền nghiệm là nửa mặt phẳng bờ d {b:không chứa} O, kể cả d (không bị gạch).")], 20)
    ev.append((1, "Vẽ đường", mp((40, 313, 434, 188), (-90, 210), (-70, 190), [(-1, -1, -100)], (1, 1, 100),
                                 xt=[(100, "100")], yt=[(100, "100")])))
    ev += the((486, 94, 434, 210), "VÍ DỤ 4", NGOC, [
        (2, "Ví dụ bốn", "Biểu diễn miền nghiệm của 5x − 7y ≤ 0."),
        (2, "Gợi ý", "{o:Gợi ý:} d qua O, chọn điểm thử khác O."),
        (3, "Vẽ đường", "• Vẽ d: 5x − 7y = 0, qua O và (7; 5)."),
        (3, "Lấy điểm M", "• M₀(0; 1): 5·0 − 7·1 = −7 < 0 (thoả mãn)."),
        (3, "Vậy miền", "• Miền nghiệm là nửa mặt phẳng bờ d {n:chứa} M₀(0; 1), kể cả d.")], 20)
    ev.append((3, "Vẽ đường", mp((486, 313, 434, 188), (-3, 10), (-3, 7), [(5, -7, 0)], (5, -7, 0),
                                 xt=[(7, "7")], yt=[(5, "5")],
                                 diem=[(0, 1, "M₀", 18, -10), (7, 5, "", 0, 0)])))
    return ev


def s8():
    ev = [(0, "Luyện tập hai", khung(8, H2, "Luyện tập 2 và Bài tập 2.2", NGOC))]
    for k, (ten, mau, x, de, goi_y, giai, cum, hinh) in enumerate([
            ("LUYỆN TẬP 2", XANH, 40, "Biểu diễn miền nghiệm: 2x + y < 200.", "thử với O, chú ý dấu <.",
             "O(0; 0): 0 < 200. Miền nghiệm chứa O, {b:bỏ} đường thẳng d.", "Luyện tập hai",
             dict(xlim=(-60, 160), ylim=(-70, 250), mien=[(2, 1, 200)], duong=(2, 1, 200), dut=True,
                  xt=[(100, "100")], yt=[(200, "200")])),
            ("BÀI 2.2a", NGOC, 338, "Biểu diễn miền nghiệm: 3x + 2y ≥ 300.", "thử với O, xem có lấy d không.",
             "O(0; 0): 0 < 300. Miền nghiệm {n:không chứa} O, kể cả d.", "Bài tập hai",
             dict(xlim=(-60, 160), ylim=(-50, 210), mien=[(-3, -2, -300)], duong=(3, 2, 300),
                  xt=[(100, "100")], yt=[(150, "150")])),
            ("BÀI 2.2b", TIM, 635, "Biểu diễn miền nghiệm: 7x + 20y < 0.", "d qua O, thử với (0; 1).",
             "(0; 1): 20 > 0. Miền nghiệm {t:không chứa} (0; 1), bỏ d.", "Bài tập hai",
             dict(xlim=(-28, 22), ylim=(-7, 11), mien=[(7, 20, 0)], duong=(7, 20, 0), dut=True,
                  xt=[(-20, "−20")], yt=[(7, "7")], diem=[(-20, 7, "", 0, 0)]))]):
        ev += the((x, 94, 285, 180), ten, mau, [
            (2 * k, cum, de), (2 * k, "Gợi ý", "{o:Gợi ý:} " + goi_y), (2 * k + 1, "Lời giải", giai)], 20)
        ev.append((2 * k + 1, "Vậy miền", mp((x, 284, 285, 217), **hinh)))
    return ev


def s9():
    ev = [(0, "Ví dụ năm", khung(9, H2, "Ví dụ 5. Giải bài toán mở đầu", NGOC))]
    ev += the((40, 94, 506, 118), "ĐỀ BÀI", CAM, [
        (0, "Rạp chiếu phim bán", "Rạp bán vé loại 1 giá 50 nghìn đồng, loại 2 giá 100 nghìn đồng. Để không phải bù lỗ, tiền vé phải đạt tối thiểu 20 triệu đồng."),
        (0, "Số lượng vé", "Số lượng vé bán được trong những trường hợp nào thì rạp phải bù lỗ?"),
        (0, "Gợi ý", "{o:Gợi ý:} lập bất phương trình rồi biểu diễn miền nghiệm.")], 18)
    ev += the((40, 218, 506, 156), "LỜI GIẢI", XANH, [
        (1, "Gọi x", "Gọi x, y ∈ ℕ là số vé loại 1, loại 2 bán được."),
        (1, "Rạp phải", "Bù lỗ khi 50x + 100y < 20 000, hay x + 2y < 400."),
        (1, "Vẽ đường", "Vẽ d: x + 2y = 400, cắt hai trục tại A(0; 200), B(400; 0)."),
        (1, "Tại O", "O: 0 < 400 nên miền nghiệm chứa O, không kể d.")], 19)
    ev += the((40, 380, 506, 121), "KẾT LUẬN", LUC, [
        (1, "Kết luận", "• (x; y) trong tam giác OAB (không kể cạnh AB): {r:phải bù lỗ}."),
        (1, "Điểm thuộc", "• (x; y) thuộc đoạn AB: {g:hoà vốn}, ví dụ (200; 100)."),
        (1, "Bán một trăm", "• (150; 150): {g:có lãi};  (100; 100): {r:bù lỗ}.")], 18)
    ev.append((1, "Vẽ đường", mp((559, 94, 362, 407), (-90, 480), (-90, 320),
                                 [(1, 2, 400), (-1, 0, 0), (0, -1, 0)], (1, 2, 400), dut=True,
                                 xt=[(200, "200"), (400, "400")], yt=[(100, "100"), (200, "200")],
                                 diem=[(0, 200, "A", 14, -12), (400, 0, "B", 12, -14), (200, 100, "", 0, 0)])))
    return ev


def s10():
    ev = [(0, "Hoạt động vận dụng", khung(10, "HOẠT ĐỘNG 4: VẬN DỤNG", "Vận dụng: Tính cước điện thoại", CAM))]
    ev += the((40, 94, 506, 195), "ĐỀ BÀI", CAM, [
        (0, "Một công ty", "Một công ty viễn thông tính phí 1 nghìn đồng mỗi phút gọi nội mạng và 2 nghìn đồng mỗi phút gọi ngoại mạng."),
        (0, "Em có thể", "Em có thể sử dụng bao nhiêu phút gọi mỗi loại trong một tháng nếu muốn số tiền phải trả {o:ít hơn 200 nghìn đồng}?"),
        (0, "Gợi ý", "{o:Gợi ý:} đặt ẩn, viết số tiền phải trả, lập bất phương trình.")], 19)
    ev += the((40, 298, 506, 202), "LỜI GIẢI", LUC, [
        (1, "Gọi x", "Gọi x, y (x, y ≥ 0) là số phút gọi nội mạng, ngoại mạng."),
        (1, "Số tiền", "Số tiền phải trả: x + 2y (nghìn đồng)."),
        (1, "Điều kiện", "Điều kiện: x + 2y < 200."),
        (1, "Các điểm", "(x; y) thuộc tam giác OAB bỏ cạnh AB, với A(0; 100), B(200; 0)."),
        (1, "Ví dụ", "Ví dụ: 100 phút nội mạng và 40 phút ngoại mạng.")], 20)
    ev.append((1, "Các điểm", mp((559, 94, 362, 407), (-45, 240), (-45, 160),
                                 [(1, 2, 200), (-1, 0, 0), (0, -1, 0)], (1, 2, 200), dut=True,
                                 xt=[(100, "100"), (200, "200")], yt=[(100, "100")],
                                 diem=[(0, 100, "A", 14, -12), (200, 0, "B", 12, -14), (100, 40, "", 0, 0)])))
    return ev


def s11():
    ev = [(0, "Hoạt động luyện", khung(11, H3, "Bài tập 2.1 và 2.3 (SGK trang 25)", LUC))]
    ev += the((40, 94, 434, 96), "BÀI 2.1", XANH, [
        (0, "Bài tập hai", "Bất phương trình nào là bất phương trình bậc nhất hai ẩn?"),
        (0, "Câu a", "a) 2x + 3y > 6;  b) 2²x + y ≤ 0;  c) 2x² − y ≥ 1."),
        (0, "Gợi ý", "{o:Gợi ý:} phân biệt bình phương của số và của ẩn.")], 17)
    ev += the((486, 94, 434, 96), "LỜI GIẢI", LUC, [
        (1, "Câu a", "a), b) {g:là} bất phương trình bậc nhất hai ẩn (2²x = 4x)."),
        (1, "Câu c", "c) {r:không là} vì chứa x².")], 18)
    ev += the((40, 196, 535, 112), "BÀI 2.3. THUÊ Ô TÔ MỘT TUẦN", CAM, [
        (2, "Gọi x", "x, y: số km đi từ thứ Hai đến thứ Sáu và trong hai ngày cuối tuần."),
        (2, "Hãy lập", "Lập bất phương trình sao cho tổng tiền không quá 14 triệu đồng."),
        (2, "Gợi ý", "{o:Gợi ý:} cộng phí cố định của 5 + 2 ngày với phí theo km.")], 18)
    tieu, hang = bang(53, 418, [260, 225, 228], ("", "Cố định (nghìn/ngày)", "Theo km (nghìn/km)"), [
        ("Thứ Hai đến thứ Sáu", "900", "8"), ("Thứ Bảy, Chủ nhật", "1 500", "10")], 17, 34)
    ev.append((2, "Từ thứ Hai", VGroup(tieu, *[m for o in hang[0] for m in o])))
    ev.append((2, "Thứ Bảy", VGroup(*[m for o in hang[1] for m in o])))
    ev += the((40, 414, 535, 87), "LỜI GIẢI", LUC, [
        (3, "Đổi ra", "5·900 + 8x + 2·1 500 + 10y ≤ 14 000"),
        (3, "Rút gọn", "⇔ 8x + 10y ≤ 6 500 ⇔ 4x + 5y ≤ 3 250 (x, y ≥ 0).")], 18)
    ev.append((3, "Rút gọn", mp((588, 196, 333, 305), (-130, 960), (-110, 800),
                                [(4, 5, 3250), (-1, 0, 0), (0, -1, 0)], (4, 5, 3250),
                                xt=[(812.5, "812,5")], yt=[(650, "650")])))
    return ev


def s12():
    ev = [(0, "Trắc nghiệm", khung(12, "TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))]

    def lua_chon(o, chu_, noi_dung, dung=False):
        x, y, w, h = pt(*o)
        mau = LUC if dung else VIEN
        t = khoi(noi_dung, 21, w - 70)
        return VGroup(hop(x, y, w, h, mau, "#A7F3D0" if dung else WHITE, 10, 3 if dung else 2),
                      tron(x + 24, y + h / 2, 15, XANH if not dung else LUC, XANH if not dung else LUC),
                      chu(chu_, x + 24, y + h / 2, 16, WHITE, True), dat(t, x + 50, y + (h - t.cao) / 2))

    def cau(y, mau, s):
        px = pt(40, y, 881, 49)
        t = khoi(s, 22, px[2] - 40)
        return VGroup(hop(*px, mau, NEN[mau]), dat(t, px[0] + 18, px[1] + (px[3] - t.cao) / 2))

    ev.append((0, "Câu một", cau(94, XANH, "{b:Câu 1.} Cặp số nào là nghiệm của bất phương trình 3x − 2y > 4?")))
    for i, (k, s, cum) in enumerate([("A", "(0; 0)", "A, không"), ("B", "(1; 1)", "B, một"),
                                     ("C", "(2; 0)", "C, hai"), ("D", "(0; 3)", "D, không")]):
        o = (58 + i * 217.3, 152, 194, 40)
        ev.append((0, cum, lua_chon(o, k, s)))
        if k == "C":
            ev.append((1, "Đáp án", lua_chon(o, k, s, True)))
    ev.append((0, "Gợi ý", cau(205, CAM, "{o:Gợi ý:} thay từng cặp số vào vế trái rồi so sánh với 4.")))
    ev.append((1, "Vì ba", cau(205, LUC, "{g:Giải.} 3·2 − 2·0 = 6 > 4.")))
    ev.append((2, "Câu hai", cau(278, NGOC, "{n:Câu 2.} Miền nghiệm của x − y ≤ 2 là nửa mặt phẳng bờ d: x − y = 2")))
    for k, s, cum, o in [("A", "chứa điểm O, kể cả bờ d", "A, chứa", (58, 337, 411, 40)),
                         ("B", "chứa điểm O, không kể bờ d", "B, chứa", (493, 337, 411, 40)),
                         ("C", "không chứa điểm O, kể cả bờ d", "C, không", (58, 385, 411, 40)),
                         ("D", "không chứa điểm O, không kể bờ d", "D, không", (493, 385, 411, 40))]:
        ev.append((2, cum, lua_chon(o, k, s)))
        if k == "A":
            ev.append((3, "Đáp án", lua_chon(o, k, s, True)))
    ev.append((2, "Gợi ý", cau(438, CAM, "{o:Gợi ý:} thử điểm O, xem dấu có dấu bằng hay không.")))
    ev.append((3, "Vì không", cau(438, LUC, "{g:Giải.} 0 − 0 = 0 ≤ 2 đúng nên chứa O; dấu ≤ nên lấy cả bờ d.")))
    return ev


def s13():
    ev = [(0, "Tổng kết", khung(13, "TỔNG KẾT", "Sơ đồ tổng kết bài học", NGOC))]
    g = pt(275, 94, 410, 43)
    ev.append((0, "Bất phương trình", VGroup(hop(*g, "#0F172A", "#0F172A"),
        chu("BẤT PHƯƠNG TRÌNH BẬC NHẤT HAI ẨN", 640, g[1] + g[3] / 2, 18, WHITE, True))))
    for i, (ten, mau, cum, muc) in enumerate([
            ("DẠNG", XANH, "Dạng", ["• ax + by ≤ c (hoặc ≥, <, >).", "• a, b không đồng thời bằng 0."]),
            ("NGHIỆM", NGOC, "Nghiệm:", ["• Cặp (x₀; y₀) thoả mãn bất phương trình.", "• Luôn có {n:vô số} nghiệm."]),
            ("MIỀN NGHIỆM", CAM, "Miền nghiệm:", ["• Vẽ d: ax + by = c.", "• Thử một điểm không thuộc d.",
                                                  "• Chọn nửa mặt phẳng."]),
            ("LƯU Ý", TIM, "Lưu ý", ["• Dấu <, >: vẽ d {t:nét đứt}.", "• Dấu ≤, ≥: vẽ d {t:nét liền}."])]):
        x = 40 + i * 223
        cx = pt(x + 105)[0]
        ev.append((0, cum, Arrow(P(640 + (i - 1.5) * 120, g[1] + g[3]), P(cx, pt(166)[0]), buff=0, color=mau,
                                 stroke_width=3, max_tip_length_to_length_ratio=0.08)))
        ev += the((x, 166, 210, 335), ten, mau, [(0, cum, s) for s in muc], 23)
    return ev


def s14():
    nen = VGroup(Circle(radius=D(345), stroke_width=0, fill_color="#DBEAFE", fill_opacity=0.6).move_to(P(1225, 140)),
                 Circle(radius=D(230), stroke_width=0, fill_color="#CCFBF1", fill_opacity=0.6).move_to(P(1250, 690)),
                 Rectangle(width=D(1280), height=D(16), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(640, 8)),
                 Rectangle(width=D(1280), height=D(16), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(640, 712)))
    ev = [(0, "Dặn dò", nen)]
    ev += the((115, 216, 729, 259), "DẶN DÒ VỀ NHÀ", CAM, [
        (0, "Một:", "{b:1.} Ghi nhớ ba bước biểu diễn miền nghiệm của bất phương trình bậc nhất hai ẩn."),
        (0, "Hai:", "{b:2.} Hoàn thành các bài tập 2.1 đến 2.3 (SGK trang 25)."),
        (0, "Ba:", "{b:3.} Lập một bất phương trình bậc nhất hai ẩn từ một tình huống chi tiêu của em."),
        (0, "Chuẩn bị", "{o:Chuẩn bị bài sau:} Bài 4. Hệ bất phương trình bậc nhất hai ẩn.")], 23)
    ev.append((0, "Cảm ơn", VGroup(hop(*pt(130, 68, 690, 126), XANH),
                                   chu("CẢM ƠN CÁC EM ĐÃ CHÚ Ý LẮNG NGHE!", 635, 145, 31, XANH, True),
                                   chu("Chúc các em học tốt môn Toán 10!", 640, 215, 22))))
    ev.append((0, "Hãy theo dõi", chu("Theo dõi kênh Thầy Khánh Nguyên", 640, 665, 25, CAM, True)))
    return ev


class BPT1(BaiGiang):
    slide, so_doan = [s1, s2, s3, s4, s5, s6], [1, 1, 3, 5, 2, 1]
    loi_doc, giong = "loi_doc_bpt_p1_toan10.md", "giong_bpt_p1"


class BPT2(BaiGiang):
    trang_dau = 7
    slide, so_doan = [s7, s8, s9, s10, s11, s12, s13, s14], [4, 6, 2, 2, 4, 4, 1, 1]
    loi_doc, giong = "loi_doc_bpt_p2_toan10.md", "giong_bpt_p2"
