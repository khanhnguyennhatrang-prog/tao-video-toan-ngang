"""Bài 12 Vectơ trong mặt phẳng toạ độ (Toán 10 KNTT), theo 20 slide PowerPoint, chia hai video.

Trong chữ, ⟨AB⟩ là vectơ AB, {^:AMB} là góc có mũ, {h:...|...} là hệ hai phương trình.
Hình "*_de" là bản chưa lộ đáp án (bỏ các nét đáp án khỏi slide rồi cắt lại).
"""

from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 12: Vectơ trong mặt phẳng toạ độ",
        chan="Bài giảng điện tử Toán 10  •  Chương IV: Vectơ",
        so_trang=20, hinh="hinh_toa_do")

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


def hai_hinh(d, cum, ten, o):
    """Hình đề ở đoạn d, hình đầy đủ vẽ đè ở đoạn d + 1."""
    return [hinh_o(d, cum, ten + "_de", o), hinh_o(d + 1, "Lời giải", ten, o)]


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG IV: VECTƠ", "BÀI 12 – PHẦN 1", "VECTƠ TRONG MẶT\nPHẲNG TỌA ĐỘ",
                     "Nguồn: SGK Toán 10 Tập 1, trang 60 – 65 và mục 3, trang 68 – 70",
                     ["Nhận biết toạ độ của vectơ.", "Biểu thức toạ độ của các phép toán vectơ.",
                      "Biểu thức toạ độ của tích vô hướng.", "Ứng dụng: xác định vị trí của vật."],
                     "h1", "hôm nay", "bài mười hai",
                     cum_muc_tieu=["nhận biết được", "của các phép toán", "của tích vô hướng", "ứng dụng"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Dự báo đường đi của bão", XANH))]
    ev.append(hinh_o(0, "Dự báo", "h2", (40, 94, 419, 407)))
    ev += the((472, 94, 448, 127), "TÌNH HUỐNG", CAM, muc(0, [
        ("Trong mười hai",
         "Trong 12 giờ, tâm bão di chuyển thẳng đều từ vị trí có toạ độ (13,8;108,3) đến vị trí có toạ độ (14,1;106,3).")]), 20)
    ev += the((472, 234, 448, 127), "CÂU HỎI", XANH, muc(0, [
        ("Câu hỏi", "Dựa vào thông tin trên, liệu ta có thể dự đoán được vị trí của tâm bão tại thời điểm bất kì trong khoảng thời gian 12 giờ đó hay không?")]), 20)
    ev += the((472, 373, 448, 127), "DẪN DẮT", NGOC, muc(0, [
        ("Dẫn dắt", "Ta gắn cho mỗi vectơ trên mặt phẳng toạ độ một {n:cặp số} để làm việc với vectơ thông qua cặp số đó.")]), 20)
    return ev


def s3a():
    ev = [(0, "Một, tọa độ", khung(3, H2, "1. Toạ độ của vectơ: Khám phá", NGOC))]
    ev.append(hinh_o(0, "Hoạt động một", "h3a", (232, 94, 497, 165)))
    ev += the((40, 269, 881, 232), "HĐ1", XANH, muc(0, [
        ("Trên trục số", "Trên trục số, A biểu diễn số 1, ⟨OA⟩ = ⟨ı⟩; M, N biểu diễn các số 4 và −{f:3|2}. Biểu thị ⟨OM⟩, ⟨ON⟩ theo ⟨ı⟩."),
        ("Gợi ý", GY + "so sánh hướng và độ dài của mỗi vectơ với ⟨ı⟩.")]) + muc(1, [
        ("Lời giải", "⟨OM⟩ = 4⟨ı⟩; ⟨ON⟩ = −{f:3|2}⟨ı⟩.")]), 23)
    return ev


def s3b():
    ev = [(0, "Hoạt động hai", khung(3, H2, "1. Toạ độ của vectơ: Khám phá", NGOC))]
    ev.append(hinh_o(0, "Hoạt động hai", "h3b", (40, 94, 318, 407)))
    ev += the((371, 94, 550, 270), "HĐ2", XANH, muc(0, [
        ("Câu a", "a) Biểu thị ⟨OM⟩, ⟨ON⟩ theo ⟨ı⟩, ⟨ȷ⟩."),
        ("Câu b", "b) Biểu thị ⟨MN⟩ theo ⟨ı⟩, ⟨ȷ⟩."),
        ("Gợi ý", GY + "chiếu điểm lên hai trục; viết ⟨MN⟩ thành hiệu của hai vectơ chung gốc O.")]) + muc(1, [
        ("Câu a", "a) ⟨OM⟩ = 3⟨ı⟩ + 5⟨ȷ⟩; ⟨ON⟩ = −2⟨ı⟩ + {f:5|2}⟨ȷ⟩."),
        ("Câu b", "b) ⟨MN⟩ = ⟨ON⟩ − ⟨OM⟩ = −5⟨ı⟩ − {f:5|2}⟨ȷ⟩.")]), 21)
    ev += the((371, 374, 550, 127), "HỆ TRỤC TOẠ ĐỘ", NGOC, muc(2, [
        ("Hệ gồm", "Hệ gồm hai trục Ox, Oy vuông góc với nhau tại gốc O, với các vectơ đơn vị ⟨ı⟩, ⟨ȷ⟩ gọi là {n:hệ trục toạ độ} Oxy. Mặt phẳng chứa hệ đó là {n:mặt phẳng toạ độ} Oxy.")]), 20)
    return ev


def s4():
    ev = [(0, "Định nghĩa", khung(4, H2, "Toạ độ của vectơ", NGOC))]
    ev.append(hinh_o(0, "Định nghĩa", "h4", (40, 94, 333, 210)))
    ev += the((385, 94, 535, 210), "ĐỊNH NGHĨA", NGOC, muc(0, [
        ("Với mỗi vectơ", "Với mỗi vectơ ⟨u⟩ trên mặt phẳng Oxy, có {n:duy nhất} cặp số (x{_:0};y{_:0}) sao cho ⟨u⟩ = x{_:0}⟨ı⟩ + y{_:0}⟨ȷ⟩."),
        ("Ta nói", "Ta nói vectơ ⟨u⟩ có {n:toạ độ} (x{_:0};y{_:0}) và viết ⟨u⟩ = (x{_:0};y{_:0}) hay ⟨u⟩(x{_:0};y{_:0}). Các số x{_:0}, y{_:0} tương ứng gọi là {n:hoành độ}, {n:tung độ} của ⟨u⟩.")]), 21)
    ev += the((40, 317, 434, 184), "HAI VECTƠ BẰNG NHAU", CAM, muc(0, [
        ("Hai vectơ bằng", "⟨u⟩(x;y) = ⟨v⟩(x′;y′) ⇔ {h:x = x′|y = y′}")]), 25)
    ev += the((486, 317, 434, 184), "VÍ DỤ 1. LUYỆN TẬP 1", XANH, muc(1, [
        ("Tìm tọa độ", "Tìm toạ độ của ⟨ı⟩, ⟨ȷ⟩ và ⟨0⟩."),
        ("Gợi ý", GY + "viết theo ⟨ı⟩, ⟨ȷ⟩.")]) + muc(2, [
        ("Vectơ i bằng", "• ⟨ı⟩ = 1⟨ı⟩ + 0⟨ȷ⟩ nên ⟨ı⟩ = (1;0)."),
        ("Vectơ j bằng", "• ⟨ȷ⟩ = 0⟨ı⟩ + 1⟨ȷ⟩ nên ⟨ȷ⟩ = (0;1)."),
        ("Vectơ không bằng", "• ⟨0⟩ = 0⟨ı⟩ + 0⟨ȷ⟩ nên ⟨0⟩ = (0;0).")]), 20)
    return ev


def s5():
    ev = [(0, "Hai, biểu thức", khung(5, H2, "2. Biểu thức toạ độ của các phép toán vectơ", NGOC))]
    ev += the((40, 94, 881, 201), "HĐ3", XANH, muc(0, [
        ("Cho vectơ u", "Cho ⟨u⟩ = (2;−3), ⟨v⟩ = (4;1), ⟨a⟩ = (8;−12). a) Biểu thị mỗi vectơ theo ⟨ı⟩, ⟨ȷ⟩. b) Tìm toạ độ của ⟨u⟩ + ⟨v⟩, 4⟨u⟩. c) Tìm mối liên hệ giữa ⟨u⟩ và ⟨a⟩."),
        ("Gợi ý", GY + "hoành độ là hệ số của ⟨ı⟩, tung độ là hệ số của ⟨ȷ⟩.")]) + muc(1, [
        ("Câu a", "a) ⟨u⟩ = 2⟨ı⟩ − 3⟨ȷ⟩; ⟨v⟩ = 4⟨ı⟩ + ⟨ȷ⟩; ⟨a⟩ = 8⟨ı⟩ − 12⟨ȷ⟩."),
        ("Câu b", "b) ⟨u⟩ + ⟨v⟩ = 6⟨ı⟩ − 2⟨ȷ⟩ = (6;−2); 4⟨u⟩ = 8⟨ı⟩ − 12⟨ȷ⟩ = (8;−12)."),
        ("Câu c", "c) ⟨a⟩ = 4⟨u⟩.")]), 20)
    ev += the((40, 305, 434, 196), "CÔNG THỨC", NGOC, muc(2, [
        ("Cho vectơ u", "Cho hai vectơ ⟨u⟩ = (x;y) và ⟨v⟩ = (x′;y′). Khi đó:"),
        ("vectơ u cộng", "⟨u⟩ + ⟨v⟩ = (x + x′;y + y′)"),
        ("Vectơ u trừ", "⟨u⟩ − ⟨v⟩ = (x − x′;y − y′)"),
        ("Với số thực", "k⟨u⟩ = (kx;ky) với k ∈ ℝ")]), 20)
    ev += the((486, 305, 434, 196), "NHẬN XÉT", CAM, muc(2, [
        ("Nhận xét", "Vectơ ⟨v⟩(x′;y′) cùng phương với ⟨u⟩(x;y) ≠ ⟨0⟩ khi và chỉ khi tồn tại số k sao cho x′ = kx, y′ = ky (hay {f:x′|x} = {f:y′|y} nếu xy ≠ 0).")]), 20)
    return ev


def s6():
    ev = [(0, "Ví dụ hai", khung(6, H2, "Ví dụ 2", NGOC))]
    ev += hai_hinh(0, "Ví dụ hai", "h6", (40, 94, 318, 407))
    ev += the((371, 94, 550, 173), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho vectơ a", "Cho ⟨a⟩ = (1;2), ⟨b⟩ = ({f:3|2};3)."),
        ("Câu a", "a) Tìm toạ độ của ⟨a⟩ + ⟨b⟩, ⟨a⟩ − 2⟨b⟩."),
        ("Câu b", "b) Hỏi ⟨a⟩ và ⟨b⟩ có cùng phương hay không?"),
        ("Gợi ý", GY + "tính theo toạ độ; tìm k sao cho ⟨b⟩ = k⟨a⟩.")]), 20)
    ev += the((371, 280, 550, 221), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) ⟨a⟩ + ⟨b⟩ = (1 + {f:3|2};2 + 3) = ({f:5|2};5)."),
        ("Hai vectơ b", "2⟨b⟩ = (3;6) nên ⟨a⟩ − 2⟨b⟩ = (−2;−4)."),
        ("Câu b", "b) {f:3|2}⟨a⟩ = ({f:3|2};3) = ⟨b⟩ nên hai vectơ ⟨a⟩ và ⟨b⟩ {n:cùng phương}.")]), 20)
    return ev


