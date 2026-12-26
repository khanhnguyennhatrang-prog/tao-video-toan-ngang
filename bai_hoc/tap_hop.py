"""Bài 2 Tập hợp và các phép toán trên tập hợp (Toán 10 KNTT), dựng theo 20 slide PowerPoint."""

from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 2: Tập hợp và các phép toán trên tập hợp",
        chan="Bài giảng điện tử Toán 10  •  Chương I: Mệnh đề và tập hợp", so_trang=20, hinh="hinh_tap_hop")

H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"


# ---------- 20 slide ----------
def s1():
    ev = []
    nen = VGroup(Circle(radius=D(345), stroke_width=0, fill_color="#DBEAFE", fill_opacity=0.6).move_to(P(1225, 140)),
                 Rectangle(width=D(27), height=D(720), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(13, 360)),
                 Rectangle(width=D(9), height=D(720), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(31, 360)))
    ev.append((0, "Chào các em", nen))
    ev.append((0, "Chương một", nhan("CHƯƠNG I: MỆNH ĐỀ VÀ TẬP HỢP", 91, 82, NGOC, 18)))
    ev.append((0, "Bài hai", VGroup(dat(khoi("BÀI 2", 34, 300, CAM, True), 91, 140),
                                   dat(khoi("TẬP HỢP VÀ CÁC PHÉP\nTOÁN TRÊN TẬP HỢP", 40, 700, XANH, True), 91, 200))))
    ev.append((0, "môn Toán", VGroup(
        Rectangle(width=D(115), height=D(5), stroke_width=0, fill_color=VANG, fill_opacity=1).move_to(P(148, 415)),
        dat(khoi("Môn Toán 10 – Bộ sách Kết nối tri thức với cuộc sống", 18, 700, MUC, True), 91, 428),
        dat(khoi("Nguồn: SGK Toán 10 Tập 1, trang 12 – 19", 17, 690, XAM), 91, 466))))
    ev.append((0, "Môn Toán", VGroup(khung_hinh((590, 65, 324, 295)), ven(1004, 283, 118, "A", "B", "giao"),
                                    chu("A ∩ B", 1004, 283, 22, WHITE, True))))
    for i, (s, mau, cum) in enumerate([
            ("Nhận biết tập hợp, tập con, tập hợp bằng nhau, tập rỗng.", XANH, "Mục tiêu một"),
            ("Nắm quan hệ giữa các tập hợp số và các tập con của ℝ.", NGOC, "Mục tiêu hai"),
            ("Thực hiện phép giao, hợp, hiệu, phần bù.", CAM, "Mục tiêu ba"),
            ("Dùng biểu đồ Ven giải bài toán thực tiễn.", LUC, "Mục tiêu bốn")]):
        ev += the((68 + i * 216.3, 392, 203, 118), f"MỤC TIÊU {i + 1}", mau, [(0, cum, s)], 20)
    return ev


def s2():
    ev = [(0, "Hoạt động một", khung(2, "HOẠT ĐỘNG 1: MỞ ĐẦU", "Có bao nhiêu thành viên vắng mặt?", XANH))]
    ev += the((40, 94, 881, 93), "TÌNH HUỐNG", XANH, [
        (0, "Câu lạc bộ", "Câu lạc bộ Lịch sử có {b:12 thành viên} (không trùng tên), tổ chức hai chuyên đề trên phần mềm họp trực tuyến.")])
    ev.append((0, "Hai màn hình", Group(khung_hinh((40, 199, 881, 196)), anh("hai_man_hinh.png", *pt(199, 206, 563, 181)))))
    ev += the((40, 408, 434, 93), "CÂU HỎI", CAM, [(0, "Câu hỏi", "Có bao nhiêu thành viên {o:vắng mặt} trong cả hai chuyên đề?")])
    ev += the((486, 408, 434, 93), "GỢI Ý", NGOC, [(0, "Gợi ý", "Cần đếm số bạn tham gia {n:ít nhất một} chuyên đề, chú ý các bạn có tên ở cả hai màn hình.")])
    return ev


def s3():
    ev = [(0, "Phần một", khung(3, H2, "1. Các khái niệm cơ bản: Tập hợp", NGOC))]
    ev += the((40, 94, 434, 266), "HĐ1", XANH, [
        (0, "Hoạt động một", "A: tập hợp thành viên tham gia Chuyên đề 1; B: tập hợp thành viên tham gia Chuyên đề 2."),
        (0, "A gồm Nam", "A = {Nam; Tú; Khánh; Hương; Bình; Chi; Ngân}"),
        (0, "B gồm Hương", "B = {Hương; Khánh; Hiền; Chi; Bình; Lam; Tú; Hân}"),
        (0, "Ta viết", "Nam ∈ A;  Ngân ∉ B.")])
    ev += the((486, 94, 434, 266), "HĐ2", XANH, [
        (0, "Hoạt động hai", "C = {châu Á; châu Âu; châu Đại Dương; châu Mĩ; châu Nam Cực; châu Phi}"),
        (0, "Tính chất đặc trưng là", "• Tính chất đặc trưng: là các châu lục trên Trái Đất."),
        (0, "Tập C có", "• C có 6 phần tử.")])
    ev += the((40, 373, 434, 128), "HAI CÁCH MÔ TẢ TẬP HỢP", NGOC, [
        (0, "Có hai cách", "Cách 1. {n:Liệt kê} các phần tử của tập hợp."),
        (0, "Cách hai", "Cách 2. Chỉ ra {n:tính chất đặc trưng} cho các phần tử.")])
    ev += the((486, 373, 434, 128), "KÍ HIỆU", CAM, [
        (0, "Về kí hiệu", "• a ∈ S: a thuộc S;  a ∉ S: a không thuộc S."),
        (0, "Số phần tử", "• n(S): số phần tử của tập hợp S.")])
    return ev


