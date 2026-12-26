"""Bài 4 Hệ bất phương trình bậc nhất hai ẩn (Toán 10 KNTT), theo 14 slide PowerPoint, chia hai video."""

from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 4: Hệ bất phương trình bậc nhất hai ẩn",
        chan="Bài giảng điện tử Toán 10  •  Chương II: Bất phương trình bậc nhất hai ẩn",
        so_trang=14, hinh="hinh_he_bpt")

H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"
GY = "{o:Gợi ý:} "


def hinh(tep, o):
    return anh(tep + ".png", *pt(*o))


def nen_trang(ca_duoi=False):
    g = VGroup(Circle(radius=D(345), stroke_width=0, fill_color="#DBEAFE", fill_opacity=0.6).move_to(P(1225, 140)))
    if ca_duoi:
        g.add(Circle(radius=D(230), stroke_width=0, fill_color="#CCFBF1", fill_opacity=0.6).move_to(P(1250, 690)),
              Rectangle(width=D(1280), height=D(16), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(640, 8)),
              Rectangle(width=D(1280), height=D(16), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(640, 712)))
    else:
        g.add(Rectangle(width=D(27), height=D(720), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(13, 360)),
              Rectangle(width=D(9), height=D(720), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(31, 360)))
    return g


def buoc(y, cao, muc, d):
    """Ba thẻ BƯỚC nằm ngang có mũi tên."""
    ev = []
    for i, ((cum, s), mau) in enumerate(zip(muc, [XANH, NGOC, CAM])):
        x = 40 + i * 303.7
        ra = the((x, y, 273, cao), f"BƯỚC {i + 1}", mau, [(d, cum, s)], 19)
        if i:
            a, b = pt(x - 27, y + cao / 2), pt(x - 4, y + cao / 2)
            ra[0] = (d, cum, VGroup(Arrow(P(*a), P(*b), buff=0, color=XAM, stroke_width=6,
                                          max_tip_length_to_length_ratio=0.5), ra[0][2]))
        ev += ra
    return ev


# ---------- Phần 1 ----------
def s1():
    ev = [(0, "Chào các em", nen_trang())]
    ev.append((0, "Chương hai", nhan("CHƯƠNG II: BẤT PHƯƠNG TRÌNH BẬC NHẤT HAI ẨN", 91, 82, NGOC, 14)))
    ev.append((0, "Bài bốn", VGroup(dat(khoi("BÀI 4 – PHẦN 1", 32, 500, CAM, True), 91, 140),
                                   dat(khoi("HỆ BẤT PHƯƠNG TRÌNH\nBẬC NHẤT HAI ẨN", 40, 690, XANH, True), 91, 200))))
    ev.append((0, "môn Toán", VGroup(
        Rectangle(width=D(115), height=D(5), stroke_width=0, fill_color=VANG, fill_opacity=1).move_to(P(148, 415)),
        dat(khoi("Môn Toán 10 – Bộ sách Kết nối tri thức với cuộc sống", 18, 700, MUC, True), 91, 428),
        dat(khoi("Nguồn: SGK Toán 10 Tập 1, trang 26 – 30", 17, 690, XAM), 91, 466))))
    ev.append((0, "môn Toán", Group(khung_hinh((590, 65, 324, 295)), hinh("bia", (592, 67, 320, 291)))))
    for i, (s, mau, cum) in enumerate([
            ("Nhận biết hệ bất phương trình bậc nhất hai ẩn.", XANH, "Mục tiêu một"),
            ("Biểu diễn miền nghiệm của hệ.", NGOC, "Mục tiêu hai"),
            ("Tìm giá trị lớn nhất, nhỏ nhất của F = ax + by.", CAM, "Mục tiêu ba"),
            ("Giải bài toán kinh tế thực tiễn.", LUC, "Mục tiêu bốn")]):
        ev += the((68 + i * 216.3, 392, 203, 118), f"MỤC TIÊU {i + 1}", mau, [(0, cum, s)], 20)
    return ev


