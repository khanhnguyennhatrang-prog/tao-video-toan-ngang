"""Bài 16 Hàm số (Toán 10 KNTT), theo 21 slide PowerPoint, chia hai video."""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 16: Hàm số",
        chan="Bài giảng điện tử Toán 10  •  Chương VI: Hàm số, đồ thị và ứng dụng",
        so_trang=21, hinh="hinh_ham_so")

# V (chương V...), "A, B" trong "√(A)" giữ nghiêng như PPT
_nghieng = khung_ppt.khoang_nghieng
khung_ppt.khoang_nghieng = lambda s: [(a, b) for a, b in _nghieng(s) if s[a:b] not in ("VI", "V", "PM", "M") or (s[a:b] == "M" and s[b:b + 1] == "(")]

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"
NUA = "{f:1|2}"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


def trang(d, cum, o):
    """Khung trắng rỗng giữ chỗ cho hình chưa được hiện."""
    return (d, cum, khung_hinh(o))


def luoi_truc(o, xlim, ylim, xt, yt):
    x, y, w, h = pt(*o)
    g = VGroup(hop(x, y, w, h))
    x, y, w, h = x + 16, y + 16, w - 32, h - 32

    def Q(u, v):
        return P(x + (u - xlim[0]) / (xlim[1] - xlim[0]) * w, y + h - (v - ylim[0]) / (ylim[1] - ylim[0]) * h)

    for u in xt:
        g.add(Line(Q(u, ylim[0]), Q(u, ylim[1]), color="#E2E8F0", stroke_width=1.5))
    for v in yt:
        g.add(Line(Q(xlim[0], v), Q(xlim[1], v), color="#E2E8F0", stroke_width=1.5))
    g.add(Arrow(Q(xlim[0], 0), Q(xlim[1], 0), buff=0, color=MUC, stroke_width=2, tip_length=0.12),
          Arrow(Q(0, ylim[0]), Q(0, ylim[1]), buff=0, color=MUC, stroke_width=2, tip_length=0.12))

    def ghi(s, u, v, dx, dy, mau=MUC, co=15):
        return chu(s, 0, 0, co, mau, nghieng=True).move_to(Q(u, v) + RIGHT * D(dx) + DOWN * D(dy))

    g.add(ghi("x", xlim[1], 0, -8, 15), ghi("y", 0, ylim[1], 14, 8), ghi("O", 0, 0, -13, 14))
    for u in xt:
        if u:
            g.add(ghi(str(u).replace("-", "−"), u, 0, 0, 15))
    for v in yt:
        if v:
            g.add(ghi(str(v).replace("-", "−"), 0, v, -18, 0))
    return g, Q, ghi