def s7a():
    ev = [(0, "Tọa độ của điểm", khung(7, H2, "Toạ độ của điểm và độ dài vectơ", NGOC))]
    ev.append(hinh_o(0, "Tọa độ của điểm", "h7", (40, 94, 333, 223)))
    ev += the((385, 94, 535, 223), "HĐ4", XANH, muc(0, [
        ("Cho điểm M", "Cho điểm M(x{_:0};y{_:0}); P, Q là hình chiếu vuông góc của M trên Ox, Oy."),
        ("Câu a", "a) P biểu diễn số nào? Biểu thị ⟨OP⟩ theo ⟨ı⟩, tính OP."),
        ("Câu b", "b) Q biểu diễn số nào? Biểu thị ⟨OQ⟩ theo ⟨ȷ⟩, tính OQ."),
        ("Câu c", "c) Tính OM. d) Biểu thị ⟨OM⟩ theo ⟨ı⟩, ⟨ȷ⟩."),
        ("Gợi ý", GY + "OPMQ là hình chữ nhật.")]), 19)
    ev += the((40, 327, 881, 174), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) x{_:0}: ⟨OP⟩ = x{_:0}⟨ı⟩, OP = |x{_:0}|."),
        ("Câu b", "b) y{_:0}: ⟨OQ⟩ = y{_:0}⟨ȷ⟩, OQ = |y{_:0}|."),
        ("Câu c", "c) OM = {c:OP² + OQ²} = {c:x{_:0}² + y{_:0}²}."),
        ("Câu d", "d) ⟨OM⟩ = ⟨OP⟩ + ⟨OQ⟩ = x{_:0}⟨ı⟩ + y{_:0}⟨ȷ⟩.")]), 20)
    return ev


