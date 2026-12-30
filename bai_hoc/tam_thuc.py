"""Bài 18 Dấu của tam thức bậc hai (Toán 10 KNTT), theo 17 slide PowerPoint, chia hai video."""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 18: Dấu của tam thức bậc hai",
        chan="Bài giảng điện tử Toán 10  •  Chương VI: Hàm số, đồ thị và ứng dụng",
        so_trang=17, hinh="hinh_tam_thuc")

# f, g (tên hàm), m (tham số) và các tích viết liền in nghiêng như PPT
_nghieng = khung_ppt.khoang_nghieng
_THEM = re.compile(r"(?<![^\W\d_])(?:ax|bx)(?![^\W\d_])|(?<![^\W\d_])(?:ax|bx)(?=[²₀])|(?<=\d)ac(?![^\W\d_])"
                   r"|(?<![^\W\d_])ac(?= =| −|,| \()|(?<![^\W\d_])[fg](?=\()|(?<![^\W\d_])g(?= ≈)"
                   r"|(?<![^\W\d_])m(?=²| để| <|\))|(?<=\d)m(?=[ )+])|(?<![^\W\d_])x(?=⁴)|(?<=\()m(?= \+ 1)")


def _them(s):
    ra = list(_nghieng(s))
    for x in _THEM.finditer(s):
        a, b = x.span()
        if x[0] == "m" and re.search(r"\d\s$", s[:a]):
            continue  # "48 m²" là đơn vị mét
        ra.append((a, b))
    return sorted(set(ra))


khung_ppt.khoang_nghieng = _them

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


def trong(d, cum, o):
    """Khung trắng giữ chỗ cho hình chưa được hiện."""
    return (d, cum, khung_hinh(o))


def dong(o, d, cum, s, mau=LUC, co=20):
    """Ô kết luận một, hai dòng, không nhãn."""
    x, y, w, h = pt(*o)
    k = khoi(s, co, w - 32)
    return (d, cum, VGroup(hop(x, y, w, h, mau, NEN[mau]), dat(k, x + 16, y + (h - k.cao) / 2)))