def do_thi_lt3(o):
    """Đồ thị y = 3x + 1 và y = −2x² (slide không vẽ)."""
    g, Q, ghi = luoi_truc(o, (-3, 3), (-9, 8), [-2, -1, 1, 2], [-8, -6, -4, -2, 1, 2, 4, 6])
    g.add(Line(Q(-2.6, -6.8), Q(2.2, 7.6), color=XANH, stroke_width=4))
    cong = VMobject(color=CAM, stroke_width=4)
    cong.set_points_as_corners([Q(u / 50, -2 * (u / 50) ** 2) for u in range(-105, 106)])
    g.add(cong)
    for u, v in ((0, 1), (1, 4), (1, -2), (-1, -2)):
        g.add(Dot(Q(u, v), radius=D(5), color=DO))
    g.add(ghi("y = 3x + 1", 2.0, 5.5, 18, 0, XANH, 17), ghi("y = −2x²", 2.05, -6.5, 34, 0, CAM, 17))
    return g


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG VI: HÀM SỐ, ĐỒ THỊ VÀ ỨNG DỤNG", "BÀI 16 – PHẦN 1", "HÀM SỐ",
                     "Nguồn: SGK Toán 10 Tập 2, Hàm số, trang 4 – 10",
                     ["Nhận biết mô hình dẫn đến khái niệm hàm số.", "Tìm tập xác định, tập giá trị; vẽ đồ thị.",
                      "Nhận biết hàm số đồng biến, nghịch biến.", "Vận dụng hàm số vào bài toán thực tiễn."],
                     "h1", "chương sáu", "bài mười sáu",
                     cum_muc_tieu=["nhận biết được mô hình", "tìm được tập xác định",
                                   "nhận biết được hàm số đồng biến", "vận dụng hàm số"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Hoá đơn tiền điện nói lên điều gì?", XANH))]
    ev.append(hinh_o(0, "Quan sát", "h2", (40, 94, 347, 407)))
    ev += the((400, 94, 521, 156), "QUAN SÁT", CAM, muc(0, [
        ("Quan sát", "Hãy cho biết tổng lượng điện tiêu thụ trong tháng và số tiền phải trả (chưa tính thuế giá trị gia tăng)."),
        ("Gợi ý", GY + "tìm cột số dùng, rồi cộng tiền từng bậc.")]) + muc(1, [
        ("Lượng điện", "Lượng điện tiêu thụ là 118 kWh."),
        ("Số tiền", "Số tiền: 50·1 678 + 50·1 734 + 18·2 014 = 206 852 (đồng).")]), 20)
    ev += the((400, 263, 521, 99), "CÂU HỎI", XANH, muc(2, [
        ("Câu hỏi", "Có cách nào mô tả sự phụ thuộc của số tiền phải trả vào tổng lượng điện tiêu thụ hay không?")]), 20)
    ev += the((400, 375, 521, 126), "DẪN DẮT", NGOC, muc(2, [
        ("Mỗi lượng", "Mỗi lượng điện tiêu thụ ứng với {t:một và chỉ một} số tiền phải trả. Mối quan hệ đó được mô tả bằng một {t:hàm số}.")]), 20)
    return ev


def s3():
    ev = [(0, "Một, khái niệm", khung(3, H2, "1. Khái niệm hàm số: Khám phá (HĐ1, HĐ2)", NGOC))]
    ev += the((40, 94, 419, 195), "HĐ1. NỒNG ĐỘ BỤI PM 2.5", XANH, muc(0, [
        ("Cho bảng", "Hà Nội, ngày 25-3-2021."),
        ("Câu a", "a) Cho biết nồng độ bụi tại 8 giờ, 12 giờ, 16 giờ."),
        ("Câu b", "b) Mỗi thời điểm tương ứng với bao nhiêu giá trị?"),
        ("Gợi ý", GY + "tìm cột ứng với từng thời điểm.")]) + muc(1, [
        ("Câu a", "a) 57,9; 69,07; 81,78 (µg/m³)."),
        ("Câu b", "b) Mỗi thời điểm ứng với {b:đúng một} giá trị.")]), 19)
    tieu, ds = bang(*pt(472, 147), pt(148, 60, 60, 60, 60, 60), ["Thời điểm (giờ)", "0", "4", "8", "12", "16"],
                    [["PM 2.5 (µg/m³)", "74,27", "64,58", "57,9", "69,07", "81,78"]], 17, 58, XANH)
    ev.append((0, "Cho bảng", VGroup(tieu, *[VGroup(*c) for d in ds for c in d])))
    ev += the((40, 301, 419, 199), "HĐ2. MỰC NƯỚC BIỂN Ở TRƯỜNG SA", NGOC, muc(2, [
        ("Câu a", "a) Thời gian theo dõi từ năm nào đến năm nào?"),
        ("Câu b", "b) Năm nào mực nước biển trung bình cao nhất, thấp nhất?"),
        ("Gợi ý", GY + "đọc trục ngang, tìm điểm cao nhất, thấp nhất.")]) + muc(3, [
        ("Câu a", "a) Từ năm 2013 đến năm 2019."),
        ("Câu b", "b) Cao nhất: 2013 và 2018 (242 mm)."),
        ("Thấp nhất", "Thấp nhất: 2015 (237 mm).")]), 19)
    ev.append(hinh_o(2, "Biểu đồ", "h3", (472, 301, 448, 199)))
    return ev


def s4():
    ev = [(0, "Hoạt động ba", khung(4, H2, "Khám phá: Tính tiền điện (HĐ3)", NGOC))]
    gia = [("Bậc 1 (từ 0 đến 50 kWh)", "1 678"), ("Bậc 2 (từ trên 50 đến 100 kWh)", "1 734"),
           ("Bậc 3 (từ trên 100 đến 200 kWh)", "2 014"), ("Bậc 4 (từ trên 200 đến 300 kWh)", "2 536"),
           ("Bậc 5 (từ trên 300 đến 400 kWh)", "2 834"), ("Bậc 6 (từ trên 400 kWh trở lên)", "2 927")]
    tieu, ds = bang(*pt(40, 94), pt(314, 120), ["Mức điện tiêu thụ", "Giá (đồng/kWh)"],
                    [[a, b] for a, b in gia], 19, 70, XANH)
    ev.append((0, "Cho bảng", VGroup(tieu, *[VGroup(*c) for d in ds for c in d])))
    ev += the((486, 94, 434, 214), "HĐ3", XANH, muc(0, [
        ("Câu a", "a) Tính số tiền phải trả ứng với mỗi lượng điện tiêu thụ 50; 100; 200 kWh."),
        ("Câu b", "b) Gọi x (kWh) là lượng điện tiêu thụ, y (nghìn đồng) là số tiền phải trả. Viết công thức mô tả sự phụ thuộc của y vào x khi 0 ≤ x ≤ 50."),
        ("Gợi ý", GY + "tính luỹ tiến, mỗi phần điện nhân giá đúng bậc.")]), 20)
    t2, d2 = bang(*pt(486, 321), pt(161, 91, 91, 91), ["Lượng điện (kWh)", "50", "100", "200"],
                  [["Số tiền (nghìn đồng)", "{r:83,9}", "{r:170,6}", "{r:372}"]], 19, 66, NGOC)
    ev.append((0, "Câu a", VGroup(t2, VGroup(*d2[0][0]), *[c[0] for c in d2[0][1:]])))
    for i, cum in enumerate(("phải trả", "một trăm ki lô", "hai trăm ki lô"), 1):
        ev.append((1, cum, d2[0][i][1]))
    ev += the((486, 428, 434, 73), "CÂU b", LUC, muc(1, [("Câu b", "y = 1,678x với 0 ≤ x ≤ 50.")]), 20)
    return ev


def s5():
    ev = [(0, "Định nghĩa", khung(5, H2, "Khái niệm hàm số", NGOC))]
    ev += the((40, 94, 881, 199), "ĐỊNH NGHĨA", NGOC, muc(0, [
        ("Nếu với", "Nếu với mỗi giá trị của x thuộc tập hợp số D có {t:một và chỉ một} giá trị tương ứng của y thuộc tập số thực ℝ thì ta có một {t:hàm số}."),
        ("Ta gọi", "• Ta gọi x là {t:biến số} và y là {t:hàm số} của x."),
        ("Tập hợp D gọi", "• Tập hợp D gọi là {t:tập xác định} của hàm số."),
        ("Tập tất cả", "• Tập tất cả các giá trị y nhận được gọi là {t:tập giá trị} của hàm số.")]), 22)
    ev += the((40, 305, 434, 195), "VÍ DỤ 1. HÀM SỐ CHO BẰNG BẢNG", XANH, muc(1, [
        ("Trong hoạt động", "Trong HĐ1, x là thời điểm, y là nồng độ bụi PM 2.5."),
        ("Tập xác định", "• Tập xác định: D = {0; 4; 8; 12; 16}."),
        ("Tập giá trị", "• Tập giá trị: {74,27; 64,58; 57,9; 69,07; 81,78}.")]), 20)
    ev += the((486, 305, 434, 195), "KÍ HIỆU", CAM, muc(2, [
        ("Về kí hiệu", "Khi y là hàm số của x, ta có thể viết y = f(x), y = g(x),..."),
        ("Một hàm số", "Một hàm số có thể được cho bằng {o:bảng}, bằng {o:biểu đồ}, bằng {o:công thức} hoặc bằng {o:mô tả}.")]), 20)
    return ev


def s6a():
    ev = [(0, "Ví dụ hai", khung(6, H2, "Ví dụ 2", NGOC))]
    ev += the((40, 94, 463, 407), "VÍ DỤ 2", XANH, muc(0, [
        ("Viết hàm số", "Viết hàm số mô tả quãng đường đi được theo thời gian của một vật chuyển động thẳng đều với vận tốc 2 m/s."),
        ("Tìm tập", "Tìm tập xác định. Tính quãng đường sau 5 s, 10 s."),
        ("Gợi ý", GY + "quãng đường bằng vận tốc nhân thời gian, thời gian không âm.")]) + muc(1, [
        ("S bằng", "S = 2t, tập xác định D = [0; +∞)."),
        ("Sau năm", "S(5) = 2·5 = 10 (m);"),
        ("sau mười", "S(10) = 2·10 = 20 (m).")]), 22)
    ev += the((515, 94, 405, 407), "CHÚ Ý", CAM, muc(2, [
        ("Chú ý", "Khi cho hàm số bằng công thức y = f(x) mà không chỉ rõ tập xác định thì ta quy ước tập xác định của hàm số là tập hợp tất cả các số thực x sao cho biểu thức f(x) {o:có nghĩa}.")]), 22)
    return ev


def s6b():
    ev = [(0, "Ví dụ ba", khung(6, H2, "Ví dụ 3", NGOC))]
    ev += the((40, 94, 881, 170), "VÍ DỤ 3", XANH, muc(0, [
        ("Tìm tập", "Tìm tập xác định của các hàm số:"),
        ("Câu a", "a) y = {c:2x − 4};"),
        ("Câu b", "b) y = {f:1|x − 1}."),
        ("Gợi ý", GY + "biểu thức trong căn không âm, mẫu thức khác 0.")]), 22)
    ev += the((40, 278, 881, 223), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) {c:2x − 4} có nghĩa khi 2x − 4 ≥ 0, tức là x ≥ 2."),
        ("Vậy", "Vậy D = [2; +∞)."),
        ("Câu b", "b) {f:1|x − 1} có nghĩa khi x − 1 ≠ 0, tức là x ≠ 1."),
        (("Vậy", 120), "Vậy D = ℝ \\ {1}.")]), 22)
    return ev