def s4():
    ev = [(0, "Ví dụ một", khung(4, H2, "Ví dụ 1. Tập rỗng. Luyện tập 1", NGOC))]
    ev += the((40, 94, 434, 154), "VÍ DỤ 1", XANH, [
        (0, "Cho D", "Cho D = {n ∈ ℕ | n là số nguyên tố, 5 < n < 20}."),
        (0, "Câu a", "a) Dùng ∈, ∉: 5; 12; 17; 18 có thuộc D không?"),
        (0, "Câu b", "b) Viết D bằng cách liệt kê. D có bao nhiêu phần tử?"),
        (0, "Gợi ý", "{o:Gợi ý:} tìm các số nguyên tố giữa 5 và 20.")], 20)
    ev += the((486, 94, 434, 154), "LỜI GIẢI", LUC, [
        (1, "Câu a", "a) 5 ∉ D; 12 ∉ D; 17 ∈ D; 18 ∉ D."),
        (1, "Câu b", "b) D = {7; 11; 13; 17; 19}, n(D) = 5.")])
    ev += the((40, 261, 881, 99), "TẬP RỖNG", CAM, [
        (1, "Tiếp theo", "Tập hợp không chứa phần tử nào gọi là {o:tập rỗng}, kí hiệu ∅."),
        (1, "Ví dụ, tập nghiệm", "Ví dụ: tập nghiệm của phương trình x² + 1 = 0.")], 20)
    ev += the((40, 373, 434, 128), "LUYỆN TẬP 1", NGOC, [
        (2, "Luyện tập một", "X là tập nghiệm của x² − 24x + 143 = 0. Đúng hay sai?"),
        (2, "Câu a", "a) 13 ∈ X;  b) 11 ∉ X;  c) n(X) = 2."),
        (2, "Gợi ý", "{o:Gợi ý:} giải phương trình.")], 20)
    ev += the((486, 373, 434, 128), "LỜI GIẢI", LUC, [
        (3, "Phương trình có", "x² − 24x + 143 = 0 ⇔ x = 11 hoặc x = 13."),
        (3, "Do đó", "a) {g:Đúng};  b) {r:Sai};  c) {g:Đúng}.")])
    return ev


def s5():
    ev = [(0, "Tập hợp con", khung(5, H2, "Tập hợp con", NGOC))]
    ev += the((40, 94, 564, 256), "KHÁI NIỆM", NGOC, [
        (0, "Nếu mọi", "Nếu mọi phần tử của T đều là phần tử của S thì T là {n:tập hợp con} (tập con) của S."),
        (0, "Ta viết", "T ⊂ S ⇔ (∀x, x ∈ T ⇒ x ∈ S)"),
        (0, "Ta còn viết", "• T ⊂ S còn viết S ⊃ T; T ⊄ S: T không là tập con của S."),
        (0, "Quy ước", "• Quy ước: ∅ là tập con của mọi tập hợp.")], 24)
    ev.append((0, "Trên biểu đồ", VGroup(khung_hinh((617, 94, 304, 256)),
        bau_duc(1025, 275, 360, 215, XANH, "#BFDBFE"), bau_duc(1065, 285, 170, 122, CAM, WHITE),
        chu("S", 888, 250, 26, nghieng=True), chu("T", 1065, 285, 26, CAM, nghieng=True),
        chu("Biểu đồ Ven: T ⊂ S", 1025, 440, 17, XAM))))
    ev += the((40, 363, 434, 138), "VÍ DỤ 2", XANH, [
        (1, "Cho S", "Cho S = {2; 3; 5}. Tập nào là tập con của S?"),
        (1, "S một", "S₁ = {3};  S₂ = {0; 2};  S₃ = {3; 5}."),
        (1, "Gợi ý", "{o:Gợi ý:} xét từng phần tử có thuộc S không.")])
    ev += the((486, 363, 434, 138), "LỜI GIẢI", LUC, [
        (2, "S một", "S₁ và S₃ là các tập con của S."),
        (2, "Còn S hai", "S₂ ⊄ S vì 0 ∈ S₂ nhưng 0 ∉ S.")])
    return ev


