"""Bài 21 Vị trí tương đối giữa hai đường thẳng (Toán 10 KNTT), theo 20 slide PowerPoint, chia hai video."""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 21: Vị trí tương đối giữa hai đường thẳng",
        chan="Bài giảng điện tử Toán 10  •  Chương VII: Phương pháp toạ độ trong mặt phẳng",
        so_trang=20, hinh="hinh_vi_tri")

# n, chữ Hy Lạp và các tích viết liền in nghiêng như PPT; số La Mã, số hình đứng thẳng
_nghieng = khung_ppt.khoang_nghieng
_THEM = re.compile(r"(?<![^\W\d_])(?:ax|Ax|by|aa′|a′x|[nαφs])(?![^\W\d_])|(?<![^\W\d_])(?:ax|by)(?=₀)")


def _them(s):
    ra = set(_nghieng(s))
    ra |= {(a, b) for a, b in (x.span() for x in _THEM.finditer(s)) if not any(c < b and a < d for c, d in ra)}
    return sorted((a, b) for a, b in ra if s[a:b] != "VII" and not re.search(r"\d\.\d$", s[:a]))


khung_ppt.khoang_nghieng = _them

# Phân số có giá trị tuyệt đối: dùng ¦ ngăn tử và mẫu, vì | là dấu giá trị tuyệt đối
_chia = khung_ppt.chia_phan_so


def _chia_moi(s):
    mo = 0
    for i, c in enumerate(s):
        mo += (c == "{") - (c == "}")
        if c == "¦" and not mo:
            return s[:i], s[i + 1:]
    return _chia(s)


khung_ppt.chia_phan_so = _chia_moi

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"

D1, D2, D0 = "Δ{_:1}", "Δ{_:2}", "Δ{_:0}"
N1, N2, U1, U2 = "⟨n_1⟩", "⟨n_2⟩", "⟨u_1⟩", "⟨u_2⟩"
COS_CT = "{f:|a{_:1}a{_:2} + b{_:1}b{_:2}|¦{c:a{_:1}² + b{_:1}²} · {c:a{_:2}² + b{_:2}²}}"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