def s7a():
    ev = [(0, "Luyện tập một", khung(7, H3, "Luyện tập 1 (SGK trang 6)", XANH))]
    ev += the((40, 94, 881, 90), "ĐỀ BÀI", XANH, muc(0, [
        ("Bảng tuổi", "a) Bảng 6.4 có cho ta một hàm số không? Nếu có, tìm tập xác định và tập giá trị."),
        ("Gợi ý", GY + "mỗi năm ứng với mấy giá trị tuổi thọ?")]), 21)
    tieu, ds = bang(*pt(40, 200), pt(311, *[95] * 6), ["Thời điểm (năm)", "2013", "2014", "2015", "2016", "2017", "2018"],
                    [["Tuổi thọ trung bình (tuổi)", "73,1", "73,2", "73,3", "73,4", "73,5", "73,5"]], 19, 52, NGOC)
    ev.append((0, "Bảng tuổi", VGroup(tieu, *[VGroup(*c) for d in ds for c in d])))
    ev += the((40, 320, 881, 181), "LỜI GIẢI", LUC, muc(1, [
        ("Có,", "a) Có, vì mỗi năm ứng với đúng một giá trị."),
        ("Tập xác định", "D = {2013; 2014; …; 2018};"),
        ("Tập giá trị", "tập giá trị {73,1; 73,2; 73,3; 73,4; 73,5}.")]), 22)
    return ev


