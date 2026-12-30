"""Bài 22 Đường tròn trong mặt phẳng toạ độ (Toán 10 KNTT), theo 17 slide PowerPoint, chia hai video."""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 22: Đường tròn trong mặt phẳng toạ độ",
        chan="Bài giảng điện tử Toán 10  •  Chương VII: Phương pháp toạ độ trong mặt phẳng",
        so_trang=17, hinh="hinh_duong_tron")

# các tích viết liền in nghiêng như PPT; số La Mã, số hình, "SGK" đứng thẳng
_nghieng = khung_ppt.khoang_nghieng
_THEM = re.compile(r"(?<![^\W\d_])(?:ax|by|xy)(?![^\W\d_])|π[xy]")


def _them(s):
    ra = set(_nghieng(s))
    ra |= {(a, b) for a, b in (x.span() for x in _THEM.finditer(s)) if not any(c < b and a < d for c, d in ra)}
    return sorted((a, b) for a, b in ra if s[a:b] not in ("VII", "SGK") and not re.search(r"\d\.\d$", s[:a]))


khung_ppt.khoang_nghieng = _them

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"

PT1 = "(x − a)² + (y − b)² = R²"
PT2 = "x² + y² − 2ax − 2by + c = 0"
DK = "a² + b² − c"
CAN = "{c:a² + b² − c}"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG VII: PHƯƠNG PHÁP TOẠ ĐỘ TRONG MẶT PHẲNG", "BÀI 22",
                     "ĐƯỜNG TRÒN TRONG\nMẶT PHẲNG TOẠ ĐỘ",
                     "Nguồn: SGK Toán 10 Tập 2, trang 43 – 47",
                     ["Lập phương trình đường tròn.", "Xác định tâm và bán kính từ phương trình.",
                      "Lập phương trình tiếp tuyến tại một điểm.", "Vận dụng vào bài toán thực tiễn."],
                     "h1", "chương bảy", "bài hai mươi hai",
                     cum_muc_tieu=["lập được phương trình đường tròn", "xác định được", "lập được phương trình tiếp",
                                   "vận dụng"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Thiết kế bể sục trong hồ bơi", XANH))]
    ev.append(hinh_o(0, "Hoạt động một", "h2", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 209), "TÌNH HUỐNG", CAM, muc(0, [
        ("Tình huống", "Bên trong một hồ bơi, người ta dự định thiết kế hai bể sục nửa hình tròn bằng nhau và một bể sục hình tròn để người bơi có thể ngồi tựa lưng vào thành các bể sục thư giãn."),
        ("Tìm bán kính", "Tìm bán kính của các bể sục để tổng chu vi của ba bể là 32 m mà tổng diện tích là nhỏ nhất.")]), 21)
    ev += the((414, 315, 506, 186), "DẪN DẮT", NGOC, muc(0, [
        ("Cũng như", "Cũng như đối với đường thẳng, việc đại số hoá đường tròn gồm hai bước:"),
        ("thiết lập phương trình", "• Thiết lập {n:phương trình của đường tròn}."),
        ("rồi chuyển", "• Chuyển các yếu tố liên quan tới đường tròn từ hình học sang đại số.")]), 21)
    return ev


def s3():
    ev = [(0, "Một, phương", khung(3, H2, "1. Phương trình đường tròn", XANH))]
    ev.append(hinh_o(0, "Một, phương", "h3", (40, 94, 347, 407)))
    ev += the((400, 94, 521, 226), "HĐ1", XANH, muc(0, [
        ("Cho đường tròn", "Cho đường tròn (C), tâm I(a; b), bán kính R. Điểm M(x; y) thuộc (C) khi và chỉ khi toạ độ của nó thoả mãn điều kiện đại số nào?"),
        ("Gợi ý", GY + "tính khoảng cách từ M đến tâm theo toạ độ.")])
        + muc(1, [("Lời giải", "M ∈ (C) ⇔ IM = R"),
                  ("khi và chỉ khi căn", "⇔ {c:(x − a)² + (y − b)²} = R.")]), 21)
    ev += the((400, 330, 521, 171), "KẾT LUẬN", NGOC, muc(2, [
        ("Kết luận", "Điểm M(x; y) thuộc {n:đường tròn} (C), tâm I(a; b), bán kính R khi và chỉ khi"),
        ("bán kính rờ khi", f"               {PT1}   (1)"),
        ("Ta gọi", "Ta gọi (1) là {n:phương trình của đường tròn} (C).")]), 22)
    return ev


def s4():
    ev = [(0, "Ví dụ một", khung(4, H2, "Ví dụ 1 và Luyện tập 1", XANH))]
    ev += the((40, 94, 881, 205), "VÍ DỤ 1", XANH, muc(0, [
        ("Tìm tâm", "Tìm tâm và bán kính của đường tròn (C): (x − 2)² + (y + 3)² = 16. Viết phương trình đường tròn (C′) có tâm J(2; −1) và có bán kính gấp đôi bán kính đường tròn (C)."),
        ("Gợi ý", GY + "đưa phương trình về đúng dạng để đọc tâm và bán kính.")])
        + muc(1, [("Viết", "• Viết (C) ở dạng (x − 2)² + (y − (−3))² = 4². Vậy (C) có tâm I(2; −3) và bán kính R = 4."),
                  ("Đường tròn C phẩy", "• (C′) có tâm J(2; −1), bán kính R′ = 2R = 8 nên có phương trình (x − 2)² + (y + 1)² = 64.")]), 20)
    ev += the((40, 307, 434, 194), "LUYỆN TẬP 1", NGOC, muc(2, [
        ("Luyện tập một", "Tìm tâm và bán kính của đường tròn (C): (x + 2)² + (y − 4)² = 7."),
        ("Gợi ý", GY + "chú ý dấu của toạ độ tâm.")])
        + muc(3, [("Lời giải", "(x − (−2))² + (y − 4)² = ({c:7})²."),
                  ("Vậy tâm", "Vậy tâm I(−2; 4), bán kính R = {c:7}.")]), 20)
    ev += the((486, 307, 434, 194), "LƯU Ý VỀ DẤU", CAM, muc(3, [
        ("Lưu ý", "• (x + 2)² = (x − (−2))² nên hoành độ tâm là −2."),
        ("Vế phải", "• Vế phải là R², muốn có R phải lấy căn bậc hai.")]), 21)
    return ev


def s5():
    ev = [(0, "Ví dụ hai", khung(5, H2, "Ví dụ 2. Dạng khai triển", XANH))]
    ev += the((40, 94, 881, 106), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho", f"Cho a, b, c là các hằng số. Tìm tập hợp những điểm M(x; y) thoả mãn phương trình {PT2} (2)."),
        ("Gợi ý", GY + "nhóm các số hạng chứa x, chứa y để tạo ra các bình phương.")]), 19)
    ev += the((40, 208, 881, 180), "LỜI GIẢI", LUC, muc(1, [
        ("Phương trình hai", f"(2) ⇔ (x − a)² + (y − b)² = {DK}."),
        ("Xét I", f"Xét I(a; b), phương trình trở thành IM² = {DK}  (3)."),
        ("Nếu a bình phương cộng bê bình phương trừ xê lớn", f"• Nếu {DK} > 0: tập hợp điểm M là đường tròn tâm I(a; b), bán kính R = {CAN}."),
        ("Nếu a bình phương cộng bê bình phương trừ xê bằng", f"• Nếu {DK} = 0: tập hợp điểm M chỉ gồm một điểm I(a; b)."),
        ("Nếu a bình phương cộng bê bình phương trừ xê bé", f"• Nếu {DK} < 0: tập hợp điểm M là tập rỗng.")]), 20)
    ev += the((40, 396, 881, 105), "KẾT LUẬN", NGOC, muc(2, [
        ("Kết luận", f"Phương trình {PT2} là phương trình của một đường tròn (C) khi và chỉ khi {DK} > 0."),
        ("Khi đó", f"Khi đó (C) có tâm I(a; b) và bán kính R = {CAN}.")]), 19)
    return ev


