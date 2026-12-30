"""Bài 24 Quy tắc cộng và quy tắc nhân (Toán 10 KNTT), theo 19 slide PowerPoint, chia hai video."""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 24: Quy tắc cộng và quy tắc nhân",
        chan="Bài giảng điện tử Toán 10  •  Chương VIII: Đại số tổ hợp",
        so_trang=19, hinh="hinh_dem")

# n₁, m₂, tập A, B, gen AA/Aa/aa in nghiêng như PPT; "VIII", tên lớp 10A, "S là sấp" đứng thẳng
_nghieng = khung_ppt.khoang_nghieng
_THEM = re.compile(r"(?<![^\W\d_])(?:abc|AA|Aa|aa|a|b|c|n|m)(?![^\W\d_])")


def _them(s):
    ra = set(_nghieng(s))
    ra |= {(a, b) for a, b in (x.span() for x in _THEM.finditer(s))
           if not any(c < b and a < d for c, d in ra) and s[b:b + 1] != ")"}
    bo = ("VIII", "S", "N", "X")
    lop = [x.span() for x in re.finditer(r"\d\d[ABC](?![^\W\d_])", s)]
    # "SE7", "a7", "k05", "câu b", "từ a đến z" đứng thẳng như PPT
    return sorted((a, b) for a, b in ra
                  if s[a:b] not in bo and not any(c <= a < d for c, d in lop)
                  and not s[b:b + 1].isdigit() and not re.search(r"(câu|từ|đến) $", s[:a]))


khung_ppt.khoang_nghieng = _them

# dấu nhân Caladea quá sát số ("3·2" trông như "32"): chèn khoảng rất mảnh hai bên khi vẽ
_ve_dong = khung_ppt.ve_dong


def _thoang(dong, *a, **k):
    dong = [[(m.replace("·", "\u200a·\u200a"), c) for m, c in w] for w in dong]
    return _ve_dong(dong, *a, **k)


khung_ppt.ve_dong = _thoang

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"
NB = "\u00a0"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


def mui(d, cum, x, y):
    """Mũi tên giữa hai thẻ, toạ độ pt."""
    a, b = pt(x, y), pt(x + 36, y)
    return (d, cum, Arrow(P(*a), P(*b), buff=0, color="#94A3B8", stroke_width=9, tip_length=0.18))


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG VIII: ĐẠI SỐ TỔ HỢP", "BÀI 24", "QUY TẮC CỘNG VÀ\nQUY TẮC NHÂN",
                     "Nguồn: SGK Toán 10 Tập 2, Quy tắc đếm, trang 60 – 65",
                     ["Vận dụng quy tắc cộng để đếm.", "Vận dụng quy tắc nhân để đếm.",
                      "Vận dụng sơ đồ hình cây.", "Kết hợp hai quy tắc trong bài toán thực tế."],
                     "h1", "chương tám", "bài hai mươi tư")


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Có thể tạo được bao nhiêu mật khẩu?", XANH))]
    ev.append(hinh_o(0, "Hoạt động một", "h2", (40, 94, 333, 407)))
    ev += the((385, 94, 535, 196), "TÌNH HUỐNG", CAM, muc(0, [
        ("Mỗi mật khẩu", "Mỗi mật khẩu của một trang web là một dãy có từ 2 tới 3 kí tự, trong đó kí tự đầu tiên là một trong 26 chữ cái in thường trong bảng chữ cái tiếng Anh (từ a đến z), mỗi kí tự còn lại là một chữ số từ 0 đến 9."),
        ("Hỏi có thể", "Hỏi có thể tạo được bao nhiêu mật khẩu khác nhau?")]), 20)
    ev += the((385, 298, 535, 97), "DỰ ĐOÁN", XANH, muc(0, [
        ("Dự đoán", "• Hãy viết thử 3 mật khẩu hợp lệ."),
        ("Ví dụ", "• Ví dụ: a7, k05, z99. Liệt kê hết có dễ không?")]), 20)
    ev += the((385, 403, 535, 98), "DẪN DẮT", NGOC, muc(0, [
        ("Bài học này", "Bài học này giúp em {n:đếm nhanh} mà không cần liệt kê, nhờ hai quy tắc đếm cơ bản.")]), 20)
    return ev