def s2():
    ev = [(0, "Hoạt động một", khung(2, "HOẠT ĐỘNG 1: MỞ ĐẦU", "Nhập bao nhiêu máy điều hoà để lãi nhiều nhất?", XANH))]
    ev += the((40, 94, 881, 147), "TÌNH HUỐNG", XANH, [
        (0, "Một cửa hàng", "Một cửa hàng điện lạnh kinh doanh hai loại máy điều hoà với số vốn ban đầu không vượt quá {b:1,2 tỉ đồng}."),
        (0, "Tổng nhu cầu", "Tổng nhu cầu của thị trường không vượt quá {b:100 máy} cả hai loại.")], 24)
    tieu, ds = bang(*pt(40, 254), pt(290, 295.5, 295.5), ["", "Điều hoà hai chiều", "Điều hoà một chiều"],
                    [["Giá mua vào", "20 triệu đồng/1 máy", "10 triệu đồng/1 máy"],
                     ["Lợi nhuận dự kiến", "3,5 triệu đồng/1 máy", "2 triệu đồng/1 máy"]], 21, 48)
    ev.append((0, "Máy hai chiều", VGroup(tieu, *[VGroup(*o[0]) for o in ds])))
    ev.append((0, ("Máy hai chiều", 0), VGroup(*[VGroup(*o[1]) for o in ds])))
    ev.append((0, "Máy một chiều", VGroup(*[VGroup(*o[2]) for o in ds])))
    ev += the((40, 386, 881, 115), "CÂU HỎI", CAM, [
        (0, "Nếu là chủ", "Nếu là chủ cửa hàng, em cần đầu tư kinh doanh mỗi loại bao nhiêu máy để {o:lợi nhuận thu được là lớn nhất}?")], 24)
    return ev


def s3a():
    ev = [(0, "Phần một", khung(3, H2, "1. Hệ bất phương trình bậc nhất hai ẩn", NGOC))]
    ev += the((40, 94, 434, 248), "HĐ1", XANH, [
        (0, "Hoạt động một", "x, y: số máy hai chiều, một chiều cần nhập."),
        (0, "Câu a", "a) Viết bất phương trình biểu thị nhu cầu của thị trường."),
        (0, "Câu b", "b) Viết bất phương trình biểu thị số vốn."),
        (0, "Câu c", "c) Viết biểu thức tính tiền lãi dự kiến."),
        (0, "Gợi ý", GY + "tính tổng số máy, tiền vốn, tiền lãi theo x, y (đơn vị: triệu đồng).")], 20)
    ev += the((486, 94, 434, 248), "LỜI GIẢI", LUC, [
        (1, "Tiền vốn", "Tiền vốn: 20x + 10y (triệu đồng)."),
        (1, "Câu a", "a) x + y ≤ 100."),
        (1, "Câu b", "b) 20x + 10y ≤ 1 200."),
        (1, "Câu c", "c) Tiền lãi dự kiến: 3,5x + 2y (triệu đồng).")], 22)
    ev += the((40, 356, 881, 145), "KHÁI NIỆM", NGOC, [
        (2, "Khái niệm", "• {n:Hệ bất phương trình bậc nhất hai ẩn} là hệ gồm hai hay nhiều bất phương trình bậc nhất hai ẩn."),
        (2, "Cặp số", "• (x₀; y₀) là {n:nghiệm} của hệ khi nó đồng thời là nghiệm của {n:tất cả} các bất phương trình trong hệ.")], 23)
    return ev