def s6():
    ev = [(0, "Luyện tập hai", khung(6, H3, "Luyện tập 2 (SGK trang 44)", NGOC))]
    ev += the((40, 94, 881, 90), "ĐỀ BÀI", NGOC, muc(0, [
        ("Phương trình nào", "Phương trình nào dưới đây là phương trình của một đường tròn? Tìm tâm, bán kính của đường tròn tương ứng.")]), 19)
    ev += bang_giai(0, (40, 192, [284, 327, 270]), ["Phương trình", "Phân tích", "Kết luận"], [
        ("Câu a", ("Câu a", 0), ["a) x² − y² − 2x + 4y − 1 = 0", "{r:Hệ số của x² và y² không bằng nhau}", "{r:Không phải}"]),
        ("Câu b", ("Câu b", 0), ["b) x² + y² − 2x + 4y + 6 = 0", "{r:a = 1; b = −2; c = 6; a² + b² − c = −1 < 0}", "{r:Không phải}"]),
        ("Câu c", ("Câu c", 0), ["c) x² + y² + 6x − 4y + 2 = 0", "{r:a = −3; b = 2; c = 2; a² + b² − c = 11 > 0}",
                                "{r:Đường tròn tâm I(−3; 2), R = {c:11}}"])], 1, 18, cao=46)
    ev += the((40, 380, 881, 121), "CÁC BƯỚC NHẬN DẠNG", CAM, muc(0, [
        ("Một, hệ số", "1. Hệ số của x² và y² bằng nhau, không có số hạng chứa xy."),
        ("Hai, xác định", "2. Xác định a, b, c (chú ý hệ số của x là −2a, của y là −2b)."),
        ("Ba, kiểm tra", f"3. Kiểm tra {DK} > 0.")]), 19)
    return ev