def xet_dau(o, a, b, ham, dau, co=19, mau=XANH):
    """Bảng xét dấu tại (x, y, rộng) pt: nghiệm a < b, dau = 3 dấu."""
    x, y, rong = o
    c = rong * 0.16
    cot = [c] + [(rong - c) / 7] * 7
    d = ["{r:%s}" % v for v in (dau[0], "0", dau[1], "0", dau[2])]
    t, ds = bang(*pt(x, y), pt(*cot), ["x", "−∞", "", a, "", b, "", "+∞"], [[ham, ""] + d + [""]], co, 34, mau)
    return VGroup(t, *[VGroup(*c_) for c_ in ds[0]])


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG VI: HÀM SỐ, ĐỒ THỊ VÀ ỨNG DỤNG", "BÀI 18", "DẤU CỦA TAM THỨC BẬC\u00a0HAI",
                     "Nguồn: SGK Toán 10 Tập 2, Dấu của tam thức bậc hai, trang 19 – 24",
                     ["Nhận biết tam thức bậc hai.", "Giải thích định lí về dấu của tam thức bậc hai.",
                      "Giải bất phương trình bậc hai.", "Vận dụng vào bài toán thực tiễn."],
                     "h1", "chương sáu", "bài mười tám",
                     cum_muc_tieu=["nhận biết tam thức", "giải thích định lí", "giải bất phương trình",
                                   "vận dụng vào bài toán"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Rào vườn với diện tích không nhỏ hơn 48 m²", XANH))]
    ev.append(hinh_o(0, "Rào vườn", "h2", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 150), "TÌNH HUỐNG", CAM, muc(0, [
        ("Xét bài toán", "Xét bài toán rào vườn ở Bài 17, nhưng ta trả lời câu hỏi: Hai cột góc hàng rào cần phải cắm cách bờ tường bao nhiêu mét để mảnh đất được rào chắn có diện tích {o:không nhỏ hơn 48 m²}?")]), 20)
    ev += the((414, 257, 506, 131), "PHÂN TÍCH", XANH, muc(0, [
        ("Phân tích", "Diện tích mảnh đất là S(x) = −2x² + 20x với 0 < x < 10."),
        ("Yêu cầu", "Yêu cầu: −2x² + 20x ≥ 48, hay 2x² − 20x + 48 ≤ 0.")]), 20)
    ev += the((414, 401, 506, 100), "DẪN DẮT", NGOC, muc(0, [
        ("Để trả lời", "Để trả lời, ta cần biết {t:dấu} của biểu thức 2x² − 20x + 48 khi x thay đổi.")]), 20)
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
    ev = [(0, "Một, tam thức", khung(3, H2, "1. Tam thức bậc hai", NGOC))]
    ev += the((40, 94, 434, 153), "HĐ1", XANH, muc(0, [
        ("Chỉ ra", "Chỉ ra một đặc điểm chung của các biểu thức: A = 0,5x²;  B = 1 − x²;"),
        ("C bằng", "C = x² + x + 1;  D = (1 − x)(2x + 1)."),
        ("Gợi ý", GY + "thu gọn, rồi xem số mũ lớn nhất của x.")]) + muc(1, [
        ("Đều là", "Đều là {t:đa thức bậc hai} của biến x.")]), 19)
    ev += the((486, 94, 434, 153), "ĐỊNH NGHĨA", NGOC, muc(2, [
        ("Định nghĩa", "{t:Tam thức bậc hai} (đối với x) là biểu thức có dạng ax² + bx + c, trong đó a, b, c là những số thực cho trước (với a ≠ 0), được gọi là các hệ số của tam thức bậc hai.")]), 19)
    ev.append(dong((40, 255, 881, 38), 3, "Luyện tập", "{t:Luyện tập 1.} Biểu thức nào sau đây là tam thức bậc hai?", TIM, 19))
    o = [(40, 300, 434, 48), (486, 300, 434, 48), (40, 354, 434, 48), (486, 354, 434, 48)]
    da = ["3x + 2{c:x} + 1", "−5x⁴ + 3x² + 4", "−{f:2|3}x² + 7x − 4", "({f:1|x})² + 2 · {f:1|x} + 3"]
    for q, ky, s, cum in zip(o, "ABCD", da, ["A, ba", "B, trừ", "C, trừ", "D, bình"]):
        ev.append((3, cum, phuong_an(q, ky, s)))
    ev.append((3, "Gợi ý", dat(khoi(GY + "đối chiếu với định nghĩa, chú ý biến và số mũ của biến.", 17, 1150), 56, 540)))
    ev.append((4, "Chọn C", phuong_an(o[2], "C", da[2], True)))
    x, y, w, h = pt(40, 424, 881, 80)
    k1 = khoi("{o:Chú ý.} Nghiệm của phương trình ax² + bx + c = 0 cũng được gọi là nghiệm của tam thức.", 18, w - 32)
    k2 = khoi("Δ = b² − 4ac và Δ′ = b′² − ac (với b = 2b′) là {o:biệt thức} và {o:biệt thức thu gọn} của tam thức.", 18, w - 32)
    ev.append((4, "Chú ý", VGroup(hop(x, y, w, h, CAM, NEN[CAM]), dat(k1, x + 16, y + 16))))
    ev.append((4, "Đen ta bằng", dat(k2, x + 16, y + 58)))
    return ev


def s4a():
    ev = [(0, "Khám phá", khung(4, H2, "Khám phá dấu của tam thức qua đồ thị", NGOC))]
    ev.append(hinh_o(0, "Hoạt động hai", "h4a", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 195), "HĐ2.  a = 1 > 0", XANH, muc(0, [
        ("Cho", "Cho f(x) = x² − 4x + 3."),
        ("Câu a", "a) Tính f(0), f(1), f(2), f(3), f(4)."),
        ("Câu b", "b), c) Trên mỗi khoảng, đồ thị nằm phía trên hay phía dưới Ox; f(x) cùng dấu hay trái dấu với a?"),
        ("Gợi ý", GY + "chia khoảng theo giao điểm với trục hoành.")]), 19)
    ev += the((414, 299, 506, 202), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) f(0) = 3, f(1) = 0, f(2) = −1, f(3) = 0, f(4) = 3."),
        ("Câu b", "b) Trên (−∞; 1) và (3; +∞): đồ thị {b:phía trên} Ox, f(x) cùng dấu với a."),
        ("Câu c", "c) Trên (1; 3): đồ thị {b:phía dưới} Ox, f(x) trái dấu với a.")]), 20)
    return ev