def s3b():
    ev = [(0, "Ví dụ một", khung(3, H2, "Ví dụ 1 và Luyện tập 1", NGOC))]
    ev += the((40, 94, 434, 210), "VÍ DỤ 1", TIM, [
        (0, "Ví dụ một", "Cho hệ:  x ≥ 0;  y ≥ 0;  x + y ≤ 150."),
        (0, "Đây có phải", "Đây có phải là hệ bất phương trình bậc nhất hai ẩn không?"),
        (0, "Cặp số", "Cặp (0; 0) có là nghiệm của hệ không?"),
        (0, "Gợi ý", GY + "thay x = 0, y = 0 vào từng bất phương trình.")], 20)
    ev += the((486, 94, 434, 210), "LỜI GIẢI", LUC, [
        (1, "Đây là", "Đây là hệ bất phương trình bậc nhất hai ẩn."),
        (1, "Cặp số", "(0; 0) thoả mãn cả ba bất phương trình nên {g:là nghiệm} của hệ.")], 22)
    ev += the((40, 317, 434, 184), "LUYỆN TẬP 1", NGOC, [
        (2, "Luyện tập một", "Cho hệ của tình huống mở đầu:"),
        (2, "x lớn hơn", "x ≥ 0;  y ≥ 0;  x + y ≤ 100;  2x + y ≤ 120."),
        (2, "Hãy chỉ ra", "Hãy chỉ ra một nghiệm của hệ."),
        (2, "Gợi ý", GY + "chọn hai số không âm, không quá lớn, rồi thử.")], 20)
    ev += the((486, 317, 434, 184), "ĐÁP ÁN", LUC, [
        (3, "Chẳng hạn", "Chẳng hạn x = 20, y = 50:"),
        (3, "Khi đó", "20 + 50 = 70 ≤ 100;  2·20 + 50 = 90 ≤ 120."),
        (3, "Vậy cặp", "Vậy {g:(20; 50)} là một nghiệm của hệ.")], 22)
    return ev


def s4():
    ev = [(0, "Phần hai", khung(4, H2, "2. Biểu diễn miền nghiệm của hệ: Khám phá", NGOC))]
    ev += the((40, 94, 506, 200), "HĐ2", XANH, [
        (0, "Hoạt động hai", "Đường thẳng d: x + y = 150 cắt Ox, Oy tại A, B."),
        (0, "Câu a", "a) Xác định miền nghiệm D₁, D₂, D₃ của: x ≥ 0;  y ≥ 0;  x + y ≤ 150."),
        (0, "Câu b", "b) Miền tam giác OAB quan hệ gì với ba miền đó?"),
        (0, "Câu c", "c) (1; 2) và (1; 149) có là nghiệm của hệ không?"),
        (0, "Gợi ý", GY + "xét phần chung của ba nửa mặt phẳng.")], 19)
    ev.append((0, "Đường thẳng d", khung_hinh((559, 94, 362, 407))))
    ev += the((40, 301, 506, 108), "LỜI GIẢI", LUC, [
        (1, "Câu a", "a) D₁: bên phải Oy; D₂: phía trên Ox; D₃: bờ d, chứa O."),
        (1, "Câu b", "b) Miền OAB là {g:giao} của D₁, D₂, D₃."),
        (1, "Câu c", "c) Cả hai cặp đều là nghiệm của hệ.")], 17)
    ev.append((1, "Câu a", hinh("h4", (561, 96, 358, 403))))
    ev += the((40, 416, 506, 92), "KHÁI NIỆM", NGOC, [
        (2, "Tập hợp", "• {n:Miền nghiệm} của hệ: tập hợp các điểm có toạ độ là nghiệm của hệ."),
        (2, "Miền nghiệm của hệ là", "• Đó là {n:giao} các miền nghiệm của các bất phương trình.")], 17)
    return ev