def bai(so, nhan_hd, ten, mau, nhan_de, de, giai, cao_de=170, co=23, anh=None, rong_anh=320, co_giai=None,
        nhan_giai="LỜI GIẢI", d=0, dau=None):
    """Một bài trọn màn hình: thẻ đề (đoạn d), thẻ lời giải (đoạn d + 1). anh = (tệp đề, tệp giải) đặt bên trái."""
    ev = [(d, dau or de[0][0], khung(so, nhan_hd, ten, mau))]
    x = 40
    if anh:
        o = (40, 94, rong_anh, 407)
        ev.append(hinh_o(d, dau or de[0][0], anh[0], o))
        if anh[1] != anh[0]:
            ev.append(hinh_o(d + 1, giai[0][0], anh[1], o))
        x = 52 + rong_anh
    ev += the((x, 94, 921 - x, cao_de), nhan_de, mau, muc(d, de), co)
    ev += the((x, 104 + cao_de, 921 - x, 397 - cao_de), nhan_giai, LUC, muc(d + 1, giai), co_giai or co)
    return ev


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG VII: PHƯƠNG PHÁP TOẠ ĐỘ TRONG MẶT PHẲNG", "BÀI 21",
                     "VỊ TRÍ TƯƠNG ĐỐI GIỮA\nHAI ĐƯỜNG THẲNG",
                     "Nguồn: SGK Toán 10 Tập 2, trang 36 – 42 (gồm cả góc và khoảng cách)",
                     ["Xét vị trí tương đối của hai đường thẳng.", "Tính góc giữa hai đường thẳng.",
                      "Tính khoảng cách từ điểm đến đường thẳng.", "Vận dụng vào bài toán thực tiễn."],
                     "h1", "chương bảy", "bài hai mươi mốt",
                     cum_muc_tieu=["xét được", "tính được góc", "tính được khoảng cách", "vận dụng"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Lưỡi câu có rơi vào nơi nuôi vịt không?", XANH))]
    ev.append(hinh_o(0, "Hoạt động một", "h2", (40, 94, 376, 407)))
    ev += the((429, 94, 492, 192), "TÌNH HUỐNG", CAM, muc(0, [
        ("Ao cá", "Ao cá nhà ông bà nội Nam có dạng hình chữ nhật ABCD với chiều dài AD = 15 m, chiều rộng AB = 12 m. Phần tam giác DEF là nơi nuôi vịt, AE = 5 m, CF = 6 m."),
        ("Nam đứng", "Nam đứng ở vị trí B câu cá và có thể quăng lưỡi câu xa 10,7 m. Hỏi lưỡi câu có thể rơi vào nơi nuôi vịt hay không?")]), 20)
    ev += the((429, 299, 492, 94), "PHÂN TÍCH", XANH, muc(0, [
        ("Phân tích", "Ta cần so sánh 10,7 m với {b:khoảng cách từ điểm B đến đường thẳng EF}.")]), 20)
    ev += the((429, 406, 492, 95), "DẪN DẮT", NGOC, muc(0, [
        ("Vậy các yếu tố", "Các yếu tố về vị trí, góc, khoảng cách của đường thẳng được thể hiện thế nào qua {n:phương trình} của chúng?")]), 20)
    return ev


def s3():
    return bai(3, H2, "1. Vị trí tương đối: Khám phá (HĐ1)", XANH, "HĐ1", [
        ("Một, vị trí", f"Cho hai đường thẳng {D1}: x − 2y + 3 = 0 và {D2}: 3x − y − 1 = 0."),
        ("Câu a", "a) Điểm M(1; 2) có thuộc cả hai đường thẳng không?"),
        ("Câu b", "b) Giải hệ {h:x − 2y + 3 = 0|3x − y − 1 = 0}"),
        ("Câu c", "c) Nêu mối quan hệ giữa toạ độ giao điểm và nghiệm của hệ."),
        ("Gợi ý", GY + "thay toạ độ M vào từng phương trình.")], [
        ("Câu a", "a) Có, vì 1 − 4 + 3 = 0 và 3 − 2 − 1 = 0."),
        ("Câu b", "b) Hệ có nghiệm duy nhất (1; 2)."),
        ("Câu c", f"c) Toạ độ giao điểm của {D1} và {D2} là {{b:nghiệm của hệ}}.")],
        250, 21, ("h3_de", "h3"), 362)


def s4():
    ev = [(0, "Xét vị trí", khung(4, H2, "Xét vị trí tương đối bằng hệ phương trình", NGOC))]
    ev += the((40, 94, 881, 146), "KẾT LUẬN", NGOC, muc(0, [
        ("Kết luận", f"Hai đường thẳng {D1}: a{{_:1}}x + b{{_:1}}y + c{{_:1}} = 0 và {D2}: a{{_:2}}x + b{{_:2}}y + c{{_:2}} = 0."),
        ("Xét hệ", "Xét hệ {h:a{_:1}x + b{_:1}y + c{_:1} = 0|a{_:2}x + b{_:2}y + c{_:2} = 0}  (∗)")]), 22)
    cum = ["Đen ta một cắt", "Đen ta một song song", "Đen ta một trùng"]
    for x, tep, c in zip([40, 338, 635], ["h4a", "h4b", "h4c"], cum):
        ev.append(hinh_o(0, c, tep, (x, 252, 285, 126)))
    for x, mau, c, s in zip([40, 338, 635], [XANH, NGOC, CAM], cum, [
            f"{D1} {{b:cắt}} {D2} tại M(x{{_:0}}; y{{_:0}}) ⇔ hệ (∗) có {{b:nghiệm duy nhất}} (x{{_:0}}; y{{_:0}}).",
            f"{D1} {{n:song song}} với {D2} ⇔ hệ (∗) {{n:vô nghiệm}}.",
            f"{D1} {{o:trùng}} {D2} ⇔ hệ (∗) có {{o:vô số nghiệm}}."]):
        ev += the((x, 391, 285, 110), "", mau, [(0, c, s)], 21)
    return ev


def s5():
    ev = [(0, "Xét vị trí", khung(5, H2, "Xét vị trí tương đối bằng vectơ", XANH))]
    ev += [hinh_o(0, "Xét vị trí", "h5a", (40, 94, 434, 130)), hinh_o(0, "Xét vị trí", "h5b", (486, 94, 434, 130))]
    ev += the((40, 236, 881, 155), "CHÚ Ý", CAM, muc(0, [
        ("Chú ý", f"Dựa vào các vectơ chỉ phương {U1}, {U2} hoặc các vectơ pháp tuyến {N1}, {N2} của {D1}, {D2}, ta có:"),
        ("song song hoặc trùng nhau khi", f"• {D1} và {D2} {{o:song song hoặc trùng nhau}} ⇔ {U1} và {U2} cùng phương ⇔ {N1} và {N2} cùng phương."),
        ("cắt nhau khi", f"• {D1} và {D2} {{o:cắt nhau}} ⇔ {U1} và {U2} không cùng phương ⇔ {N1} và {N2} không cùng phương.")]), 20)
    ev += the((40, 403, 881, 98), "NHẬN XÉT", NGOC, muc(0, [
        ("Nhận xét", f"Khi {U1}, {U2} (hay {N1}, {N2}) cùng phương: nếu {D1} và {D2} có điểm chung thì chúng {{n:trùng nhau}}; nếu có điểm thuộc {D1} nhưng không thuộc {D2} thì chúng {{n:song song}}.")]), 20)
    return ev


def s6a():
    return bai(6, H2, "Ví dụ 1", XANH, "VÍ DỤ 1", [
        ("Ví dụ một", "Xét vị trí tương đối giữa Δ: x − {c:2}y + 4{c:3} = 0 và mỗi đường thẳng:"),
        (("Đen ta một:", 0), f"{D1}: {{c:3}}x − {{c:6}}y + 12 = 0;     {D2}: {{c:2}}x − 2y = 0."),
        ("Gợi ý", GY + "so sánh các vectơ pháp tuyến, hoặc nhân hai vế với một số thích hợp.")], [
        ("Nhân hai vế", "• Nhân hai vế phương trình của Δ với {c:3} được {c:3}x − {c:6}y + 12 = 0."),
        ("Vậy đen ta và đen ta một", f"  Vậy Δ và {D1} {{b:trùng nhau}}."),
        ("Hai vectơ", f"• ⟨n⟩(1; −{{c:2}}) và {N2}({{c:2}}; −2) cùng phương."),
        ("Điểm O", f"  Điểm O(0; 0) thuộc {D2} nhưng không thuộc Δ."),
        ("Vậy đen ta và đen ta hai", f"  Vậy Δ và {D2} {{b:song song}}.")], 185, 22)


def s6b():
    return bai(6, H2, "Luyện tập 1", NGOC, "LUYỆN TẬP 1", [
        ("Luyện tập một", "Xét vị trí tương đối giữa các cặp đường thẳng:"),
        ("Câu a", f"a) {D1}: x + 4y − 3 = 0 và {D2}: x − 4y − 3 = 0;"),
        ("Câu b", f"b) {D1}: x + 2y − {{c:5}} = 0 và {D2}: 2x + 4y − 3{{c:5}} = 0."),
        ("Gợi ý", GY + "xét hai vectơ pháp tuyến có cùng phương không.")], [
        ("Câu a", f"a) {N1}(1; 4), {N2}(1; −4) không cùng phương. Hai đường thẳng {{n:cắt nhau}}."),
        ("Câu b", f"b) {N2} = 2{N1} và điểm ({{c:5}}; 0) thuộc {D1} nhưng không thuộc {D2}."),
        ("Hai đường thẳng song song", "Hai đường thẳng {n:song song}.")], 200, 23)


def s7():
    ev = [(0, "Hai, góc", khung(7, H2, "2. Góc giữa hai đường thẳng", NGOC))]
    ev.append(hinh_o(0, "Hai, góc", "h7", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 157), "HĐ2", XANH, muc(0, [
        ("Hai đường thẳng", f"Hai đường thẳng {D1} và {D2} cắt nhau tạo thành bốn góc. Các số đo của bốn góc đó có mối quan hệ gì với nhau?")])
        + muc(1, [("Các góc đối", "• Các góc đối đỉnh bằng nhau."),
                  ("Các góc kề", "• Các góc kề bù có tổng số đo bằng 180°: α + φ = 180°.")]), 20)
    ev += the((414, 259, 506, 166), "ĐỊNH NGHĨA", NGOC, muc(2, [
        ("Định nghĩa", "• Hai đường thẳng cắt nhau tạo thành bốn góc, số đo của góc {n:không tù} được gọi là số đo góc (hay đơn giản là {n:góc}) giữa hai đường thẳng."),
        ("Góc giữa hai", "• Góc giữa hai đường thẳng song song hoặc trùng nhau được quy ước bằng 0°.")]), 20)
    ev += the((414, 433, 506, 68), "LƯU Ý", CAM, muc(2, [
        ("Lưu ý", "Góc φ giữa hai đường thẳng luôn thoả mãn 0° ≤ φ ≤ 90°.")]), 20)
    return ev


def s8():
    ev = [(0, "Công thức", khung(8, H2, "Công thức tính góc", XANH))]
    ev += [hinh_o(0, "Công thức", "h8a", (40, 94, 235, 174)), hinh_o(0, "Công thức", "h8b", (288, 94, 235, 174))]
    ev += the((536, 94, 385, 174), "HĐ3", XANH, muc(0, [
        ("Gọi phi", f"Gọi φ là góc giữa {D1}, {D2} có vectơ pháp tuyến {N1}, {N2}. Nêu mối quan hệ giữa: a) φ và ({N1}, {N2}); b) cos φ và cos ({N1}, {N2})."),
        ("Gợi ý", GY + "góc giữa hai vectơ có thể tù.")])
        + muc(1, [("Câu a", "a) Hai góc {b:bằng nhau} hoặc {b:bù nhau}."),
                  ("Câu b", f"b) cos φ = |cos ({N1}, {N2})|.")]), 19)
    ev += the((40, 275, 881, 124), "CÔNG THỨC", NGOC, muc(2, [
        ("Công thức", f"Với {D1}: a{{_:1}}x + b{{_:1}}y + c{{_:1}} = 0 và {D2}: a{{_:2}}x + b{{_:2}}y + c{{_:2}} = 0, góc φ được xác định bởi:"),
        (("cốt phi bằng giá trị", 0), f"     cos φ = |cos ({N1}, {N2})| = {{f:|{N1} · {N2}|¦|{N1}| · |{N2}|}} = {COS_CT}.")]), 20)
    ev += the((40, 405, 881, 96), "CHÚ Ý", CAM, muc(2, [
        ("Chú ý", f"• {D1} ⊥ {D2} ⇔ {N1} ⊥ {N2} ⇔ a{{_:1}}a{{_:2}} + b{{_:1}}b{{_:2}} = 0."),
        ("Nếu đen ta", f"• Nếu {D1}, {D2} có vectơ chỉ phương {U1}, {U2} thì cos φ = |cos ({U1}, {U2})|.")]), 19)
    return ev


def s9a():
    return bai(9, H2, "Ví dụ 2", XANH, "VÍ DỤ 2", [
        ("Ví dụ hai", f"Tính góc giữa hai đường thẳng {D1}: {{c:3}}x − y + 2 = 0 và {D2}: x − {{c:3}}y − 2 = 0."),
        ("Gợi ý", GY + "đọc hai vectơ pháp tuyến rồi dùng công thức côsin.")], [
        ("Vectơ pháp tuyến", f"Vectơ pháp tuyến: {N1} = ({{c:3}}; −1), {N2} = (1; −{{c:3}})."),
        ("Gọi phi", "Gọi φ là góc giữa hai đường thẳng."),
        ("Cốt phi", "cos φ = {f:|{c:3} · 1 + (−1) · (−{c:3})|¦{c:({c:3})² + (−1)²} · {c:1² + (−{c:3})²}} = {f:2{c:3}|4} = {f:{c:3}|2}."),
        ("Do đó", f"Do đó góc giữa {D1} và {D2} là {{b:φ = 30°}}.")], 120, 23)


def s9b():
    return bai(9, H2, "Luyện tập 2", NGOC, "LUYỆN TẬP 2", [
        ("Luyện tập hai", f"Tính góc giữa hai đường thẳng {D1}: x + 3y + 2 = 0 và {D2}: y = 3x + 1."),
        ("Gợi ý", GY + "đưa phương trình thứ hai về dạng tổng quát.")], [
        ("Đen ta hai:", f"• {D2}: 3x − y + 1 = 0;"),
        ("n một tọa độ", f"  {N1}(1; 3), {N2}(3; −1)."),
        ("n một nhân vô hướng", f"• {N1} · {N2} = 3 − 3 = 0"),
        ("nên", f"  nên {D1} ⊥ {D2}, góc giữa chúng bằng {{n:90°}}.")], 160, 26)


def s10a():
    return bai(10, H2, "Ví dụ 3", XANH, "VÍ DỤ 3", [
        ("Ví dụ ba", f"Tính góc giữa {D1}: x = 3 và {D2}: {{h:x = 2 − t|y = 3 + t}}"),
        ("Gợi ý", GY + "tìm vectơ pháp tuyến của mỗi đường thẳng.")], [
        ("Đen ta một:", f"• {D1}: x − 3 = 0 có vectơ pháp tuyến {N1}(1; 0)."),
        ("Đen ta hai có", f"• {D2} có vectơ chỉ phương {U2}(−1; 1) nên có vectơ pháp tuyến {N2}(1; 1)."),
        ("Cốt phi", "• cos φ = {f:|1 · 1 + 0 · 1|¦{c:1² + 0²} · {c:1² + 1²}} = {f:1|{c:2}}."),
        ("Vậy phi", "Vậy {b:φ = 45°}.")], 140, 23)


def s10b():
    return bai(10, H2, "Luyện tập 3", NGOC, "LUYỆN TẬP 3", [
        ("Luyện tập ba", f"Tính góc giữa {D1}: {{h:x = 2 + t|y = 1 − 2t}}  và  {D2}: {{h:x = 1 + t|y = 5 + 3t}}"),
        ("Gợi ý", GY + "tính côsin qua hai vectơ chỉ phương.")], [
        ("Vectơ chỉ phương", f"• Vectơ chỉ phương {U1}(1; −2), {U2}(1; 3)."),
        ("Cốt phi", "• cos φ = {f:|1 · 1 + (−2) · 3|¦{c:5} · {c:10}} = {f:5|5{c:2}} = {f:1|{c:2}}."),
        ("Vậy phi", "Vậy {n:φ = 45°}.")], 160, 25)


# ---------- Phần 2 ----------
def s11():
    return bai(11, H3, "Luyện tập 4. Ý nghĩa hình học của hệ số góc", NGOC, "ĐỀ BÀI", [
        ("Hoạt động ba", "Cho Δ: y = ax + b, a ≠ 0; α{_:Δ} là số đo góc tạo bởi tia Ax và phần của Δ phía trên trục hoành."),
        ("Câu a", "a) Chứng minh Δ cắt trục hoành."),
        ("Câu b", f"b) Lập phương trình {D0} đi qua O, song song (hoặc trùng) với Δ."),
        ("Câu c", "c) So sánh α{_:Δ} và α{_:Δ₀}.    d) Chứng minh tan α{_:Δ} = a."),
        ("Gợi ý", GY + f"lấy một điểm trên {D0} thuộc nửa đường tròn đơn vị.")], [
        ("Câu a", "a) y = 0 ⇔ x = −{f:b|a} nên Δ cắt Ox tại A(−{f:b|a}; 0)."),
        ("Câu b", f"b) {D0}: y = ax."),
        ("Câu c", "c) α{_:Δ} = α{_:Δ₀} (hai góc đồng vị hoặc trùng nhau)."),
        ("Câu d", "d) M(x{_:0}; ax{_:0}) thuộc nửa đường tròn đơn vị nên cos α{_:Δ₀} = x{_:0}, sin α{_:Δ₀} = ax{_:0}."),
        ("Suy ra", "     Suy ra tan α{_:Δ} = {f:ax{_:0}|x{_:0}} = a.")],
        205, 20, ("h11_sua", "h11_sua"), 300, 19)


def s12():
    ev = [(0, "Ba, khoảng", khung(12, H2, "3. Khoảng cách từ một điểm đến một đường thẳng", XANH))]
    ev.append(hinh_o(0, "Ba, khoảng", "h12", (40, 94, 300, 256)))
    ev += the((352, 94, 569, 141), "HĐ4", XANH, muc(0, [
        ("Cho điểm", "Cho M(x{_:0}; y{_:0}) và Δ: ax + by + c = 0. Gọi H(x{_:1}; y{_:1}) là hình chiếu vuông góc của M trên Δ."),
        ("Câu a", "a) Tính |⟨n⟩ · ⟨HM⟩| theo HM.    b) Tính ⟨n⟩ · ⟨HM⟩ theo toạ độ của M."),
        ("Câu c", "c) Từ đó suy ra công thức tính HM."),
        ("Gợi ý", GY + "⟨n⟩ và ⟨HM⟩ cùng vuông góc với Δ.")]), 19)
    ev += the((352, 243, 569, 165), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) |⟨n⟩ · ⟨HM⟩| = |⟨n⟩| · |⟨HM⟩| = {c:a² + b²} · HM."),
        ("Câu b", "b) ⟨n⟩ · ⟨HM⟩ = a(x{_:0} − x{_:1}) + b(y{_:0} − y{_:1})"),
        ("bằng a ích không cộng", "     = ax{_:0} + by{_:0} + c (vì c = −ax{_:1} − by{_:1})."),
        ("Câu c", "c) HM = {f:|ax{_:0} + by{_:0} + c|¦{c:a² + b²}}.")]), 19)
    ev += the((40, 416, 881, 85), "CÔNG THỨC", NGOC, muc(2, [
        ("Công thức", "Khoảng cách từ M(x{_:0}; y{_:0}) đến Δ: ax + by + c = 0:     d(M, Δ) = {f:|ax{_:0} + by{_:0} + c|¦{c:a² + b²}}")]), 21)
    return ev