def s6():
    ev = [(0, "Hai tập hợp", khung(6, H2, "Hai tập hợp bằng nhau", NGOC))]
    ev += the((40, 94, 434, 168), "HĐ4. AI VIẾT ĐÚNG?", XANH, [
        (0, "Xét tập hợp", "Tập hợp các số chính phương nhỏ hơn 100:"),
        (0, "Bạn Sơn", "Sơn: S = {0; 1; 4; 9; 16; 25; 36; 49; 64; 81};"),
        (0, "Bạn Thu", "Thu: T = {n ∈ ℕ | n là số chính phương; n < 100}."),
        (0, "Cả hai bạn", "{b:Cả hai bạn đều viết đúng.}")], 19)
    ev += the((486, 94, 434, 168), "KHÁI NIỆM", NGOC, [
        (0, "Khái niệm", "S và T là {n:hai tập hợp bằng nhau} nếu mỗi phần tử của T cũng là phần tử của S và ngược lại."),
        (0, "Tức là", "S = T ⇔ {S ⊂ T; T ⊂ S}")], 20)
    ev += the((40, 275, 434, 135), "VÍ DỤ 3", XANH, [
        (1, "Cho C", "C = {n ∈ ℕ | n là bội chung của 2 và 3; n < 30};"),
        (1, "D là tập", "D = {n ∈ ℕ | n là bội của 6; n < 30}."),
        (1, "Chứng minh", "Chứng minh C = D."),
        (1, "Gợi ý", "{o:Gợi ý:} liệt kê rồi so sánh.")], 18)
    ev += the((40, 423, 434, 77), "LỜI GIẢI", LUC, [
        (2, "C gồm", "C = D = {0; 6; 12; 18; 24}."),], 20)
    ev += the((486, 275, 434, 135), "LUYỆN TẬP 2", TIM, [
        (3, "Gọi C", "C: tập các hình bình hành có hai đường chéo vuông góc; D: tập các hình vuông."),
        (3, "Mệnh đề nào", "a) C ⊂ D;  b) C ⊃ D;  c) C = D."),
        (3, "Gợi ý", "{o:Gợi ý:} đó là hình gì?")], 18)
    ev += the((486, 423, 434, 77), "LỜI GIẢI", LUC, [
        (4, "hình thoi", "C là tập các {g:hình thoi}: a) {r:Sai};  b) {g:Đúng};  c) {r:Sai}.")], 18)
    return ev


def s7():
    ev = [(0, "Phần hai", khung(7, H2, "2. Các tập hợp số", NGOC))]
    ev += the((40, 94, 506, 214), "CÁC TẬP HỢP SỐ", XANH, [
        (0, "Tập số tự nhiên", "• Số tự nhiên: ℕ = {0; 1; 2; 3; …}."),
        (0, "Tập số nguyên", "• Số nguyên: ℤ = {…; −2; −1; 0; 1; 2; …}."),
        (0, "Tập số hữu tỉ", "• Số hữu tỉ ℚ: các số dạng a/b với a, b ∈ ℤ, b ≠ 0."),
        (0, "Tập số thực", "• Số thực ℝ: gồm các số hữu tỉ và các số vô tỉ."),
        (0, "Ta có quan hệ", "ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ")], 21)
    h = VGroup(khung_hinh((559, 94, 362, 407)))
    for w, hh, nen, cx in [(425, 260, "#FECACA", 993), (352, 208, "#FED7AA", 1018),
                           (268, 158, "#FEF08A", 1043), (166, 102, "#BBF7D0", 1071)]:
        h.add(bau_duc(cx, 376, w, hh, MUC, nen))
    for s, x in [("ℝ", 800), ("ℚ", 862), ("ℤ", 930), ("ℕ", 1020)]:
        h.add(chu(s, x, 376, 24, nghieng=True))
    h.add(chu("0; 1; 2;…", 1094, 376, 17), chu("Quan hệ giữa các tập hợp số", 993, 640, 17, XAM))
    ev.append((0, "Biểu đồ Ven bên phải", h))
    ev += the((40, 321, 506, 180), "VÍ DỤ 4 VÀ LUYỆN TẬP 3", NGOC, [
        (1, "Câu a", "a) 3,274 ∈ ℚ;  b) √2 ∈ ℝ;  c) 3/4 ∈ ℤ."),
        (2, "Câu a đúng", "a) {g:Đúng};  b) {g:Đúng};  c) {r:Sai}."),
        (1, "cho C", "Cho C = {−4; 0; 1; 2}: C ⊂ ℤ?  C ⊂ ℕ?  C ⊂ ℝ?"),
        (2, "Với tập C", "C ⊂ ℤ {g:đúng};  C ⊂ ℕ {r:sai};  C ⊂ ℝ {g:đúng}."),
        (1, "Gợi ý", "{o:Gợi ý:} nhớ lại mỗi tập gồm những số nào.")], 20)
    return ev


def s8():
    ev = [(0, "Các tập con", khung(8, H2, "Các tập con thường dùng của ℝ", NGOC))]
    tieu, hang = bang(53, 125, [130, 130, 370], ("Tên gọi", "Kí hiệu", "Tập hợp"), [
        ("Khoảng", "(a; b)", "{x ∈ ℝ | a < x < b}"), (" ", "(a; +∞)", "{x ∈ ℝ | x > a}"),
        (" ", "(−∞; b)", "{x ∈ ℝ | x < b}"), ("Đoạn", "[a; b]", "{x ∈ ℝ | a ≤ x ≤ b}"),
        ("Nửa khoảng", "[a; b)", "{x ∈ ℝ | a ≤ x < b}"), (" ", "(a; b]", "{x ∈ ℝ | a < x ≤ b}"),
        (" ", "[a; +∞)", "{x ∈ ℝ | x ≥ a}"), (" ", "(−∞; b]", "{x ∈ ℝ | x ≤ b}")], 19, 54)
    for k, (cum, d) in enumerate(zip(["Khoảng a b", "Khoảng a đến", "Khoảng âm vô cực", "Đoạn a b", "Nửa khoảng lấy",
                                      "hoặc lấy đầu b", "Nửa khoảng từ a", "Nửa khoảng từ âm"], hang)):
        g = VGroup(*[m for o in d for m in o])
        ev.append((0, cum, VGroup(tieu, g) if k == 0 else g))
    a, b, x0, x1 = 865, 1055, 800, 1195
    h = VGroup(khung_hinh((530, 94, 391, 407)), chu("Phần không bị gạch là tập hợp cần biểu diễn", 968, 645, 15, XAM))
    for y, ten, moc, gach in [
            (180, "(a; b)", [(a, "(", "a"), (b, ")", "b")], [(x0, a - 5), (b + 5, x1 - 15)]),
            (305, "[a; b]", [(a, "[", "a"), (b, "]", "b")], [(x0, a - 5), (b + 5, x1 - 15)]),
            (430, "(a; +∞)", [(a, "(", "a")], [(x0, a - 5)]),
            (555, "(−∞; b]", [(b, "]", "b")], [(b + 5, x1 - 15)])]:
        h.add(truc(x0, x1, y, moc, gach), dat(khoi(ten, 17, 100), 718, y - 13))
    ev.append((0, "Trên trục số", h))
    return ev