def s7():
    ev = [(0, "Ví dụ ba", khung(7, H2, "Ví dụ 3. Đường tròn đi qua ba điểm", XANH))]
    o = (40, 94, 362, 407)
    ev += [hinh_o(0, "Ví dụ ba", "h7_de", o), hinh_o(1, "Trung trực", "h7", o)]
    ev += the((414, 94, 506, 118), "ĐỀ BÀI", XANH, muc(0, [
        ("Viết phương trình", "Viết phương trình đường tròn (C) đi qua ba điểm A(2; 0), B(0; 4), C(−7; 3)."),
        ("Gợi ý", GY + "tâm cách đều ba điểm nên nằm trên các đường trung trực.")]), 20)
    ev += the((414, 220, 506, 281), "LỜI GIẢI", LUC, muc(1, [
        ("Trung điểm", "• Trung điểm của AB, AC là M(1; 2), N(−{f:5|2}; {f:3|2})."),
        ("Trung trực đen ta một", "• Trung trực Δ{_:1} của AB đi qua M, ⟨AB⟩(−2; 4) cùng phương ⟨n_1⟩(1; −2): x − 2y + 3 = 0."),
        ("Trung trực đen ta hai", "• Trung trực Δ{_:2} của AC đi qua N, ⟨AC⟩(−9; 3) cùng phương ⟨n_2⟩(3; −1): 3x − y + 9 = 0."),
        ("Tâm I", "• Tâm I: {h:x − 2y + 3 = 0|3x − y + 9 = 0} nên I(−3; 0), R = IA = 5."),
        (("Vậy", 0), "Vậy (C): (x + 3)² + y² = 25.")]), 19)
    return ev