def s13a():
    return bai(13, H2, "Ví dụ 4 và Trải nghiệm", XANH, "VÍ DỤ 4", [
        ("Ví dụ bốn", "Tính khoảng cách từ điểm M(2; 4) đến đường thẳng Δ: 3x + 4y − 12 = 0."),
        ("Gợi ý", GY + "thay toạ độ M vào công thức khoảng cách.")], [
        (("đê M đen ta", 0), "d(M, Δ) = {f:|3 · 2 + 4 · 4 − 12|¦{c:3² + 4²}} = {f:10|5} = 2."),
        ("Trải nghiệm", "{b:Trải nghiệm:} Đo đoạn MH trên hình rồi so sánh với độ dài 2 đơn vị.")],
        170, 23, ("h13", "h13"), 347)


def s13b():
    return bai(13, H2, "Luyện tập 5", NGOC, "LUYỆN TẬP 5", [
        ("Luyện tập năm", "Tính khoảng cách từ điểm M(1; 2) đến đường thẳng Δ: {h:x = 5 + 3t|y = −5 − 4t}"),
        ("Gợi ý", GY + "chuyển phương trình tham số về phương trình tổng quát.")], [
        ("Đen ta đi qua", "• Δ đi qua (5; −5), ⟨u⟩(3; −4)"),
        ("nên vectơ pháp tuyến", "   nên ⟨n⟩(4; 3);"),
        (("đen ta: bốn ích", 0), "   Δ: 4x + 3y − 5 = 0."),
        ("đê M đen ta", "• d(M, Δ) = {f:|4 · 1 + 3 · 2 − 5|¦{c:4² + 3²}} = {f:5|5} = 1.")], 160, 24)