def s3():
    ev = [(0, "Một, quy tắc cộng", khung(3, H2, "1. Quy tắc cộng: Khám phá", XANH))]
    ev.append(hinh_o(0, "Hoạt động một", "h3a", (40, 94, 362, 182)))
    ev += the((414, 94, 506, 188), "HĐ1. CHỌN CHUYẾN ĐI", XANH, muc(0, [
        ("Từ Hà Nội", "Từ Hà Nội vào Vinh mỗi ngày có 7 chuyến tàu hoả và 2 chuyến máy bay. Bạn An muốn đi từ Hà Nội vào Vinh bằng tàu hoả hoặc máy bay. Hỏi bạn An có bao nhiêu cách chọn chuyến đi?"),
        ("Gợi ý", GY + "mỗi chuyến tàu hay chuyến bay là một cách đi, An chỉ chọn đúng một chuyến.")])
        + muc(1, [("Lời giải", "Có 7 + 2 = 9 cách chọn chuyến đi.")]), 19)
    ev.append(hinh_o(2, "Hoạt động hai", "h3b", (40, 289, 362, 212)))
    ev += the((414, 289, 506, 212), "HĐ2. CHỌN VÉ TÀU", XANH, muc(2, [
        ("Tàu", "Tàu SE7 có toa ngồi (ngồi cứng, ngồi mềm) và toa nằm (khoang 4 giường có tầng 1, 2; khoang 6 giường có tầng 1, 2, 3)."),
        ("Câu a", "a) Có bao nhiêu loại vé ghế ngồi, bao nhiêu loại vé giường nằm?"),
        ("Câu b", "b) Có bao nhiêu loại vé để bạn An lựa chọn?"),
        ("Gợi ý", GY + "đếm các nhánh cuối cùng của sơ đồ, theo từng loại toa.")])
        + muc(3, [("Câu a", "a) 2 loại vé ghế ngồi, 2 + 3 = 5 loại vé giường nằm."),
                  ("Câu b", "b) Có 2 + 5 = 7 loại vé.")]), 18)
    return ev


def s4():
    ev = [(0, "Quy tắc cộng", khung(4, H2, "Quy tắc cộng và sơ đồ hình cây", XANH))]
    ev += the((40, 94, 521, 234), "QUY TẮC CỘNG", NGOC, muc(0, [
        ("giả sử", "Giả sử một công việc nào đó có thể thực hiện theo {n:một trong hai phương án} khác nhau:"),
        ("Phương án một", "• Phương án một có n{_:1} cách thực hiện,"),
        ("phương án hai", "• Phương án hai có n{_:2} cách thực hiện."),
        ("Khi đó", "Khi đó số cách thực hiện công việc sẽ là n{_:1} + n{_:2} cách.")]), 22)
    ev.append(hinh_o(0, "Phương án một", "h4", (573, 94, 347, 234)))
    ev += the((40, 341, 881, 160), "CHÚ Ý", CAM, muc(0, [
        ("Chú ý", "• Sơ đồ như Hình 8.2 được gọi là {o:sơ đồ hình cây}. Sơ đồ hình cây giúp việc đếm thuận tiện và không bỏ sót trường hợp."),
        ("Ta áp dụng", "• Ta áp dụng quy tắc cộng cho một công việc có nhiều phương án khi các phương án đó phải {o:rời nhau}, không phụ thuộc vào nhau.")]), 22)
    return ev


def s5():
    ev = [(0, "Ví dụ một", khung(5, H2, "Ví dụ 1. Chọn món ăn sáng", XANH))]
    ev += the((414, 94, 506, 255), "ĐỀ BÀI", XANH, muc(0, [
        ("Một quán", "Một quán phục vụ ăn sáng có bán phở và bún. Phở có 2 loại là phở bò và phở gà. Bún có 3 loại là bún bò, bún riêu cua và bún cá. Một khách hàng muốn chọn một món để ăn sáng. Vẽ sơ đồ hình cây minh hoạ và cho biết khách hàng đó có bao nhiêu cách lựa chọn."),
        ("Gợi ý", GY + "chia thành hai phương án: chọn phở hoặc chọn bún.")]), 21)
    ev.append(hinh_o(1, "Lời giải", "h5", (40, 94, 362, 407)))
    ev += the((414, 362, 506, 139), "LỜI GIẢI", LUC, muc(1, [
        ("Ta có", "Ta có sơ đồ hình cây như Hình 8.3."),
        ("Theo quy tắc", f"Theo quy tắc cộng, số cách chọn một món ăn sáng là 2{NB}+{NB}3{NB}={NB}5 (cách).")]), 21)
    return ev