def s7b():
    ev = [(0, "Kết luận", khung(7, H2, "Toạ độ của điểm và độ dài vectơ", NGOC))]
    ev += the((40, 94, 881, 407), "KẾT LUẬN", NGOC, muc(0, [
        ("Nếu điểm M", "• Nếu điểm M có toạ độ (x;y) thì ⟨OM⟩ = (x;y) và |⟨OM⟩| = {c:x² + y²}."),
        ("Với vectơ u", "• Với ⟨u⟩ = (x;y) thì |⟨u⟩| = {c:x² + y²}. Chẳng hạn, ⟨u⟩ = (2;−1) có |⟨u⟩| = {c:2² + (−1)²} = {c:5}."),
        ("Với hai điểm", "• Với hai điểm M(x;y) và N(x′;y′) thì ⟨MN⟩ = (x′ − x;y′ − y) và"),
        ("và độ dài M N", "MN = |⟨MN⟩| = {c:(x′ − x)² + (y′ − y)²}")]), 24)
    return ev


def s8():
    ev = [(0, "Ví dụ ba", khung(8, H2, "Ví dụ 3", NGOC))]
    ev += hai_hinh(0, "Ví dụ ba", "h8", (40, 94, 333, 407))
    ev += the((385, 94, 535, 160), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho ba điểm", "Cho ba điểm A(1;−2), B(3;2), C(7;4)."),
        ("Câu a", "a) Tìm toạ độ của ⟨AB⟩, ⟨BC⟩. So sánh các khoảng cách từ B tới A và C. b) Ba điểm A, B, C có thẳng hàng không? c) Tìm điểm D(x;y) để ABCD là hình thoi."),
        ("Gợi ý", GY + "hình thoi là hình bình hành có hai cạnh kề bằng nhau.")]), 18)
    ev += the((385, 263, 535, 238), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) ⟨AB⟩ = (2;4), ⟨BC⟩ = (4;2); AB = BC = {c:20} = 2{c:5}."),
        ("Câu b", "b) {f:2|4} ≠ {f:4|2} nên ⟨AB⟩, ⟨BC⟩ không cùng phương. Ba điểm {g:không thẳng hàng}."),
        ("Câu c", "c) Vì BA = BC nên ABCD là hình thoi khi và chỉ khi ⟨AD⟩ = ⟨BC⟩."),
        ("Suy ra", "⇔ {h:x − 1 = 4|y + 2 = 2} ⇔ {h:x = 5|y = 0}. Vậy D(5;0).")]), 19)
    return ev