def s8():
    ev = [(0, "Luyện tập ba", khung(8, H3, "Luyện tập 3 (SGK trang 45)", NGOC))]
    o = (559, 94, 362, 407)
    ev += [hinh_o(0, "Luyện tập ba", "h8_de", o), hinh_o(1, "Giải hệ", "h8", o)]
    ev += the((40, 94, 506, 126), "ĐỀ BÀI", NGOC, muc(0, [
        ("Viết phương trình", "Viết phương trình đường tròn (C) đi qua ba điểm M(4; −5), N(2; −1), P(3; −8)."),
        ("Gợi ý", GY + "gọi phương trình dạng khai triển rồi thay toạ độ ba điểm.")]), 20)
    ev += the((40, 228, 506, 273), "LỜI GIẢI", LUC, muc(1, [
        ("Gọi", f"Gọi (C): {PT2}."),
        ("thuộc C nên", "Vì M, N, P ∈ (C) nên:"),
        ("bốn mươi mốt", "  41 − 8a + 10b + c = 0;"),
        ("năm trừ bốn a", "  5 − 4a + 2b + c = 0;"),
        ("bảy mươi ba", "  73 − 6a + 16b + c = 0."),
        ("Giải hệ", "⇔ a = −1; b = −5; c = 1."),
        (("Rờ bằng căn", 0), f"R = {CAN} = {{c:1 + 25 − 1}} = 5."),
        (("Vậy", 0), "Vậy (C): (x + 1)² + (y + 5)² = 25.")]), 19)
    return ev


# ---------- Phần 2 ----------
def s9():
    ev = [(0, "Bài hai mươi hai", khung(9, H2, "2. Phương trình tiếp tuyến của đường tròn", XANH))]
    o = (40, 94, 347, 407)
    ev += [hinh_o(0, "Bài hai mươi hai", "h9_de", o), hinh_o(1, "Lời giải", "h9", o)]
    ev += the((400, 94, 521, 251), "HĐ2", XANH, muc(0, [
        ("Cho", "Cho (C): (x − 1)² + (y − 2)² = 25 và điểm M(4; −2)."),
        ("Câu a", "a) Chứng minh M ∈ (C).     b) Xác định tâm và bán kính."),
        ("Câu c", "c) Viết phương trình tiếp tuyến Δ của (C) tại M."),
        ("Gợi ý", GY + "tiếp tuyến vuông góc với bán kính tại tiếp điểm.")])
        + muc(1, [("Câu a", "a) (4 − 1)² + (−2 − 2)² = 25 nên M ∈ (C)."),
                  ("Câu b", "b) I(1; 2), R = 5."),
                  ("Câu c", "c) Δ ⊥ MI nên nhận ⟨MI⟩(−3; 4) làm vectơ pháp tuyến:"),
                  ("trừ ba nhân", "     −3(x − 4) + 4(y + 2) = 0 hay 3x − 4y − 20 = 0.")]), 20)
    ev += the((400, 353, 521, 148), "KẾT LUẬN", NGOC, muc(2, [
        ("Kết luận", "Cho M(x{_:0}; y{_:0}) thuộc (C): (x − a)² + (y − b)² = R² (tâm I(a; b))."),
        ("Tiếp tuyến đen ta", "Tiếp tuyến Δ của (C) tại M có vectơ pháp tuyến ⟨MI⟩ = (a − x{_:0}; b − y{_:0}) và phương trình"),
        ("và phương trình", "          (a − x{_:0})(x − x{_:0}) + (b − y{_:0})(y − y{_:0}) = 0")]), 19)
    return ev


def s10():
    ev = [(0, "Ví dụ bốn", khung(10, H2, "Ví dụ 4 và Luyện tập 4", XANH))]
    ev += the((40, 94, 434, 407), "VÍ DỤ 4", XANH, muc(0, [
        ("Cho", "Cho (C): (x + 1)² + (y − 3)² = 5. Điểm M(0; 1) có thuộc (C) không? Nếu có, viết phương trình tiếp tuyến tại M của (C)."),
        ("Gợi ý", GY + "thay toạ độ M, rồi tìm vectơ nối M với tâm.")])
        + muc(1, [("Lời giải", "• (0 + 1)² + (1 − 3)² = 5 nên M ∈ (C)."),
                  ("Tâm I", "• Tâm I(−1; 3), tiếp tuyến tại M có vectơ pháp tuyến ⟨MI⟩ = (−1; 2)."),
                  ("Phương trình:", "• Phương trình: −1(x − 0) + 2(y − 1) = 0 hay x − 2y + 2 = 0.")]), 21)
    ev += the((486, 94, 434, 278), "LUYỆN TẬP 4", NGOC, muc(2, [
        ("Luyện tập bốn", "Cho (C): x² + y² − 2x + 4y + 1 = 0. Viết phương trình tiếp tuyến Δ của (C) tại điểm N(1; 0)."),
        ("Gợi ý", GY + "tìm tâm từ dạng khai triển.")])
        + muc(3, [("Lời giải", "• a = 1, b = −2 nên tâm I(1; −2)."),
                  ("N I bằng", "• ⟨NI⟩ = (0; −2), phương trình:"),
                  ("không nhân ích", "  0(x − 1) − 2(y − 0) = 0 hay y = 0."),
                  ("Vậy đen ta", "Vậy Δ là trục hoành.")]), 20)
    o = (486, 380, 434, 121)
    ev += [hinh_o(2, "Luyện tập bốn", "h10_de", o), hinh_o(3, "Lời giải", "h10", o)]
    return ev