def s5():
    ev = [(0, "Cách xác định", khung(5, H2, "Cách xác định miền nghiệm của hệ", NGOC))]
    ev += buoc(94, 135, [
        ("Bước một", "Trên cùng một mặt phẳng toạ độ, xác định miền nghiệm của {b:mỗi} bất phương trình trong hệ."),
        ("Bước hai", "Với mỗi bất phương trình, {n:gạch bỏ} miền không phải là miền nghiệm."),
        ("Bước ba", "Miền {o:không bị gạch} là miền nghiệm của hệ bất phương trình đã cho.")], 0)
    ev += the((40, 242, 477, 128), "VÍ DỤ 2", TIM, [
        (1, "Ví dụ hai", "Biểu diễn miền nghiệm của hệ:"),
        (1, "bảy x", "7x + 4y ≤ 2 400;  x + y ≤ 100;  x ≥ 0."),
        (1, "Gợi ý", GY + "vẽ từng đường bờ, rồi thử một điểm không nằm trên bờ.")], 19)
    ev.append((1, "Ví dụ hai", khung_hinh((530, 242, 391, 259))))
    ev += the((40, 377, 477, 124), "LỜI GIẢI", LUC, [
        (2, "Gốc O", "• O thoả 7x + 4y < 2 400: miền D₁ chứa O."),
        (2, "Gốc O cũng", "• O thoả x + y < 100: miền D₂ chứa O."),
        (2, "Với x", "• x ≥ 0: nửa mặt phẳng bờ Oy chứa (1; 0)."),
        (2, "Gạch bỏ", "• Phần không bị gạch là miền nghiệm.")], 17)
    ev.append((2, "Gốc O", hinh("h5", (532, 244, 387, 255))))
    return ev


def s6():
    ev = [(0, "Luyện tập hai", khung(6, H2, "Luyện tập 2 và chú ý về dấu < , >", NGOC))]
    ev += the((40, 94, 463, 167), "LUYỆN TẬP 2", XANH, [
        (0, "Luyện tập hai", "Biểu diễn miền nghiệm của hệ:"),
        (0, "x lớn hơn", "x ≥ 0;  y > 0;  x + y ≤ 100;  2x + y < 120."),
        (0, "Gợi ý", GY + "bất phương trình dấu >, < không lấy đường bờ, vẽ bờ bằng nét đứt.")], 21)
    ev.append((0, "Luyện tập hai", khung_hinh((515, 94, 405, 407))))
    ev += the((40, 268, 463, 105), "LỜI GIẢI", LUC, [
        (1, "Miền nghiệm", "Miền tứ giác OABC với A(0; 100), B(20; 80), C(60; 0),"),
        (1, "bỏ đi", "{g:bỏ đi} cạnh BC và cạnh OC.")], 18)
    ev.append((1, "Miền nghiệm", hinh("h6", (517, 96, 401, 403))))
    ev += the((40, 380, 463, 121), "CHÚ Ý", CAM, [
        (2, "Chú ý", "Nếu thay x + y ≤ 150 (HĐ2) bằng x + y < 150 thì miền nghiệm là miền tam giác OAB bỏ đi cạnh AB.")], 21)
    return ev


def s7a():
    ev = [(0, "Phần ba", khung(7, H2, "3. Ứng dụng của hệ bất phương trình bậc nhất hai ẩn", NGOC))]
    ev += the((40, 94, 881, 192), "HĐ3", XANH, [
        (0, "Hoạt động ba", "Xét F(x; y) = 2x + 3y trên miền tam giác OAB ở HĐ2, với O(0; 0), A(150; 0), B(0; 150)."),
        (0, "Câu a", "a) Tính giá trị của F tại O, A và B."),
        (0, "Câu b", "b) Tìm giá trị nhỏ nhất của F trên miền đó."),
        (0, "Câu c", "c) Tìm giá trị lớn nhất của F."),
        (0, "Gợi ý", GY + "dùng x ≥ 0, y ≥ 0 và viết F theo tổng x + y.")], 21)
    ev += the((40, 297, 881, 204), "LỜI GIẢI", LUC, [
        (1, "Câu a", "a) F(0; 0) = 0;  F(150; 0) = 300;  F(0; 150) = 450."),
        (1, "Câu b", "b) x ≥ 0, y ≥ 0 nên F ≥ 0. Giá trị nhỏ nhất: {g:0} tại O."),
        (1, "Câu c", "c) F = 2(x + y) + y."),
        (1, "Tổng x", "x + y ≤ 150 và y ≤ 150 nên F ≤ 300 + 150 = 450."),
        (1, "Giá trị lớn nhất", "Giá trị lớn nhất: {g:450} tại B.")], 23)
    return ev