def s14():
    ev = [(0, "Hoạt động bốn", khung(14, H4, "Vận dụng. Nam câu cá", CAM))]
    o = (40, 94, 391, 407)
    ev.append(hinh_o(0, "Hoạt động bốn", "h2", o))
    ev.append(hinh_o(1, "Câu a", "h14", o))
    ev += the((443, 94, 478, 148), "ĐỀ BÀI", CAM, muc(0, [
        ("Ao cá", "Ao cá hình chữ nhật ABCD, AD = 15 m, AB = 12 m. Nơi nuôi vịt là tam giác DEF, AE = 5 m, CF = 6 m."),
        ("Nam đứng", "Nam đứng ở B, quăng lưỡi câu xa 10,7 m. Lưỡi câu có thể rơi vào nơi nuôi vịt không?"),
        ("Gợi ý", GY + "đặt hệ trục có gốc tại B, tính khoảng cách từ B đến EF.")]), 19)
    ev += the((443, 250, 478, 251), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) Chọn hệ Oxy có O trùng B, tia Ox trùng tia BC, tia Oy trùng tia BA."),
        ("Khi đó", "A(0; 12), B(0; 0), C(15; 0), D(15; 12), E(5; 12), F(15; 6)."),
        ("Vectơ E F", "⟨EF⟩ = (10; −6), chọn ⟨n⟩(3; 5)."),
        ("Đường thẳng E F", "EF: 3(x − 5) + 5(y − 12) = 0 hay 3x + 5y − 75 = 0."),
        ("Câu b", "b) d(B, EF) = {f:|3 · 0 + 5 · 0 − 75|¦{c:3² + 5²}} = {f:75|{c:34}} ≈ 12,86 (m)."),
        ("Vì mười hai", "Vì 12,86 > 10,7 nên lưỡi câu {n:không thể} rơi vào nơi nuôi vịt.")]), 19)
    return ev


