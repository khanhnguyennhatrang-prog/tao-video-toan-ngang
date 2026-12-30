"""Bài 17 Hàm số bậc hai (Toán 10 KNTT), theo 21 slide PowerPoint, chia hai video."""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 17: Hàm số bậc hai",
        chan="Bài giảng điện tử Toán 10  •  Chương VI: Hàm số, đồ thị và ứng dụng",
        so_trang=21, hinh="hinh_bac_hai")

# n (n = a − bx), g (gia tốc) in nghiêng như PPT
_nghieng = khung_ppt.khoang_nghieng
_THEM = re.compile(r"(?<![^\W\d_])(?:ax|bx|gt|n(?= = )|g(?= ≈))(?![^\W\d_²])|(?<![^\W\d_])(?:ax|bx|gt)(?=²)|(?<=−)g(?![^\W\d_])|(?<=\d)ac(?![^\W\d_])")
khung_ppt.khoang_nghieng = lambda s: sorted(_nghieng(s) + [m.span() for m in _THEM.finditer(s)])

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


def trong(d, cum, o):
    """Khung trắng giữ chỗ cho hình chưa được hiện."""
    return (d, cum, khung_hinh(o))


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG VI: HÀM SỐ, ĐỒ THỊ VÀ ỨNG DỤNG", "BÀI 17", "HÀM SỐ BẬC HAI",
                     "Nguồn: SGK Toán 10 Tập 2, Hàm số bậc hai, trang 11 – 18",
                     ["Nhận biết hàm số bậc hai, lập bảng giá trị.", "Vẽ parabol; xác định đỉnh, trục đối xứng.",
                      "Giải thích tính chất của hàm số qua đồ thị.", "Vận dụng vào bài toán thực tiễn."],
                     "h1", "chương sáu", "bài mười bảy",
                     cum_muc_tieu=["nhận biết hàm số bậc hai", "vẽ parabol", "giải thích tính chất",
                                   "vận dụng vào bài toán"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Rào vườn sao cho diện tích lớn nhất", XANH))]
    ev.append(hinh_o(0, "Rào vườn", "h2", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 244), "TÌNH HUỐNG", CAM, muc(0, [
        ("Bác Việt", "Bác Việt có một tấm lưới hình chữ nhật dài 20 m. Bác muốn dùng tấm lưới này rào chắn ba mặt áp bên bờ tường của khu vườn nhà mình thành một mảnh đất hình chữ nhật để trồng rau."),
        ("Hỏi hai cột", "Hỏi hai cột góc hàng rào cần phải cắm cách bờ tường bao xa để mảnh đất được rào chắn có {o:diện tích lớn nhất}?")]), 20)
    ev += the((414, 350, 506, 151), "DỰ ĐOÁN", XANH, muc(0, [
        ("dự đoán", "Nếu hai cột cách bờ tường 2 m, 4 m, 6 m thì diện tích là bao nhiêu?"),
        ("Gợi ý", GY + "lưới chia cho ba cạnh, hai cạnh vuông góc với tường.")]) + muc(1, [
        ("Diện tích lần lượt", "2 · 16 = 32 (m²); 4 · 12 = 48 (m²); 6 · 8 = 48 (m²).")]), 19)
    return ev


def phuong_an(o, ky, chu_, dung=False):
    x, y, w, h = pt(*o)
    g = VGroup(hop(x, y, w, h, LUC if dung else VIEN, "#A7F3D0" if dung else WHITE, 14, 3 if dung else 2))
    mau = LUC if dung else TIM
    g.add(tron(x + 33, y + h / 2, 17, mau, mau), chu("✓" if dung else ky, x + 33, y + h / 2, 16, WHITE, True))
    k = khoi(chu_, 20, w - 75)
    g.add(dat(k, x + 62, y + (h - k.cao) / 2))
    return g


def s3():
    ev = [(0, "Một, khái niệm", khung(3, H2, "1. Khái niệm hàm số bậc hai", NGOC))]
    ev += the((40, 94, 434, 213), "HĐ1", XANH, muc(0, [
        ("Gọi ích", "Gọi x mét (0 < x < 10) là khoảng cách từ điểm cắm cọc đến bờ tường. Tính theo x:"),
        ("câu a", "a) độ dài cạnh PQ;   b) diện tích S(x) của mảnh đất."),
        ("Gợi ý", GY + "hai cạnh vuông góc với tường cùng dài x.")]) + muc(1, [
        ("Câu a", "a) PQ = 20 − 2x (m)."),
        ("Câu b", "b) S(x) = x(20 − 2x) = −2x² + 20x (m²).")]), 19)
    ev += the((486, 94, 434, 213), "ĐỊNH NGHĨA", NGOC, muc(2, [
        ("Định nghĩa", "{t:Hàm số bậc hai} là hàm số cho bởi công thức"),
        ("y bằng", "            y = ax² + bx + c"),
        ("trong đó", "trong đó x là biến số, a, b, c là các hằng số và a ≠ 0."),
        ("Tập xác định", "Tập xác định của hàm số bậc hai là ℝ.")]), 20)
    x, y, w, h = pt(40, 315, 881, 48)
    k = khoi("{t:Câu hỏi.} Hàm số nào dưới đây là hàm số bậc hai?", 21, w - 32)
    ev.append((3, "Câu hỏi", VGroup(hop(x, y, w, h, TIM, NEN[TIM]), dat(k, x + 16, y + (h - k.cao) / 2))))
    o = [(40, 368, 434, 52), (486, 368, 434, 52), (40, 426, 434, 52), (486, 426, 434, 52)]
    da = ["y = x⁴ + 3x² + 2", "y = {f:1|x²}", "y = −3x² + 1", "y = 3({f:1|x})² + 3 · {f:1|x} − 1"]
    for q, ky, s, cum in zip(o, "ABCD", da, ["A, y", "B, y", "C, y", "D, y"]):
        ev.append((3, cum, phuong_an(q, ky, s)))
    ev.append((3, "Gợi ý", dat(khoi(GY + "đối chiếu với định nghĩa, chú ý số mũ của x.", 18, 1150), 56, 658)))
    ev.append((4, "Chọn C", phuong_an(o[2], "C", da[2], True)))
    return ev


def bang_xy(o, cac_cot, dau, hang, mau):
    x, y = o
    return bang(*pt(x, y), pt(*cac_cot), dau, [hang], 21, 46, mau)


def s4():
    ev = [(0, "Ví dụ một", khung(4, H2, "Ví dụ 1 và Luyện tập 1", NGOC))]
    ev += the((40, 94, 881, 76), "VÍ DỤ 1", XANH, muc(0, [
        ("Hoàn thành", "Hoàn thành bảng giá trị của hàm số bậc hai y = −2x² + 20x."),]), 21)
    t, ds = bang_xy((40, 180), [125] + [108] * 7, ["x", "0", "2", "4", "5", "6", "8", "10"], ["y"] + [""] * 7, XANH)
    ev.append((0, "Hoàn thành", VGroup(t, *[VGroup(*c) for c in ds[0][:1]], *[c[0] for c in ds[0][1:]])))
    _, d2 = bang_xy((40, 180), [125] + [108] * 7, ["x", "0", "2", "4", "5", "6", "8", "10"],
                    ["y"] + ["{r:%s}" % v for v in (0, 32, 48, 50, 48, 32, 0)], XANH)
    ev.append((1, "lần lượt bằng", VGroup(*[c[1] for c in d2[0][1:]])))
    ev += the((40, 262, 434, 160), "LUYỆN TẬP 1", NGOC, muc(2, [
        ("Luyện tập", "Cho hàm số y = (x − 1)(2 − 3x)."),
        ("Câu a", "a) Đây có phải là hàm số bậc hai không? Nếu có, xác định a, b, c."),
        ("Câu b", "b) Hoàn thành bảng giá trị."),
        ("Gợi ý", GY + "nhân hai thừa số rồi thu gọn.")]), 19)
    cot2 = [217, 166, 166, 166, 166]
    dau2 = ["x", "−2", "−1", "0", "1"]
    t, ds = bang_xy((40, 433), cot2, dau2, ["y", "", "", "", ""], NGOC)
    ev.append((2, "hoàn thành bảng", VGroup(t, VGroup(*ds[0][0]), *[c[0] for c in ds[0][1:]])))
    ev += the((486, 262, 434, 160), "LỜI GIẢI", LUC, muc(3, [
        ("Câu a", "a) y = −3x² + 5x − 2 là hàm số bậc hai với a = −3, b = 5, c = −2."),
        ("Câu b", "b) Bảng giá trị ở dưới.")]), 20)
    _, d2 = bang_xy((40, 433), cot2, dau2, ["y"] + ["{r:%s}" % v for v in ("−24", "−10", "−2", "0")], NGOC)
    ev.append((3, "lần lượt bằng", VGroup(*[c[1] for c in d2[0][1:]])))
    return ev


def s5():
    ev = [(0, "Vận dụng một", khung(5, H4, "Vận dụng 1. Viên bi rơi tự do", CAM))]
    ev.append(trong(0, "Viên bi", (588, 94, 333, 407)))
    ev += the((40, 94, 535, 260), "ĐỀ BÀI", CAM, muc(0, [
        ("Một viên bi", "Một viên bi rơi tự do từ độ cao 19,6 m xuống mặt đất. Độ cao h (mét) so với mặt đất của viên bi phụ thuộc vào thời gian t (giây) theo công thức h = 19,6 − 4,9t²; h, t ≥ 0."),
        ("Câu a", "a) Sau bao nhiêu giây kể từ khi rơi viên bi chạm đất?"),
        ("Câu b", "b) Tìm tập xác định và tập giá trị của hàm số h."),
        ("Gợi ý", GY + "khi chạm đất, độ cao bằng bao nhiêu?")]), 20)
    ev += the((40, 363, 535, 138), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) Viên bi chạm đất khi h = 0: 4,9t² = 19,6 ⇔ t² = 4, do t ≥ 0 nên t = 2 (giây)."),
        ("Câu b", "b) Tập xác định: [0; 2]. Tập giá trị: [0; 19,6].")]), 19)
    ev.append(hinh_o(1, "Câu a", "h5", (588, 94, 333, 407)))
    return ev