def s9():
    ev = [(0, "Luyện tập hai", khung(9, H3, "Luyện tập 2 và Ví dụ 4", XANH))]
    ev += the((40, 94, 376, 251), "LUYỆN TẬP 2", NGOC, muc(0, [
        ("Cho hai điểm", "Cho A(2;1), B(3;3)."),
        ("Câu a", "a) O, A, B có thẳng hàng không?"),
        ("Câu b", "b) Tìm M(x;y) để OABM là hình bình hành."),
        ("Gợi ý", GY + "xét cùng phương; dùng hai vectơ bằng nhau.")]) + muc(1, [
        ("Câu a", "a) ⟨OA⟩ = (2;1), ⟨OB⟩ = (3;3); {f:2|3} ≠ {f:1|3} nên {n:không} thẳng hàng."),
        ("Câu b", "b) ⟨OM⟩ = ⟨AB⟩ = (1;2). Vậy M(1;2).")]), 18)
    ev += hai_hinh(0, "Luyện tập hai", "h9", (40, 353, 376, 148))
    ev += the((429, 94, 492, 248), "VÍ DỤ 4", XANH, muc(2, [
        ("Cho ba điểm", "Cho A(1;3), B(−2;6), C(5;1). Tìm toạ độ trung điểm I của AB và trọng tâm G của tam giác ABC."),
        ("Gợi ý", GY + "dùng tổng vectơ bằng ⟨0⟩.")]) + muc(3, [
        ("Từ vectơ I A", "⟨IA⟩ + ⟨IB⟩ = ⟨0⟩ ⇔ {h:−1 − 2x = 0|9 − 2y = 0}. Vậy I(−{f:1|2};{f:9|2})."),
        ("Từ tổng ba", "⟨GA⟩ + ⟨GB⟩ + ⟨GC⟩ = ⟨0⟩ ⇔ {h:4 − 3x = 0|10 − 3y = 0}. Vậy G({f:4|3};{f:10|3}).")]), 19)
    ev += the((429, 350, 492, 151), "CÔNG THỨC CẦN NHỚ", CAM, muc(4, [
        ("trung điểm", "• Trung điểm M của AB: M({f:x{_:A} + x{_:B}|2};{f:y{_:A} + y{_:B}|2})."),
        ("trọng tâm tam giác", "• Trọng tâm G của tam giác ABC: G({f:x{_:A} + x{_:B} + x{_:C}|3};{f:y{_:A} + y{_:B} + y{_:C}|3}).")]), 18)
    return ev