def s15a():
    ev = [(0, "Bài bảy", khung(15, H3, "Bài tập 7.7 (SGK trang 41)", XANH))]
    ev += bang_giai(0, (40, 100, [360, 381, 140]), ["Bài 7.7. Cặp đường thẳng", "Nhận xét", "Vị trí"], [
        ("Câu a", ("Câu a", 0), ["a) 3{c:2}x + {c:2}y − {c:3} = 0;  6x + 2y − {c:6} = 0",
                                "{r:Nhân phương trình thứ nhất với {c:2}}", "{r:Trùng nhau}"]),
        ("Câu b", ("Câu b", 0), ["b) x − {c:3}y + 2 = 0;  {c:3}x − 3y + 2 = 0",
                                "{r:⟨n_2⟩ = {c:3}⟨n_1⟩,  {c:3} · 2 ≠ 2}", "{r:Song song}"]),
        ("Câu c", ("Câu c", 0), ["c) x − 2y + 1 = 0;  3x + y − 2 = 0",
                                "{r:⟨n_1⟩(1; −2), ⟨n_2⟩(3; 1) không cùng phương}", "{r:Cắt nhau}"])], 1, 20, cao=70)
    ev += the((40, 330, 881, 90), "", CAM, muc(0, [("Gợi ý", GY + "so sánh hai vectơ pháp tuyến, rồi so tiếp hệ số tự do.")]), 22)
    return ev


