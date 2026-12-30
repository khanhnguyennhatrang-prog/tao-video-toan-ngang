"""Bài 20 Phương trình đường thẳng (Toán 10 KNTT), theo 19 slide PowerPoint, chia hai video."""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 20: Phương trình đường thẳng",
        chan="Bài giảng điện tử Toán 10  •  Chương VII: Phương pháp toạ độ trong mặt phẳng",
        so_trang=19, hinh="hinh_duong_thang")

# n, m, e và các tích viết liền (ax, by, kn, at...) in nghiêng như PPT; "độ C", "°F", số La Mã đứng thẳng
_nghieng = khung_ppt.khoang_nghieng
_THEM = re.compile(r"(?<![^\W\d_])(?:ax|ay|bx|by|bt|at|ab|kn|ku|tv|nx|nd)(?![^\W\d_])|(?<![^\W\d_])(?:ax|by)(?=₀)"
                   r"|(?<![^\W\d_])[nm](?![^\W\d_])|(?<![^\W\d_])b(?=\) là)")


def _them(s):
    ra = set(_nghieng(s)) | {x.span() for x in _THEM.finditer(s)}
    return sorted((a, b) for a, b in ra
                  if s[a:b] != "VII" and not (s[a:b] in ("C", "F") and re.search(r"(°|độ )$", s[:a]))
                  and not re.search(r"\d\.\d$", s[:a]))  # "Hình 7.2a"


khung_ppt.khoang_nghieng = _them

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