def s4b():
    ev = [(0, "Hoạt động ba", khung(4, H2, "Khám phá dấu của tam thức (HĐ3)", NGOC))]
    ev.append(hinh_o(0, "Hoạt động ba", "h4b", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 138), "HĐ3.  a = −2 < 0", XANH, muc(0, [
        ("Cho", "Cho g(x) = −2x² + x + 3."),
        ("Quan sát", "Cho biết dấu của g(x) trên từng khoảng, cùng dấu hay trái dấu với a."),
        ("Gợi ý", GY + "làm như HĐ2, bề lõm quay xuống.")]), 19)
    ev += the((414, 240, 506, 150), "LỜI GIẢI", LUC, muc(1, [
        ("Trên", "• Trên (−∞; −1) và ({f:3|2}; +∞): đồ thị phía dưới Ox, g(x) < 0, cùng dấu với a."),
        (("Trên", 80), "• Trên (−1; {f:3|2}): đồ thị phía trên Ox, g(x) > 0, trái dấu với a.")]), 19)
    ev += the((414, 398, 506, 103), "NHẬN XÉT", CAM, muc(1, [
        ("Nhận xét", "Nếu tam thức có hai nghiệm phân biệt x{_:1} < x{_:2} thì f(x) {o:cùng dấu} với a ở ngoài đoạn hai nghiệm và {o:trái dấu} với a ở trong khoảng hai nghiệm.")]), 18)
    return ev


def s5():
    ev = [(0, "Hoạt động bốn", khung(5, H2, "Vị trí của đồ thị so với trục Ox (HĐ4)", NGOC))]
    ev += the((40, 94, 147, 130), "a > 0", XANH, muc(0, [("a lớn hơn không", "Parabol quay bề lõm lên trên.")]), 18)
    ev += the((40, 232, 147, 130), "a < 0", CAM, muc(0, [("a nhỏ hơn không", "Parabol quay bề lõm xuống dưới.")]), 18)
    for i, n in enumerate("abc"):
        ev.append(hinh_o(0, "a lớn hơn không", "h5" + n, (200 + 244.5 * i, 94, 232, 130)))
    for i, n in enumerate("def"):
        ev.append(hinh_o(0, "a nhỏ hơn không", "h5" + n, (200 + 244.5 * i, 232, 232, 130)))
    cac = [154, 242, 242, 243]
    tren = [["a > 0", "Nằm hoàn toàn phía trên Ox", "Phía trên Ox, tiếp xúc Ox",
             "Phía dưới Ox khi x{_:1} < x < x{_:2}, phía trên khi x < x{_:1} hoặc x > x{_:2}"],
            ["a < 0", "Nằm hoàn toàn phía dưới Ox", "Phía dưới Ox, tiếp xúc Ox",
             "Phía trên Ox khi x{_:1} < x < x{_:2}, phía dưới khi x < x{_:1} hoặc x > x{_:2}"]]
    t, ds = bang(*pt(40, 370), pt(*cac), ["", "Δ < 0", "Δ = 0", "Δ > 0"],
                 [[h[0]] + ["{r:%s}" % v if "{" not in v else v for v in h[1:]] for h in tren], 16, 46, NGOC)
    ev.append((0, "hoàn thành bảng", VGroup(t, *[VGroup(VGroup(*d[0]), *[c[0] for c in d[1:]]) for d in ds])))
    ev.append((0, "Gợi ý", dat(khoi(GY + "số giao điểm với trục hoành bằng số nghiệm của tam thức.", 14, 1100), 56, 655)))
    cum = [["đồ thị nằm hoàn toàn", "đồ thị phía trên", "đồ thị phía dưới"],
           [("đồ thị nằm hoàn toàn", 200), ("đồ thị phía dưới", 200), ("đồ thị phía trên", 200)]]
    for d, c3 in zip(ds, cum):
        for j, c in enumerate(c3, 1):
            ev.append((1, c, d[j][1]))
    return ev