def s9():
    ev = [(0, "Ví dụ năm", khung(9, H2, "Ví dụ 5 và Luyện tập 4", NGOC))]
    ev += the((40, 94, 434, 136), "VÍ DỤ 5", XANH, [
        (0, "Viết các", "Viết dưới dạng khoảng, đoạn, nửa khoảng rồi biểu diễn trên trục số:"),
        (0, "C là tập", "C = {x ∈ ℝ | 2 ≤ x ≤ 7};  D = {x ∈ ℝ | x < 2}."),
        (0, "Gợi ý", "{o:Gợi ý:} đầu mút nào được lấy?")], 19)
    ev.append((1, "C là đoạn", VGroup(khung_hinh((40, 242, 434, 258)),
        truc(210, 610, 420, [(300, "[", "2"), (480, "]", "7")], [(210, 295), (485, 595)], [(300, 480)]),
        dat(khoi("C = [2; 7]", 18, 150), 68, 406))))
    ev.append((1, "D là khoảng", VGroup(
        truc(210, 610, 565, [(310, ")", "2")], [(315, 595)]), dat(khoi("D = (−∞; 2)", 18, 150), 68, 551))))
    ev += the((486, 94, 434, 128), "LUYỆN TẬP 4", NGOC, [
        (2, "Ghép mỗi", "Ghép mỗi dòng ở cột trái với một dòng thích hợp ở cột phải."),
        (2, "Gợi ý", "{o:Gợi ý:} ngoặc vuông ứng với dấu có bằng.")], 20)
    tieu, hang = bang(648, 312, [225, 250, 105], ("Cột trái", "Cột phải", "Ghép"), [
        ("1) x ∈ [2; 5]", "a) 2 < x ≤ 5", "{r:1 – d}"), ("2) x ∈ (2; 5]", "b) x ≥ 7", "{r:2 – a}"),
        ("3) x ∈ [7; +∞)", "c) 7 < x < 10", "{r:3 – b}"), ("4) x ∈ (7; 10)", "d) 2 ≤ x ≤ 5", "{r:4 – c}"),
        (" ", "e) 2 ≤ x < 5", " ")], 20, 44)
    ev.append((2, "Cột trái. Một", VGroup(tieu, *[VGroup(*d[0]) for d in hang], *[d[1][0] for d in hang],
                                          *[d[2][0] for d in hang])))
    for d, cum in zip(hang, ["a: hai", "b: x", "c: bảy", "d: x", "e: x"]):
        ev.append((2, cum, d[1][1]))
    for d, cum in zip(hang, ["Một ghép", "Hai ghép", "Ba ghép", "Bốn ghép"]):
        ev.append((3, cum, d[2][1]))
    return ev


def s10():
    ev = [(0, "Phần ba", khung(10, H2, "3. Các phép toán: Giao của hai tập hợp", NGOC))]
    ev += the((40, 94, 550, 195), "KHÁI NIỆM", NGOC, [
        (0, "Tập hợp gồm", "Tập hợp gồm các phần tử thuộc {n:cả hai} tập hợp S và T gọi là {n:giao} của S và T."),
        (0, "Kí hiệu", "S ∩ T = {x | x ∈ S và x ∈ T}"),
        (0, "Hoạt động bảy", "{b:HĐ7.} X = A ∩ B = {Tú; Khánh; Hương; Bình; Chi};"),
        (0, "X là tập con", "X ⊂ A, X ⊂ B.")], 21)
    ev.append((0, "Trên biểu đồ", VGroup(khung_hinh((602, 94, 318, 195)), ven(1015, 235, 95, "S", "T", "giao"),
                                        chu("Phần tô màu: S ∩ T", 1015, 362, 15, XAM))))
    ev += the((40, 302, 328, 199), "VÍ DỤ 6", XANH, [
        (1, "Câu a", "a) C = {4; 7; 27}, D = {2; 4; 9; 27; 36}. Tìm C ∩ D."),
        (1, "Câu b", "b) E = [1; +∞), F = (−∞; 3]. Tìm E ∩ F."),
        (1, "Gợi ý", "{o:Gợi ý:} giao là phần chung."),
        (2, "Câu a", "{b:Giải:} C ∩ D = {4; 27}."),
        (2, "Câu b", "{b:Giải:} E ∩ F = [1; 3].")], 18)
    ev.append((2, "Câu b", VGroup(khung_hinh((380, 302, 299, 199)),
        truc(580, 885, 535, [(665, "[", "1"), (785, "]", "3")], [(580, 660), (790, 870)], [(665, 785)]),
        chu("E ∩ F", 543, 535, 18, nghieng=True))))
    ev += the((692, 302, 228, 199), "LUYỆN TẬP 5", LUC, [
        (3, "Luyện tập năm", "C = [1; 5], D = [−2; 3]. Tìm C ∩ D."),
        (3, "Gợi ý", "{o:Gợi ý:} tìm các số thuộc cả hai đoạn."),
        (4, "C giao D", "{b:Giải:} C ∩ D = [1; 3].")], 20)
    return ev