def s6():
    ev = [(0, "Hai, đồ thị", khung(6, H2, "2. Đồ thị của hàm số bậc hai: Khám phá (HĐ2)", NGOC))]
    ev.append(hinh_o(0, "Hoạt động hai", "h6", (40, 94, 405, 407)))
    ev += the((458, 94, 463, 244), "HĐ2", XANH, muc(0, [
        ("Xét hàm số", "Xét hàm số y = S(x) = −2x² + 20x (0 < x < 10)."),
        ("Câu a", "a) Dạng đồ thị có giống đồ thị của hàm số y = −2x² không?"),
        ("Câu b", "b) Tìm toạ độ điểm cao nhất của đồ thị."),
        ("Câu c", "c) Tìm giá trị lớn nhất của diện tích."),
        ("Gợi ý", GY + "quan sát Hình 6.10, đưa về bình phương của một hiệu.")]) + muc(1, [
        ("Câu a", "a) {b:Giống}: cùng dạng đường cong có bề lõm quay xuống."),
        ("Câu b", "b) Điểm cao nhất là (5; 50).")]), 18)
    ev += the((458, 347, 463, 154), "BIẾN ĐỔI", NGOC, muc(1, [
        ("Câu c", "c) y = −2(x² − 10x) = −2(x² − 2 · 5 · x + 25) + 50"),
        ("rồi cộng", "    = −2(x − 5)² + 50 ≤ 50."),
        ("Diện tích lớn nhất", "Diện tích lớn nhất bằng {n:50 m²} khi x = 5."),
        ("Vậy hai cột", "Vậy hai cột góc phải cắm cách bờ tường {n:5 m}.")]), 19)
    return ev