def s6():
    ev = [(0, "Định lí", khung(6, H2, "Định lí về dấu tam thức bậc hai", NGOC))]
    ev += the((40, 94, 881, 230), "ĐỊNH LÍ", NGOC, muc(0, [
        ("Cho tam thức", "Cho tam thức bậc hai f(x) = ax² + bx + c (a ≠ 0)."),
        ("Nếu", "• Nếu Δ < 0 thì f(x) {t:cùng dấu} với hệ số a với mọi x ∈ ℝ."),
        (("Nếu", 100), "• Nếu Δ = 0 thì f(x) {t:cùng dấu} với hệ số a với mọi x ≠ −{f:b|2a} và f(−{f:b|2a}) = 0."),
        (("Nếu đen ta lớn", 0), "• Nếu Δ > 0 thì f(x) có hai nghiệm phân biệt x{_:1} < x{_:2}. Khi đó f(x) {t:cùng dấu} với a với mọi x ∈ (−∞; x{_:1}) ∪ (x{_:2}; +∞); f(x) {t:trái dấu} với a với mọi x ∈ (x{_:1}; x{_:2}).")]), 21)
    ev.append(hinh_o(0, "Mẹo nhớ", "h6", (40, 332, 550, 169)))
    ev += the((602, 332, 318, 169), "MẸO NHỚ", CAM, muc(0, [
        ("Mẹo nhớ", "Khi Δ > 0: {o:“Trong trái, ngoài cùng”}."),
        ("Có thể thay", "Có thể thay Δ bởi Δ′.")]), 21)
    return ev


def s7():
    ev = [(0, "Ví dụ một", khung(7, H2, "Ví dụ 1. Xét dấu tam thức bậc hai", NGOC))]
    ev += the((40, 94, 881, 100), "ĐỀ BÀI", XANH, muc(0, [
        ("Xét dấu", "Xét dấu các tam thức: a) f(x) = x² + x + 1;  b) g(x) = −{f:3|2}x² + 9x − {f:27|2};  c) h(x) = 2x² + 6x − 8."),
        ("Gợi ý", GY + "tính Δ hoặc Δ′, xác định dấu của a, rồi áp dụng định lí.")]), 19)
    ev += the((40, 201, 434, 100), "CÂU a", LUC, muc(1, [
        ("Câu a", "Δ = −3 < 0 và a = 1 > 0 nên f(x) > 0 với mọi x ∈ ℝ.")]), 19)
    ev += the((486, 201, 434, 100), "CÂU b", LUC, muc(1, [
        ("Câu b", "Δ = 0 và a = −{f:3|2} < 0 nên g(x) có nghiệm kép x = 3 và g(x) < 0 với mọi x ≠ 3.")]), 19)
    ev += the((40, 308, 881, 72), "CÂU c", LUC, muc(1, [
        ("Câu c", "Δ′ = 25 > 0, a = 2 > 0, hai nghiệm phân biệt x{_:1} = −4; x{_:2} = 1. Bảng xét dấu:")]), 19)
    ev.append((1, "Lập bảng", xet_dau((40, 387, 881), "−4", "1", "h(x)", "+−+", 18, NGOC)))
    ev.append(dong((40, 462, 881, 40), 1, "Vậy", "h(x) > 0 với mọi x ∈ (−∞; −4) ∪ (1; +∞) và h(x) < 0 với mọi x ∈ (−4; 1).", LUC, 19))
    return ev