def s15b():
    ev = [(0, "Bài bảy", khung(15, H3, "Bài tập 7.8 (SGK trang 41)", NGOC))]
    ev += the((40, 94, 434, 170), "BÀI 7.8a", XANH, muc(0, [
        ("Bài bảy", f"Góc giữa {D1}: {{c:3}}x + y − 4 = 0 và {D2}: x + {{c:3}}y + 3 = 0."),
        ("Gợi ý", GY + "dùng công thức côsin với hai vectơ pháp tuyến.")]), 22)
    ev += the((40, 276, 434, 225), "LỜI GIẢI a", LUC, muc(1, [
        ("Cốt phi", "cos φ = {f:|{c:3} + {c:3}|¦2 · 2} = {f:{c:3}|2}."),
        ("Vậy phi", "Vậy {b:φ = 30°}.")]), 24)
    ev += the((486, 94, 434, 170), "BÀI 7.8b", NGOC, muc(2, [
        ("Câu b", "Góc giữa d{_:1}: {h:x = −1 + 2t|y = 3 + 4t}  và  d{_:2}: {h:x = 3 + s|y = 1 − 3s}"),
        ("Gợi ý", GY + "đọc vectơ chỉ phương từ hệ số của tham số.")]), 22)
    ev += the((486, 276, 434, 225), "LỜI GIẢI b", LUC, muc(3, [
        ("Cốt phi", "cos φ = {f:|2 · 1 + 4 · (−3)|¦{c:20} · {c:10}} = {f:10|10{c:2}} = {f:1|{c:2}}."),
        ("Vậy phi", "Vậy {n:φ = 45°}.")]), 24)
    return ev