def s7b():
    ev = [(0, "Nhận xét", khung(7, H2, "Cách tìm giá trị lớn nhất, nhỏ nhất", NGOC))]
    ev += the((40, 94, 881, 172), "NHẬN XÉT QUAN TRỌNG", NGOC, [
        (0, "Nhận xét", "Giá trị lớn nhất (hay nhỏ nhất) của F(x; y) = ax + by, với (x; y) thuộc {n:miền đa giác} A₁A₂…Aₙ, đạt được tại {n:một trong các đỉnh} của đa giác đó.")], 28)
    ev += buoc(285, 216, [
        ("Bước một", "Lập hệ bất phương trình, xác định miền nghiệm và toạ độ các đỉnh."),
        ("Bước hai", "Tính giá trị của F tại các đỉnh."),
        ("Bước ba", "So sánh, kết luận giá trị lớn nhất (nhỏ nhất).")], 0)
    return ev


# ---------- Phần 2 ----------
def s8():
    ev = [(0, "Ví dụ ba", khung(8, H2, "Ví dụ 3. Giải bài toán mở đầu", NGOC))]
    ev += the((40, 94, 492, 188), "ĐỀ BÀI", TIM, [
        (0, "Một cửa hàng", "Cửa hàng kinh doanh hai loại máy điều hoà, vốn không quá 1,2 tỉ đồng, nhu cầu không quá 100 máy cả hai loại."),
        (0, "Máy hai chiều", "Máy hai chiều: giá mua 20 triệu, lãi 3,5 triệu đồng."),
        (0, "Máy một chiều", "Máy một chiều: giá mua 10 triệu, lãi 2 triệu đồng."),
        (0, "Cần nhập", "Cần nhập mỗi loại bao nhiêu máy để lãi lớn nhất?"),
        (0, "Gợi ý", GY + "lập hệ, tìm các đỉnh, tính lãi tại từng đỉnh.")], 17)
    ev.append((0, "Một cửa hàng", khung_hinh((544, 94, 376, 407))))
    ev += the((40, 286, 492, 84), "LẬP HỆ", XANH, [
        (1, "Ta có hệ", "x ≥ 0;  y ≥ 0;  x + y ≤ 100;  2x + y ≤ 120."),
        (1, "Lợi nhuận", "F(x; y) = 3,5x + 2y (triệu đồng).")], 17)
    tieu, ds = bang(*pt(40, 376), pt(60, 108, 108, 108, 108), ["Đỉnh", "O(0; 0)", "A(0; 100)", "B(20; 80)", "C(60; 0)"],
                    [["F", "", "", "", ""]], 16, 36)
    ev.append((1, "Miền nghiệm", VGroup(tieu, *[VGroup(*c) for c in ds[0]])))
    ev.append((1, "Miền nghiệm", hinh("h8", (546, 96, 372, 403))))
    for (o, gt), cum in zip(enumerate(["0", "200", "230", "210"]), ["Tại O", "Tại A", "Tại B", "Tại C"]):
        nen = ds[0][o + 1][0]
        ev.append((1, cum, chu(gt, 0, 0, 20, DO, True).move_to(nen)))
    k = khoi("Nhập {g:20 máy hai chiều} và {g:80 máy một chiều}: lãi lớn nhất 230 triệu đồng.", 18, 640)
    ev.append((1, "Vậy cửa hàng", VGroup(hop(*pt(40, 455, 492, 49), LUC, NEN[LUC]), dat(k, pt(40)[0] + 10, pt(455)[0] + 12))))
    return ev