def s7():
    ev = [(0, "Hoạt động ba", khung(7, H2, "Khám phá dạng đồ thị (HĐ3)", NGOC))]
    ev.append(hinh_o(0, "Quan sát", "h7a", (40, 94, 285, 241)))
    ev.append(hinh_o(0, "Quan sát", "h7b_de", (338, 94, 285, 241)))
    cac = [190, 95, 125, 320, 151]
    dau = ["Hàm số", "Hệ số a", "Bề lõm", "Điểm cao nhất/thấp nhất", "Trục đối xứng"]
    h1 = ["y = x² + 2x + 2", "1", "Quay lên", "(−1; 1) (thấp nhất)", "x = −1"]
    h2 = ["y = −2x² − 3x + 1", "{r:−2}", "{r:Quay xuống}", "{r:(−}{f:3|4}{r:; }{f:17|8}{r:) (cao nhất)}", "{r:x = −}{f:3|4}"]
    t, ds = bang(*pt(40, 348), pt(*cac), dau, [h1, h2], 19, 52, XANH)
    ev.append((0, "Quan sát", t))
    ev.append((0, "Với hàm số", VGroup(*[VGroup(*c) for c in ds[0]])))
    ev.append((0, "Em hãy", VGroup(VGroup(*ds[1][0]), *[c[0] for c in ds[1][1:]])))
    for i, cum in enumerate(("có a bằng", "bề lõm", "điểm cao nhất", "trục đối xứng"), 1):
        ev.append((1, cum, ds[1][i][1]))
    ev.append(hinh_o(1, "điểm cao nhất", "h7b", (338, 94, 285, 241)))
    ev.append((0, "Gợi ý", dat(khoi(GY + "nhìn hệ số của x² và điểm được đánh dấu.", 16, 1150), 56, 657)))
    ev += the((635, 94, 285, 241), "NHẬN XÉT", CAM, muc(2, [
        ("Nhận xét", "Đồ thị của hai hàm số có dạng giống đồ thị y = ax² đã học ở lớp 9: có một {o:điểm cao nhất hoặc thấp nhất} và một {o:trục đối xứng}.")]), 20)
    return ev


DINH = "I(−{f:b|2a}; −{f:Δ|4a})"