def s11():
    ev = [(0, "Hợp của", khung(11, H2, "Hợp của hai tập hợp", NGOC))]
    ev += the((40, 94, 550, 168), "KHÁI NIỆM", NGOC, [
        (0, "Tập hợp gồm", "Tập hợp gồm các phần tử thuộc S {n:hoặc} thuộc T gọi là {n:hợp} của S và T."),
        (0, "Kí hiệu", "S ∪ T = {x | x ∈ S hoặc x ∈ T}")], 22)
    ev.append((0, "Trên biểu đồ", VGroup(khung_hinh((602, 94, 318, 168)), ven(1015, 215, 78, "S", "T", "hop"),
                                        chu("Phần tô màu: S ∪ T", 1015, 325, 15, XAM))))
    ev += the((40, 275, 196, 226), "VÍ DỤ 7", XANH, [
        (1, "Cho C", "C = {2; 3; 4; 7}; D = {−1; 2; 3; 4; 6}. Tìm C ∪ D."),
        (1, "Gợi ý", "{o:Gợi ý:} mỗi phần tử chỉ viết một lần."),
        (2, "C hợp D", "C ∪ D = {−1; 2; 3; 4; 6; 7}.")], 18)
    h = VGroup(khung_hinh((249, 275, 302, 226)), ven(533, 518, 108, None, None, None, NGOC, 62),
               chu("C", 368, 410, 22, XANH, nghieng=True), chu("D", 698, 410, 22, NGOC, nghieng=True))
    for s, x, y in [("7", 446, 518), ("2", 533, 478), ("4", 533, 518), ("3", 533, 558), ("−1", 620, 496), ("6", 620, 546)]:
        h.add(chu(s, x, y, 22))
    ev.append((2, "Trên biểu đồ", h))
    ev += the((564, 275, 356, 226), "VÍ DỤ 8. TRẢ LỜI CÂU HỎI MỞ ĐẦU", CAM, [
        (3, "Câu lạc bộ", "CLB có 12 thành viên. Bao nhiêu bạn vắng mặt trong cả hai chuyên đề?"),
        (3, "Gợi ý", "{o:Gợi ý:} tìm n(A ∪ B)."),
        (4, "A hợp B gồm", "A ∪ B = {Nam; Hương; Chi; Tú; Bình; Ngân; Khánh; Hân; Hiền; Lam},"),
        (4, "Số phần tử", "n(A ∪ B) = 10."),
        (4, "Vậy số", "Số thành viên vắng mặt: {o:12 − 10 = 2}.")], 19)
    return ev


def s12():
    ev = [(0, "Hiệu của", khung(12, H2, "Hiệu của hai tập hợp. Phần bù", NGOC))]
    ev += the((40, 94, 434, 140), "HIỆU CỦA HAI TẬP HỢP", NGOC, [
        (0, "Tập hợp gồm", "Tập hợp gồm các phần tử {n:thuộc S nhưng không thuộc T}."),
        (0, "kí hiệu S trừ", "S \\ T = {x | x ∈ S và x ∉ T}")], 21)
    ev += the((486, 94, 434, 140), "PHẦN BÙ", NGOC, [
        (0, "Nếu T", "Nếu T ⊂ S thì S \\ T gọi là {n:phần bù} của T trong S, kí hiệu CₛT."),
        (0, "Phần bù của S", "CₛS = ∅")], 21)
    ev.append((0, "Tập hợp gồm", VGroup(khung_hinh((40, 246, 285, 254)), ven(243, 481, 105, "S", "T", "hieu"),
                                       chu("S \\ T", 243, 638, 17, XAM))))
    ev.append((0, "Nếu T", VGroup(khung_hinh((338, 246, 285, 254)),
        bau_duc(641, 478, 340, 200, XANH, "#BFDBFE"), bau_duc(682, 488, 165, 105, NGOC, WHITE),
        chu("S", 520, 455, 24, nghieng=True), chu("T", 682, 488, 24, NGOC, nghieng=True),
        chu("CₛT", 641, 638, 17, XAM))))
    ev += the((635, 246, 285, 254), "HĐ9", XANH, [
        (0, "Hoạt động chín", "Thành viên {b:chỉ} tham gia Chuyên đề 1 mà không tham gia Chuyên đề 2:"),
        (0, "chính là A trừ B", "A \\ B = {Nam; Ngân}.")], 22)
    return ev