def s8():
    ev = [(0, "Luyện tập hai", khung(8, H3, "Luyện tập 2 (SGK trang 22)", XANH))]
    ev += the((40, 94, 881, 94), "ĐỀ BÀI", NGOC, muc(0, [
        ("Xét dấu", "Xét dấu các tam thức: a) −3x² + x − {c:2};   b) x² + 8x + 16;   c) −2x² + 7x − 3."),
        ("Gợi ý", GY + "tính biệt thức, tìm nghiệm nếu có, rồi xét dấu theo định lí.")]), 19)
    ev += the((40, 195, 434, 98), "CÂU a", LUC, muc(1, [
        ("Câu a", "Δ = 1 − 12{c:2} < 0 và a = −3 < 0 nên tam thức {g:âm} với mọi x ∈ ℝ.")]), 19)
    ev += the((486, 195, 434, 98), "CÂU b", LUC, muc(1, [
        ("Câu b", "Δ = 0, a = 1 > 0, nghiệm kép x = −4 nên tam thức {g:dương} với mọi x ≠ −4.")]), 19)
    ev += the((40, 300, 881, 76), "CÂU c", LUC, muc(1, [
        ("Câu c", "Δ = 25 > 0, a = −2 < 0, hai nghiệm x{_:1} = {f:1|2}; x{_:2} = 3.")]), 20)
    ev.append((1, "Lập bảng", xet_dau((40, 383, 881), "{f:1|2}", "3", "f(x)", "−+−", 18)))
    ev.append(dong((40, 462, 881, 42), 1, "Vậy", "f(x) > 0 với x ∈ ({f:1|2}; 3); f(x) < 0 với x ∈ (−∞; {f:1|2}) ∪ (3; +∞).", LUC, 17))
    return ev


# ---------- Phần 2 ----------
def s9():
    ev = [(0, "Hai, bất", khung(9, H2, "2. Bất phương trình bậc hai", NGOC))]
    ev += the((40, 94, 881, 104), "HĐ5", XANH, muc(0, [
        ("Mảnh đất", "Mảnh đất có diện tích không nhỏ hơn 48 m²: −2x² + 20x ≥ 48, hay 2x² − 20x + 48 ≤ 0 (1). Đây là một {b:bất phương trình bậc hai}.")]), 20)
    ev += the((40, 206, 881, 188), "ĐỊNH NGHĨA", NGOC, muc(0, [
        ("Định nghĩa", "• {t:Bất phương trình bậc hai} ẩn x là bất phương trình có dạng ax² + bx + c > 0 (hoặc ≥ 0, < 0, ≤ 0), trong đó a, b, c là những số thực đã cho và a ≠ 0."),
        ("Số thực", "• Số thực x{_:0} gọi là một {t:nghiệm} của ax² + bx + c > 0 nếu ax{_:0}² + bx{_:0} + c > 0. Tập hợp gồm tất cả các nghiệm gọi là {t:tập nghiệm}."),
        ("Giải bất", "• {t:Giải} bất phương trình bậc hai là tìm tập nghiệm của nó.")]), 19)
    return ev + buoc(404, 97, [("Bước một", "Đưa về dạng một vế bằng 0."), ("Bước hai", "Xét dấu tam thức bậc hai."),
                               ("Bước ba", "Chọn khoảng phù hợp, kết luận tập nghiệm.")])


def s10():
    ev = [(0, "Ví dụ hai", khung(10, H2, "Ví dụ 2. Giải bất phương trình", NGOC))]
    ev += the((40, 94, 881, 94), "ĐỀ BÀI", XANH, muc(0, [
        ("Giải các", "Giải các bất phương trình: a) 3x² + x + 5 ≤ 0;   b) −3x² + 2{c:3}x − 1 ≥ 0;   c) −x² + 2x + 1 > 0."),
        ("Gợi ý", GY + "xét dấu vế trái, rồi chọn những x làm bất phương trình đúng.")]), 19)
    ev += the((40, 195, 434, 141), "CÂU a", LUC, muc(1, [
        ("Câu a", "Δ = −59 < 0, a = 3 > 0 nên 3x² + x + 5 > 0 với mọi x ∈ ℝ."),
        ("Bất phương trình vô", "Bất phương trình {t:vô nghiệm}.")]), 19)
    ev += the((486, 195, 434, 141), "CÂU b", LUC, muc(1, [
        ("Câu b", "Δ′ = 0, a = −3 < 0 nên vế trái âm với mọi x ≠ {f:{c:3}|3}."),
        ("Nghiệm duy", "Nghiệm duy nhất x = {f:{c:3}|3}.")]), 19)
    ev += the((40, 343, 881, 80), "CÂU c", LUC, muc(1, [
        ("Câu c", "Δ′ = 2 > 0, a = −1 < 0, hai nghiệm x{_:1} = 1 − {c:2}, x{_:2} = 1 + {c:2}. Tập nghiệm: S = (1 − {c:2}; 1 + {c:2}).")]), 19)
    ev.append((1, "Tập nghiệm", xet_dau((40, 431, 881), "1 − {c:2}", "1 + {c:2}", "f(x)", "−+−", 18)))
    return ev