def s8():
    ev = [(0, "Biến đổi", khung(8, H2, "Biến đổi tổng quát", NGOC))]
    ev += the((40, 94, 881, 124), "DẠNG ĐỈNH CỦA HÀM SỐ BẬC HAI", NGOC, muc(0, [
        ("Với a", "Với a ≠ 0 và Δ = b² − 4ac, ta có:"),
        ("y bằng", "                              y = ax² + bx + c = a(x + {f:b|2a})² − {f:Δ|4a}")]), 21)
    ev += the((40, 228, 434, 160), "NẾU a > 0", XANH, muc(1, [
        ("Nếu a", "y ≥ −{f:Δ|4a} với mọi x."),
        ("Điểm", f"Điểm {DINH} là điểm {{b:thấp nhất}} của đồ thị.")]), 20)
    ev += the((486, 228, 434, 160), "NẾU a < 0", CAM, muc(1, [
        ("Nếu a nhỏ", "y ≤ −{f:Δ|4a} với mọi x."),
        (("Điểm", 230), f"Điểm {DINH} là điểm {{o:cao nhất}} của đồ thị.")]), 20)
    ev += the((40, 399, 881, 102), "DỊCH CHUYỂN ĐỒ THỊ", TIM, muc(2, [
        ("Dịch chuyển", "Gọi (P{_:0}) là parabol y = ax². Nếu “dịch chuyển” (P{_:0}) theo vectơ ⟨OI⟩ thì ta thu được đồ thị (P)"),
        ("thì ta thu", "của hàm số y = ax² + bx + c. Vậy đồ thị hàm số bậc hai là một {t:parabol}.")]), 19)
    return ev


def s9():
    ev = [(0, "Kết luận", khung(9, H2, "Đồ thị của hàm số bậc hai", NGOC))]
    ev.append(hinh_o(0, "Kết luận", "h9a", (40, 94, 249, 271)))
    ev.append(hinh_o(0, "Kết luận", "h9b", (302, 94, 249, 271)))
    ev += the((564, 94, 356, 271), "KẾT LUẬN", NGOC, muc(0, [
        ("Đồ thị hàm số", "Đồ thị hàm số y = ax² + bx + c (a ≠ 0) là một đường {n:parabol}:"),
        ("có đỉnh", f"• có {{n:đỉnh}} {DINH};"),
        ("có trục", "• có {n:trục đối xứng} x = −{f:b|2a};"),
        ("quay bề", "• quay bề lõm {n:lên trên} nếu a > 0, {n:xuống dưới} nếu a < 0.")]), 20)
    buoc_ = [("bước một|Bước một", f"Xác định đỉnh {DINH}."), ("Bước hai", "Vẽ trục đối xứng x = −{f:b|2a}."),
             ("Bước ba", "Tìm giao điểm với các trục và vài điểm đặc biệt."), ("Bước bốn", "Vẽ parabol.")]
    for i, ((cum, s), mau) in enumerate(zip(buoc_, [XANH, NGOC, CAM, TIM])):
        x = 40 + i * 228
        cac = the((x, 378, 198, 123), f"BƯỚC {i + 1}", mau, [(1, cum, s)], 19)
        ev += cac
        if i:
            ev.append((1, cum, Arrow(P(*pt(x - 27, 440)), P(*pt(x - 3, 440)), buff=0, color=XAM, stroke_width=8,
                                     max_tip_length_to_length_ratio=0.5)))
    return ev


def s10():
    ev = [(0, "Ví dụ hai", khung(10, H2, "Ví dụ 2. Vẽ parabol và đọc đồ thị", NGOC))]
    ev.append(trong(0, "Ví dụ hai", (40, 94, 333, 407)))
    ev += the((385, 94, 535, 136), "ĐỀ BÀI", XANH, muc(0, [
        ("Câu a", "a) Vẽ parabol y = −2x² − 2x + 4."),
        ("Câu b", "b) Từ đồ thị, tìm khoảng đồng biến, nghịch biến và giá trị lớn nhất của hàm số."),
        ("Gợi ý", GY + "làm bốn bước, bắt đầu từ a và đỉnh.")]), 18)
    ev += the((385, 238, 535, 263), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) a = −2 < 0 nên parabol quay bề lõm xuống dưới."),
        ("Đỉnh", "• Đỉnh I(−{f:1|2}; {f:9|2}), trục đối xứng x = −{f:1|2}."),
        ("Cắt", "• Cắt Oy tại A(0; 4); cắt Ox tại x = 1 và x = −2."),
        ("Điểm đối", "• Điểm đối xứng với A qua trục là B(−1; 4)."),
        ("Câu b", "b) Đồng biến trên (−∞; −{f:1|2}), nghịch biến trên (−{f:1|2}; +∞)."),
        ("Giá trị lớn", "• Giá trị lớn nhất là y = {f:9|2}, khi x = −{f:1|2}.")]), 19)
    ev.append(hinh_o(1, "Đỉnh", "h10", (40, 94, 333, 407)))
    return ev