def s11a():
    ev = [(0, "Hoạt động bốn", khung(11, H4, "Vận dụng. Bán kính các bể sục", CAM))]
    ev.append(hinh_o(0, "Hoạt động bốn", "h2", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 407), "ĐỀ BÀI", CAM, muc(0, [
        ("Bên trong", "Bên trong một hồ bơi, người ta dự định thiết kế hai bể sục nửa hình tròn bằng nhau và một bể sục hình tròn."),
        ("Tìm bán kính", "Tìm bán kính của các bể sục để tổng chu vi của ba bể là 32 m mà tổng diện tích là nhỏ nhất."),
        ("Gợi ý", GY + "đặt hai bán kính là ẩn; chu vi cho một đường thẳng, diện tích liên quan một đường tròn tâm O.")]), 23)
    return ev


def s11b():
    ev = [(0, "Lời giải", khung(11, H4, "Vận dụng. Bán kính các bể sục", CAM))]
    ev.append(hinh_o(0, "Lời giải", "h11a", (40, 94, 304, 195)))
    ev.append(hinh_o(1, "tiếp xúc", "h11b", (40, 302, 304, 199)))
    ev += the((356, 94, 564, 407), "LỜI GIẢI (LẤY π = 3,14)", LUC, muc(0, [
        ("Gọi bán kính", "• Gọi bán kính bể hình tròn và bể nửa hình tròn lần lượt là x, y (m)."),
        ("Tổng chu vi", "Tổng chu vi bằng 32 m:"),
        ("hai pi ích", "          2πx + 2(πy + 2y) = 32 ⇔ 1,57x + 2,57y − 8 = 0"),
        ("Gọi ét", "• Gọi S (m²) là tổng diện tích của ba bể:"),
        ("pi ích bình phương", "          πx² + πy² = S ⇔ x² + y² = {f:S|3,14}")])
        + muc(1, [("Tìm", "• Tìm R = {c:{f:S|3,14}} nhỏ nhất để đường tròn (C) tâm O, bán kính R và Δ: 1,57x + 2,57y − 8 = 0 có điểm chung."),
                  ("nhỏ nhất khi", "• R nhỏ nhất khi (C) tiếp xúc với Δ tại H, hình chiếu của O trên Δ."),
                  ("Đường thẳng", "• OH: 2,57x − 1,57y = 0. Giải hệ được x ≈ 1,38; y ≈ 2,27."),
                  ("Vậy bể", "Vậy bể hình tròn có bán kính khoảng {g:1,38 m}, hai bể nửa hình tròn có bán kính khoảng {g:2,27 m}.")]), 19)
    return ev