def s6():
    ev = [(0, "Ví dụ hai", khung(6, H2, "Ví dụ 2. Đếm quân cờ vua", XANH))]
    ev.append(hinh_o(0, "Ví dụ hai", "h6a", (40, 94, 333, 210)))
    ev += the((385, 94, 535, 140), "ĐỀ BÀI", XANH, muc(0, [
        ("Một bộ cờ", "Một bộ cờ vua có 32 quân cờ."),
        ("Câu a", "a) Bạn Nam lấy ra tất cả các quân tốt. Nam lấy ra bao nhiêu quân cờ?"),
        ("Câu b", "b) Bạn Nam lấy ra tất cả các quân cờ trắng và tất cả các quân tốt. Đếm số quân cờ Nam lấy ra."),
        ("Gợi ý", GY + "ở câu b, có quân nào vừa là quân trắng, vừa là quân tốt?")]), 18)
    ev.append(hinh_o(1, "Lời giải", "h6b", (40, 316, 333, 185)))
    ev += the((385, 242, 535, 164), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) Có 8 quân tốt trắng, 8 quân tốt đen. Nam lấy ra 8 + 8 = 16 (quân cờ)."),
        ("Câu b", "b) Có 16 quân cờ trắng, 16 quân tốt, trong đó 8 quân tốt trắng đã được đếm hai lần."),
        ("Số quân cờ Nam lấy ra là", "Số quân cờ Nam lấy ra là 16 + 16 − 8 = 24 (quân cờ).")]), 18)
    ev += the((385, 414, 535, 87), "NHẬN XÉT", CAM, muc(1, [
        ("Nhận xét", "Vì A ∩ B ≠ ∅ nên {o:không thể} áp dụng quy tắc cộng:"),
        ("số phần tử của", f"n(A{NB}∪{NB}B) ≠ n(A){NB}+{NB}n(B).")]), 18)
    return ev


def s7():
    ev = [(0, "Luyện tập một", khung(7, H3, "Luyện tập 1 (SGK trang 62)", LUC))]
    ev += the((40, 94, 881, 112), "ĐỀ BÀI", NGOC, muc(0, [
        ("Có bao nhiêu", "Có bao nhiêu số tự nhiên từ 1 đến 30 mà {n:không} nguyên tố cùng nhau với 35?"),
        ("Hai số tự nhiên", "(Hai số tự nhiên a và b gọi là nguyên tố cùng nhau nếu chúng có ước chung lớn nhất là 1.)"),
        ("Gợi ý", GY + "phân tích 35 ra thừa số nguyên tố.")]), 19)
    ev += the((40, 214, 434, 107), "PHƯƠNG ÁN 1: CHIA HẾT CHO 5", XANH, muc(1, [
        ("Phương án một", "5; 10; 15; 20; 25; 30"),
        ("có sáu", "Có 6 số.")]), 20)
    ev += the((486, 214, 434, 107), "PHƯƠNG ÁN 2: CHIA HẾT CHO 7", CAM, muc(1, [
        ("Phương án hai", "7; 14; 21; 28"),
        ("có bốn", "Có 4 số.")]), 20)
    ev += the((40, 334, 881, 167), "LỜI GIẢI", LUC, muc(1, [
        ("Lời giải", "• 35 = 5·7 nên số không nguyên tố cùng nhau với 35 là số chia hết cho 5 hoặc chia hết cho 7."),
        ("Không có số", "• Không có số nào từ 1 đến 30 chia hết cho cả 5 và 7, nên hai phương án rời nhau."),
        ("Theo quy tắc", "• Theo quy tắc cộng có 6 + 4 = 10 (số).")]), 21)
    return ev