def s11():
    ev = [(0, "Luyện tập hai", khung(11, H3, "Luyện tập 2 (SGK trang 15)", XANH))]
    ev.append(trong(0, "Luyện tập", (40, 94, 318, 407)))
    ev += the((371, 94, 550, 138), "ĐỀ BÀI", NGOC, muc(0, [
        ("Vẽ parabol", "Vẽ parabol y = 3x² − 10x + 7. Từ đó tìm khoảng đồng biến, nghịch biến và giá trị nhỏ nhất của hàm số."),
        ("Gợi ý", GY + "tìm đỉnh, trục đối xứng, giao điểm với hai trục.")]), 19)
    ev += the((371, 240, 550, 261), "LỜI GIẢI", LUC, muc(1, [
        ("a bằng", "a = 3 > 0 nên parabol quay bề lõm lên trên."),
        ("Đỉnh", "• Đỉnh I({f:5|3}; −{f:4|3}), trục đối xứng x = {f:5|3}."),
        ("Cắt", "• Cắt Oy tại (0; 7); cắt Ox tại (1; 0) và ({f:7|3}; 0)."),
        ("Nghịch biến", "• Nghịch biến trên (−∞; {f:5|3}), đồng biến trên ({f:5|3}; +∞)."),
        ("Giá trị nhỏ", "• Giá trị nhỏ nhất là y = −{f:4|3}, khi x = {f:5|3}.")]), 19)
    ev.append(hinh_o(1, "Đỉnh", "h11", (40, 94, 318, 407)))
    return ev


# ---------- Phần 2 ----------
def s12():
    ev = [(0, "Tính chất", khung(12, H2, "Tính chất của hàm số bậc hai", NGOC))]
    dau = ["Tính chất", "Với a > 0", "Với a < 0"]
    ten = ["Khoảng (−∞; −{f:b|2a})", "Khoảng (−{f:b|2a}; +∞)", "−{f:Δ|4a}", "Tập giá trị"]
    da = [["Hàm số nghịch biến", "Hàm số đồng biến"], ["Hàm số đồng biến", "Hàm số nghịch biến"],
          ["Giá trị nhỏ nhất của hàm số", "Giá trị lớn nhất của hàm số"], ["[−{f:Δ|4a}; +∞)", "(−∞; −{f:Δ|4a}]"]]
    t, ds = bang(*pt(40, 114), pt(293, 294, 294), dau,
                 [[a] + ["{r:%s}" % v if "{" not in v else v for v in b] for a, b in zip(ten, da)], 21, 100, NGOC)
    ev.append((0, "Tính chất", t))
    for i, cum in enumerate(("đồng biến hay", "và khoảng", "giá trị trừ", "tập giá trị")):
        ev.append((0, cum, VGroup(VGroup(*ds[i][0]), ds[i][1][0], ds[i][2][0])))
    for i, cum in enumerate(("hàm số nghịch biến", "hàm số đồng biến", "giá trị nhỏ nhất", "tập giá trị là")):
        ev.append((1, cum, ds[i][1][1]))
    for i, cum in enumerate(("Với a nhỏ", "trên khoảng thứ hai", "giá trị lớn nhất", ("tập giá trị là", 250))):
        ev.append((1, cum, ds[i][2][1]))
    ev.append((0, "Gợi ý", dat(khoi(GY + "hình dung parabol rồi đi từ trái sang phải.", 18, 1100), 56, 640)))
    return ev


def s13():
    ev = [(0, "Vận dụng hai", khung(13, H4, "Vận dụng 2. Trụ tháp cầu vượt ngã ba Huế", CAM))]
    ev.append(hinh_o(0, "Trụ tháp", "h13a", (40, 94, 347, 206)))
    ev.append(trong(0, "Trụ tháp", (40, 312, 347, 189)))
    ev += the((400, 94, 521, 176), "ĐỀ BÀI", CAM, muc(0, [
        ("Trụ tháp cầu có", "Trụ tháp cầu có dạng đường parabol, khoảng cách giữa hai chân trụ tháp khoảng 27 m, chiều cao của trụ tháp tính từ điểm trên mặt đất cách chân trụ tháp 2,26 m là 20 m. Ước lượng độ cao của đỉnh trụ tháp cầu."),
        ("Gợi ý", GY + "đặt gốc toạ độ tại một chân trụ tháp.")]), 18)
    ev += the((400, 278, 521, 223), "LỜI GIẢI", LUC, muc(1, [
        ("Chọn hệ", "• Chọn hệ trục Oxy: một chân trụ tháp tại O, chân còn lại trên tia Ox. Trụ tháp là một phần của đồ thị y = ax² + bx."),
        (("Đi qua", 0), "• Đi qua (27; 0): b = −27a, nên y = ax(x − 27)."),
        (("Đi qua", 190), "• Đi qua (2,26; 20): a = {f:20|2,26 · (2,26 − 27)} ≈ −0,358."),
        ("Đỉnh có", "• Đỉnh có hoành độ 13,5, tung độ −13,5² · a ≈ 65,2."),
        ("Vậy", "Vậy đỉnh trụ tháp cầu cao khoảng {n:65,2 m}.")]), 18)
    ev.append(hinh_o(1, "Chọn hệ", "h13b", (40, 312, 347, 189)))
    return ev