def s7b():
    ev = [(0, "Câu b", khung(7, H3, "Luyện tập 1 (tiếp)", XANH))]
    ev += the((40, 94, 434, 222), "ĐỀ BÀI", XANH, muc(0, [
        ("Hàm số ở", "b) Hàm số ở HĐ2 được cho bằng biểu đồ. Tìm giá trị của hàm số tại x = 2018, tập xác định, tập giá trị."),
        ("Câu c", "c) Cho hàm số y = f(x) = −2x². Tính f(1); f(2), tìm tập xác định, tập giá trị."),
        ("Gợi ý", GY + "câu b đọc trên biểu đồ; câu c chú ý dấu của x².")]), 20)
    ev.append(hinh_o(0, "Hàm số ở", "h3", (486, 94, 434, 222)))
    ev += the((40, 328, 881, 173), "LỜI GIẢI", LUC, muc(1, [
        ("Câu b", "b) Tại x = 2018, giá trị là 242."),
        ("Tập xác định gồm", "D = {2013; 2014; …; 2019}; tập giá trị {237; 239; 241; 242}."),
        ("Câu c", "c) f(1) = −2; f(2) = −8;"),
        ("Tập xác định là", "D = ℝ; tập giá trị (−∞; 0] vì −2x² ≤ 0 với mọi x.")]), 21)
    return ev


def s8():
    ev = [(0, "Hai, đồ thị", khung(8, H2, "2. Đồ thị của hàm số", NGOC))]
    ev.append(hinh_o(0, "Quan sát", "h8", (40, 94, 347, 407)))
    ev += the((400, 94, 521, 264), "HĐ4", XANH, muc(0, [
        ("Quan sát", f"Quan sát hình, cho biết điểm nào nằm trên đồ thị của hàm số y = {NUA}x²: (0; 0), (2; 2), (−2; 2), (1; 2), (−1; 2)."),
        ("Nhận xét", "Nhận xét mối quan hệ giữa hoành độ và tung độ của những điểm nằm trên đồ thị."),
        ("Gợi ý", GY + "thay hoành độ vào công thức rồi so với tung độ.")]) + muc(1, [
        ("Các điểm", "• Các điểm (0; 0), (2; 2), (−2; 2) nằm trên đồ thị."),
        ("Tung độ", "• Tung độ bằng một nửa bình phương hoành độ.")]), 20)
    ev += the((400, 371, 521, 130), "KHÁI NIỆM", NGOC, muc(2, [
        ("Khái niệm", "{t:Đồ thị của hàm số} y = f(x) xác định trên tập D là tập hợp tất cả các điểm M(x; f(x)) trên mặt phẳng toạ độ với mọi x thuộc D.")]), 20)
    return ev


def s9():
    ev = [(0, "Ví dụ bốn", khung(9, H2, "Ví dụ 4 và Vận dụng 1. Đồ thị tiền điện", NGOC))]
    ev.append(trang(0, "Viết công thức", (40, 94, 391, 407)))
    ev.append(hinh_o(1, "Đồ thị là", "h9a", (40, 94, 391, 407)))
    ev += the((443, 94, 477, 227), "VÍ DỤ 4", XANH, muc(0, [
        ("Viết công thức", "Viết công thức của hàm số ở HĐ3b, tìm tập xác định, tập giá trị và vẽ đồ thị."),
        ("Gợi ý", GY + "đồ thị là đoạn thẳng, chỉ cần tìm hai đầu mút.")]) + muc(1, [
        ("y bằng", "• y = 1,678x, tập xác định D = [0; 50]."),
        ("Vì", "• 0 ≤ x ≤ 50 nên 0 ≤ y ≤ 83,9."),
        ("Tập giá trị là", "Tập giá trị: [0; 83,9]."),
        ("Đồ thị là", "• Đồ thị là một đoạn thẳng.")]), 19)
    ev += the((443, 334, 477, 167), "VẬN DỤNG 1", NGOC, muc(2, [
        ("Vận dụng", "Với 50 < x ≤ 100, viết công thức và vẽ tiếp đồ thị."),
        ("Gợi ý", GY + "50 kWh đầu giá bậc 1, phần còn lại giá bậc 2.")]) + muc(3, [
        ("y bằng", "• y = 83,9 + 1,734(x − 50) = 1,734x − 2,8."),
        ("Trên", "• Trên D = (50; 100], tập giá trị là (83,9; 170,6].")]), 19)
    ev.append(hinh_o(3, "Trên", "h9", (40, 94, 391, 407)))
    return ev