def s8():
    ev = [(0, "Hai, quy tắc nhân", khung(8, H2, "2. Quy tắc nhân: Khám phá", XANH))]
    ev.append(hinh_o(0, "Hoạt động ba", "h8a", (40, 94, 434, 197)))
    ev += the((486, 94, 434, 201), "HĐ3", XANH, muc(0, [
        ("Từ Hà Nội", "Từ Hà Nội vào Huế có thể đi bằng 3 cách, từ Huế vào Quảng Nam có thể đi bằng 2 cách. Hỏi thầy Trung có bao nhiêu cách chọn các phương tiện để đi từ Hà Nội vào Quảng Nam (qua Huế)?"),
        ("Gợi ý", GY + "hai chặng nối tiếp; mỗi cách đi chặng đầu ghép được với những cách nào ở chặng sau?")])
        + muc(1, [("Lời giải", "Với mỗi cách trong 3 cách ở chặng đầu có 2 cách ở chặng sau."),
                  ("Có ba nhân", "Có 3·2 = 6 (cách).")]), 18)
    ev.append(hinh_o(2, "Hoạt động bốn", "h8b", (40, 303, 289, 198)))
    ev += the((342, 303, 578, 198), "HĐ4", XANH, muc(2, [
        ("Các ghế", "Các ghế trong phòng chiếu phim được gắn nhãn bằng một chữ cái in hoa (26 chữ cái từ A đến Z) đứng trước và một số nguyên từ 1 đến 20, chẳng hạn X15, Z2,... Hỏi có thể gắn nhãn tối đa cho bao nhiêu ghế?"),
        ("Gợi ý", GY + "hai công đoạn: chọn chữ cái rồi chọn số.")])
        + muc(3, [("Chọn chữ cái", "Chọn chữ cái có 26 cách, với mỗi chữ cái chọn số có 20 cách."),
                  ("Gắn được", "Gắn được tối đa 26·20 = 520 (ghế).")]), 19)
    return ev


def s9():
    ev = [(0, "Quy tắc nhân", khung(9, H2, "Quy tắc nhân", XANH))]
    ev += the((40, 94, 881, 190), "QUY TẮC NHÂN", NGOC, muc(0, [
        ("giả sử", "Giả sử một công việc nào đó phải hoàn thành qua {n:hai công đoạn liên tiếp} nhau:"),
        ("Công đoạn một có", "• Công đoạn một có m{_:1} cách thực hiện,"),
        ("Với mỗi cách", "• Với mỗi cách thực hiện công đoạn một, có m{_:2} cách thực hiện công đoạn hai."),
        ("Khi đó", "Khi đó số cách thực hiện công việc là m{_:1}·m{_:2} cách.")]), 22)
    for x, ten, mau, cum, chu_ in ((40, "CÔNG ĐOẠN 1", XANH, "Công đoạn một có", "m{_:1} cách"),
                                   (343, "CÔNG ĐOẠN 2", NGOC, "có em hai", "m{_:2} cách"),
                                   (647, "HOÀN THÀNH", CAM, "Khi đó", "m{_:1}·m{_:2} cách")):
        ev += the((x, 296, 273, 81), ten, mau, [(0, cum, chu_)], 22)
    ev.append(mui(0, "Với mỗi cách", 310, 336))
    ev.append(mui(0, "Khi đó", 614, 336))
    ev += the((40, 390, 881, 111), "CHÚ Ý", CAM, muc(0, [
        ("Chú ý", "Quy tắc nhân áp dụng để tính số cách thực hiện một công việc có {o:nhiều công đoạn}, các công đoạn nối tiếp nhau và những công đoạn này độc lập với nhau.")]), 22)
    return ev


def s10():
    ev = [(0, "Ví dụ ba", khung(10, H2, "Ví dụ 3 và Luyện tập 2", XANH))]
    ev.append(hinh_o(1, "Công đoạn", "h10", (40, 94, 318, 407)))
    ev += the((371, 94, 550, 236), "VÍ DỤ 3", XANH, muc(0, [
        ("Có ba chuyến", "Có ba chuyến tàu từ Hà Nội vào Vinh là SE5, SE7 và SE35. Trên mỗi tàu có 2 loại vé ngồi: ngồi cứng hoặc ngồi mềm. Hỏi có bao nhiêu loại vé ngồi khác nhau để lựa chọn?"),
        ("Gợi ý", GY + "chọn chuyến tàu trước, sau đó chọn loại vé.")])
        + muc(1, [("Công đoạn", "• Công đoạn 1, chọn chuyến tàu: 3 cách. Công đoạn 2, chọn loại vé: 2 cách."),
                  ("Theo quy tắc nhân", "• Theo quy tắc nhân, có 3·2 = 6 (cách)."),
                  ("Cũng có thể", "• Cũng có thể dùng quy tắc cộng theo ba trường hợp: 2 + 2 + 2 = 6 (cách).")]), 19)
    ev += the((371, 337, 550, 164), "LUYỆN TẬP 2", NGOC, muc(2, [
        ("World Cup", "World Cup 2018, vòng bảng có 32 đội chia vào 8 bảng, mỗi bảng 4 đội thi đấu vòng tròn. Vòng bảng có tất cả bao nhiêu trận đấu?"),
        ("Gợi ý", GY + "đếm số trận trong một bảng trước, mỗi trận có hai đội.")])
        + muc(3, [("Mỗi bảng có", "• Mỗi bảng có (4·3)/2 = 6 trận (mỗi trận được tính hai lần)."),
                  ("Cả vòng bảng", "• Cả vòng bảng có 8·6 = 48 (trận).")]), 18)
    return ev