# ---------- Phần 2 ----------
def s10():
    ev = [(0, "Chào các em", khung(10, H2, "3. Biểu thức toạ độ của tích vô hướng", NGOC))]
    ev += the((40, 94, 881, 221), "THIẾT LẬP CÔNG THỨC (HĐ3, TRANG 68)", XANH, muc(0, [
        ("Cho vectơ u", "Cho ⟨u⟩ = (x;y), ⟨v⟩ = (x′;y′) không cùng phương. Lấy A(x;y), B(x′;y′) thì ⟨OA⟩ = ⟨u⟩, ⟨OB⟩ = ⟨v⟩."),
        ("Theo định lí", "Theo định lí côsin: ⟨OA⟩ · ⟨OB⟩ = {f:OA² + OB² − AB²|2}"),
        ("Thay tọa độ", "= {f:(x² + y²) + (x′² + y′²) − [(x′ − x)² + (y′ − y)²]|2} = xx′ + yy′.")]), 22)
    ev += the((40, 324, 362, 177), "CÔNG THỨC", NGOC, muc(1, [
        ("Công thức", "Với ⟨u⟩ = (x;y) và ⟨v⟩ = (x′;y′):"),
        ("Tích vô hướng", "⟨u⟩ · ⟨v⟩ = xx′ + yy′")]), 23)
    ev += the((414, 324, 506, 177), "NHẬN XÉT", CAM, muc(1, [
        ("Nhận xét", "• ⟨u⟩ ⊥ ⟨v⟩ ⇔ xx′ + yy′ = 0."),
        ("Bình phương vô hướng", "• ⟨u⟩² = x² + y²."),
        ("côsin của góc", "• cos (⟨u⟩, ⟨v⟩) = {f:xx′ + yy′|{c:x² + y²} · {c:x′² + y′²}} (⟨u⟩, ⟨v⟩ ≠ ⟨0⟩).")]), 21)
    return ev


def s11():
    ev = [(0, "Ví dụ ba", khung(11, H2, "Ví dụ 3 và Luyện tập 3 (SGK trang 68)", NGOC))]
    ev += the((40, 94, 564, 193), "VÍ DỤ 3", XANH, muc(0, [
        ("Tính tích", "Tính tích vô hướng của các cặp vectơ:"),
        ("câu a", "a) ⟨u⟩ = (2;−3) và ⟨v⟩ = (5;3); b) ⟨ı⟩ và ⟨ȷ⟩."),
        ("Gợi ý", GY + "hoành nhân hoành, tung nhân tung rồi cộng.")]) + muc(1, [
        ("Câu a", "a) ⟨u⟩ · ⟨v⟩ = 2 · 5 + (−3) · 3 = 1."),
        ("Câu b", "b) ⟨ı⟩ = (1;0), ⟨ȷ⟩ = (0;1) nên ⟨ı⟩ · ⟨ȷ⟩ = 1 · 0 + 0 · 1 = 0.")]), 20)
    ev += the((40, 296, 564, 205), "LUYỆN TẬP 3", NGOC, muc(2, [
        ("Tính tích", "Tính tích vô hướng và góc giữa hai vectơ ⟨u⟩ = (0;−5), ⟨v⟩ = ({c:3};1)."),
        ("Gợi ý", GY + "tính tích vô hướng, độ dài rồi suy ra côsin.")]) + muc(3, [
        ("u chấm v", "⟨u⟩ · ⟨v⟩ = 0 · {c:3} + (−5) · 1 = −5;"),
        ("Độ dài của u", "|⟨u⟩| = 5; |⟨v⟩| = 2."),
        ("Côsin của góc", "cos (⟨u⟩, ⟨v⟩) = {f:−5|5 · 2} = −{f:1|2} nên (⟨u⟩, ⟨v⟩) = 120°.")]), 20)
    ev.append(hinh_o(0, "Ví dụ ba", "h11_de", (617, 94, 304, 407)))
    ev.append(hinh_o(3, "Vậy góc", "h11", (617, 94, 304, 407)))
    return ev


def s12():
    ev = [(0, "Luyện tập bốn", khung(12, H3, "Luyện tập 4 (SGK trang 70)", XANH))]
    ev += hai_hinh(0, "Luyện tập bốn", "h12", (40, 94, 318, 407))
    ev += the((371, 94, 550, 126), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho tam giác", "Cho tam giác ABC với A(−1;2), B(8;−1), C(8;8), trực tâm H. a) Chứng minh ⟨AH⟩ · ⟨BC⟩ = 0 và ⟨BH⟩ · ⟨CA⟩ = 0. b) Tìm toạ độ của H. c) Giải tam giác ABC."),
        ("Gợi ý", GY + "trực tâm là giao của các đường cao.")]), 17)
    ev += the((371, 228, 550, 273), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) AH ⊥ BC, BH ⊥ CA nên hai tích vô hướng đều bằng 0."),
        ("Câu b", "b) H(x;y): ⟨AH⟩ = (x + 1;y − 2), ⟨BC⟩ = (0;9) nên y = 2."),
        ("Vectơ B H", "⟨BH⟩ = (x − 8;3), ⟨CA⟩ = (−9;−6): −9(x − 8) − 18 = 0 nên x = 6. Vậy H(6;2)."),
        ("Câu c", "c) AB = 3{c:10}, BC = 9, CA = 3{c:13}."),
        ("Côsin góc B", "cos {^:B} = {f:⟨BA⟩ · ⟨BC⟩|BA · BC} = {f:27|27{c:10}} ≈ 0,316; {^:B} ≈ 71°34′."),
        ("Côsin góc C", "cos {^:C} = {f:54|27{c:13}} ≈ 0,555; {^:C} ≈ 56°19′;"),
        ("Góc A xấp", "{^:A} ≈ 52°7′.")]), 18)
    return ev