def s16a():
    return bai(16, H3, "Bài tập 7.9 (SGK trang 41)", XANH, "BÀI 7.9", [
        ("Bài bảy", "Cho điểm A(0; −2) và Δ: x + y − 4 = 0."),
        ("Câu a", "a) Tính khoảng cách từ A đến Δ."),
        ("Câu b", "b) Viết phương trình đường thẳng a đi qua M(−1; 0), song song với Δ."),
        ("Câu c", "c) Viết phương trình đường thẳng b đi qua N(0; 3), vuông góc với Δ."),
        ("Gợi ý", GY + "chọn đúng vectơ pháp tuyến cho mỗi đường.")], [
        ("Câu a", "a) d(A, Δ) = {f:|0 − 2 − 4|¦{c:2}} = 3{c:2}."),
        ("Câu b", "b) a: 1(x + 1) + 1(y − 0) = 0 hay x + y + 1 = 0."),
        ("Câu c", "c) b có vectơ pháp tuyến (1; −1):"),
        ("một nhân ích trừ", "     1(x − 0) − 1(y − 3) = 0 hay x − y + 3 = 0.")], 205, 22)


def s16b():
    return bai(16, H3, "Bài tập 7.10 (SGK trang 41)", NGOC, "BÀI 7.10", [
        ("Bài bảy", "Tam giác ABC có A(1; 0), B(3; 2), C(−2; −1)."),
        ("Câu a", "a) Tính độ dài đường cao kẻ từ A.    b) Tính diện tích tam giác."),
        ("Gợi ý", GY + "đường cao từ A chính là khoảng cách từ A đến BC.")], [
        ("Câu a", "a) ⟨BC⟩ = (−5; −3),  BC: 3x − 5y + 1 = 0."),
        ("Khoảng cách từ A", "     d(A, BC) = {f:|3 − 0 + 1|¦{c:34}} = {f:4|{c:34}}."),
        ("Câu b", "b) BC = {c:34},"),
        ("diện tích bằng", "     S = {f:1|2} · {c:34} · {f:4|{c:34}} = 2.")], 150, 22, ("h16", "h16"), 320)


def s17a():
    return bai(17, H4, "Bài tập 7.11 (SGK trang 41)", XANH, "BÀI 7.11", [
        ("Bài bảy", "Chứng minh rằng hai đường thẳng d: y = ax + b (a ≠ 0) và d′: y = a′x + b′ (a′ ≠ 0) vuông góc với nhau khi và chỉ khi aa′ = −1."),
        ("Gợi ý", GY + "viết ở dạng tổng quát rồi xét tích vô hướng hai vectơ pháp tuyến.")], [
        ("Đê:", "• d: ax − y + b = 0 có vectơ pháp tuyến ⟨n⟩(a; −1)."),
        ("Đê phẩy:", "• d′: a′x − y + b′ = 0 có vectơ pháp tuyến ⟨n′⟩(a′; −1)."),
        ("đê vuông góc", "• d ⊥ d′ ⇔ ⟨n⟩ · ⟨n′⟩ = 0 ⇔ aa′ + 1 = 0 ⇔ aa′ = −1.")], 185, 24)