def s12():
    ev = [(0, "Hoạt động ba", khung(12, H3, "Bài tập 7.13 và 7.14 (SGK trang 46)", XANH))]
    ev += the((40, 94, 881, 114), "BÀI 7.13", XANH, muc(0, [
        ("Bài bảy", "Tìm tâm và tính bán kính của đường tròn (x + 3)² + (y − 3)² = 36."),
        ("Gợi ý", GY + "đọc trực tiếp từ dạng phương trình đường tròn.")])
        + muc(1, [("Tâm I", "Tâm I(−3; 3), bán kính R = 6.")]), 19)
    ev += bang_giai(2, (40, 216, [337, 327, 217]), ["Bài 7.14. Phương trình", "Phân tích", "Kết luận"], [
        ("Câu a", ("Câu a", 0), ["a) x² + y² + xy + 4x − 2 = 0", "{r:Có số hạng xy}", "{r:Không phải}"]),
        ("Câu b", ("Câu b", 0), ["b) x² + y² − 2x − 4y + 5 = 0", "{r:a = 1; b = 2; c = 5; a² + b² − c = 0}", "{r:Không phải}"]),
        ("Câu c", ("Câu c", 0), ["c) x² + y² + 6x − 8y + 1 = 0", "{r:a = −3; b = 4; c = 1; a² + b² − c = 24 > 0}",
                                "{r:Đường tròn tâm I(−3; 4), R = 2{c:6}}"])], 1, 18, cao=52)
    ev += the((40, 430, 881, 71), "", CAM, muc(2, [
        ("Gợi ý", GY + f"kiểm tra số hạng xy, rồi xét dấu của {DK}.")]), 20)
    return ev


def s13():
    ev = [(0, "Bài bảy", khung(13, H3, "Bài tập 7.15 (SGK trang 47)", XANH))]
    ev += bang_giai(0, (40, 96, [337, 300, 244]), ["Viết phương trình đường tròn (C)", "Bán kính", "Phương trình"], [
        ("Câu a", ("Câu a", 0), ["a) Tâm I(−2; 5), bán kính R = 7", "{r:R = 7}", "{r:(x + 2)² + (y − 5)² = 49}"]),
        ("Câu b", ("Câu b", 0), ["b) Tâm I(1; −2), đi qua A(−2; 2)", "{r:R = IA = {c:(−3)² + 4²} = 5}", "{r:(x − 1)² + (y + 2)² = 25}"]),
        ("Câu c", ("Câu c", 0), ["c) Đường kính AB, A(−1; −3), B(−3; 5)", "{r:Tâm I(−2; 1), R = IA = {c:17}}", "{r:(x + 2)² + (y − 1)² = 17}"]),
        ("Câu d", ("Câu d", 0), ["d) Tâm I(1; 3), tiếp xúc với x + 2y + 3 = 0", "{r:R = {f:∣1 + 6 + 3∣|{c:5}} = 2{c:5}}",
                                "{r:(x − 1)² + (y − 3)² = 20}"])], 1, 19, cao=62)
    ev += the((40, 430, 881, 71), "", CAM, muc(0, [("Gợi ý", GY + "mỗi câu cần tìm được tâm và bán kính.")]), 20)
    return ev


def s14():
    ev = [(0, "Bài bảy", khung(14, H3, "Bài tập 7.16 và 7.17 (SGK trang 47)", XANH))]
    ev += the((40, 94, 463, 407), "BÀI 7.16", XANH, muc(0, [
        ("Bài bảy", "Tam giác ABC có A(6; −2), B(4; 2), C(5; −5). Viết phương trình đường tròn ngoại tiếp tam giác."),
        ("Gợi ý", GY + "đường tròn đi qua ba đỉnh.")])
        + muc(1, [("Gọi đường", f"Gọi đường tròn là {PT2}:"),
                  ("bốn mươi trừ", "  40 − 12a + 4b + c = 0;"),
                  ("hai mươi trừ tám", "  20 − 8a − 4b + c = 0;"),
                  ("năm mươi trừ", "  50 − 10a + 10b + c = 0."),
                  ("Giải hệ", "⇔ a = 1; b = −2; c = −20."),
                  (("Rờ bằng căn", 0), "R = {c:1 + 4 + 20} = 5."),
                  ("Phương trình:", "Phương trình: (x − 1)² + (y + 2)² = 25.")]), 20)
    ev += the((515, 94, 406, 236), "BÀI 7.17", NGOC, muc(2, [
        ("Bài bảy", "Cho (C): x² + y² + 2x − 4y + 4 = 0. Viết phương trình tiếp tuyến d của (C) tại điểm M(0; 2)."),
        ("Gợi ý", GY + "tìm tâm, lấy ⟨MI⟩ làm vectơ pháp tuyến.")])
        + muc(3, [("Tâm I", "• Tâm I(−1; 2), bán kính R = 1."),
                  ("M I bằng", "• ⟨MI⟩ = (−1; 0), d:"),
                  ("trừ một nhân ích", "  −1(x − 0) + 0(y − 2) = 0 hay x = 0.")]), 19)
    o = (515, 338, 406, 163)
    ev += [hinh_o(2, "Bài bảy", "h14_de", o), hinh_o(3, "Lời giải", "h14", o)]
    return ev