def s9():
    ev = [(0, "Hoạt động vận dụng", khung(9, H4, "Vận dụng: Kế hoạch nhập máy tính", CAM))]
    ev += the((40, 94, 506, 205), "ĐỀ BÀI", CAM, [
        (0, "Một cửa hàng", "Một cửa hàng nhập hai loại máy tính."),
        (0, "Máy loại A", "Máy A: giá 10 triệu, lãi 2,5 triệu đồng/máy."),
        (0, "Máy loại B", "Máy B: giá 20 triệu, lãi 4 triệu đồng/máy."),
        (0, "Số vốn", "Vốn không quá 4 tỉ đồng, nhu cầu không quá 250 máy."),
        (0, "Cần nhập", "Cần nhập bao nhiêu máy mỗi loại để lãi lớn nhất?"),
        (0, "Gợi ý", GY + "đổi 4 tỉ = 4 000 triệu, lập hệ, xét các đỉnh.")], 19)
    ev.append((0, "Một cửa hàng", khung_hinh((559, 94, 362, 407))))
    ev += the((40, 306, 506, 198), "LỜI GIẢI", LUC, [
        (1, "Câu a", "a) x ≥ 0;  y ≥ 0;  x + y ≤ 250;  x + 2y ≤ 400."),
        (1, "Câu b", "b) F(x; y) = 2,5x + 4y (triệu đồng)."),
        (1, "Câu c", "c) F(0; 0) = 0;"),
        (1, "hai trăm năm mươi, y bằng không", "F(250; 0) = 625;"),
        (1, "Với x bằng một trăm", "F(100; 150) = 850;"),
        (1, "Với x bằng không", "F(0; 200) = 800."),
        (1, "Vậy cần nhập", "Vậy nhập {g:100 máy A} và {g:150 máy B}, lãi 850 triệu đồng.")], 18)
    ev.append((1, "Câu a", hinh("h9", (561, 96, 358, 403))))
    return ev


def s10():
    ev = [(0, "Hoạt động luyện tập", khung(10, H3, "Bài tập 2.4 và 2.5 (SGK trang 30)", XANH))]
    ev += the((40, 94, 579, 188), "BÀI 2.4. HỆ NÀO LÀ HỆ BẬC NHẤT HAI ẨN?", XANH, [
        (0, "Hệ a:", "a)  x < 0;  y ≥ 0"),
        (0, "Hệ b:", "b)  x + y² < 0;  y − x > 1"),
        (0, "Hệ c:", "c)  x + y + z < 0;  y < 0"),
        (0, "Hệ d:", "d)  −2x + y < 3²;  4²x + 3y < 1"),
        (0, "Gợi ý", GY + "xem số ẩn và bậc của các ẩn.")], 20)
    ev += the((631, 94, 289, 188), "ĐÁP ÁN", LUC, [
        (1, "Hệ a", "a) và d) {g:là} hệ bậc nhất hai ẩn."),
        (1, "Hệ b chứa", "b) chứa y²; c) có ba ẩn: {r:không là}.")], 21)
    ev += the((40, 290, 881, 212), "BÀI 2.5. BIỂU DIỄN MIỀN NGHIỆM CỦA HỆ", TIM, [
        (2, "Bài hai chấm năm", "Biểu diễn miền nghiệm của các hệ sau:"),
        (2, "Câu a", "a)  y − x < −1;  x > 0;  y < 0"),
        (2, "Câu b", "b)  x ≥ 0;  y ≥ 0;  2x + y ≤ 4"),
        (2, "Câu c", "c)  x ≥ 0;  x + y > 5;  x − y < 0"),
        (2, "Gợi ý", GY + "vẽ các đường bờ, dấu không có bằng thì bỏ bờ, rồi lấy phần chung.")], 22)
    ev.append((3, "Miền nghiệm", Rectangle(width=D(1200), height=D(292), stroke_width=0, fill_color="#F8FAFC",
                                           fill_opacity=1).move_to(P(640, 530))))
    for tep, x, cum in [("h10a", 40, "Câu a"), ("h10b", 338, "Câu b"), ("h10c", 635, "Câu c")]:
        ev.append((3, cum, hinh(tep, (x, 288, 285, 212))))
    return ev