# ---------- Phần 2 ----------
def s11():
    ev = [(0, "Ba, kết hợp", khung(11, H2, "3. Kết hợp quy tắc cộng và quy tắc nhân", XANH))]
    ev += the((40, 94, 881, 111), "VÍ DỤ 4", XANH, muc(0, [
        ("Thực đơn", "Thực đơn gồm một món khai vị, một món chính và một món tráng miệng. Khai vị có 2 loại súp và 3 loại sa lát; món chính có 4 loại thịt, 3 loại cá và 3 loại tôm; tráng miệng có 5 loại kem và 3 loại bánh. Hỏi có thể thiết kế bao nhiêu thực đơn khác nhau?"),
        ("Gợi ý", GY + "trong mỗi món ta cộng, còn ba món nối tiếp nhau thì sao?")]), 18)
    for x, ten, mau, cum, chu_ in ((40, "KHAI VỊ", XANH, "Khai vị có", "2 + 3 = 5 (cách)"),
                                   (343, "MÓN CHÍNH", NGOC, "Món chính", "4 + 3 + 3 = 10 (cách)"),
                                   (647, "TRÁNG MIỆNG", CAM, "Tráng miệng", "5 + 3 = 8 (cách)")):
        ev += the((x, 213, 273, 70), ten, mau, [(1, cum, chu_)], 20)
    ev.append(mui(1, "Món chính", 310, 248))
    ev.append(mui(1, "Tráng miệng", 614, 248))
    ev += the((40, 291, 881, 72), "KẾT QUẢ", LUC, muc(1, [
        ("Theo quy tắc nhân", "Theo quy tắc nhân, số cách chọn thực đơn là 5·10·8 = 400 (cách).")]), 20)
    ev += the((40, 371, 881, 130), "PHÂN BIỆT HAI QUY TẮC", CAM, muc(1, [
        ("Phân biệt", "• {o:Quy tắc cộng}: công việc chia thành các {o:phương án} phân biệt (thực hiện một trong các phương án để hoàn thành)."),
        ("Quy tắc nhân:", "• {o:Quy tắc nhân}: công việc có nhiều {o:công đoạn} nối tiếp nhau (phải thực hiện tất cả các công đoạn để hoàn thành).")]), 20)
    return ev


def s12():
    ev = [(0, "Luyện tập ba", khung(12, H3, "Luyện tập 3 (SGK trang 64)", LUC))]
    ev += the((40, 94, 881, 97), "ĐỀ BÀI", NGOC, muc(0, [
        ("Từ các chữ số", "Từ các chữ số 0, 1, 2, 3 có thể lập được bao nhiêu số thoả mãn: a) Là số tự nhiên có ba chữ số khác nhau? b) Là số tự nhiên chẵn có ba chữ số khác nhau?"),
        ("Gợi ý", GY + "chữ số hàng trăm phải khác 0; với số chẵn, chú ý chữ số tận cùng.")]), 18)
    ev += the((40, 198, 434, 204), "CÂU a", LUC, muc(1, [
        ("gọi số", "Gọi số cần lập là {~:abc}."),
        ("khác không", "• Chọn a ≠ 0: 3 cách."),
        ("bê khác a:", "• Chọn b ≠ a: 3 cách."),
        ("xê khác a,", "• Chọn c ≠ a, c ≠ b: 2 cách."),
        ("Có ba nhân", "Có 3·3·2 = 18 (số).")]), 20)
    ev += the((486, 198, 434, 204), "CÂU b", LUC, muc(1, [
        ("Câu b", "Số chẵn nên c = 0 hoặc c = 2."),
        ("Trường hợp", "• Trường hợp c = 0: a có 3 cách, b có 2 cách, được 3·2 = 6 (số)."),
        ("Trường hợp xê bằng hai", "• Trường hợp c = 2: a ∈ {1;3} có 2 cách, b có 2 cách, được 2·2 = 4 (số)."),
        ("Có sáu", "Có 6 + 4 = 10 (số).")]), 19)
    ev += the((40, 410, 881, 91), "KINH NGHIỆM", CAM, muc(1, [
        ("Kinh nghiệm", "Chọn trước vị trí có {o:điều kiện đặc biệt} (chữ số đầu khác 0, chữ số cuối chẵn), sau đó mới chọn các vị trí còn lại.")]), 19)
    return ev