def bang_67(dap_an):
    dau = ["Parabol", "Đỉnh", "Khoảng đồng biến", "Khoảng nghịch biến"]
    ham = ["a) y = x² − 3x + 2", "b) y = −2x² + 2x + 3", "c) y = x² + 2x + 1", "d) y = −x² + x − 1"]
    da = [["({f:3|2}; −{f:1|4})", "({f:3|2}; +∞)", "(−∞; {f:3|2})"],
          ["({f:1|2}; {f:7|2})", "(−∞; {f:1|2})", "({f:1|2}; +∞)"],
          ["(−1; 0)", "(−1; +∞)", "(−∞; −1)"],
          ["({f:1|2}; −{f:3|4})", "(−∞; {f:1|2})", "({f:1|2}; +∞)"]]
    return bang(*pt(40, 295), pt(266, 175, 220, 220), dau,
                [[h] + (d if dap_an else [""] * 3) for h, d in zip(ham, da)], 19, 46, XANH)


def s14a():
    ev = [(0, "Bài tập sáu chấm bảy", khung(14, H3, "Bài tập 6.7 và 6.8 (SGK trang 16)", XANH))]
    ev += the((40, 94, 881, 189), "ĐỀ BÀI", XANH, muc(0, [
        ("Vẽ các", "6.7. Vẽ các parabol sau:"),
        ("a, y", "a) y = x² − 3x + 2;                          b) y = −2x² + 2x + 3;"),
        ("c, y", "c) y = x² + 2x + 1;                          d) y = −x² + x − 1."),
        ("Từ các", "6.8. Từ các parabol đã vẽ, hãy cho biết đỉnh, khoảng đồng biến và khoảng nghịch biến của mỗi hàm số."),
        ("Gợi ý", GY + "tìm hoành độ đỉnh trước, rồi xét dấu của a.")]), 20)
    t, ds = bang_67(False)
    ev.append((0, "Vẽ các", VGroup(t, *[VGroup(*c) for d in ds for c in d])))
    return ev


def s14b():
    ev = [(0, "Câu a", khung(14, H3, "Bài tập 6.7 và 6.8 (lời giải)", XANH))]
    t, ds = bang_67(True)
    ev.append((0, "Câu a", t))
    for d in ds:
        ev.append((0, "Câu a", VGroup(VGroup(*d[0]), *[c[0] for c in d[1:]])))
    for i, (d, cum) in enumerate(zip(ds, ("Câu a", "Câu b", "Câu c", "Câu d"))):
        ev.append(hinh_o(0, cum, "h14" + "abcd"[i], (40 + 223.3 * i, 94, 211, 189)))
        ev.append((0, cum, VGroup(*[c[1] for c in d[1:]])))
    return ev


def s15():
    ev = [(0, "Bài tập sáu chấm chín", khung(15, H3, "Bài tập 6.9 (SGK trang 16)", XANH))]
    ev += the((40, 94, 881, 135), "ĐỀ BÀI", XANH, muc(0, [
        ("Xác định", "Xác định parabol y = ax² + bx + 1, trong mỗi trường hợp sau:"),
        ("a, đi qua", "a) Đi qua hai điểm A(1; 0) và B(2; 4);     b) Đi qua điểm A(1; 0) và có trục đối xứng x = 1;"),
        ("c, có đỉnh", "c) Có đỉnh I(1; 2);     d) Đi qua điểm A(−1; 6) và có tung độ đỉnh −0,25."),
        ("Gợi ý", GY + "mỗi điều kiện cho một phương trình với hai ẩn a, b.")]), 18)
    ev += the((40, 237, 434, 264), "CÂU a, b", LUC, muc(1, [
        ("Câu a", "a) {h:a + b + 1 = 0|4a + 2b + 1 = 4} ⇔ {h:a = {f:5|2}|b = −{f:7|2}}"),
        ("Vậy", "y = {f:5|2}x² − {f:7|2}x + 1."),
        ("Câu b", "b) {h:a + b + 1 = 0|−{f:b|2a} = 1} ⇔ {h:a = 1|b = −2}"),
        (("Vậy", 180), "y = x² − 2x + 1.")]), 19)
    ev += the((486, 237, 434, 264), "CÂU c, d", LUC, muc(2, [
        ("Câu c", "c) {h:−{f:b|2a} = 1|a + b + 1 = 2} ⇔ {h:a = −1|b = 2} ;"),
        ("parabol là", "y = −x² + 2x + 1."),
        ("Câu d", "d) b = a − 5 và 1 − {f:b²|4a} = −0,25 nên b² = 5a."),
        ("Khi đó", "(a − 5)² = 5a ⇔ a² − 15a + 25 = 0"),
        ("tương đương a bằng", "⇔ a = {f:15 ± 5{c:5}|2}, tương ứng b = {f:5 ± 5{c:5}|2}."),
        ("Có hai", "Có hai parabol thoả mãn.")]), 18)
    return ev


