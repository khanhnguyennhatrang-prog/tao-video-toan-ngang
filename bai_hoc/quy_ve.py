"""Bài 19 Phương trình quy về phương trình bậc hai (Toán 10 KNTT), theo 15 slide PowerPoint, chia hai video."""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 19: PT quy về PT bậc hai",
        chan="Bài giảng điện tử Toán 10  •  Chương VI: Hàm số, đồ thị và ứng dụng",
        so_trang=15, hinh="hinh_quy_ve")

# e, f (hệ số) và các tích viết liền ax, bx, dx, ex in nghiêng như PPT
_nghieng = khung_ppt.khoang_nghieng
_THEM = re.compile(r"(?<![^\W\d_])(?:ax|bx|dx|ex)(?![^\W\d_])|(?<![^\W\d_])(?:ax|bx|dx)(?=²)|(?<![^\W\d_])[ef](?![^\W\d_])")


def _them(s):
    return sorted(set(list(_nghieng(s)) + [x.span() for x in _THEM.finditer(s)]))


khung_ppt.khoang_nghieng = _them

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"

HAI_VE = "{c:ax² + bx + c} = {c:dx² + ex + f}"
MOT_VE = "{c:ax² + bx + c} = dx + e"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


def bai(so, nhan_hd, ten, mau, nhan_de, de, giai, cao_de=150, co=22, co_giai=None):
    """Một bài trọn màn hình: thẻ đề (đoạn 0), thẻ lời giải (đoạn 1) bên dưới."""
    ev = [(0, de[0][0], khung(so, nhan_hd, ten, mau))]
    ev += the((40, 94, 881, cao_de), nhan_de, mau, muc(0, de), co)
    ev += the((40, 104 + cao_de, 881, 397 - cao_de), "LỜI GIẢI", LUC, muc(1, giai), co_giai or co)
    return ev


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG VI: HÀM SỐ, ĐỒ THỊ VÀ ỨNG DỤNG", "BÀI 19", "PHƯƠNG TRÌNH QUY VỀ PHƯƠNG TRÌNH BẬC\u00a0HAI",
                     "Nguồn: SGK Toán 10 Tập 2, trang 25 – 27",
                     ["Giải phương trình có hai vế đều chứa căn bậc hai.", "Giải phương trình có một vế chứa căn bậc hai.",
                      "Biết thử lại và loại nghiệm ngoại lai.", "Lập phương trình cho bài toán thực tế."],
                     "h1", "chương sáu", "bài mười chín",
                     cum_muc_tieu=["giải phương trình có hai vế", "giải phương trình có một vế",
                                   "biết thử lại", "lập phương trình"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Bác Việt và anh Nam gặp nhau ở đâu?", XANH))]
    ev.append(hinh_o(0, "Hoạt động một", "h2", (40, 94, 391, 407)))
    ev += the((443, 94, 477, 232), "TÌNH HUỐNG", CAM, muc(0, [
        ("Trạm hải đăng", "Trạm hải đăng ở A cách bờ biển 4 km; bến Bính ở B; thôn Hoành ở C cách bến Bính 9,25 km. Bác Việt chèo thuyền thẳng từ A vào điểm M trên bờ với vận tốc 4 km/h, anh Nam kéo xe từ C dọc bờ biển tới M với vận tốc 5 km/h."),
        ("Tìm vị trí", "Tìm vị trí M để hai người đến cùng lúc."),
        ("Gợi ý", GY + "đặt đoạn BM làm ẩn, rồi cho hai thời gian bằng nhau.")]), 19)
    ev += the((443, 334, 477, 167), "THIẾT LẬP PHƯƠNG TRÌNH", XANH, muc(1, [
        ("Đặt", "Đặt BM = x (x > 0). Thời gian chèo thuyền bằng thời gian kéo xe:"),
        ("căn của ích", "          {f:{c:x² + 16}|4} = {f:9,25 − x|5}"),
        ("Phương trình này", "Phương trình này chứa ẩn trong dấu căn. Giải thế nào?")]), 19)
    return ev


def s3a():
    return bai(3, H2, "1. Phương trình " + HAI_VE, NGOC, "HĐ1", [
        ("Hoạt động một", "Cho phương trình {c:x² − 3x + 2} = {c:−x² − 2x + 2}."),
        ("Câu a", "a) Bình phương hai vế và giải phương trình nhận được.    b) Thử lại."),
        ("Gợi ý", GY + "bình phương để mất dấu căn, rồi thay từng giá trị vào phương trình ban đầu.")], [
        ("Câu a", "a) x² − 3x + 2 = −x² − 2x + 2 ⇔ 2x² − x = 0 ⇔ x = 0 hoặc x = {f:1|2}."),
        ("Câu b", "b) x = 0: {c:2} = {c:2} (đúng);"),
        ("phần hai: căn", "     x = {f:1|2}: {f:{c:3}|2} = {f:{c:3}|2} (đúng)."),
        ("Cả hai", "Cả hai giá trị đều là nghiệm.")], 160, 22)


def s3b():
    ev = [(0, "Cách giải", khung(3, H2, "1. Phương trình " + HAI_VE, NGOC))]
    ev += the((40, 94, 881, 130), "CÁCH GIẢI", NGOC, muc(0, [
        ("Để giải", "Để giải phương trình " + HAI_VE + ", ta thực hiện như sau:")]), 24)
    ev += the((40, 240, 425, 180), "BƯỚC 1", XANH, muc(0, [
        ("Bước một", "{b:Bình phương} hai vế và giải phương trình nhận được.")]), 24)
    ev += the((495, 240, 425, 180), "BƯỚC 2", NGOC, muc(0, [
        ("Bước hai", "{n:Thử lại} các giá trị x tìm được ở trên có thoả mãn phương trình đã cho hay không và kết luận nghiệm.")]), 24)
    ev.append((0, "Bước hai", Arrow(P(*pt(466, 330)), P(*pt(494, 330)), buff=0, color=XAM, stroke_width=8)))
    return ev


def s4a():
    return bai(4, H2, "Ví dụ 1", NGOC, "VÍ DỤ 1", [
        ("Ví dụ một", "Giải phương trình {c:2x² − 4x − 2} = {c:x² − x − 2}."),
        ("Gợi ý", GY + "làm theo hai bước: bình phương hai vế rồi thử lại.")], [
        ("Bình phương", "Bình phương hai vế: 2x² − 4x − 2 = x² − x − 2"),
        ("tương đương ích bình", "⇔ x² − 3x = 0 ⇔ x = 0 hoặc x = 3."),
        ("Thử lại", "• x = 0: {c:−2} không có nghĩa, loại."),
        ("ích bằng ba: căn", "• x = 3: {c:4} = {c:4}, thoả mãn."),
        ("Vậy", "Vậy nghiệm của phương trình là x = 3.")], 120, 24)


def s4b():
    return bai(4, H2, "Luyện tập 1", XANH, "LUYỆN TẬP 1", [
        ("Luyện tập", "Giải các phương trình:  a) {c:3x² − 6x + 1} = {c:−2x² − 9x + 1};   b) {c:2x² − 3x − 5} = {c:x² − 7}."),
        ("Gợi ý", GY + "bình phương, giải, rồi thử lại; biểu thức dưới dấu căn không được âm.")], [
        ("Câu a", "a) 5x² + 3x = 0 ⇔ x = 0 hoặc x = −{f:3|5}."),
        ("Thử lại", "Thử lại: cả hai đều thoả mãn. S = {0; −{f:3|5}}."),
        ("Câu b", "b) x² − 3x + 2 = 0 ⇔ x = 1 hoặc x = 2."),
        (("Thử lại", 120), "Thử lại: x² − 7 < 0 với cả hai giá trị nên đều loại. Phương trình {t:vô nghiệm}.")], 130, 23)


def s5a():
    return bai(5, H2, "2. Phương trình " + MOT_VE, NGOC, "HĐ2", [
        ("Hai, phương trình", "Cho phương trình {c:26x² − 63x + 38} = 5x − 6."),
        ("Câu a", "a) Bình phương hai vế và giải phương trình nhận được.    b) Thử lại."),
        ("Gợi ý", GY + "thay từng giá trị vào cả hai vế, chú ý dấu của vế phải.")], [
        ("Câu a", "a) 26x² − 63x + 38 = 25x² − 60x + 36"),
        ("tương đương ích bình", "⇔ x² − 3x + 2 = 0 ⇔ x = 1 hoặc x = 2."),
        ("Câu b", "b) x = 1: vế trái bằng 1, vế phải bằng −1, loại."),
        ("ích bằng hai: căn", "     x = 2: {c:16} = 4, thoả mãn.")], 150, 23)


def s5b():
    ev = [(0, "Cách giải", khung(5, H2, "2. Phương trình " + MOT_VE, NGOC))]
    ev += the((40, 94, 881, 225), "CÁCH GIẢI", NGOC, muc(0, [
        ("Để giải", "Để giải phương trình " + MOT_VE + ":"),
        ("bình phương hai vế", "• {b:Bình phương} hai vế và giải phương trình nhận được;"),
        ("thử lại", "• {n:Thử lại} các giá trị x tìm được có thoả mãn phương trình đã cho hay không và kết luận nghiệm.")]), 25)
    ev += the((40, 335, 881, 166), "LƯU Ý", CAM, muc(0, [
        ("Lưu ý", "Giá trị x làm cho vế phải dx + e {o:âm} chắc chắn không là nghiệm, vì vế trái không âm. Khi đó không cần thay vào vế trái.")]), 25)
    return ev


def s6a():
    return bai(6, H2, "Ví dụ 2", NGOC, "VÍ DỤ 2", [
        ("Ví dụ hai", "Giải phương trình {c:2x² − 5x − 9} = x − 1."),
        ("Gợi ý", GY + "bình phương hai vế, khi thử lại hãy xét dấu vế phải trước.")], [
        ("Bình phương", "Bình phương hai vế: 2x² − 5x − 9 = x² − 2x + 1"),
        ("tương đương ích bình", "⇔ x² − 3x − 10 = 0 ⇔ x = −2 hoặc x = 5."),
        ("ích bằng trừ hai: vế", "• x = −2: vế phải bằng −3 < 0, loại."),
        ("ích bằng năm: căn", "• x = 5: {c:16} = 4, thoả mãn."),
        ("Vậy", "Vậy nghiệm của phương trình là x = 5.")], 120, 24)


def s6b():
    return bai(6, H2, "Luyện tập 2", XANH, "LUYỆN TẬP 2", [
        ("Luyện tập", "Giải các phương trình:  a) {c:2x² + x + 3} = 1 − x;   b) {c:3x² − 13x + 14} = x − 3."),
        ("Gợi ý", GY + "làm như Ví dụ 2, giá trị làm vế phải âm thì loại ngay.")], [
        ("Câu a", "a) x² + 3x + 2 = 0 ⇔ x = −1 hoặc x = −2."),
        ("Thử lại", "Thử lại: {c:4} = 2; {c:9} = 3, cả hai thoả mãn. S = {−1; −2}."),
        ("Câu b", "b) 2x² − 7x + 5 = 0 ⇔ x = 1 hoặc x = {f:5|2}."),
        ("Cả hai giá trị", "Cả hai giá trị đều làm vế phải x − 3 < 0 nên đều loại. Phương trình {t:vô nghiệm}.")], 130, 23)


def s7():
    ev = [(0, "Vì sao", khung(7, H2, "Vì sao phải thử lại?", NGOC))]
    ev.append(hinh_o(0, "Vì sao", "h7", (40, 94, 376, 407)))
    ev += the((429, 94, 492, 175), "PHÂN TÍCH", CAM, muc(0, [
        ("Từ", "• Từ A = B suy ra A² = B², nhưng từ A² = B² chỉ suy ra A = B hoặc A = −B."),
        ("Phép bình phương", "• Phép bình phương có thể làm xuất hiện {o:nghiệm ngoại lai}, ví dụ x = −2 ở Ví dụ 2.")]), 21)
    ev += the((429, 281, 492, 132), "QUAN SÁT ĐỒ THỊ", LUC, muc(0, [
        ("Quan sát", "Đồ thị hai hàm số y = {c:2x² − 5x − 9} và y = x − 1 chỉ cắt nhau tại {g:một điểm} có hoành độ x = 5.")]), 21)
    ev += the((429, 425, 492, 76), "GHI NHỚ", TIM, muc(0, [("Ghi nhớ", "Luôn {t:thử lại} trước khi kết luận nghiệm.")]), 21)
    return ev


def s8():
    ev = [(0, "Vận dụng", khung(8, H4, "Vận dụng. Giải bài toán gặp nhau", CAM))]
    ev += the((40, 94, 881, 130), "ĐỀ BÀI", CAM, muc(0, [
        ("Trạm hải đăng", "Trạm hải đăng ở A cách bờ biển 4 km, thôn Hoành ở C cách bến Bính B 9,25 km. Bác Việt chèo thuyền từ A vào điểm M trên bờ với vận tốc 4 km/h, anh Nam kéo xe từ C tới M với vận tốc 5 km/h. Tìm vị trí điểm M để hai người đến cùng lúc."),
        ("Gợi ý", GY + "đặt x = BM, tìm điều kiện của x, rồi giải phương trình đã lập ở đầu bài.")]), 19)
    ev.append(hinh_o(0, "Trạm hải đăng", "h8", (40, 234, 290, 267)))
    ev += the((340, 234, 581, 267), "LỜI GIẢI", LUC, muc(1, [
        ("Điều kiện", "Điều kiện 0 < x < 9,25."),
        ("Căn của ích", "{f:{c:x² + 16}|4} = {f:9,25 − x|5} ⇔ 5{c:x² + 16} = 37 − 4x."),
        ("Bình phương hai vế", "Bình phương: 25(x² + 16) = 1369 − 296x + 16x²"),
        ("tương đương chín", "⇔ 9x² + 296x − 969 = 0 ⇔ x = 3 hoặc x = −{f:323|9} (loại vì x > 0)."),
        ("Thử lại", "Thử lại x = 3: {f:5|4} = {f:6,25|5} (đúng)."),
        ("Vậy hai người", "Vậy hai người gặp nhau tại điểm cách bến Bính {g:3 km}, sau {g:1,25 giờ}.")]), 19)
    return ev


# ---------- Phần 2 ----------
def bang_bai(so, ten, mau, hang, gy, cao):
    ev = [(0, "Bài tập", khung(so, H3, ten, mau))]
    ev += bang_giai(0, (40, 94, [290, 340, 251]), ["Phương trình", "Bình phương, thu gọn", "Thử lại và kết luận"],
                    hang, 1, 19, mau, cao)
    ev.append((0, "Gợi ý", dat(khoi(GY + gy, 19, 1170), 56, 634)))
    return ev


def s9():
    de = ["a) {c:3x² − 4x − 1} = {c:2x² − 4x + 3}", "b) {c:x² + 2x − 3} = {c:−2x² + 5}",
          "c) {c:2x² + 3x − 3} = {c:−x² − x + 1}", "d) {c:−x² + 5x − 4} = {c:−2x² + 4x + 2}"]
    giai = [("{r:x² = 4, x = 2 hoặc x = −2}", "{r:Đều thoả mãn: S = {−2; 2}}"),
            ("{r:3x² + 2x − 8 = 0, x = {f:4|3} hoặc x = −2}", "{r:x = −2 loại: S = {{f:4|3}}}"),
            ("{r:3x² + 4x − 4 = 0, x = {f:2|3} hoặc x = −2}", "{r:Đều loại: phương trình vô nghiệm}"),
            ("{r:x² + x − 6 = 0, x = 2 hoặc x = −3}", "{r:x = −3 loại: S = {2}}")]
    cum = [("a, căn", "Câu a"), ("b, căn", "Câu b"), ("c, căn", "Câu c"), ("d, căn", "Câu d")]
    return bang_bai(9, "Bài tập 6.20 (SGK trang 27)", XANH,
                    [(c, g, [d, *v]) for (c, g), d, v in zip(cum, de, giai)],
                    "bình phương hai vế, giải, rồi thử lại từng giá trị vào biểu thức dưới dấu căn.", 98)


def s10():
    de = ["a) {c:6x² + 13x + 13} = 2x + 4", "b) {c:2x² + 5x + 3} = −3 − x",
          "c) {c:3x² − 17x + 23} = x − 3", "d) {c:−x² + 2x + 4} = x − 2"]
    giai = [("2x² − 3x − 3 = 0, x = {f:3 ± {c:33}|4}", "Đều thoả mãn: S = {{f:3 − {c:33}|4}; {f:3 + {c:33}|4}}"),
            ("x² − x − 6 = 0, x = 3 hoặc x = −2", "Vế phải âm, đều loại: vô nghiệm"),
            ("2x² − 11x + 14 = 0, x = 2 hoặc x = {f:7|2}", "x = 2 loại: S = {{f:7|2}}"),
            ("2x² − 6x = 0, x = 0 hoặc x = 3", "x = 0 loại: S = {3}")]
    cum = [("a, căn", "Câu a"), ("b, căn", "Câu b"), ("c, căn", "Câu c"), ("d, căn", "Câu d")]
    return bang_bai(10, "Bài tập 6.21 (SGK trang 27)", NGOC,
                    [(c, g, [d, *["{r:%s}" % x for x in v]]) for (c, g), d, v in zip(cum, de, giai)],
                    "bình phương hai vế, khi thử lại thì loại ngay giá trị làm vế phải âm.", 98)


def s11():
    ev = [(0, "Bài tập", khung(11, H3, "Bài tập 6.22 (SGK trang 27)", XANH))]
    ev.append(hinh_o(0, "Tứ giác", "h11", (40, 94, 300, 407)))
    ev += the((350, 94, 571, 150), "ĐỀ BÀI", XANH, muc(0, [
        ("Tứ giác", "Tứ giác ABCD có AB ⊥ CD; AB = 2; BC = 13; CD = 8; DA = 5. Gọi H là giao điểm của AB và CD, đặt x = AH. Lập phương trình tính x, từ đó tính diện tích ABCD."),
        ("Gợi ý", GY + "tính HD, HC theo x bằng định lí Pythagore, rồi dùng CD = 8.")]), 20)
    ev += the((350, 252, 571, 249), "LỜI GIẢI", LUC, muc(1, [
        ("H D bằng", "• HD = {c:25 − x²}; HC = {c:169 − (x + 2)²} và HC = HD + 8."),
        ("Ta có", "• {c:169 − (x + 2)²} = {c:25 − x²} + 8. Thu gọn: 4{c:25 − x²} = 19 − x."),
        ("Bình phương tiếp", "• 17x² − 38x − 39 = 0 ⇔ x = 3 hoặc x = −{f:13|17} (loại)."),
        (("H D bằng bốn", 0), "• HD = 4, HC = 12, HB = 5."),
        ("Diện tích", "• S{_:ABCD} = S{_:HBC} − S{_:HAD} = {f:1|2} · 5 · 12 − {f:1|2} · 3 · 4 = {g:24}.")]), 20)
    return ev


def s12():
    ev = [(0, "Bài tập", khung(12, H4, "Bài tập 6.23. Điểm hẹn của Hùng và Minh", CAM))]
    ev.append(hinh_o(0, "Minh đứng", "h12_de", (40, 94, 300, 407)))
    ev += the((350, 94, 571, 180), "ĐỀ BÀI", CAM, muc(0, [
        ("Minh đứng", "Minh đứng tại A cách lề đường 50 m. Khi thấy Hùng đạp xe đến B, cách mình 200 m, Minh bắt đầu đi bộ ra lề đường. Vận tốc của Minh là 5 km/h, của Hùng là 15 km/h. Xác định vị trí C trên lề đường để hai bạn gặp nhau mà không bạn nào phải chờ (làm tròn đến hàng phần mười)."),
        ("Gợi ý", GY + "kẻ AH vuông góc với lề đường, đặt CH = x, cho hai thời gian bằng nhau.")]), 19)
    ev += the((350, 282, 571, 219), "LỜI GIẢI", LUC, muc(1, [
        ("B H bằng", "• BH = {c:200² − 50²} = 50{c:15} ≈ 193,65 (m). Đặt CH = x (m)."),
        ("Thời gian", "• {f:{c:x² + 2500}|5} = {f:50{c:15} − x|15} ⇔ 3{c:x² + 2500} = 50{c:15} − x."),
        ("Bình phương, thu gọn", "• 8x² + 100{c:15}x − 15\u00a0000 = 0 ⇔ x ≈ 25,4 (loại nghiệm âm)."),
        ("Vậy", "Vậy C cách H khoảng {g:25,4 m} (về phía B).")]), 19)
    ev.append(hinh_o(1, "B H bằng", "h12", (40, 94, 300, 407)))
    return ev


def s13():
    return [(0, "Trắc nghiệm", khung(13, "TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))] + trac_nghiem([
        ("Nghiệm của phương trình {c:x + 2} = x là", "bình phương hai vế hoặc thử trực tiếp, xét dấu vế phải.",
         ["x = −1", "x = 2", "x = −1 và x = 2", "vô nghiệm"], 1,
         "x² − x − 2 = 0 có x = −1 (loại vì vế phải âm) và x = 2 (thoả mãn).", "Câu một", "Chọn B"),
        ("Số nghiệm của phương trình {c:x² − 4} = −1 là", "so sánh dấu của hai vế.",
         ["0", "1", "2", "4"], 0,
         "Vế trái không âm, vế phải âm nên phương trình vô nghiệm.", "Câu hai", "Chọn A")])


def s14():
    ev = [(0, "Sơ đồ", khung(14, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("PHƯƠNG TRÌNH CHỨA CĂN BẬC HAI", [
        ("Dạng hai vế", "HAI VẾ CHỨA CĂN", XANH, [HAI_VE]),
        ("Dạng một vế", "MỘT VẾ CHỨA CĂN", NGOC, [MOT_VE, "Loại ngay giá trị làm vế phải âm."]),
        ("Các bước", "CÁC BƯỚC GIẢI", CAM, ["Bình phương hai vế.", "Giải phương trình nhận được.", "{o:Thử lại}, kết luận."])],
        "Sơ đồ")


def s15():
    return trang_ket([("Một, nắm", "{b:1.} Nắm vững hai dạng phương trình và các bước giải."),
                      ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 6.20 đến 6.23 (SGK trang 27)."),
                      ("Ba, ôn", "{b:3.} Ôn lại toàn bộ chương VI, chuẩn bị bài tập cuối chương."),
                      ("Chuẩn bị bài sau", "{o:Chuẩn bị bài sau:} Ôn tập chương 6.")])


class QuyVe1(BaiGiang):
    slide = [s1, s2, s3a, s3b, s4a, s4b, s5a, s5b, s6a, s6b, s7, s8]
    so_doan = [1, 2, 2, 1, 2, 2, 2, 1, 2, 2, 1, 2]
    loi_doc, giong = "loi_doc_quy_ve_p1_toan10.md", "giong_quy_ve_p1"
    ket, hieu_ung = False, True
    chu_chay = True


class QuyVe2(BaiGiang):
    slide = [s9, s10, s11, s12, s13, s14, s15]
    so_doan = [2, 2, 2, 2, 4, 1, 1]
    loi_doc, giong = "loi_doc_quy_ve_p2_toan10.md", "giong_quy_ve_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 9
    chu_chay = True