def s13():
    ev = [(0, "Ví dụ chín", khung(13, H2, "Ví dụ 9 và Luyện tập 7", NGOC))]
    ev += the((40, 94, 434, 227), "VÍ DỤ 9", XANH, [
        (0, "Cho D", "D = {−2; 3; 5; 6};"),
        (0, "E là tập", "E = {x | x là số nguyên tố nhỏ hơn 10};"),
        (0, "X là tập", "X = {x | x là số nguyên dương nhỏ hơn 10}."),
        (0, "Câu a", "a) Tìm D \\ E và E \\ D."),
        (0, "Câu b", "b) E có là tập con của X không? Tìm phần bù của E trong X (nếu có)."),
        (0, "Gợi ý", "{o:Gợi ý:} liệt kê E và X trước.")], 20)
    ev += the((486, 94, 434, 227), "LỜI GIẢI", LUC, [
        (1, "Câu a", "a) E = {2; 3; 5; 7}."),
        (1, "Do đó", "D \\ E = {−2; 6};  E \\ D = {2; 7}."),
        (1, "Câu b", "b) X = {1; 2; 3; 4; 5; 6; 7; 8; 9} nên E ⊂ X."),
        (1, "Phần bù của E", "CₓE = X \\ E = {1; 4; 6; 8; 9}.")], 21)
    ev += the((40, 333, 328, 167), "LUYỆN TẬP 7", TIM, [
        (2, "Tìm phần bù", "Tìm phần bù trong ℝ của:"),
        (2, "câu a", "a) (−∞; −2);  b) [−5; +∞)."),
        (2, "Gợi ý", "{o:Gợi ý:} đổi trạng thái của đầu mút.")], 20)
    ev.append((3, "Câu a", VGroup(khung_hinh((380, 333, 313, 167)),
        truc(610, 905, 500, [(740, "[", "−2")], [(610, 735)], [(740, 885)]), dat(khoi("[−2; +∞)", 15, 100), 518, 489))))
    ev.append((3, "Câu b", VGroup(
        truc(610, 905, 595, [(740, ")", "−5")], [(745, 890)], [(610, 740)]), dat(khoi("(−∞; −5)", 15, 100), 518, 584))))
    ev += the((707, 333, 214, 167), "ĐÁP SỐ", LUC, [
        (3, "Câu a", "a) [−2; +∞)"), (3, "Câu b", "b) (−∞; −5)")], 22)
    return ev


def s14():
    ev = [(0, "Hoạt động ba", khung(14, H3, "Bài tập 1.8 đến 1.12 (SGK trang 19)", LUC))]
    du_lieu = [
        ("1.8", "X: các quốc gia tiếp giáp với Việt Nam. Liệt kê các phần tử.", "đường biên giới trên đất liền",
         "X = {Trung Quốc; Lào; Campuchia}"),
        ("1.9", "E: các quốc gia khu vực Đông Nam Á. E có bao nhiêu phần tử?", "kể cả các nước hải đảo",
         "11: Việt Nam, Lào, Campuchia, Thái Lan, Myanmar, Malaysia, Singapore, Indonesia, Brunei, Philippines, Đông Timor"),
        ("1.10", "Nêu tính chất đặc trưng: A = {0; 4; 8; 12; 16}.", "cùng chia hết cho số nào?",
         "A = {n ∈ ℕ | n là bội của 4, n ≤ 16}"),
        ("1.11", "Tập nào rỗng? A = {x ∈ ℝ | x² − 6 = 0}; B = {x ∈ ℤ | x² − 6 = 0}.", "nghiệm có thuộc tập đang xét?",
         "B = ∅ vì ±√6 ∉ ℤ"),
        ("1.12", "Cho X = {a; b}. Đúng hay sai: a) a ⊂ X;  b) {a} ⊂ X;  c) ∅ ∈ X.", "phân biệt ∈ và ⊂",
         "a) Sai (a ∈ X);  b) Đúng;  c) Sai (∅ ⊂ X)")]
    tieu, hang = bang(53, 120, [70, 640, 464], ("Bài", "Đề bài và gợi ý", "Lời giải"),
                      [(so, f"{de}\nGợi ý: {gy}", "{r:" + giai + "}") for so, de, gy, giai in du_lieu], 18, 99)
    for k, (d, cum) in enumerate(zip(hang, ["Bài một chấm tám", "Bài một chấm chín", "Bài một chấm mười.",
                                            "Bài một chấm mười một", "Bài một chấm mười hai"])):
        trai = VGroup(*d[0], *d[1], d[2][0])
        ev.append((2 * k, cum, VGroup(tieu, trai) if k == 0 else trai))
        ev.append((2 * k + 1, "Lời giải", d[2][1]))
    return ev


def s15():
    ev = [(0, "Bài một chấm mười ba", khung(15, H3, "Bài tập 1.13 và 1.14 (SGK trang 19)", LUC))]
    ev += the((40, 94, 318, 171), "BÀI 1.13", XANH, [
        (0, "Cho A", "Cho A = {2; 5}, B = {5; x}, C = {2; y}."),
        (0, "Tìm x", "Tìm x và y để A = B = C."),
        (0, "Gợi ý", "{o:Gợi ý:} so sánh A với B, A với C.")], 21)
    ev += the((40, 278, 318, 223), "LỜI GIẢI", LUC, [
        (1, "A bằng B", "A = B ⇔ x = 2."), (1, "A bằng C", "A = C ⇔ y = 5."), (1, "Vậy", "Vậy x = 2, y = 5.")], 23)
    ev += the((371, 94, 550, 171), "BÀI 1.14", NGOC, [
        (2, "Cho A", "A = {x ∈ ℤ | x < 4};"),
        (2, "B là tập", "B = {x ∈ ℤ | (5x − 3x²)(x² + 2x − 3) = 0}."),
        (2, "Câu a", "a) Liệt kê các phần tử của A, B."),
        (2, "Câu b", "b) Tìm A ∩ B, A ∪ B, A \\ B."),
        (2, "Gợi ý", "{o:Gợi ý:} cho từng thừa số bằng 0, chỉ giữ nghiệm nguyên.")], 19)
    ev += the((371, 278, 550, 223), "LỜI GIẢI", LUC, [
        (3, "Câu a", "a) A = {…; −2; −1; 0; 1; 2; 3}."),
        (3, "Phương trình năm", "5x − 3x² = 0 ⇔ x = 0 hoặc x = 5/3;"),
        (3, "Phương trình x", "x² + 2x − 3 = 0 ⇔ x = 1 hoặc x = −3."),
        (3, "Vậy B", "Vậy B = {−3; 0; 1}."),
        (3, "Câu b", "b) B ⊂ A nên A ∩ B = B; A ∪ B = A;"),
        (3, "A trừ B", "A \\ B = {…; −5; −4; −2; −1; 2; 3}.")], 21)
    return ev