def s11a():
    ev = [(0, "Ví dụ ba", khung(11, H2, "Ví dụ 3. Trở lại bài toán rào vườn", NGOC))]
    ev += the((40, 94, 881, 100), "ĐỀ BÀI", XANH, muc(0, [
        ("Giải bất", "Giải bất phương trình 2x² − 20x + 48 ≤ 0. Từ đó cho biết hai cột góc hàng rào phải cắm cách bờ tường bao nhiêu mét."),
        ("Gợi ý", GY + "tìm hai nghiệm của vế trái, rồi dùng “trong trái, ngoài cùng”.")]), 19)
    ev.append(trong(0, "Giải bất", (486, 202, 434, 299)))
    ev += the((40, 202, 434, 299), "LỜI GIẢI", LUC, muc(1, [
        ("Lời giải", "• f(x) = 2x² − 20x + 48 có hai nghiệm x{_:1} = 4; x{_:2} = 6 và a = 2 > 0."),
        ("Tập nghiệm", "• Tập nghiệm là đoạn [4; 6]."),
        ("Vậy", "Vậy hai cột góc phải cắm cách bờ tường {b:từ 4 m đến 6 m}.")]), 21)
    ev.append(hinh_o(1, "Lời giải", "h11", (486, 202, 434, 299)))
    return ev


def s11b():
    ev = [(0, "Luyện tập ba", khung(11, H3, "Luyện tập 3 (SGK trang 23)", XANH))]
    ev += the((40, 94, 881, 150), "ĐỀ BÀI", NGOC, muc(0, [
        ("Giải các", "Giải các bất phương trình:"),
        ("a, trừ", "a) −5x² + x − 1 ≤ 0;        b) x² − 8x + 16 ≤ 0;        c) x² − x + 6 > 0."),
        ("Gợi ý", GY + "tính Δ của từng vế trái.")]), 21)
    ev += the((40, 254, 881, 247), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) Δ = −19 < 0, a = −5 < 0 nên vế trái luôn âm. Tập nghiệm S = ℝ."),
        ("Câu b", "b) (x − 4)² ≤ 0 ⇔ x = 4. Tập nghiệm S = {4}."),
        ("Câu c", "c) Δ = −23 < 0, a = 1 > 0 nên vế trái luôn dương. Tập nghiệm S = ℝ.")]), 22)
    return ev


def s12():
    ev = [(0, "Vận dụng", khung(12, H4, "Vận dụng. Quả bóng được ném lên", CAM))]
    ev.append(hinh_o(0, "Quả bóng", "h12_de", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 195), "ĐỀ BÀI", CAM, muc(0, [
        ("Độ cao so", "Độ cao so với mặt đất của một quả bóng được ném lên theo phương thẳng đứng được mô tả bởi hàm số h(t) = −4,9t² + 20t + 1 (h tính bằng mét, t tính bằng giây). Trong khoảng thời điểm nào quả bóng sẽ ở độ cao trên 5 m so với mặt đất?"),
        ("Gợi ý", GY + "viết thành bất phương trình bậc hai ẩn t.")]), 19)
    ev += the((414, 297, 506, 204), "LỜI GIẢI", LUC, muc(1, [
        ("Lời giải", "h(t) > 5 ⇔ −4,9t² + 20t − 4 > 0."),
        ("Đen ta phẩy", "Δ′ = 10² − 4,9 · 4 = 80,4 > 0, hai nghiệm t{_:1} ≈ 0,21; t{_:2} ≈ 3,87."),
        ("Hệ số", "Hệ số a = −4,9 < 0 nên nghiệm là t{_:1} < t < t{_:2}."),
        ("Quả bóng ở", "Quả bóng ở độ cao trên 5 m trong khoảng từ {g:0,21 giây} đến {g:3,87 giây}.")]), 19)
    ev.append(hinh_o(1, "hai nghiệm", "h12", (40, 94, 362, 407)))
    return ev