def s11():
    ev = [(0, "Bài hai chấm sáu", khung(11, H3, "Bài tập 2.6. Khẩu phần ăn tiết kiệm (SGK trang 30)", XANH))]
    ev += the((40, 94, 506, 212), "ĐỀ BÀI", XANH, [
        (0, "Mỗi ngày", "Mỗi ngày một gia đình cần ít nhất 900 đơn vị protein và 400 đơn vị lipit."),
        (0, "Một ki lô gam thịt bò", "1 kg thịt bò: 800 protein, 200 lipit, giá 250 nghìn đồng."),
        (0, "Một ki lô gam thịt lợn", "1 kg thịt lợn: 600 protein, 400 lipit, giá 160 nghìn đồng."),
        (0, "Gia đình chỉ", "Mua tối đa 1,6 kg thịt bò và 1,1 kg thịt lợn."),
        (0, "Cần mua", "Cần mua mỗi loại bao nhiêu để chi phí ít nhất?"),
        (0, "Gợi ý", GY + "lập hệ, tìm bốn đỉnh, so sánh chi phí.")], 18)
    ev.append((0, "Mỗi ngày", khung_hinh((559, 94, 362, 407))))
    ev += the((40, 309, 506, 196), "LỜI GIẢI", LUC, [
        (1, "Câu a", "a) 0 ≤ x ≤ 1,6;  0 ≤ y ≤ 1,1;  8x + 6y ≥ 9;  x + 2y ≥ 2."),
        (1, "Câu b", "b) F = 250x + 160y (nghìn đồng)."),
        (1, "Câu c", "c) F(0,3; 1,1) = 251;  F(0,6; 0,7) = 262;"),
        (1, "Tại C", "F(1,6; 0,2) = 432;  F(1,6; 1,1) = 576."),
        (1, "Vậy mua", "Mua {g:0,3 kg thịt bò} và {g:1,1 kg thịt lợn}: ít nhất 251 nghìn đồng.")], 17)
    ev.append((1, "Câu a", hinh("h11", (561, 96, 358, 403))))
    return ev