def s13():
    ev = [(0, "Vận dụng", khung(13, H4, "Vận dụng. Vị trí tâm bão", CAM))]
    ev.append(hinh_o(0, "Vận dụng", "h13", (486, 94, 434, 157)))
    ev += the((40, 94, 434, 160), "ĐỀ BÀI", CAM, muc(0, [
        ("Trong mười hai", "Trong 12 giờ, tâm bão di chuyển thẳng đều từ A(13,8;108,3) tới B(14,1;106,3). Xác định toạ độ vị trí M của tâm bão tại thời điểm {o:9 giờ} trong khoảng thời gian 12 giờ đó."),
        ("Gợi ý", GY + "biểu thị ⟨AM⟩ theo ⟨AB⟩.")]), 19)
    ev += the((40, 263, 881, 238), "LỜI GIẢI", LUC, muc(1, [
        ("Gọi M", "Gọi M(x;y). Tâm bão chuyển động thẳng đều nên ⟨AM⟩ = {f:9|12}⟨AB⟩ = {f:3|4}⟨AB⟩."),
        ("Vectơ A B", "⟨AB⟩ = (0,3;−2), ⟨AM⟩ = (x − 13,8;y − 108,3)."),
        ("Suy ra", "{h:x − 13,8 = {f:3|4} · 0,3|y − 108,3 = {f:3|4} · (−2)} ⇔ {h:x = 14,025|y = 106,8}"),
        ("Vậy tâm bão", "Vậy tâm bão ở vị trí {g:14,025° vĩ bắc, 106,8° kinh đông}.")]), 20)
    return ev


def s14():
    ev = [(0, "Bài tập bốn chấm mười sáu", khung(14, H3, "Bài tập 4.16 và 4.17 (SGK trang 65)", XANH))]
    ev += the((40, 94, 434, 257), "BÀI 4.16", XANH, muc(0, [
        ("Cho hai điểm", "Cho M(1;3), N(4;2)."),
        ("Câu a", "a) Tính độ dài OM, ON, MN."),
        ("Câu b", "b) Chứng minh tam giác OMN vuông cân."),
        ("Gợi ý", GY + "công thức độ dài, Pythagore đảo.")]) + muc(1, [
        ("Câu a", "a) OM = {c:10}; ON = {c:20} = 2{c:5}; MN = {c:10}."),
        ("Câu b", "b) OM = MN và OM² + MN² = 20 = ON² nên tam giác OMN vuông cân tại M.")]), 18)
    ev.append(hinh_o(0, "Bài tập", "h14_de", (40, 360, 434, 141)))
    ev.append(hinh_o(1, "Vậy tam giác", "h14", (40, 360, 434, 141)))
    ev += the((486, 94, 434, 407), "BÀI 4.17", NGOC, muc(2, [
        ("Cho vectơ a", "Cho ⟨a⟩ = 3⟨ı⟩ − 2⟨ȷ⟩, ⟨b⟩ = (4;−1) và M(−3;6), N(3;−3)."),
        ("Câu a", "a) Tìm mối liên hệ giữa ⟨MN⟩ và 2⟨a⟩ − ⟨b⟩."),
        ("Câu b", "b) O, M, N có thẳng hàng không?"),
        ("Câu c", "c) Tìm P(x;y) để OMNP là hình bình hành."),
        ("Gợi ý", GY + "tính toạ độ từng vectơ rồi so sánh.")]) + muc(3, [
        ("Câu a", "a) ⟨a⟩ = (3;−2) nên 2⟨a⟩ − ⟨b⟩ = (2;−3). ⟨MN⟩ = (6;−9) = 3(2⟨a⟩ − ⟨b⟩)."),
        ("Câu b", "b) ⟨OM⟩ = (−3;6), ⟨ON⟩ = (3;−3); {f:−3|3} ≠ {f:6|−3} nên {n:không} thẳng hàng."),
        ("Câu c", "c) ⟨OP⟩ = ⟨MN⟩ = (6;−9). Vậy P(6;−9).")]), 19)
    return ev