def s10():
    ev = [(0, "Tìm hiểu thêm", khung(10, H2, "Tìm hiểu thêm. Hàm số cho bởi nhiều công thức", NGOC))]
    tieu, ds = bang(*pt(40, 94), pt(217, 217), ["Số tiền y (nghìn đồng)", "Lượng điện x (kWh)"],
                    [["1,678x", "0 ≤ x ≤ 50"], ["1,734x − 2,8", "50 < x ≤ 100"], ["2,014x − 30,8", "100 < x ≤ 200"],
                     ["2,536x − 135,2", "200 < x ≤ 300"], ["2,834x − 224,6", "300 < x ≤ 400"],
                     ["2,927x − 261,8", "x > 400"]], 20, 70, XANH)
    ev.append((0, "Tính tiếp", VGroup(tieu, *[VGroup(*c) for d in ds for c in d])))
    ev.append(hinh_o(0, "Đồ thị gồm", "h10", (486, 94, 434, 407)))
    return ev


def s11():
    ev = [(0, "Luyện tập hai", khung(11, H3, "Luyện tập 2 (SGK trang 7)", XANH))]
    ev += the((40, 94, 521, 210), "ĐỀ BÀI", XANH, muc(0, [
        ("Dựa vào", f"a) Dựa vào đồ thị của hàm số y = {NUA}x², tìm x sao cho y = 8."),
        ("Câu b", "b) Vẽ đồ thị của các hàm số y = 2x + 1 và y = 2x² trên cùng một mặt phẳng toạ độ."),
        ("Gợi ý", GY + f"câu a giải {NUA}x² = 8; câu b lập bảng giá trị.")]), 20)
    ev.append(hinh_o(0, "Dựa vào", "h8", (573, 94, 347, 407)))
    ev += the((40, 314, 521, 187), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", f"a) {NUA}x² = 8 ⇔ x² = 16. Vậy x = 4 hoặc x = −4."),
        ("Câu b", "b) Đường thẳng y = 2x + 1 đi qua (0; 1) và (1; 3)."),
        ("Parabol", "• Parabol y = 2x² có đỉnh O, đi qua (1; 2), (−1; 2), (2; 8), (−2; 8).")]), 20)
    ev.append(hinh_o(1, "Câu b", "h11", (573, 94, 347, 407)))
    return ev


# ---------- Phần 2 ----------
def s12():
    ev = [(0, "Ba, sự đồng biến", khung(12, H2, "3. Sự đồng biến, nghịch biến của hàm số: Khám phá", NGOC))]
    ev += the((40, 94, 463, 180), "HĐ5", XANH, muc(0, [
        ("Cho hàm số", "Cho hàm số y = −x + 1 và y = x. Hoàn thành bảng."),
        ("Khi giá trị", "Khi giá trị x tăng, giá trị y tương ứng của mỗi hàm số tăng hay giảm?"),
        ("Gợi ý", GY + "thay x vào công thức, đọc hàng y từ trái sang phải.")]), 20)
    t, ds = bang(*pt(40, 286), pt(133, 66, 66, 66, 66, 66), ["x", "−2", "−1", "0", "1", "2"],
                 [["y = −x + 1"] + ["{r:%s}" % v for v in ("3", "2", "1", "0", "−1")],
                  ["y = x"] + ["{r:%s}" % v for v in ("−2", "−1", "0", "1", "2")]], 20, 40, XANH)
    ev.append((0, "Hoàn thành", VGroup(t, *[VGroup(*d[0]) for d in ds], *[c[0] for d in ds for c in d[1:]])))
    ev.append((1, "ta được ba", VGroup(*[c[1] for c in ds[0][1:]])))
    ev.append((1, "ta được trừ hai", VGroup(*[c[1] for c in ds[1][1:]])))
    ev += the((40, 418, 463, 83), "NHẬN XÉT", LUC, muc(1, [
        ("Vậy khi", "Khi x tăng: y = −x + 1 {g:giảm}, y = x {g:tăng}.")]), 20)
    ev += the((515, 94, 405, 199), "HĐ6", NGOC, muc(2, [
        ("Quan sát", "Quan sát đồ thị của f(x) = −x². Khi x tăng, f(x) tăng hay giảm trên (−∞; 0)? Trên (0; +∞)?"),
        ("Gợi ý", GY + "nhìn đồ thị từ trái sang phải.")]) + muc(3, [
        ("Trên", "• Trên (−∞; 0): f(x) {b:tăng}."),
        (("Trên", 20), "• Trên (0; +∞): f(x) {b:giảm}.")]), 19)
    ev.append(hinh_o(2, "Quan sát", "h12", (515, 306, 405, 195)))
    return ev


def s13():
    ev = [(0, "Định nghĩa", khung(13, H2, "Hàm số đồng biến, hàm số nghịch biến", NGOC))]
    ev += the((40, 94, 881, 173), "ĐỊNH NGHĨA", NGOC, muc(0, [
        ("Định nghĩa", "• Hàm số y = f(x) được gọi là {t:đồng biến} (tăng) trên khoảng (a; b), nếu"),
        ("nếu với mọi", "      ∀x{_:1}, x{_:2} ∈ (a; b), x{_:1} < x{_:2} ⇒ f(x{_:1}) < f(x{_:2})")]) + muc(1, [
        ("Hàm số được", "• Hàm số y = f(x) được gọi là {t:nghịch biến} (giảm) trên khoảng (a; b), nếu"),
        ("nếu với mọi", "      ∀x{_:1}, x{_:2} ∈ (a; b), x{_:1} < x{_:2} ⇒ f(x{_:1}) > f(x{_:2})")]), 21)
    ev.append(hinh_o(2, "đồng biến trên", "h13a", (40, 279, 235, 222)))
    ev.append(hinh_o(2, "nghịch biến trên", "h13b", (288, 279, 235, 222)))
    ev += the((536, 279, 385, 222), "CHÚ Ý", CAM, muc(2, [
        ("Đồ thị của", "• Đồ thị của một hàm số {o:đồng biến} trên khoảng (a; b) là đường “đi lên” từ trái sang phải."),
        ("nghịch biến trên", "• Đồ thị của một hàm số {o:nghịch biến} trên khoảng (a; b) là đường “đi xuống” từ trái sang phải.")]), 20)
    return ev