def s12():
    ev = [(0, "Trắc nghiệm", khung(12, "TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))]
    for k, cau, y, mau, de, gy, lua, dung, giai, cum_de, cum_giai in [
            (0, "Câu 1.", 94, XANH, "Điểm nào thuộc miền nghiệm của hệ  x + y > 1;  2x − y ≤ 3?",
             "thay toạ độ từng điểm vào cả hai bất phương trình.", ["(0; 0)", "(1; 1)", "(3; 1)", "(0; 1)"], 1,
             "{g:Giải.} 1 + 1 = 2 > 1 và 2·1 − 1 = 1 ≤ 3.", "Câu một", "Vì một"),
            (2, "Câu 2.", 303, NGOC, "GTLN của F = x + 2y trên miền tam giác có các đỉnh (0; 0), (4; 0), (0; 3) là",
             "giá trị lớn nhất đạt tại một trong các đỉnh.", ["4", "5", "6", "8"], 2,
             "{g:Giải.} F(0; 0) = 0;  F(4; 0) = 4;  F(0; 3) = 6.", "Câu hai", "Giá trị của F")]:
        x, yy, w, h = pt(40, y, 881, 82)
        ev.append((k, cum_de, VGroup(hop(x, yy, w, h, mau, NEN[mau]),
                                     dat(khoi(f"{{b:{cau}}} {de}", 21, w - 30), x + 16, yy + 18))))
        ev.append((k, "Gợi ý", dat(khoi(GY + gy, 19, w - 30), x + 16, yy + 66)))
        o, vt = VGroup(), []
        for i, s in enumerate(lua):
            bx, by, bw, bh = pt(50 + i * 217.7, y + 90, 207, 41)
            vt.append((bx, by, bw, bh))
            o.add(hop(bx, by, bw, bh), Dot(P(bx + 28, by + bh / 2), radius=D(15), color=mau),
                  chu("ABCD"[i], bx + 28, by + bh / 2, 17, WHITE, True),
                  dat(khoi(s, 23, bw - 60), bx + 54, by + 10))
        ev.append((k, "A, ", o))
        bx, by, bw, bh = vt[dung]
        ev.append((k + 1, "Chọn", VGroup(hop(bx, by, bw, bh, LUC, "#6EE7B7", day=4),
            Dot(P(bx + 28, by + bh / 2), radius=D(15), color=LUC), chu("✓", bx + 28, by + bh / 2, 20, WHITE, True),
            dat(khoi(lua[dung], 23, bw - 60), bx + 54, by + 10))))
        x, yy, w, h = pt(40, y + 141, 881, 50)
        ev.append((k + 1, cum_giai, VGroup(hop(x, yy, w, h, LUC, NEN[LUC]),
                                           dat(khoi(giai, 21, w - 30), x + 16, yy + 17))))
    return ev


def s13():
    ev = [(0, "Tổng kết", khung(13, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    ev.append((0, "Tổng kết", VGroup(hop(*pt(261, 94, 438, 43), "#0F172A", "#0F172A"),
                                     chu("HỆ BẤT PHƯƠNG TRÌNH BẬC NHẤT HAI ẨN", 640, 154, 17, WHITE, True))))
    for i, (ten, mau, cum, dong) in enumerate([
            ("KHÁI NIỆM", XANH, "Về khái niệm", ["• Gồm hai hay nhiều bất phương trình bậc nhất hai ẩn.",
                                                  "• Nghiệm: thoả mãn {b:tất cả} bất phương trình."]),
            ("MIỀN NGHIỆM", NGOC, "Về miền nghiệm", ["• {n:Giao} các miền nghiệm.",
                                                     "• Gạch bỏ phần không thoả mãn; phần còn lại là miền nghiệm."]),
            ("GTLN, GTNN", CAM, "Về giá trị", ["• F = ax + by trên miền đa giác đạt GTLN, GTNN tại {o:đỉnh}."]),
            ("BÀI TOÁN THỰC TẾ", TIM, "Về bài toán", ["• Đặt ẩn, lập hệ.", "• Vẽ miền, tìm đỉnh.", "• Tính F, kết luận."])]):
        o = (40 + i * 223.3, 166, 210, 335)
        cac = the(o, ten, mau, [(0, cum, s) for s in dong], 22)
        xm = pt(o[0] + o[2] / 2)[0]
        mui = Arrow(P(640 + (i - 1.5) * 130, 183), P(xm, 219), buff=0, color=mau, stroke_width=3,
                    max_tip_length_to_length_ratio=0.08)
        ev.append((0, cum, VGroup(mui, *[m for _, _, m in cac])))
    return ev


def s14():
    ev = [(0, "Dặn dò", nen_trang(True))]
    ev += the((115, 216, 729, 229), "DẶN DÒ VỀ NHÀ", CAM, [
        (0, "Một,", "{b:1.} Nắm vững cách xác định miền nghiệm của hệ và ba bước tìm giá trị lớn nhất, nhỏ nhất."),
        (0, "Hai,", "{b:2.} Hoàn thành các bài tập 2.4 đến 2.6 (SGK trang 30)."),
        (0, "Ba,", "{b:3.} Đọc trước các bài 2.7 đến 2.16 (SGK trang 31, 32)."),
        (0, "Chuẩn bị", "{o:Chuẩn bị bài sau:} Ôn tập chương 2 (Bài tập cuối chương II).")], 23)
    ev.append((0, "Cảm ơn", VGroup(hop(*pt(115, 68, 729, 126), XANH),
                                   chu("CẢM ƠN CÁC EM ĐÃ CHÚ Ý LẮNG NGHE!", 640, 145, 34, XANH, True),
                                   chu("Chúc các em học tốt môn Toán 10!", 640, 215, 22))))
    ev.append((0, "Chúc các em", chu("Theo dõi kênh Thầy Khánh Nguyên", 640, 650, 27, CAM, True)))
    return ev


class HeBPT1(BaiGiang):
    slide = [s1, s2, s3a, s3b, s4, s5, s6, s7a, s7b]
    so_doan = [1, 1, 3, 4, 3, 3, 3, 2, 1]
    loi_doc, giong = "loi_doc_he_bpt_toan10_p1.md", "giong_he_bpt_p1"
    ket = False


class HeBPT2(BaiGiang):
    slide = [s8, s9, s10, s11, s12, s13, s14]
    so_doan = [2, 2, 4, 2, 4, 1, 1]
    loi_doc, giong = "loi_doc_he_bpt_toan10_p2.md", "giong_he_bpt_p2"
    bia = False