def s13():
    ev = [(0, "Bài tập sáu chấm mười lăm", khung(13, H3, "Bài tập 6.15 (SGK trang 24)", XANH))]
    ev += the((40, 94, 881, 96), "ĐỀ BÀI", XANH, muc(0, [
        ("Xét dấu", "Xét dấu các tam thức: a) 3x² − 4x + 1;   b) x² + 2x + 1;   c) −x² + 3x − 2;   d) −x² + x − 1."),
        ("Gợi ý", GY + "tìm nghiệm trước, rồi kết hợp với dấu của a.")]), 19)
    ev += the((40, 196, 434, 96), "CÂU a", LUC, muc(1, [("Câu a", "Hai nghiệm {f:1|3} và 1; a = 3 > 0.")]), 20)
    ev.append((1, "Tam thức dương ở ngoài", xet_dau((40, 300, 434), "{f:1|3}", "1", "f(x)", "+−+", 17, NGOC)))
    ev += the((40, 395, 434, 106), "CÂU b", LUC, muc(1, [
        ("Câu b", "Δ = 0, nghiệm kép x = −1, a > 0: tam thức {g:dương} với mọi x ≠ −1.")]), 19)
    ev += the((486, 196, 434, 96), "CÂU c", LUC, muc(1, [("Câu c", "Hai nghiệm 1 và 2; a = −1 < 0.")]), 20)
    ev.append((1, "Tam thức âm ở ngoài", xet_dau((486, 300, 434), "1", "2", "f(x)", "−+−", 17, NGOC)))
    ev += the((486, 395, 434, 106), "CÂU d", LUC, muc(1, [
        ("Câu d", "Δ = −3 < 0, a = −1 < 0: tam thức {g:âm} với mọi x ∈ ℝ.")]), 19)
    return ev


def s14a():
    ev = [(0, "Bài tập sáu chấm mười sáu", khung(14, H3, "Bài tập 6.16 (SGK trang 24)", XANH))]
    ham = ["a) x² − 1 ≥ 0", "b) x² − 2x − 1 < 0", "c) −3x² + 12x + 1 ≤ 0", "d) 5x² + x + 1 ≥ 0"]
    da = ["{r:(−∞; −1] ∪ [1; +∞)}", "{r:(1 − }{c:2}{r:; 1 + }{c:2}{r:)}",
          "{r:(−∞; {f:6 − {c:39}|3}] ∪ [{f:6 + {c:39}|3}; +∞)}", "{r:ℝ (vì Δ = −19 < 0, a = 5 > 0)}"]
    ev += bang_giai(0, (40, 94, [337, 544]), ["Giải bất phương trình", "Tập nghiệm"],
                    [(de, f"Câu {k}", [h, s]) for de, k, h, s in zip(
                        ("a, ích", "b, ích", "c, trừ", "d, năm"), "abcd", ham, da)], 1, 20, XANH, 56)
    ev.append((0, "Gợi ý", dat(khoi(GY + "tìm nghiệm của vế trái, rồi chọn khoảng theo dấu của bất phương trình.", 20, 1150), 56, 450)))
    return ev


def s14b():
    ev = [(0, "Bài tập sáu chấm mười bảy", khung(14, H3, "Bài tập 6.17 (SGK trang 24)", XANH))]
    ev += the((40, 94, 881, 150), "BÀI 6.17", NGOC, muc(0, [
        ("Tìm", "Tìm m để tam thức x² + (m + 1)x + 2m + 3 dương với mọi x ∈ ℝ."),
        ("Gợi ý", GY + "hệ số a đã dương, hãy tìm điều kiện của Δ.")]), 23)
    ev += the((40, 254, 881, 247), "LỜI GIẢI", LUC, muc(1, [
        ("Vì", "Vì a = 1 > 0 nên điều kiện là Δ < 0 ⇔ (m + 1)² − 4(2m + 3) < 0"),
        ("tương đương em bình", "⇔ m² − 6m − 11 < 0"),
        ("tương đương em nằm", "⇔ 3 − 2{c:5} < m < 3 + 2{c:5}.")]), 24)
    return ev