def bai(so, nhan_hd, ten, mau, nhan_de, de, giai, cao_de=160, co=23, anh=None, rong_anh=320, co_giai=None,
        nhan_giai="LỜI GIẢI"):
    """Một bài trọn màn hình: thẻ đề (đoạn 0), thẻ lời giải (đoạn 1). anh = (tệp đề, tệp giải) đặt bên trái."""
    ev = [(0, de[0][0], khung(so, nhan_hd, ten, mau))]
    x = 40
    if anh:
        o = (40, 94, rong_anh, 407)
        ev.append(hinh_o(0, de[0][0], anh[0], o))
        if anh[1] != anh[0]:
            ev.append(hinh_o(1, giai[0][0], anh[1], o))
        x = 52 + rong_anh
    ev += the((x, 94, 921 - x, cao_de), nhan_de, mau, muc(0, de), co)
    ev += the((x, 104 + cao_de, 921 - x, 397 - cao_de), nhan_giai, LUC, muc(1, giai), co_giai or co)
    return ev


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG VII: PHƯƠNG PHÁP TOẠ ĐỘ TRONG MẶT PHẲNG", "BÀI 20", "PHƯƠNG TRÌNH ĐƯỜNG\u00a0THẲNG",
                     "Nguồn: SGK Toán 10 Tập 2, trang 30 – 35",
                     ["Nhận biết vectơ pháp tuyến, vectơ chỉ phương.", "Lập phương trình tổng quát, tham số.",
                      "Giải thích liên hệ với đồ thị hàm số bậc nhất.", "Vận dụng vào bài toán thực tiễn."],
                     "h1", "chương bảy", "bài hai mươi",
                     cum_muc_tieu=["nhận biết vectơ", "lập phương trình", "giải thích liên hệ", "vận dụng"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Từ hình học đến đại số", XANH))]
    ev.append(hinh_o(0, "Hoạt động một", "h2", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 108), "TÌNH HUỐNG", CAM, muc(0, [
        ("Trong các phần mềm", "Trong các phần mềm vẽ hình như GeoGebra hay AutoCAD, máy tính “hiểu” một đường thẳng bằng cách nào?")]), 20)
    ev += the((414, 214, 506, 165), "PHÂN TÍCH", XANH, muc(0, [
        ("Đường thẳng là", "• Đường thẳng là một {b:tập hợp điểm}, được xác định bởi tính chất đặc trưng của các điểm thuộc đường thẳng đó."),
        ("đại số hóa", "• Ta “đại số hoá” đường thẳng bằng cách thể hiện tính chất đặc trưng đó bởi {b:điều kiện đối với toạ độ} của các điểm.")]), 20)
    ev += the((414, 393, 506, 108), "CÂU HỎI CỦA BÀI HỌC", NGOC, muc(0, [
        ("Câu hỏi", "Điểm M(x; y) thuộc đường thẳng Δ khi x và y thoả mãn điều kiện nào?")]), 20)
    return ev


def s3():
    ev = [(0, "Một, phương trình", khung(3, H2, "1. Phương trình tổng quát: Vectơ pháp tuyến", NGOC))]
    ev += [hinh_o(0, "Một, phương trình", "h3a", (40, 94, 333, 197)),
           hinh_o(0, "Một, phương trình", "h3b", (40, 303, 333, 197))]
    ev += the((385, 94, 535, 132), "HĐ1", XANH, muc(0, [
        ("Cho vectơ", "Cho vectơ ⟨n⟩ ≠ ⟨0⟩ và điểm A. Tìm tập hợp những điểm M sao cho ⟨AM⟩ vuông góc với ⟨n⟩."),
        ("Gợi ý", GY + "xét đường thẳng AM so với giá của ⟨n⟩.")])
        + muc(1, [("Đó là", "Đó là {b:đường thẳng đi qua A và vuông góc với giá của} ⟨n⟩.")]), 20)
    ev += the((385, 238, 535, 98), "ĐỊNH NGHĨA", NGOC, muc(1, [
        ("Định nghĩa", "Vectơ ⟨n⟩ khác ⟨0⟩ được gọi là {n:vectơ pháp tuyến} của đường thẳng Δ nếu giá của nó vuông góc với Δ.")]), 20)
    ev += the((385, 349, 535, 152), "NHẬN XÉT", CAM, muc(1, [
        ("Nhận xét", "• Nếu ⟨n⟩ là vectơ pháp tuyến của Δ thì k⟨n⟩ (k ≠ 0) cũng là vectơ pháp tuyến của Δ."),
        ("Đường thẳng hoàn toàn", "• Đường thẳng hoàn toàn xác định nếu biết {o:một điểm} và {o:một vectơ pháp tuyến} của nó.")]), 20)
    return ev


def s4():
    return bai(4, H2, "Ví dụ 1. Chỉ ra vectơ pháp tuyến", XANH, "ĐỀ BÀI", [
        ("Ví dụ một", "Cho tam giác có ba đỉnh A(3; 1), B(4; 0), C(5; 3). Chỉ ra một vectơ pháp tuyến của đường trung trực của đoạn thẳng AB và một vectơ pháp tuyến của đường cao kẻ từ A của tam giác ABC."),
        ("Gợi ý", GY + "mỗi đường đó vuông góc với một đoạn thẳng nào?")], [
        ("Đường trung trực", "• Đường trung trực của AB vuông góc với AB nên có vectơ pháp tuyến ⟨AB⟩(1; −1)."),
        ("Đường cao", "• Đường cao kẻ từ A vuông góc với BC nên có vectơ pháp tuyến ⟨BC⟩(1; 3).")],
        225, 21, ("h4", "h4"), 376)


def s5():
    return bai(5, H2, "Phương trình tổng quát của đường thẳng", NGOC, "HĐ2", [
        ("Phương trình tổng quát", "Đường thẳng Δ đi qua A(x{_:0}; y{_:0}), có vectơ pháp tuyến ⟨n⟩(a; b). Chứng minh M(x; y) ∈ Δ ⇔ a(x − x{_:0}) + b(y − y{_:0}) = 0  (1)."),
        ("Gợi ý", GY + "M thuộc Δ khi ⟨AM⟩ ⊥ ⟨n⟩, viết bằng tích vô hướng.")], [
        ("Ta có", "• ⟨AM⟩ = (x − x{_:0}; y − y{_:0})."),
        ("M thuộc đen ta", "• M ∈ Δ ⇔ ⟨AM⟩ ⊥ ⟨n⟩ ⇔ ⟨n⟩ · ⟨AM⟩ = 0 ⇔ a(x − x{_:0}) + b(y − y{_:0}) = 0."),
        ("Đặt", "• Đặt c = −ax{_:0} − by{_:0} thì (1) có dạng ax + by + c = 0."),
        ("Kết luận", "{n:Kết luận:} mọi đường thẳng đều có {n:phương trình tổng quát} dạng ax + by + c = 0, với a và b không đồng thời bằng 0."),
        ("Ngược lại", "Ngược lại, mỗi phương trình ax + by + c = 0 (a, b không đồng thời bằng 0) đều là phương trình của một đường thẳng, nhận ⟨n⟩(a; b) là một vectơ pháp tuyến.")],
        130, 21, nhan_giai="LỜI GIẢI VÀ KẾT LUẬN")


def s6a():
    return bai(6, H2, "Ví dụ 2", XANH, "VÍ DỤ 2", [
        ("Ví dụ hai", "Lập phương trình tổng quát của đường thẳng Δ đi qua điểm A(2; 1) và nhận ⟨n⟩(3; 4) là một vectơ pháp tuyến."),
        ("Gợi ý", GY + "thay toạ độ điểm và vectơ pháp tuyến vào dạng vừa chứng minh.")], [
        ("Ba nhân", "3(x − 2) + 4(y − 1) = 0"),
        ("hay", "hay 3x + 4y − 10 = 0.")], 190, 26)


def s6b():
    return bai(6, H2, "Luyện tập 1", NGOC, "LUYỆN TẬP 1", [
        ("Luyện tập một", "Tam giác có ba đỉnh A(−1; 5), B(2; 3), C(6; 1). Lập phương trình tổng quát của đường cao kẻ từ A của tam giác ABC."),
        ("Gợi ý", GY + "đường cao kẻ từ A vuông góc với cạnh BC.")], [
        (("Vectơ B C", 0), "⟨BC⟩ = (4; −2), chọn vectơ pháp tuyến ⟨n⟩(2; −1)."),
        ("Phương trình", "Phương trình: 2(x + 1) − 1(y − 5) = 0"),
        ("hay", "hay 2x − y + 7 = 0.")], 210, 23, ("h6_de", "h6"), 362)


def s7a():
    return bai(7, H2, "Ví dụ 3", XANH, "VÍ DỤ 3", [
        ("Ví dụ ba", "Lập phương trình đường thẳng Δ đi qua điểm A(0; b) và có vectơ pháp tuyến ⟨n⟩(a; −1). Đường thẳng Δ có mối liên hệ gì với đồ thị của hàm số y = ax + b?"),
        ("Gợi ý", GY + "viết phương trình tổng quát, rồi rút y theo x.")], [
        ("Đen ta:", "• Δ: a(x − 0) − 1(y − b) = 0 hay ax − y + b = 0."),
        (("a ích trừ y cộng bê bằng không tương đương", 0), "• ax − y + b = 0 ⇔ y = ax + b."),
        ("Vậy đồ thị", "Vậy đồ thị của hàm số y = ax + b chính là đường thẳng Δ: ax − y + b = 0.")], 170, 25)


def s7b():
    ev = [(0, "Luyện tập hai", khung(7, H2, "Luyện tập 2", NGOC))]
    ev += the((40, 94, 434, 190), "LUYỆN TẬP 2", NGOC, muc(0, [
        ("Luyện tập hai", "Chỉ ra một vectơ pháp tuyến của đường thẳng Δ: y = 3x + 4."),
        ("Gợi ý", GY + "đưa về dạng tổng quát rồi đọc hệ số.")]), 23)
    ev += the((40, 300, 434, 201), "LỜI GIẢI", LUC, muc(1, [
        ("Đen ta:", "Δ: 3x − y + 4 = 0 nên có vectơ pháp tuyến ⟨n⟩(3; −1).")]), 23)
    ev += the((486, 94, 434, 407), "NHẬN XÉT", CAM, muc(1, [
        ("Nhận xét", "Cho đường thẳng Δ: ax + by + c = 0."),
        ("Nếu bê bằng không", "• Nếu b = 0: Δ có dạng x = m (với m = −{f:c|a}), vuông góc với Ox."),
        ("Nếu bê khác không", "• Nếu b ≠ 0: Δ có dạng y = nx + p (với n = −{f:a|b}, p = −{f:c|b}).")]), 25)
    return ev


def s8():
    ev = [(0, "Hai, phương trình", khung(8, H2, "2. Phương trình tham số: Vectơ chỉ phương", NGOC))]
    ev += [hinh_o(0, "Hai, phương trình", "h8a", (40, 94, 333, 197)),
           hinh_o(0, "Hai, phương trình", "h8b", (40, 303, 333, 197))]
    ev += the((385, 94, 535, 132), "HĐ3", XANH, muc(0, [
        ("Trong hình", "Trong Hình 7.2a, nếu một vật thể chuyển động với vectơ vận tốc bằng ⟨v⟩ và đi qua A thì nó di chuyển trên đường nào?"),
        ("Gợi ý", GY + "tìm đường thẳng qua A cùng phương với ⟨v⟩.")])
        + muc(1, [("Vật thể di chuyển", "Vật thể di chuyển trên đường thẳng Δ{_:2}.")]), 19)
    ev += the((385, 238, 535, 98), "ĐỊNH NGHĨA", NGOC, muc(1, [
        ("Định nghĩa", "Vectơ ⟨u⟩ khác ⟨0⟩ được gọi là {n:vectơ chỉ phương} của đường thẳng Δ nếu giá của nó song song hoặc trùng với Δ.")]), 20)
    ev += the((385, 349, 535, 152), "NHẬN XÉT", CAM, muc(1, [
        ("Nhận xét", "• Nếu ⟨u⟩ là vectơ chỉ phương thì k⟨u⟩ (k ≠ 0) cũng là vectơ chỉ phương."),
        ("Nếu n tọa", "• Nếu ⟨n⟩(a; b) là vectơ pháp tuyến của Δ thì ⟨u⟩(−b; a) là vectơ chỉ phương của Δ và ngược lại.")]), 20)
    return ev


def s9a():
    return bai(9, H2, "Ví dụ 4", XANH, "VÍ DỤ 4", [
        ("Ví dụ bốn", "Cho A(3; 2), B(1; −4). Chỉ ra hai vectơ chỉ phương của đường thẳng AB."),
        ("Gợi ý", GY + "⟨AB⟩ là một đáp số, vectơ còn lại lấy cùng phương với nó.")], [
        ("Vectơ A B", "⟨AB⟩(−2; −6)"),
        ("và", "và ⟨u⟩ = −{f:1|2}⟨AB⟩ = (1; 3).")], 190, 26)


def s9b():
    return bai(9, H2, "Luyện tập 3", NGOC, "LUYỆN TẬP 3", [
        ("Luyện tập ba", "Chỉ ra một vectơ chỉ phương của đường thẳng Δ: 2x − y + 1 = 0."),
        ("Gợi ý", GY + "đọc vectơ pháp tuyến trước, rồi đổi sang vectơ chỉ phương.")], [
        ("Vectơ pháp", "⟨n⟩(2; −1)"),
        ("nên", "nên ⟨u⟩(1; 2) là một vectơ chỉ phương.")], 190, 26)


def s9c():
    return bai(9, H2, "Hoạt động 4", XANH, "HĐ4", [
        ("Hoạt động bốn", "Một vật thể khởi hành từ A(2; 1) và chuyển động thẳng đều với vectơ vận tốc ⟨v⟩(3; 4)."),
        ("Câu a", "a) Vật thể chuyển động trên đường thẳng nào?"),
        ("Câu b", "b) Chứng minh tại thời điểm t (t > 0), vật thể ở vị trí có toạ độ (2 + 3t; 1 + 4t)."),
        ("Gợi ý", GY + "sau thời gian t, vật đi được vectơ t⟨v⟩.")], [
        ("Câu a", "a) Đường thẳng đi qua A(2; 1), có vectơ chỉ phương ⟨v⟩(3; 4)."),
        ("Câu b", "b) Tại thời điểm t vật ở M với ⟨AM⟩ = t⟨v⟩ = (3t; 4t),"),
        ("nên M", "nên M(2 + 3t; 1 + 4t).")], 220, 21, ("h9_de", "h9"), 304)


def s10a():
    ev = [(0, "Phương trình tham số", khung(10, H2, "Phương trình tham số của đường thẳng", NGOC))]
    ev += the((40, 94, 881, 407), "KẾT LUẬN", NGOC, muc(0, [
        ("Cho đường thẳng", "Cho đường thẳng Δ đi qua điểm A(x{_:0}; y{_:0}) và có vectơ chỉ phương ⟨u⟩(a; b)."),
        ("Khi đó", "Khi đó điểm M(x; y) thuộc Δ khi và chỉ khi tồn tại số thực t sao cho ⟨AM⟩ = t⟨u⟩, hay"),
        ("ích bằng ích không", "          {h:x = x{_:0} + at|y = y{_:0} + bt}     (2)"),
        ("Hệ đó", "Hệ (2) được gọi là {n:phương trình tham số} của đường thẳng Δ (t là tham số).")]), 28)
    return ev


def s10b():
    return bai(10, H2, "Ví dụ 5", XANH, "VÍ DỤ 5", [
        ("Ví dụ năm", "Lập phương trình tham số của Δ đi qua A(2; −3), có vectơ chỉ phương ⟨u⟩(4; −1)."),
        ("Gợi ý", GY + "thay toạ độ điểm và vectơ chỉ phương vào hệ (2).")], [
        ("Ích bằng", "          {h:x = 2 + 4t|y = −3 − t}")], 190, 28)


def s10c():
    return bai(10, H2, "Luyện tập 4", NGOC, "LUYỆN TẬP 4", [
        ("Luyện tập bốn", "Lập phương trình tham số của Δ đi qua M(−1; 2) và song song với d: 3x − 4y − 1 = 0."),
        ("Gợi ý", GY + "hai đường thẳng song song có cùng vectơ chỉ phương.")], [
        ("Đường thẳng đê", "⟨n_d⟩(3; −4)"),
        ("nên", "nên ⟨u⟩(4; 3) là vectơ chỉ phương của Δ."),
        ("Phương trình tham số:", "          {h:x = −1 + 4t|y = 2 + 3t}")], 160, 26)


def s11a():
    return bai(11, H2, "Ví dụ 6", XANH, "VÍ DỤ 6", [
        ("Ví dụ sáu", "Lập phương trình tham số của đường thẳng đi qua hai điểm A(2; 3) và B(1; 5)."),
        ("Gợi ý", GY + "vectơ nối hai điểm là một vectơ chỉ phương.")], [
        (("Đường thẳng", 0), "• Đường thẳng AB đi qua A(2; 3) và có vectơ chỉ phương ⟨AB⟩ = (−1; 2)."),
        ("Phương trình tham số", "• Phương trình tham số:  {h:x = 2 − t|y = 3 + 2t}"),
        ("Phương trình tổng quát", "• Phương trình tổng quát: vectơ pháp tuyến ⟨n⟩(2; 1),"),
        ("hai nhân", "   2(x − 2) + 1(y − 3) = 0 hay 2x + y − 7 = 0.")], 130, 24)


def s11b():
    return bai(11, H2, "Luyện tập 5", NGOC, "LUYỆN TẬP 5", [
        ("Luyện tập năm", "Lập phương trình tham số và phương trình tổng quát của đường thẳng đi qua hai điểm phân biệt A(x{_:1}; y{_:1}), B(x{_:2}; y{_:2})."),
        ("Gợi ý", GY + "làm như Ví dụ 6 với toạ độ bằng chữ.")], [
        ("Vectơ chỉ phương", "• Vectơ chỉ phương ⟨AB⟩ = (x{_:2} − x{_:1}; y{_:2} − y{_:1})."),
        ("Phương trình tham số:", "• Phương trình tham số:  {h:x = x{_:1} + (x{_:2} − x{_:1})t|y = y{_:1} + (y{_:2} − y{_:1})t}"),
        ("Vectơ pháp tuyến", "• Vectơ pháp tuyến ⟨n⟩(y{_:2} − y{_:1}; x{_:1} − x{_:2})."),
        ("Phương trình tổng quát", "• Phương trình tổng quát: (y{_:2} − y{_:1})(x − x{_:1}) − (x{_:2} − x{_:1})(y − y{_:1}) = 0.")],
        130, 22)


# ---------- Phần 2 ----------
def s12():
    return bai(12, H4, "Vận dụng. Đổi độ C và độ F", CAM, "ĐỀ BÀI", [
        ("Chào các em", "Nước đóng băng ở 0 °C, 32 °F; nước sôi ở 100 °C, 212 °F. Nếu a °C tương ứng với b °F thì điểm M(a; b) thuộc đường thẳng đi qua A(0; 32) và B(100; 212). Hỏi 0 °F, 100 °F tương ứng với bao nhiêu độ C?"),
        ("Gợi ý", GY + "lập phương trình đường thẳng AB, rồi thay y bằng số độ F.")], [
        ("Vectơ A B", "• ⟨AB⟩ = (100; 180), chọn vectơ pháp tuyến ⟨n⟩(9; −5)."),
        ("Đường thẳng", "• Đường thẳng AB: 9(x − 0) − 5(y − 32) = 0 hay 9x − 5y + 160 = 0."),
        ("Y bằng không", "• y = 0: x = −{f:160|9} ≈ −17,8. Vậy 0 °F tương ứng khoảng {g:−17,8 °C}."),
        ("Y bằng một trăm", "• y = 100: x = {f:340|9} ≈ 37,8. Vậy 100 °F tương ứng khoảng {g:37,8 °C}.")],
        175, 21, ("h12", "h12"), 300)


def s13a():
    return bai(13, H3, "Bài tập 7.1 (SGK trang 34)", XANH, "BÀI 7.1", [
        ("Bài tập bảy", "Cho ⟨n⟩ = (2; 1), ⟨v⟩ = (3; 2), A(1; 3), B(−2; 1)."),
        ("Câu a", "a) Lập phương trình tổng quát của Δ{_:1} đi qua A và có vectơ pháp tuyến ⟨n⟩."),
        ("Câu b", "b) Lập phương trình tham số của Δ{_:2} đi qua B và có vectơ chỉ phương ⟨v⟩."),
        ("Câu c", "c) Lập phương trình tham số của đường thẳng AB."),
        ("Gợi ý", GY + "xác định một điểm và một vectơ cho mỗi đường thẳng.")], [
        ("Câu a", "a) 2(x − 1) + 1(y − 3) = 0 hay 2x + y − 5 = 0."),
        ("Câu b", "b)  {h:x = −2 + 3t|y = 1 + 2t}"),
        ("Câu c", "c) ⟨AB⟩ = (−3; −2), chọn ⟨u⟩(3; 2):"),
        ("Ích bằng một", "     {h:x = 1 + 3t|y = 3 + 2t}")], 195, 22)


def s13b():
    return bai(13, H3, "Bài tập 7.2 (SGK trang 34)", NGOC, "BÀI 7.2", [
        ("Bài tập bảy", "Lập phương trình tổng quát của các trục toạ độ."),
        ("Gợi ý", GY + "mỗi trục đi qua gốc O, vectơ đơn vị của trục kia vuông góc với nó.")], [
        ("Trục O ích", "• Trục Ox đi qua O, có vectơ pháp tuyến ⟨ȷ⟩(0; 1): y = 0."),
        ("Trục O y", "• Trục Oy đi qua O, có vectơ pháp tuyến ⟨ı⟩(1; 0): x = 0.")], 160, 26)


def s14a():
    return bai(14, H3, "Bài tập 7.3 (SGK trang 34)", XANH, "BÀI 7.3", [
        ("Bài tập bảy", "Cho Δ{_:1}: {h:x = 1 + 2t|y = 3 + 5t}  và  Δ{_:2}: 2x + 3y − 5 = 0."),
        ("Câu a", "a) Lập phương trình tổng quát của Δ{_:1}.    b) Lập phương trình tham số của Δ{_:2}."),
        ("Gợi ý", GY + "tìm một điểm thuộc đường thẳng, đổi giữa vectơ chỉ phương và pháp tuyến.")], [
        ("Câu a", "a) Δ{_:1} đi qua (1; 3), ⟨u⟩(2; 5) nên ⟨n⟩(5; −2):"),
        ("năm nhân", "     5(x − 1) − 2(y − 3) = 0 hay 5x − 2y + 1 = 0."),
        ("Câu b", "b) Δ{_:2} đi qua (1; 1), ⟨n⟩(2; 3) nên ⟨u⟩(3; −2):"),
        (("ích bằng một cộng ba", 0), "     {h:x = 1 + 3t|y = 1 − 2t}")], 180, 23)


def s14b():
    return bai(14, H3, "Bài tập 7.4 (SGK trang 34)", NGOC, "BÀI 7.4", [
        ("Bài tập bảy", "Tam giác ABC có A(1; 2), B(3; 0), C(−2; −1). Lập phương trình:"),
        ("câu a", "a) đường cao kẻ từ A;    b) đường trung tuyến kẻ từ B."),
        ("Gợi ý", GY + "đường cao vuông góc với cạnh đối diện, trung tuyến đi qua trung điểm cạnh đối diện.")], [
        ("Câu a", "a) ⟨BC⟩ = (−5; −1), chọn ⟨n⟩(5; 1):"),
        ("năm nhân", "     5(x − 1) + (y − 2) = 0 hay 5x + y − 7 = 0."),
        ("Câu b", "b) Trung điểm AC là M(−{f:1|2}; {f:1|2}), ⟨BM⟩ = (−{f:7|2}; {f:1|2}),"),
        ("chọn n tọa độ một", "     chọn ⟨n⟩(1; 7): x + 7y − 3 = 0.")], 180, 22, ("h14_de", "h14"), 300)


def s15a():
    return bai(15, H3, "Bài tập 7.5. Phương trình đoạn chắn", XANH, "ĐỀ BÀI", [
        ("Bài tập bảy", "Chứng minh rằng đường thẳng đi qua hai điểm A(a; 0), B(0; b) với ab ≠ 0 có phương trình là {f:x|a} + {f:y|b} = 1."),
        ("Gợi ý", GY + "lập phương trình tổng quát của AB, rồi chia hai vế cho một số thích hợp.")], [
        ("Vectơ A B", "• ⟨AB⟩ = (−a; b) nên đường thẳng AB có vectơ pháp tuyến ⟨n⟩(b; a)."),
        ("Phương trình:", "• Phương trình: b(x − a) + a(y − 0) = 0 ⇔ bx + ay = ab."),
        ("Vì", "• Vì ab ≠ 0, chia hai vế cho ab được {f:x|a} + {f:y|b} = 1.")],
        180, 22, ("h15", "h15"), 362)


def s15b():
    return bai(15, H3, "Phương trình đoạn chắn: áp dụng", CAM, "ÁP DỤNG", [
        ("Áp dụng", "Viết phương trình đường thẳng đi qua A(3; 0), B(0; 2)."),
        ("Gợi ý", GY + "dùng ngay kết quả vừa chứng minh.")], [
        ("Đường thẳng đi qua", "Đường thẳng đi qua A(3; 0), B(0; 2) có phương trình"),
        ("ích phần ba", "          {f:x|3} + {f:y|2} = 1.")], 180, 26, ("h15", "h15"), 362, nhan_giai="ĐÁP ÁN")


def s16():
    return bai(16, H4, "Bài tập 7.6. Chuyến bay Hà Nội – Đà Nẵng", CAM, "ĐỀ BÀI", [
        ("Bài tập bảy", "Sân bay Nội Bài: 21,2° Bắc, 105,8° Đông; Đà Nẵng: 16,1° Bắc, 108,2° Đông. Tại thời điểm t giờ sau khi xuất phát, máy bay ở vĩ độ x° Bắc, kinh độ y° Đông:"),
        (("ích bằng hai mươi mốt", 0), "          {h:x = 21,2 − {f:153|40}t|y = 105,8 + {f:9|5}t}"),
        ("Câu a", "a) Chuyến bay mất mấy giờ?  b) Sau 1 giờ, máy bay đã bay qua vĩ tuyến 17 chưa?"),
        ("Gợi ý", GY + "đến Đà Nẵng thì y bằng kinh độ Đà Nẵng; rồi tính x lúc t = 1.")], [
        ("Câu a", "a) y = 108,2 ⇔ {f:9|5}t = 2,4 ⇔ t = {f:4|3}; khi đó x = 21,2 − 5,1 = 16,1 (đúng)."),
        ("Chuyến bay mất", "Chuyến bay mất {f:4|3} giờ, tức là {g:1 giờ 20 phút}."),
        ("Câu b", "b) t = 1: x = 21,2 − 3,825 = 17,375 > 17."),
        ("Máy bay chưa", "Máy bay {g:chưa} bay qua vĩ tuyến 17.")], 205, 20, ("h16_de", "h16"), 250)


def s17():
    ev = [(0, "Em có biết", khung(17, "MỞ RỘNG", "Em có biết? Hồi quy tuyến tính", CAM))]
    ev += [hinh_o(0, "Em có biết", "h17a", (40, 94, 434, 173)), hinh_o(0, "Đường thẳng", "h17b", (486, 94, 434, 173))]
    ev += the((40, 280, 881, 221), "Ý TƯỞNG", CAM, muc(0, [
        ("Hồi quy", "• {o:Hồi quy tuyến tính} là phương pháp thống kê dùng để dự báo mối quan hệ giữa hai đại lượng x và y dựa trên mẫu số liệu."),
        ("Đường thẳng", "• Đường thẳng Δ: y = ax + b được chọn sao cho tổng bình phương các khoảng cách từ M(x{_:0}; y{_:0}) đến M′(x{_:0}; ax{_:0} + b) là nhỏ nhất (phương pháp {o:bình phương nhỏ nhất})."),
        ("Không phải", "• Không phải mô hình nào cũng phù hợp với đường thẳng, vì vậy cần cẩn trọng khi dự báo.")]), 21)
    return ev


def s18():
    ev = [(0, "Sơ đồ", khung(18, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("PHƯƠNG TRÌNH ĐƯỜNG THẲNG", [
        ("Tổng quát", "TỔNG QUÁT", XANH, ["ax + by + c = 0", "Vectơ pháp tuyến ⟨n⟩(a; b)", "a(x − x{_:0}) + b(y − y{_:0}) = 0"]),
        ("Tham số", "THAM SỐ", NGOC, ["{h:x = x{_:0} + at|y = y{_:0} + bt}", "Vectơ chỉ phương ⟨u⟩(a; b)"]),
        ("Liên hệ", "LIÊN HỆ", CAM, ["⟨n⟩(a; b) thì ⟨u⟩(−b; a).", "y = ax + b ⇔ ax − y + b = 0"])],
        "Sơ đồ")


def s19():
    return trang_ket([("Một, học", "{b:1.} Học thuộc hai dạng phương trình và cách chuyển đổi."),
                      ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 7.1 đến 7.6 (SGK trang 34, 35)."),
                      ("Ba, lập", "{b:3.} Lập công thức đổi độ C sang độ F và kiểm tra với nhiệt độ hôm nay."),
                      ("Chuẩn bị bài sau", "{o:Chuẩn bị bài sau:} Bài 21. Vị trí tương đối giữa hai đường thẳng.")])


class DuongThang1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6a, s6b, s7a, s7b, s8, s9a, s9b, s9c, s10a, s10b, s10c, s11a, s11b]
    so_doan = [1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2]
    loi_doc, giong = "loi_doc_duong_thang_p1_toan10.md", "giong_duong_thang_p1"
    ket, hieu_ung = False, True
    chu_chay = True


class DuongThang2(BaiGiang):
    slide = [s12, s13a, s13b, s14a, s14b, s15a, s15b, s16, s17, s18, s19]
    so_doan = [2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 1]
    loi_doc, giong = "loi_doc_duong_thang_p2_toan10.md", "giong_duong_thang_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 12
    chu_chay = True