def s15():
    ev = [(0, "Bài tập bốn chấm mười tám", khung(15, H3, "Bài tập 4.18 và 4.19 (SGK trang 65)", XANH))]
    ev += the((40, 94, 434, 407), "BÀI 4.18", XANH, muc(0, [
        ("Cho ba điểm", "Cho A(1;3), B(2;4), C(−3;2)."),
        ("Câu a", "a) Giải thích vì sao A, B, C không thẳng hàng. b) Tìm trung điểm M của AB. c) Tìm trọng tâm G của tam giác ABC. d) Tìm D để O là trọng tâm của tam giác ABD."),
        ("Gợi ý", GY + "xét ⟨AB⟩, ⟨AC⟩; công thức trung điểm, trọng tâm.")]) + muc(1, [
        ("Câu a", "a) ⟨AB⟩ = (1;1), ⟨AC⟩ = (−4;−1) không cùng phương."),
        ("Câu b", "b) M({f:3|2};{f:7|2})."),
        ("Câu c", "c) G(0;3)."),
        ("Câu d", "d) {h:1 + 2 + x = 0|3 + 4 + y = 0} nên D(−3;−7).")]), 19)
    ev += the((486, 94, 434, 221), "BÀI 4.19", NGOC, muc(2, [
        ("Một tàu", "Một tàu thuỷ khởi hành từ A(1;2), chuyển động thẳng đều với vận tốc (tính theo giờ) biểu thị bởi ⟨v⟩ = (3;4). Xác định vị trí của tàu sau khi khởi hành 1,5 giờ."),
        ("Gợi ý", GY + "độ dời bằng 1,5 lần vectơ vận tốc.")]) + muc(3, [
        ("Gọi B", "Gọi B là vị trí của tàu: ⟨AB⟩ = 1,5⟨v⟩ = (4,5;6)."),
        ("Vậy tàu", "Vị trí của tàu: B(5,5;8).")]), 18)
    ev.append(hinh_o(2, "Bài tập", "h15_de", (486, 323, 434, 178)))
    ev.append(hinh_o(3, "Lời giải", "h15", (486, 323, 434, 178)))
    return ev


def s16():
    ev = [(0, "Bài tập bốn chấm hai mươi mốt", khung(16, H3, "Bài tập 4.21 và 4.23 (SGK trang 70)", XANH))]
    ev += bang_giai(0, (40, 94, [361, 144, 261, 115]),
                    ["Bài 4.21. Tính góc giữa hai vectơ", "⟨a⟩ · ⟨b⟩", "cos (⟨a⟩, ⟨b⟩)", "Góc"], [
        ("Câu a", "Câu a", ["a) ⟨a⟩ = (−3;1), ⟨b⟩ = (2;6)", "{r:0}", "{r:0}", "{r:90°}"]),
        ("Câu b", "Câu b", ["b) ⟨a⟩ = (3;1), ⟨b⟩ = (2;4)", "{r:10}", "{r:{f:10|{c:10} · {c:20}} = {f:{c:2}|2}}", "{r:45°}"]),
        ("Câu c", "Câu c", ["c) ⟨a⟩ = (−{c:2};1), ⟨b⟩ = (2;−{c:2})", "{r:−3{c:2}}", "{r:{f:−3{c:2}|{c:3} · {c:6}} = −1}", "{r:180°}"])],
        1, 19, XANH, 44)
    ev.append((0, "Gợi ý", dat(khoi(GY + "tính tích vô hướng, rồi côsin của góc.", 19, 1100), *pt(48, 282))))
    ev += the((40, 307, 881, 194), "BÀI 4.23", NGOC, muc(2, [
        ("Cho hai điểm", "Cho A(1;2), B(−4;3) và M(t;0) thuộc trục hoành. a) Tính ⟨AM⟩ · ⟨BM⟩ theo t. b) Tìm t để {^:AMB} = 90°."),
        ("Gợi ý", GY + "góc vuông khi tích vô hướng bằng 0.")]) + muc(3, [
        ("Câu a", "a) ⟨AM⟩ = (t − 1;−2), ⟨BM⟩ = (t + 4;−3) nên ⟨AM⟩ · ⟨BM⟩ = (t − 1)(t + 4) + 6 = t² + 3t + 2."),
        ("Câu b", "b) {^:AMB} = 90° ⇔ t² + 3t + 2 = 0 ⇔ t = −1 hoặc t = −2.")]), 20)
    return ev