def s15a():
    ev = [(0, "Bài tập sáu chấm mười tám", khung(15, H4, "Bài tập 6.18 (SGK trang 24)", CAM))]
    ev += the((40, 94, 881, 130), "BÀI 6.18", XANH, muc(0, [
        ("Một vật", "Một vật được ném thẳng đứng xuống dưới từ độ cao 320 m với vận tốc ban đầu v{_:0} = 20 m/s. Sau ít nhất bao nhiêu giây, vật đó cách mặt đất không quá 100 m?"),
        ("Gợi ý", GY + "lập công thức độ cao theo thời gian t, rồi giải bất phương trình.")]), 20)
    ev += the((40, 234, 881, 267), "LỜI GIẢI", LUC, muc(1, [
        ("Lấy", "• Lấy g ≈ 9,8 m/s², độ cao: h(t) = 320 − 20t − 4,9t²."),
        ("hát tê nhỏ", "• h(t) ≤ 100 ⇔ 4,9t² + 20t − 220 ≥ 0."),
        ("Do", "• Do t > 0 nên t ≥ {f:−10 + {c:1178}|4,9} ≈ 4,96."),
        ("Vậy sau", "Vậy sau ít nhất khoảng {b:4,96 giây}.")]), 22)
    return ev


def s15b():
    ev = [(0, "Bài tập sáu chấm mười chín", khung(15, H4, "Bài tập 6.19 (SGK trang 24)", CAM))]
    ev += the((40, 94, 668, 174), "BÀI 6.19", NGOC, muc(0, [
        ("Đường tròn", "Đường tròn đường kính AB = 4, AM = x. Tìm x để S(x) không vượt quá một nửa tổng diện tích hai hình tròn nhỏ."),
        ("Gợi ý", GY + "hai hình tròn nhỏ có đường kính AM và MB; S(x) là phần còn lại.")]), 21)
    ev.append(hinh_o(0, "Đường tròn", "h15", (720, 94, 201, 174)))
    ev += the((40, 278, 881, 223), "LỜI GIẢI", LUC, muc(1, [
        ("Tổng", "• Tổng diện tích hai hình tròn nhỏ: T = π · {f:x² + (4 − x)²|4}; S(x) = 4π − T."),
        ("ét ích nhỏ", "• S(x) ≤ {f:1|2}T ⇔ 4π ≤ {f:3|2}T ⇔ 3x² − 12x + 8 ≥ 0."),
        ("Do", "• Do 0 ≤ x ≤ 4 nên 0 ≤ x ≤ {f:6 − 2{c:3}|3} hoặc {f:6 + 2{c:3}|3} ≤ x ≤ 4.")]), 21)
    return ev


def s16():
    ev = [(0, "Sơ đồ", khung(16, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("DẤU TAM THỨC BẬC HAI", [
        ("Tam thức:", "TAM THỨC", XANH, ["f(x) = ax² + bx + c, a ≠ 0", "Δ = b² − 4ac"]),
        ("Đen ta nhỏ", "Δ < 0", NGOC, ["f(x) cùng dấu với a với mọi x."]),
        ("Đen ta bằng không", "Δ = 0", CAM, ["f(x) cùng dấu với a với mọi x ≠ −{f:b|2a}."]),
        ("Đen ta lớn", "Δ > 0", TIM, ["“Trong trái, ngoài cùng”.", "Lập bảng xét dấu."])], "Sơ đồ")


def s17():
    return trang_ket([("Một, học", "{b:1.} Học thuộc định lí về dấu tam thức bậc hai."),
                      ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 6.15 đến 6.19 (SGK trang 24)."),
                      ("Ba, dùng", "{b:3.} Dùng máy tính cầm tay kiểm tra lại nghiệm của các bất phương trình đã giải."),
                      ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Bài 19. Phương trình quy về phương trình bậc hai.")])


class TamThuc1(BaiGiang):
    slide = [s1, s2, s3, s4a, s4b, s5, s6, s7, s8]
    so_doan = [1, 1, 5, 2, 2, 2, 1, 2, 2]
    loi_doc, giong = "loi_doc_tam_thuc_p1_toan10.md", "giong_tam_thuc_p1"
    ket, hieu_ung = False, True
    chu_chay = True


class TamThuc2(BaiGiang):
    slide = [s9, s10, s11a, s11b, s12, s13, s14a, s14b, s15a, s15b, s16, s17]
    so_doan = [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1]
    loi_doc, giong = "loi_doc_tam_thuc_p2_toan10.md", "giong_tam_thuc_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 9
    chu_chay = True