def s17b():
    return bai(17, H4, "Bài tập 7.12 (SGK trang 41)", NGOC, "BÀI 7.12", [
        ("Bài bảy", "Một tín hiệu âm thanh được ba thiết bị đặt tại O(0; 0), A(1; 0), B(1; 3) ghi nhận cùng một thời điểm. Xác định vị trí phát tín hiệu."),
        ("Gợi ý", GY + "vị trí phát cách đều ba điểm đó.")], [
        ("Vị trí phát", "• Vị trí phát I(x; y) cách đều O, A, B: IO = IA = IB."),
        (("I O bằng I A khi", 0), "• IO = IA ⇔ x = {f:1|2};     IA = IB ⇔ y = {f:3|2}."),
        ("Vậy vị trí", "Vậy vị trí phát là I({f:1|2}; {f:3|2}).")], 185, 22, ("h17_de", "h17"), 340)


def s18():
    ev = [(0, "Em có biết", khung(18, "MỞ RỘNG", "Em có biết? Toán học trong phần mềm GeoGebra", CAM))]
    ev.append(hinh_o(0, "Em có biết", "h18", (40, 94, 434, 407)))
    ev += the((486, 94, 434, 407), "PHẦN MỀM TÍNH NHƯ THẾ NÀO?", CAM, muc(0, [
        ("Vẽ ba điểm", "• Vẽ ba điểm A(2; 4), B(−4; 1), C(3; −2): phần mềm tự xác định toạ độ."),
        ("Vẽ đường thẳng", "• Vẽ đường thẳng Δ đi qua A, B: phần mềm cho phương trình x − 2y + 6 = 0."),
        ("Tính khoảng cách", "• Tính khoảng cách từ C đến Δ: phần mềm cho kết quả 5,81."),
        ("Kiểm tra lại", "{o:Kiểm tra lại:} d(C, Δ) = {f:|3 − 2 · (−2) + 6|¦{c:1² + (−2)²}} = {f:13|{c:5}} ≈ 5,81."),
        ("Cơ sở", "Cơ sở toán học chính là các công thức đã học trong bài.")]), 21)
    return ev


def s19():
    ev = [(0, "Sơ đồ", khung(19, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("HAI ĐƯỜNG THẲNG", [
        ("Về vị trí", "VỊ TRÍ TƯƠNG ĐỐI", XANH, [f"• {N1}, {N2} không cùng phương: cắt nhau.",
                                             f"• {N1}, {N2} cùng phương: song song hoặc trùng."]),
        ("Về góc", "GÓC", NGOC, [f"cos φ = {{f:|{N1} · {N2}|¦|{N1}| · |{N2}|}}",
                                 "Vuông góc: a{_:1}a{_:2} + b{_:1}b{_:2} = 0"]),
        ("Về khoảng cách", "KHOẢNG CÁCH", CAM, ["d(M, Δ) = {f:|ax{_:0} + by{_:0} + c|¦{c:a² + b²}}"])],
        "Sơ đồ")


def s20():
    return trang_ket([("Một, học", "{b:1.} Học thuộc công thức tính góc và khoảng cách."),
                      ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 7.7 đến 7.12 (SGK trang 41)."),
                      ("Ba, dùng", "{b:3.} Dùng GeoGebra kiểm tra lại kết quả các bài đã làm."),
                      ("Chuẩn bị bài sau", "{o:Chuẩn bị bài sau:} Bài 22. Đường tròn trong mặt phẳng toạ độ.")])


class ViTri1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6a, s6b, s7, s8, s9a, s9b, s10a, s10b]
    so_doan = [1, 1, 2, 1, 1, 2, 2, 3, 3, 2, 2, 2, 2]
    loi_doc, giong = "loi_doc_vi_tri_p1_toan10.md", "giong_vi_tri_p1"
    ket, hieu_ung = False, True
    chu_chay = True


class ViTri2(BaiGiang):
    slide = [s11, s12, s13a, s13b, s14, s15a, s15b, s16a, s16b, s17a, s17b, s18, s19, s20]
    so_doan = [2, 3, 2, 2, 2, 2, 4, 2, 2, 2, 2, 1, 1, 1]
    loi_doc, giong = "loi_doc_vi_tri_p2_toan10.md", "giong_vi_tri_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 11
    chu_chay = True