def s14():
    ev = [(0, "Ví dụ năm", khung(14, H2, "Ví dụ 5 và Luyện tập 3", NGOC))]
    ev.append(hinh_o(0, "Ví dụ năm", "h14_de", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 183), "VÍ DỤ 5", XANH, muc(0, [
        ("Hàm số", "Hàm số y = x² đồng biến hay nghịch biến trên mỗi khoảng (−∞; 0) và (0; +∞)?"),
        ("Gợi ý", GY + "quan sát chiều đi của đồ thị trên từng khoảng.")]) + muc(1, [
        ("Trên", "• Trên (−∞; 0), đồ thị “đi xuống”: hàm số {b:nghịch biến}."),
        (("Trên", 20), "• Trên (0; +∞), đồ thị “đi lên”: hàm số {b:đồng biến}.")]), 20)
    ev.append(hinh_o(1, "Trên", "h14", (40, 94, 362, 407)))
    ev += the((414, 290, 506, 211), "LUYỆN TẬP 3", NGOC, muc(2, [
        ("Luyện tập", "Vẽ đồ thị của y = 3x + 1 và y = −2x². Xét tính đồng biến, nghịch biến."),
        ("Gợi ý", GY + "vẽ đồ thị, rồi nhìn chiều đi lên, đi xuống.")]) + muc(3, [
        ("Câu a", "a) y = 3x + 1 {t:đồng biến} trên ℝ (đường thẳng “đi lên”)."),
        ("Câu b", "b) y = −2x² {t:đồng biến} trên (−∞; 0) và {t:nghịch biến} trên (0; +∞).")]), 20)
    ev.append((3, "Câu a", do_thi_lt3((40, 94, 362, 407))))
    return ev


def s15():
    ev = [(0, "Vận dụng hai", khung(15, H4, "Vận dụng 2. Bảng giá cước taxi", CAM))]
    ev.append(hinh_o(0, "Theo bảng", "h15a", (40, 94, 347, 164)))
    ev += the((400, 94, 521, 164), "ĐỀ BÀI", CAM, muc(0, [
        ("Câu a", "a) Tính số tiền phải trả khi di chuyển 25 km."),
        ("Câu b", "b) Lập công thức tính số tiền cước theo số kilômét di chuyển."),
        ("Câu c", "c) Vẽ đồ thị và cho biết hàm số đồng biến, nghịch biến trên khoảng nào."),
        ("Gợi ý", GY + "chia quãng đường thành ba đoạn theo ba mức giá.")]), 19)
    x, y, w, h = pt(40, 270, 535, 231)
    ev.append((1, "Câu a", VGroup(hop(x, y, w, h, LUC, NEN[LUC]), nhan("LỜI GIẢI", x + 16, y + 10, LUC),
                                  dat(khoi("a) 10 + 13·(25 − 0,6) = 327,2 (nghìn đồng).", 20, w - 32), x + 16, y + 48))))
    ev.append((2, "Câu b", dat(khoi("b) Gọi x (km) là quãng đường, y (nghìn đồng) là số tiền:", 20, w - 32), x + 16, y + 86)))
    dong = VGroup(*[dat(khoi(t, 20, w - 100), x + 100, y + 124 + 32 * i) for i, t in enumerate(
        ("10 nếu 0 < x ≤ 0,6;", "13x + 2,2 nếu 0,6 < x ≤ 25;", "11x + 52,2 nếu x > 25."))])
    ngoac = Brace(dong, LEFT, buff=D(6), color=MUC)
    ev.append((2, "Nếu", VGroup(dat(khoi("y =", 20, 60), x + 36, y + 156), ngoac, dong)))
    ev.append((3, "Câu c", dat(khoi("c) Hàm số không đổi trên (0; 0,6), {g:đồng biến} trên (0,6; +∞); không có khoảng nghịch biến.", 19, w - 32), x + 16, y + 232)))
    ev.append(hinh_o(3, "Câu c", "h15b", (588, 270, 333, 231)))
    return ev