def s13a():
    ev = [(0, "Ví dụ năm", khung(13, H2, "Ví dụ 5. Giải bài toán mật khẩu", XANH))]
    ev.append(hinh_o(0, "Ví dụ năm", "h13", (40, 94, 333, 407)))
    ev += the((385, 94, 535, 407), "ĐỀ BÀI", XANH, muc(0, [
        ("Mỗi mật khẩu", "Mỗi mật khẩu của một trang web là một dãy có từ 2 tới 3 kí tự, trong đó kí tự đầu tiên là một trong 26 chữ cái in thường trong bảng chữ cái tiếng Anh, mỗi kí tự còn lại là một chữ số từ 0 đến 9."),
        ("Hỏi có thể", "Hỏi có thể tạo được bao nhiêu mật khẩu khác nhau?"),
        ("Gợi ý", GY + "chia trường hợp theo độ dài mật khẩu, trong mỗi trường hợp chọn lần lượt từng kí tự.")]), 23)
    return ev


def s13b():
    ev = [(0, "Lời giải", khung(13, H2, "Ví dụ 5. Giải bài toán mật khẩu", XANH))]
    ev.append(hinh_o(0, "Lời giải", "h13", (40, 94, 333, 407)))
    ev += the((385, 94, 535, 407), "LỜI GIẢI", LUC, muc(0, [
        ("Có hai trường hợp", "Có hai trường hợp: độ dài của mật khẩu là 2 hoặc 3 kí tự."),
        ("Trường hợp một", "{g:Trường hợp 1.} Mật khẩu có 2 kí tự:"),
        ("kí tự đầu tiên", "• Kí tự đầu tiên có 26 cách chọn, kí tự thứ hai có 10 cách chọn."),
        ("Có hai mươi sáu nhân mười bằng", "• Có 26·10 = 260 (cách)."),
        ("Trường hợp hai.", "{g:Trường hợp 2.} Mật khẩu có 3 kí tự:"),
        ("có hai mươi sáu nhân mười nhân", f"• Có 26·10·10 = 2{NB}600 (cách)."),
        ("Hai trường hợp rời", f"Hai trường hợp rời nhau, theo quy tắc cộng có 260{NB}+{NB}2{NB}600{NB}={NB}2{NB}860 (mật khẩu).")]), 22)
    return ev


def s14():
    ev = [(0, "Vận dụng", khung(14, H4, "Vận dụng. Thành lập đội cờ đỏ", CAM))]
    ev += the((40, 90, 881, 78), "ĐỀ BÀI", CAM, muc(0, [
        ("Khối lớp", "Khối lớp 10 có ba lớp 10A, 10B, 10C lần lượt có 30, 35, 32 bạn. Nhà trường muốn chọn 4 bạn để thành lập đội cờ đỏ của khối sao cho có đủ đại diện của các lớp. Hỏi có bao nhiêu cách lựa chọn?")]), 19)
    ev += the((40, 172, 881, 74), "PHÂN TÍCH", XANH, muc(0, [
        ("Gợi ý", GY + "đội 4 bạn có đủ 3 lớp nên có đúng một lớp có 2 bạn. Chọn 2 bạn từ một lớp có n bạn: {f:n(n − 1)|2} cách (không kể thứ tự).")]), 19)
    ev += bang_giai(0, (40, 251, [330, 340, 211]), ["Phương án", "Số cách chọn", "Kết quả"], [
        ("Gợi ý", "Phương án một", ["2 bạn 10A, 1 bạn 10B, 1 bạn 10C", "{r:{f:30·29|2}·35·32}", f"{{r:487{NB}200}}"]),
        ("Gợi ý", "Phương án hai", ["1 bạn 10A, 2 bạn 10B, 1 bạn 10C", "{r:30·{f:35·34|2}·32}", f"{{r:571{NB}200}}"]),
        ("Gợi ý", "Phương án ba", ["1 bạn 10A, 1 bạn 10B, 2 bạn 10C", "{r:30·35·{f:32·31|2}}", f"{{r:520{NB}800}}"]),
    ], 1, co=18, mau=NGOC, cao=34)
    ev += the((40, 437, 881, 64), "KẾT QUẢ", LUC, muc(1, [
        ("Theo quy tắc cộng", f"Theo quy tắc cộng có 487{NB}200 + 571{NB}200 + 520{NB}800 = 1{NB}579{NB}200 (cách).")]), 18)
    return ev