def s17():
    ev = [(0, "Bài tập bốn chấm hai mươi tư", khung(17, H3, "Bài tập 4.24 (SGK trang 70)", XANH))]
    ev += hai_hinh(0, "Bài tập", "h17", (40, 94, 318, 407))
    ev += the((371, 94, 550, 126), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho ba điểm", "Cho ba điểm không thẳng hàng A(−4;1), B(2;4), C(2;−2). a) Giải tam giác ABC. b) Tìm toạ độ trực tâm H của tam giác ABC."),
        ("Gợi ý", GY + "AH vuông góc với BC, BH vuông góc với AC.")]), 18)
    ev += the((371, 229, 550, 272), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) ⟨AB⟩ = (6;3), ⟨AC⟩ = (6;−3), ⟨BC⟩ = (0;−6)."),
        ("A B bằng", "AB = AC = 3{c:5}, BC = 6; tam giác cân tại A."),
        ("Côsin góc A", "cos {^:A} = {f:36 − 9|45} = 0,6 nên {^:A} ≈ 53°8′, {^:B} = {^:C} ≈ 63°26′."),
        ("Câu b", "b) H(x;y): ⟨AH⟩ · ⟨BC⟩ = 0 nên −6(y − 1) = 0, y = 1."),
        ("Từ B H", "⟨BH⟩ · ⟨AC⟩ = 0: 6(x − 2) − 3(1 − 4) = 0 nên x = {f:1|2}."),
        ("Vậy H", "Vậy H({f:1|2};1).")]), 19)
    return ev


def s18():
    ev = [(0, "Vận dụng", khung(18, H4, "Bài tập 4.20. Nước đi của quân mã", CAM))]
    ev.append(hinh_o(0, "Vận dụng", "h18", (40, 94, 347, 407)))
    ev += the((400, 94, 521, 136), "ĐỀ BÀI", CAM, muc(0, [
        ("Quân mã đang", "Quân mã đang ở vị trí có toạ độ (1;2). Hỏi sau một nước đi, quân mã có thể đến những vị trí nào?"),
        ("Gợi ý", GY + "đi hình chữ L; loại vị trí ngoài bàn cờ.")]), 20)
    ev += the((400, 240, 521, 261), "LỜI GIẢI", LUC, muc(1, [
        ("Một nước", "• Một nước đi của quân mã ứng với vectơ (±1;±2) hoặc (±2;±1)."),
        ("Từ vị trí", "• Từ (1;2), các vị trí trong bàn cờ là: (0;0), (2;0), (0;4), (2;4), (3;1), (3;3)."),
        ("Tại hai", "• Tại (2;4) và (3;3) có quân của đối phương nên quân mã có thể đến và bắt quân đó."),
        ("Vậy có sáu", "Vậy có {g:6 vị trí}.")]), 20)
    return ev


def s19():
    ev = [(0, "Tổng kết", khung(19, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    sd = so_do("VECTƠ TRONG MẶT PHẲNG TOẠ ĐỘ", [
        ("Về tọa độ", "TOẠ ĐỘ", XANH, ["⟨u⟩ = x⟨ı⟩ + y⟨ȷ⟩\n⇔ ⟨u⟩ = (x;y)", "⟨AB⟩ =\n(x{_:B} − x{_:A};y{_:B} − y{_:A})"]),
        ("Về phép toán", "PHÉP TOÁN", NGOC, ["⟨u⟩ + ⟨v⟩ =\n(x + x′;y + y′)", "k⟨u⟩ = (kx;ky)"]),
        ("Về độ dài", "ĐỘ DÀI, TÍCH VÔ HƯỚNG", CAM, ["|⟨u⟩| = {c:x² + y²}", "⟨u⟩ · ⟨v⟩ = xx′ + yy′", "⟨u⟩ ⊥ ⟨v⟩ ⇔\nxx′ + yy′ = 0"]),
        ("Về trung điểm", "", TIM, ["Trung bình cộng các toạ độ của hai điểm, của ba đỉnh."])],
        "Tổng kết")
    cum, _, m = sd[-1][0], sd[-1][1], sd[-1][2]
    x = pt(40 + 3 * ((881 - 36) / 4 + 12), 166)
    m.add(nhan("TRUNG ĐIỂM, TRỌNG TÂM", x[0] + 8, x[1] + 7, TIM, 13))
    return ev + sd


def s20():
    return trang_ket([
        ("Một, học", "{b:1.} Học thuộc các công thức toạ độ của vectơ, độ dài, tích vô hướng."),
        ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 4.16 đến 4.21, 4.23, 4.24 (SGK trang 65, 70)."),
        ("Ba, vẽ", "{b:3.} Vẽ một hình bình hành trên giấy kẻ ô li, ghi toạ độ bốn đỉnh và kiểm tra bằng vectơ."),
        ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Ôn tập chương 4.")])


class ToaDo1(BaiGiang):
    slide = [s1, s2, s3a, s3b, s4, s5, s6, s7a, s7b, s8, s9]
    so_doan = [1, 1, 2, 3, 3, 3, 2, 2, 1, 2, 5]
    loi_doc, giong = "loi_doc_toa_do_p1_toan10.md", "giong_toa_do_p1"
    ket, hieu_ung = False, True


class ToaDo2(BaiGiang):
    slide = [s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]
    so_doan = [2, 4, 2, 2, 4, 4, 4, 2, 2, 1, 1]
    loi_doc, giong = "loi_doc_toa_do_p2_toan10.md", "giong_toa_do_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 10