def s16a():
    ev = [(0, "Bài sáu chấm một", khung(16, H3, "Bài tập 6.1 (SGK trang 9)", XANH))]
    he = [("Câu a", "a) x + y = 1", "Câu a", "Có: y = 1 − x"),
          ("Câu b", "b) y = x²", "Câu b", "Có"),
          ("Câu c", "c) y² = x", "Câu c và", "Không: với x = 1 có y = 1 và y = −1"),
          ("Câu d", "d) x² − y² = 0", "đều không", "Không: với x = 1 có y = 1 và y = −1")]
    ev += bang_giai(0, (40, 100, [396, 485]), ["Hệ thức nào thì y là hàm số của x?", "Kết luận"],
                    [(cd, cg, [de, "{r:%s}" % kl]) for cd, de, cg, kl in he], 1, 22, XANH, 58)
    ev += the((40, 420, 881, 81), "", CAM, muc(0, [("Gợi ý", GY + "xem mỗi giá trị của x cho mấy giá trị của y.")]), 21)
    return ev


def s16b():
    ev = [(0, "Bài sáu chấm ba", khung(16, H3, "Bài tập 6.3 (SGK trang 9)", XANH))]
    ev += the((40, 94, 390, 407), "BÀI 6.3", NGOC, muc(0, [
        ("Tìm tập", "Tìm tập xác định:"),
        ("Câu a", "a) y = 2x³ + 3x + 1;"),
        ("Câu b", "b) y = {f:x − 1|x² − 3x + 2};"),
        ("Câu c", "c) y = {c:x + 1} + {c:1 − x}."),
        ("Gợi ý", GY + "mẫu thức khác 0, biểu thức trong mỗi căn không âm.")]), 20)
    ev += the((442, 94, 479, 407), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) D = ℝ."),
        ("Câu b", "b) x² − 3x + 2 ≠ 0 ⇔ x ≠ 1 và x ≠ 2."),
        ("Vậy", "Vậy D = ℝ \\ {1; 2}."),
        ("Câu c", "c) x + 1 ≥ 0 và 1 − x ≥ 0 ⇔ −1 ≤ x ≤ 1."),
        ("Vậy D là đoạn|D là đoạn", "Vậy D = [−1; 1].")]), 22)
    return ev


def s17():
    ev = [(0, "Bài sáu chấm bốn", khung(17, H3, "Bài tập 6.4 và 6.5 (SGK trang 9)", XANH))]
    ev += the((40, 94, 881, 108), "BÀI 6.4", XANH, muc(0, [
        ("Tìm tập", "Tìm tập xác định và tập giá trị của mỗi hàm số: a) y = 2x + 3; b) y = 2x²."),
        ("Gợi ý", GY + "xem y có thể nhận những giá trị nào.")]) + muc(1, [
        ("Câu a", "a) Tập xác định ℝ, tập giá trị ℝ.    b) Tập xác định ℝ, tập giá trị [0; +∞).")]), 19)
    ev += the((40, 215, 385, 286), "BÀI 6.5", NGOC, muc(2, [
        ("Vẽ đồ thị", "Vẽ đồ thị và chỉ ra các khoảng đồng biến, nghịch biến:"),
        ("Câu a", f"a) y = −2x + 1;    b) y = −{NUA}x²."),
        ("Gợi ý", GY + "a) là đường thẳng; b) là parabol đỉnh O.")]) + muc(3, [
        ("Câu a", "a) Hàm số nghịch biến trên ℝ."),
        ("Câu b", "b) Hàm số đồng biến trên (−∞; 0), nghịch biến trên (0; +∞).")]), 20)
    ev.append(trang(2, "Vẽ đồ thị", (437, 215, 235, 286)))
    ev.append(trang(2, "Vẽ đồ thị", (685, 215, 235, 286)))
    ev.append(hinh_o(3, "Câu a", "h17a", (437, 215, 235, 286)))
    ev.append(hinh_o(3, "Câu b", "h17b", (685, 215, 235, 286)))
    return ev


def s18():
    ev = [(0, "Bài sáu chấm sáu", khung(18, H3, "Bài tập 6.6. Giá thuê xe ô tô", XANH))]
    ev += the((40, 94, 434, 407), "ĐỀ BÀI", XANH, muc(0, [
        ("Giá thuê", "Giá thuê xe ô tô tự lái là 1,2 triệu đồng một ngày cho hai ngày đầu tiên và 900 nghìn đồng cho mỗi ngày tiếp theo."),
        ("Tổng số", "Tổng số tiền T phải trả là một hàm số của số ngày x mà khách thuê xe."),
        ("Câu a", "a) Viết công thức của hàm số T = T(x)."),
        ("Câu b", "b) Tính T(2), T(3), T(5) và cho biết ý nghĩa của mỗi giá trị này."),
        ("Gợi ý", GY + "xét thuê không quá hai ngày và trên hai ngày.")]), 21)
    ev += the((486, 94, 434, 407), "LỜI GIẢI (ĐƠN VỊ: TRIỆU ĐỒNG)", LUC, muc(1, [
        ("Câu a", "a) T(x) = {h:1,2x nếu x ≤ 2|0,9x + 0,6 nếu x > 2} (x ∈ ℕ*)"),
        ("Nếu", "vì khi x > 2: T = 2·1,2 + 0,9(x − 2) = 0,9x + 0,6."),
        ("Câu b", "b) T(2) = 2,4: thuê 2 ngày trả 2,4 triệu đồng."),
        ("T ba bằng", "• T(3) = 3,3: thuê 3 ngày trả 3,3 triệu đồng."),
        ("T năm bằng", "• T(5) = 5,1: thuê 5 ngày trả 5,1 triệu đồng.")]), 21)
    return ev