def s16a():
    ev = [(0, "Bài tập sáu chấm mười", khung(16, H3, "Bài tập 6.10 (SGK trang 16)", XANH))]
    ev += the((40, 94, 881, 150), "BÀI 6.10", XANH, muc(0, [
        ("Xác định", "Xác định parabol y = ax² + bx + c, biết rằng parabol đó đi qua điểm A(8; 0) và có đỉnh là I(6; −12)."),
        ("Gợi ý", GY + "biết đỉnh thì viết công thức theo dạng đỉnh.")]), 22)
    ev += the((40, 258, 881, 243), "LỜI GIẢI", LUC, muc(1, [
        ("Parabol có", "Parabol có đỉnh I(6; −12) nên y = a(x − 6)² − 12."),
        ("Đi qua", "Đi qua A(8; 0): 4a − 12 = 0 ⇔ a = 3."),
        ("Vậy", "Vậy y = 3(x − 6)² − 12 = 3x² − 36x + 96.")]), 23)
    return ev


def s16b():
    ev = [(0, "Bài tập sáu chấm mười một", khung(16, H3, "Bài tập 6.11 (SGK trang 16)", XANH))]
    ev += the((40, 94, 881, 122), "BÀI 6.11", XANH, muc(0, [
        ("Gọi", "Gọi (P) là đồ thị của hàm số bậc hai y = ax² + bx + c. Hãy xác định dấu của a và dấu của Δ trong mỗi trường hợp sau."),
        ("Gợi ý", GY + "bề lõm cho biết dấu của a, số giao điểm cho biết dấu của Δ.")]), 19)
    dau = ["Vị trí của (P) so với trục hoành", "Dấu của a", "Dấu của Δ"]
    vt = ["a) (P) nằm hoàn toàn phía trên trục hoành", "b) (P) nằm hoàn toàn phía dưới trục hoành",
          "c) (P) cắt trục hoành tại hai điểm phân biệt và có đỉnh nằm phía dưới trục hoành",
          "d) (P) tiếp xúc với trục hoành và nằm phía trên trục hoành"]
    da = [("a > 0", "Δ < 0"), ("a < 0", "Δ < 0"), ("a > 0", "Δ > 0"), ("a > 0", "Δ = 0")]
    t, ds = bang(*pt(40, 228), pt(557, 162, 162), dau, [[v, "{r:%s}" % a, "{r:%s}" % b] for v, (a, b) in zip(vt, da)],
                 20, 52, NGOC)
    ev.append((0, "Gọi", t))
    for d, cum in zip(ds, ("a, P", "b, P", "c, P", "d, P")):
        ev.append((0, cum, VGroup(VGroup(*d[0]), d[1][0], d[2][0])))
    for d, cum in zip(ds, ("Câu a", "Câu b", "Câu c", "Câu d")):
        ev.append((1, cum, VGroup(d[1][1], d[2][1])))
    return ev


def s17():
    ev = [(0, "Bài tập sáu chấm mười hai", khung(17, H4, "Bài tập 6.12. Cổng Trường Đại học Bách khoa Hà Nội", CAM))]
    ev.append(hinh_o(0, "Cổng", "h17", (40, 94, 376, 407)))
    ev += the((429, 94, 492, 204), "ĐỀ BÀI", CAM, muc(0, [
        ("Cổng có", "Cổng có dạng một parabol, khoảng cách giữa hai chân cổng là 8 m, chiều cao của cổng tính từ một điểm trên mặt đất cách chân cổng 0,5 m là 2,93 m. An tính ra chiều cao của cổng là 12 m, Bình nói kết quả đó không chính xác. Ai đúng?"),
        ("Gợi ý", GY + "gốc toạ độ tại một chân cổng, tính tung độ đỉnh.")]), 18)
    ev += the((429, 306, 492, 195), "LỜI GIẢI", LUC, muc(1, [
        ("Chọn hệ", "• Chọn hệ trục có gốc O là một chân cổng, chân kia là (8; 0). Khi đó y = ax(x − 8)."),
        ("Đi qua", "• Đi qua (0,5; 2,93): a = {f:2,93|0,5 · (−7,5)} ≈ −0,781."),
        ("Chiều cao", "• Chiều cao cổng ứng với x = 4: y = −16a ≈ 12,5 (m)."),
        ("Vậy", "Vậy kết quả của An không chính xác, {n:Bình nói đúng}.")]), 18)
    return ev


def s18a():
    ev = [(0, "Bài tập sáu chấm mười ba", khung(18, H4, "Bài tập 6.13 (SGK trang 16)", CAM))]
    ev += the((40, 94, 881, 165), "BÀI 6.13", XANH, muc(0, [
        ("Bác Hùng", "Bác Hùng dùng 40 m lưới thép gai rào thành một mảnh vườn hình chữ nhật."),
        ("Câu a", "a) Tính diện tích theo chiều rộng x (mét)."),
        ("Câu b", "b) Tìm kích thước để diện tích lớn nhất."),
        ("Gợi ý", GY + "chu vi mảnh vườn bằng chiều dài tấm lưới.")]), 21)
    ev += the((40, 273, 881, 228), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) Chiều dài 20 − x (m), S(x) = −x² + 20x (m²)."),
        ("Câu b", "b) S(x) = −(x − 10)² + 100 ≤ 100."),
        ("Diện tích lớn", "Diện tích lớn nhất là 100 m² khi mảnh vườn là hình vuông cạnh {b:10 m}.")]), 23)
    return ev