def s15():
    ev = [(0, "Hoạt động bốn", khung(15, H4, "Bài tập 7.18. Quỹ đạo chuyển động", CAM))]
    o = (40, 94, 304, 407)
    ev += [hinh_o(0, "Hoạt động bốn", "h15_de", o), hinh_o(1, "Lời giải", "h15", o)]
    ev += the((356, 94, 564, 224), "ĐỀ BÀI", CAM, muc(0, [
        ("Chuyển động", "Chuyển động của một vật thể trong khoảng thời gian 180 phút được thể hiện trong mặt phẳng toạ độ."),
        ("Tại thời điểm", "Tại thời điểm t (0 ≤ t ≤ 180), vật thể ở vị trí có toạ độ (2 + sin t°; 4 + cos t°)."),
        ("Câu a", "a) Tìm vị trí ban đầu và vị trí kết thúc.   b) Tìm quỹ đạo chuyển động."),
        ("Gợi ý", GY + "thay t ở hai đầu; khử t bằng sin²t° + cos²t° = 1.")]), 19)
    ev += the((356, 326, 564, 175), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) t = 0: vị trí ban đầu (2; 5). t = 180: vị trí kết thúc (2; 3)."),
        ("Câu b", "b) x − 2 = sin t°, y − 4 = cos t° nên (x − 2)² + (y − 4)² = 1."),
        ("Vì", "• Vì 0 ≤ t ≤ 180 nên sin t° ≥ 0, tức là x ≥ 2."),
        ("Vậy quỹ đạo", "Vậy quỹ đạo là {g:nửa đường tròn} tâm I(2; 4), bán kính 1, nằm bên phải đường thẳng x = 2 (kể cả hai đầu mút).")]), 19)
    return ev


def s16():
    ev = [(0, "Sơ đồ", khung(16, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("ĐƯỜNG TRÒN", [
        ("Dạng một", "DẠNG 1", XANH, [PT1, "• Tâm I(a; b), bán kính R."]),
        ("Dạng hai", "DẠNG 2", NGOC, [PT2, f"• Điều kiện {DK} > 0.", f"• R = {CAN}"]),
        ("Tiếp tuyến:", "TIẾP TUYẾN", CAM, ["• Vuông góc với MI tại M.", "• Vectơ pháp tuyến ⟨MI⟩."])],
        "Sơ đồ")


def s17():
    return trang_ket([("Một, học", "{b:1.} Học thuộc hai dạng phương trình đường tròn và cách viết tiếp tuyến."),
                      ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 7.13 đến 7.18 (SGK trang 46, 47)."),
                      ("Ba, tìm", "{b:3.} Tìm hình ảnh các đường cong elip, hypebol, parabol trong thực tế."),
                      ("Chuẩn bị bài sau", "{o:Chuẩn bị bài sau:} Bài 23. Ba đường conic.")])


class DuongTron1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6, s7, s8]
    so_doan = [1, 1, 3, 4, 3, 2, 2, 2]
    loi_doc, giong = "loi_doc_duong_tron_p1_toan10.md", "giong_duong_tron_p1"
    ket, hieu_ung = False, True
    chu_chay = True


class DuongTron2(BaiGiang):
    slide = [s9, s10, s11a, s11b, s12, s13, s14, s15, s16, s17]
    so_doan = [3, 4, 1, 2, 4, 2, 4, 2, 1, 1]
    loi_doc, giong = "loi_doc_duong_tron_p2_toan10.md", "giong_duong_tron_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 9
    chu_chay = True