def s15():
    ev = [(0, "Bài tập tám chấm một", khung(15, H3, "Bài tập 8.1 và 8.2 (SGK trang 65)", LUC))]
    ev += the((40, 94, 434, 248), "BÀI 8.1", XANH, muc(0, [
        ("Trên giá sách", "Trên giá sách có 8 cuốn truyện ngắn, 7 cuốn tiểu thuyết và 5 tập thơ (tất cả đều khác nhau). Vẽ sơ đồ hình cây minh hoạ và cho biết bạn Phong có bao nhiêu cách chọn một cuốn để đọc."),
        ("Gợi ý", GY + "chọn một cuốn thì có mấy phương án theo loại sách?")])
        + muc(1, [("Sơ đồ hình cây gồm", "Sơ đồ hình cây gồm ba nhánh: truyện ngắn, tiểu thuyết và thơ."),
                  ("Có tám cộng", "Có 8 + 7 + 5 = 20 (cách).")]), 20)
    ev.append(hinh_o(1, "Sơ đồ hình cây gồm", "h15b", (40, 355, 434, 146)))
    ev += the((486, 94, 434, 195), "BÀI 8.2", NGOC, muc(2, [
        ("Một người", "Một người gieo đồng xu hai mặt, sau mỗi lần gieo thì ghi lại kết quả là sấp hay ngửa. Hỏi nếu gieo 3 lần thì có thể có bao nhiêu khả năng xảy ra?"),
        ("Gợi ý", GY + "mỗi lần gieo là một công đoạn.")])
        + muc(3, [("Lời giải", "Có 2·2·2 = 8 (khả năng)."),
                  ("Trên sơ đồ", "(S là sấp, N là ngửa.)")]), 20)
    ev.append(hinh_o(3, "Lời giải", "h15a", (486, 297, 434, 204)))
    return ev


def s16():
    ev = [(0, "Bài tập tám chấm ba", khung(16, H3, "Bài tập 8.3 và 8.5 (SGK trang 65)", LUC))]
    ev += the((40, 94, 434, 407), "BÀI 8.3", XANH, muc(0, [
        ("Ở một loài", "Ở một loài thực vật, A là gen trội quy định tính trạng hoa kép, a là gen lặn quy định tính trạng hoa đơn."),
        ("Câu a", "a) Sự tổ hợp giữa hai gen trên tạo ra mấy kiểu gen? Viết các kiểu gen đó."),
        ("Câu b", "b) Khi giao phối ngẫu nhiên, có bao nhiêu kiểu giao phối khác nhau từ các kiểu gen đó?"),
        ("Gợi ý", GY + "ở câu b, tách hai trường hợp: bố mẹ cùng kiểu gen và khác kiểu gen.")])
        + muc(1, [("Câu a", "a) Có 3 kiểu gen: AA, Aa, aa."),
                  ("Câu b", "b) Cùng kiểu gen: 3 kiểu."),
                  ("Khác kiểu gen:", "• Khác kiểu gen: AA×Aa, AA×aa, Aa×aa: 3 kiểu."),
                  ("Có ba cộng", "Có 3 + 3 = 6 (kiểu giao phối).")]), 19)
    ev += the((486, 94, 434, 407), "BÀI 8.5", NGOC, muc(2, [
        ("Câu a", "a) Mật khẩu gồm 3 kí tự, mỗi kí tự là một chữ số. Có thể tạo được bao nhiêu mật khẩu?"),
        ("Câu b", "b) Quy định mới: mật khẩu vẫn gồm 3 kí tự, nhưng kí tự đầu tiên phải là một chữ cái in hoa (26 chữ) và 2 kí tự sau là các chữ số. Quy định mới tạo được nhiều hơn quy định cũ bao nhiêu mật khẩu?"),
        ("Gợi ý", GY + "đếm số mật khẩu theo mỗi quy định rồi lấy hiệu.")])
        + muc(3, [("Câu a", f"a) 10·10·10 = 1{NB}000 (mật khẩu)."),
                  ("Câu b", f"b) Quy định mới: 26·10·10 = 2{NB}600 (mật khẩu)."),
                  ("Nhiều hơn", f"Nhiều hơn 2{NB}600 − 1{NB}000 = 1{NB}600 (mật khẩu).")]), 19)
    return ev