def s16():
    ev = [(0, "Bài một chấm mười lăm", khung(16, H3, "Bài tập 1.15 (SGK trang 19)", LUC))]
    ev += the((40, 94, 333, 407), "ĐỀ BÀI", XANH, [
        (0, "Xác định", "Xác định các tập hợp sau và biểu diễn chúng trên trục số:"),
        (0, "Câu a", "a) (−4; 1] ∩ [0; 3)"),
        (0, "Câu b", "b) (0; 2] ∪ (−3; 1]"),
        (0, "Câu c", "c) (−2; 1) ∩ (−∞; 1]"),
        (0, "Câu d", "d) ℝ \\ (−∞; 3]"),
        (0, "Gợi ý", "{o:Gợi ý:} vẽ từng tập lên trục số rồi lấy giao, hợp, hiệu.")], 23)
    x0, x1 = 690, 1205
    ev.append((0, "Câu a", khung_hinh((385, 94, 535, 407))))
    for cum, y, ten, moc, gach, to in [
            ("Câu a", 195, "a) [0; 1]", [(830, "[", "0"), (970, "]", "1")], [(x0, 825), (975, 1185)], [(830, 970)]),
            ("Câu b", 320, "b) (−3; 2]", [(755, "(", "−3"), (1045, "]", "2")], [(x0, 750), (1050, 1185)], [(755, 1045)]),
            ("Câu c", 445, "c) (−2; 1)", [(785, "(", "−2"), (995, ")", "1")], [(x0, 780), (1000, 1185)], [(785, 995)]),
            ("Câu d", 570, "d) (3; +∞)", [(895, "(", "3")], [(x0, 890)], [(895, 1185)])]:
        ev.append((1, cum, VGroup(truc(x0, x1, y, moc, gach, to), dat(khoi(ten, 19, 140), 535, y - 14))))
    return ev


def s17():
    ev = [(0, "Hoạt động bốn", khung(17, "HOẠT ĐỘNG 4: VẬN DỤNG", "Vận dụng: Bài toán thi đấu thể thao và Bài 1.16", CAM))]
    ev += the((40, 94, 564, 126), "VẬN DỤNG", CAM, [
        (0, "Lớp mười", "Lớp 10A có 24 bạn thi đấu bóng đá và cầu lông, trong đó 16 bạn thi đấu bóng đá, 11 bạn thi đấu cầu lông. Có bao nhiêu bạn thi đấu cả hai môn?"),
        (0, "Gợi ý", "{o:Gợi ý:} gọi x là số bạn thi đấu cả hai môn.")], 19)
    ev.append((0, "Gợi ý", VGroup(khung_hinh((617, 94, 304, 263)), ven(1025, 305, 108, None, None, "giao", NGOC, 62),
        chu("Bóng đá", 915, 165, 17, XANH, True), chu("Cầu lông", 1135, 165, 17, NGOC, True),
        chu("16 − x", 927, 305, 19), chu("x", 1025, 305, 22, WHITE, True), chu("11 − x", 1123, 305, 19))))
    ev += the((40, 226, 564, 102), "LỜI GIẢI", LUC, [
        (1, "Số phần tử", "n(A ∪ B) = n(A) + n(B) − n(A ∩ B)"),
        (1, "Ta có", "24 = 16 + 11 − x ⇔ x = 3. Vậy có {g:3 bạn} thi đấu cả hai môn.")], 19)
    ev += the((40, 334, 434, 170), "BÀI 1.16", XANH, [
        (2, "Để phục vụ", "Hội nghị huy động 35 người phiên dịch tiếng Anh, 30 người tiếng Pháp, 16 người dịch được cả hai."),
        (2, "Câu a", "a) Huy động bao nhiêu người phiên dịch?"),
        (2, "Câu b", "b) Bao nhiêu người chỉ dịch tiếng Anh?"),
        (2, "Câu c", "c) Bao nhiêu người chỉ dịch tiếng Pháp?"),
        (2, "Gợi ý", "{o:Gợi ý:} 16 người đang được đếm hai lần.")], 18)
    ev += the((486, 334, 434, 170), "LỜI GIẢI", LUC, [
        (3, "Câu a", "a) Tổng số người: 35 + 30 − 16 = 49."),
        (3, "Câu b", "b) Chỉ tiếng Anh: 35 − 16 = 19."),
        (3, "Câu c", "c) Chỉ tiếng Pháp: 30 − 16 = 14.")], 20)
    return ev