def s19():
    ev = [(0, "Em có biết", khung(19, "MỞ RỘNG", "Em có biết? Hàm số và mô hình hoá", CAM))]
    buoc_ = ["Diễn tả mô hình bằng lời.", "Chọn biến số.", "Thiết lập mô hình (hàm số).",
             "Sử dụng mô hình, kiểm tra sự phù hợp."]
    for i, (s, mau, cum) in enumerate(zip(buoc_, [XANH, NGOC, CAM, TIM],
                                          ["Bước một", "Bước hai", "Bước ba", "Bước bốn"])):
        x = 40 + i * 227.7
        ev += the((x, 94, 198, 142), f"BƯỚC {i + 1}", mau, [(0, cum, s)], 20)
        if i:
            a, b = pt(x - 27, 165), pt(x - 3, 165)
            ev.append((0, cum, Arrow(P(*a), P(*b), buff=0, color=XAM, stroke_width=6,
                                     max_tip_length_to_length_ratio=0.5)))
    ev += the((40, 249, 347, 252), "VÍ DỤ", CAM, muc(1, [
        ("Bác An", "Bác An dùng 20 m lưới thép gai rào thành một mảnh vườn hình chữ nhật để trồng rau."),
        ("Bác có thể", "Bác có thể rào mảnh vườn có diện tích bằng 21 m² được không?"),
        ("Gợi ý", GY + "chọn chiều rộng làm biến, viết diện tích theo biến đó.")]), 20)
    ev += the((400, 249, 521, 252), "LỜI GIẢI", LUC, muc(2, [
        ("Gọi", "• Gọi x (m) là chiều rộng, chiều dài là 10 − x (m)."),
        ("Diện tích", "• Diện tích: S(x) = x(10 − x) = −x² + 10x (m²)."),
        ("Cho", "• S(x) = 21 ⇔ x² − 10x + 21 = 0 ⇔ x = 3 hoặc x = 7."),
        ("Chiều rộng không", "• Chiều rộng không lớn hơn chiều dài nên x = 3."),
        ("Vậy rào", "Vậy rào được mảnh vườn {g:3 m × 7 m}.")]), 20)
    return ev


def s20():
    ev = [(0, "Tổng kết", khung(20, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("HÀM SỐ", [
        ("Khái niệm:", "KHÁI NIỆM", XANH, ["• Mỗi x ∈ D có một và chỉ một y.",
                                           "• Cho bằng bảng, biểu đồ, công thức, mô tả."]),
        ("Tập xác định:", "TẬP XÁC ĐỊNH", NGOC, ["• {c:A}: A ≥ 0", "• {f:1|B}: B ≠ 0"]),
        ("Đồ thị: tập", "ĐỒ THỊ", CAM, ["• Tập hợp các điểm M(x; f(x)) với x ∈ D."]),
        ("Đồng biến thì", "ĐỒNG, NGHỊCH BIẾN", TIM, ["• Đồng biến: đồ thị đi lên.",
                                                      "• Nghịch biến: đồ thị đi xuống."])],
        "Tổng kết")


def s21():
    ev = [(0, "Cảm ơn", nen_trang(True))]
    ev.append((0, "Cảm ơn", VGroup(hop(*pt(115, 68, 729, 126), XANH),
                                   chu("CẢM ƠN CÁC EM ĐÃ CHÚ Ý LẮNG NGHE!", 640, 145, 34, XANH, True),
                                   chu("Chúc các em học tốt môn Toán 10!", 640, 215, 22))))
    ev += the((115, 216, 729, 243), "DẶN DÒ VỀ NHÀ", CAM, muc(0, [
        ("học thuộc", "{b:1.} Học thuộc khái niệm hàm số, tập xác định, tập giá trị, tính đồng biến, nghịch biến."),
        ("hoàn thành", "{b:2.} Hoàn thành các bài tập 6.1 đến 6.6 (SGK trang 9)."),
        ("lấy một", "{b:3.} Lấy một hoá đơn tiền điện của gia đình và kiểm tra lại số tiền bằng công thức hàm số."),
        ("chuẩn bị bài", "{o:Chuẩn bị bài sau:} Bài 17. Hàm số bậc hai.")]), 22)
    ev.append((0, "Chúc các em", chu("Theo dõi kênh Thầy Khánh Nguyên", 640, 650, 27, CAM, True)))
    return ev


class HamSo1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6a, s6b, s7a, s7b, s8, s9, s10, s11]
    so_doan = [1, 3, 4, 2, 3, 3, 2, 2, 2, 3, 4, 1, 2]
    loi_doc, giong = "loi_doc_ham_so_p1_toan10.md", "giong_ham_so_p1"
    ket, hieu_ung = False, True
    chu_chay = True


class HamSo2(BaiGiang):
    slide = [s12, s13, s14, s15, s16a, s16b, s17, s18, s19, s20, s21]
    so_doan = [4, 3, 4, 4, 2, 2, 4, 2, 3, 1, 1]
    loi_doc, giong = "loi_doc_ham_so_p2_toan10.md", "giong_ham_so_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 12
    chu_chay = True