def s17():
    ev = [(0, "Bài tập tám chấm bốn", khung(17, H3, "Bài tập 8.4 (SGK trang 65)", LUC))]
    ev += bang_giai(0, (40, 96, [320, 380, 181]), ["Có bao nhiêu số tự nhiên {~:abc}", "Lập luận", "Kết quả"], [
        ("câu a", "Câu a", ["a) có 3 chữ số khác nhau?", "{r:a: 9 cách; b: 9 cách; c: 8 cách}", "{r:9·9·8 = 648}"]),
        ("Câu b", "Câu b", ["b) là số lẻ có 3 chữ số khác nhau?", "{r:c: 5 cách; a: 8 cách; b: 8 cách}", "{r:5·8·8 = 320}"]),
        ("Câu c", "Câu c", ["c) là số có 3 chữ số và chia hết cho 5?", "{r:c ∈ {0;5}: 2 cách; a: 9 cách; b: 10 cách}", "{r:2·9·10 = 180}"]),
        ("Câu d", "Câu d", ["d) là số có 3 chữ số khác nhau và chia hết cho 5?", "{r:c = 0: 9·8 = 72 số; c = 5: 8·8 = 64 số}", "{r:72 + 64 = 136}"]),
    ], 1, co=21, mau=XANH, cao=72)
    ev += the((40, 436, 881, 65), "", CAM, muc(0, [("Gợi ý", GY + "chọn trước vị trí có điều kiện đặc biệt.")]), 19)
    return ev


def s18():
    ev = [(0, "Sơ đồ tổng kết", khung(18, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    ev += so_do("HAI QUY TẮC ĐẾM", [
        ("Quy tắc cộng:", "QUY TẮC CỘNG", XANH, ["• Các {b:phương án} rời nhau.", "• Số cách: n{_:1} + n{_:2}."]),
        ("Quy tắc nhân:", "QUY TẮC NHÂN", NGOC, ["• Các {n:công đoạn} nối tiếp nhau.", "• Số cách: m{_:1}·m{_:2}."]),
        ("Sơ đồ hình cây:", "SƠ ĐỒ HÌNH CÂY", CAM, ["• Minh hoạ các trường hợp.", "• Tránh đếm thiếu, đếm trùng."]),
        ("Kết hợp", "KẾT HỢP", TIM, ["• Chia trường hợp (cộng).", "• Trong mỗi trường hợp chia công đoạn (nhân)."]),
    ], "hai quy tắc đếm")
    return ev


def s19():
    return trang_ket([("Một: học", "{b:1.} Học thuộc quy tắc cộng, quy tắc nhân và phân biệt khi nào dùng quy tắc nào."),
                      ("Hai: hoàn", "{b:2.} Hoàn thành các bài tập 8.1 đến 8.5 (SGK trang 65)."),
                      ("Ba: tự", "{b:3.} Tự đặt một bài toán đếm từ thực tế lớp học của em."),
                      ("Chuẩn bị bài sau", "{o:Chuẩn bị bài sau:} Bài 25. Hoán vị, chỉnh hợp và tổ hợp.")])


class Dem1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
    so_doan = [1, 1, 4, 1, 2, 2, 2, 4, 1, 4]
    loi_doc, giong = "loi_doc_dem_p1_toan10.md", "giong_dem_p1"
    ket, hieu_ung = False, True
    chu_chay = True


class Dem2(BaiGiang):
    slide = [s11, s12, s13a, s13b, s14, s15, s16, s17, s18, s19]
    so_doan = [2, 2, 1, 1, 2, 4, 4, 2, 1, 1]
    loi_doc, giong = "loi_doc_dem_p2_toan10.md", "giong_dem_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 11
    chu_chay = True