def s18b():
    ev = [(0, "Bài tập sáu chấm mười bốn", khung(18, H4, "Bài tập 6.14 (SGK trang 17)", CAM))]
    ev += the((40, 94, 881, 142), "BÀI 6.14", NGOC, muc(0, [
        ("Quỹ đạo", "Quỹ đạo của vật ném lên từ gốc O là parabol y = {f:−3|1000}x² + x."),
        ("Câu a", "a) Tìm độ cao cực đại.      b) Tính tầm xa."),
        ("Gợi ý", GY + "độ cao cực đại là tung độ đỉnh; chạm đất khi y = 0.")]), 20)
    ev.append(trong(0, "Quỹ đạo", (486, 250, 434, 251)))
    ev += the((40, 250, 434, 251), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) Đỉnh: x = {f:500|3}, độ cao cực đại {f:250|3} ≈ 83,3 (m)."),
        ("Câu b", "b) y = 0 khi x = 0 hoặc x = {f:1000|3}."),
        ("Tầm xa", "Tầm xa: ≈ 333,3 (m).")]), 21)
    ev.append(hinh_o(1, "Câu a", "h18", (486, 250, 434, 251)))
    return ev


def s19():
    ev = [(0, "Em có biết", khung(19, "MỞ RỘNG", "Em có biết? Parabol quanh ta", CAM))]
    for i, cum in enumerate(("Đường đi", "tia nước", "tia lửa")):
        ev.append(hinh_o(0, cum, "h19" + "abc"[i], (40 + 298 * i, 94, 285, 219)))
    ev += the((40, 325, 285, 176), "VẬT NÉM LÊN THẲNG ĐỨNG", XANH, muc(0, [
        ("Vật ném", "y(t) = y{_:0} + v{_:0}t − {f:1|2}gt²"),
        ("trong đó", "y{_:0}: độ cao ban đầu; v{_:0}: vận tốc ban đầu; g ≈ 9,8 m/s².")]), 19)
    ev += the((338, 325, 285, 176), "VẬT NÉM XIÊN GÓC α", NGOC, muc(1, [
        ("Vật ném", "y = {f:−g|2v{_:0}² cos² α}x² + x tan α + h"),
        ("trong đó", "h: độ cao ban đầu; v{_:0}: vận tốc ban đầu.")]), 19)
    ev += the((635, 325, 285, 176), "DOANH THU BÁN HÀNG", CAM, muc(1, [
        ("Trong bán", "Nếu số sản phẩm bán được là n = a − bx thì doanh thu"),
        ("doanh thu e", "R(x) = x(a − bx) = ax − bx²")]), 19)
    return ev


def s20():
    ev = [(0, "Sơ đồ", khung(20, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("HÀM SỐ BẬC HAI", [
        ("Định nghĩa", "ĐỊNH NGHĨA", XANH, ["y = ax² + bx + c, a ≠ 0", "D = ℝ"]),
        ("Parabol", "PARABOL", NGOC, [f"Đỉnh {DINH}", "Trục x = −{f:b|2a}"]),
        ("Tính chất", "TÍNH CHẤT", CAM, ["a > 0: giảm rồi tăng, có giá trị nhỏ nhất.",
                                         "a < 0: tăng rồi giảm, có giá trị lớn nhất."]),
        ("Ứng dụng", "ỨNG DỤNG", TIM, ["Diện tích lớn nhất.", "Cổng, cầu, quỹ đạo vật ném."])], "Sơ đồ")


def s21():
    return trang_ket([("Một, học", "{b:1.} Học thuộc công thức đỉnh, trục đối xứng và tính chất của hàm số bậc hai."),
                      ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 6.7 đến 6.14 (SGK trang 16, 17)."),
                      ("Ba, tìm", "{b:3.} Tìm và chụp ảnh một công trình có dạng parabol ở địa phương em."),
                      ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Bài 18. Dấu của tam thức bậc hai.")])


class BacHai1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
    so_doan = [1, 2, 5, 4, 2, 2, 3, 3, 2, 2, 2]
    loi_doc, giong = "loi_doc_bac_hai_p1_toan10.md", "giong_bac_hai_p1"
    ket, hieu_ung = False, True
    chu_chay = True


class BacHai2(BaiGiang):
    slide = [s12, s13, s14a, s14b, s15, s16a, s16b, s17, s18a, s18b, s19, s20, s21]
    so_doan = [2, 2, 1, 1, 3, 2, 2, 2, 2, 2, 2, 1, 1]
    loi_doc, giong = "loi_doc_bac_hai_p2_toan10.md", "giong_bac_hai_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 12
    chu_chay = True