def s18():
    ev = [(0, "Trắc nghiệm", khung(18, "TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))]
    for k, cau, y, mau, de, lua, dung, giai, cum_de in [
            (0, "Câu 1.", 94, XANH, "Cho A = (−2; 3] và B = [1; 5). Tập hợp A ∪ B là",
             ["[1; 3]", "(−2; 5)", "(−2; 1)", "[3; 5)"], 1, "{g:Giải.} Lấy tất cả các số thuộc A hoặc thuộc B.", "Câu một"),
            (2, "Câu 2.", 303, NGOC, "Cho A = (−2; 3] và B = [1; 5). Tập hợp A \\ B là",
             ["(−2; 1)", "(−2; 1]", "(3; 5)", "[1; 3]"], 0, "{g:Giải.} Vì 1 ∈ B nên 1 ∉ A \\ B.", "Câu hai")]:
        x, yy, w, h = pt(40, y, 881, 58)
        ev.append((k, cum_de, VGroup(hop(x, yy, w, h, mau, NEN[mau]),
                                     dat(khoi(f"{{b:{cau}}} {de}", 23, w - 30), x + 16, yy + 22))))
        o, vt = VGroup(), []
        for i, s in enumerate(lua):
            bx, by, bw, bh = pt(50 + i * 217.7, y + 66, 207, 41)
            vt.append((bx, by, bw, bh))
            o.add(hop(bx, by, bw, bh), Dot(P(bx + 28, by + bh / 2), radius=D(15), color=mau),
                  chu("ABCD"[i], bx + 28, by + bh / 2, 17, WHITE, True),
                  dat(khoi(s, 23, bw - 60), bx + 54, by + 10))
        ev.append((k, "Phương án A", o))
        bx, by, bw, bh = vt[dung]
        ev.append((k + 1, "Đáp án đúng", VGroup(hop(bx, by, bw, bh, LUC, "#6EE7B7", day=4),
            Dot(P(bx + 28, by + bh / 2), radius=D(15), color=LUC), chu("✓", bx + 28, by + bh / 2, 20, WHITE, True),
            dat(khoi(lua[dung], 23, bw - 60), bx + 54, by + 10))))
        x, yy, w, h = pt(40, y + 120, 881, 68)
        ev.append((k + 1, ["Lấy tất cả", "Vì một"][k // 2], VGroup(hop(x, yy, w, h, LUC, NEN[LUC]),
                                                                dat(khoi(giai, 22, w - 30), x + 16, yy + 28))))
    return ev


def s19():
    ev = [(0, "Tổng kết", khung(19, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    giua = VGroup(hop(*pt(408, 268, 144, 43), "#0F172A", "#0F172A"), chu("TẬP HỢP", 640, 386, 21, WHITE, True))
    ev.append((0, "Tổng kết", giua))
    nhanh = [("KHÁI NIỆM", XANH, ["• Liệt kê hoặc nêu tính chất đặc trưng.", "• Tập rỗng: ∅."], "Khái niệm"),
             ("TẬP CON", NGOC, ["• S = T khi S ⊂ T và T ⊂ S."], "Tập con"),
             ("TẬP SỐ", CAM, ["• ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ", "• Khoảng, đoạn, nửa khoảng."], "Tập số"),
             ("GIAO", TIM, ["• S ∩ T: thuộc S {t:và} thuộc T."], "Giao"),
             ("HỢP", LUC, ["• S ∪ T: thuộc S {g:hoặc} thuộc T."], "Hợp"),
             ("HIỆU, PHẦN BÙ", DO, ["• S \\ T: thuộc S, không thuộc T.", "• CₛT = S \\ T khi T ⊂ S."], "Hiệu")]
    for i, (ten, mau, dong, cum) in enumerate(nhanh):
        cot, tren = i % 3, i < 3
        o = (40 + cot * 297.7, 94 if tren else 325, 285, 160 if tren else 162)
        cac = the(o, ten, mau, [(0, cum, s) for s in dong], 20)
        xm = pt(o[0] + o[2] / 2)[0]
        mui = Arrow(P(640 + (cot - 1) * 80, 357 if tren else 415), P(xm, 339 if tren else 433),
                    buff=0, color=mau, stroke_width=3, max_tip_length_to_length_ratio=0.08)
        ev.append((0, cum, VGroup(mui, *[m for _, _, m in cac])))
    return ev


def s20():
    nen = VGroup(Circle(radius=D(345), stroke_width=0, fill_color="#DBEAFE", fill_opacity=0.6).move_to(P(1225, 140)),
                 Circle(radius=D(230), stroke_width=0, fill_color="#CCFBF1", fill_opacity=0.6).move_to(P(1250, 690)),
                 Rectangle(width=D(1280), height=D(16), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(640, 8)),
                 Rectangle(width=D(1280), height=D(16), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(640, 712)))
    ev = [(0, "Dặn dò", nen)]
    ev += the((115, 216, 729, 229), "DẶN DÒ VỀ NHÀ", CAM, [
        (0, "Một:", "{b:1.} Ôn lại các khái niệm và kí hiệu về tập hợp; cách biểu diễn khoảng, đoạn trên trục số."),
        (0, "Hai:", "{b:2.} Hoàn thành các bài tập 1.8 đến 1.16 (SGK trang 19)."),
        (0, "Ba:", "{b:3.} Vẽ sơ đồ tư duy của Chương I."),
        (0, "Chuẩn bị", "{o:Chuẩn bị bài sau:} Ôn tập chương 1 (Bài tập cuối chương I).")], 23)
    ev.append((0, "Cảm ơn", VGroup(hop(*pt(115, 68, 729, 126), XANH),
                                   chu("CẢM ƠN CÁC EM ĐÃ CHÚ Ý LẮNG NGHE!", 640, 145, 34, XANH, True),
                                   chu("Chúc các em học tốt môn Toán 10!", 640, 215, 22))))
    ev.append((0, "Hãy theo dõi", chu("Theo dõi kênh Thầy Khánh Nguyên", 640, 650, 27, CAM, True)))
    return ev


SLIDE = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]
SO_DOAN = [1, 1, 1, 4, 3, 5, 3, 1, 4, 5, 5, 1, 4, 10, 4, 2, 4, 4, 1, 1]  # số đoạn lời của mỗi slide

class TapHop(BaiGiang):
    slide, so_doan = SLIDE, SO_DOAN
    loi_doc, giong = "loi_doc_tap_hop_toan10.md", "giong_tap_hop"
