"""Bài 14 Các số đặc trưng đo xu thế trung tâm (Toán 10 KNTT), theo 19 slide PowerPoint, chia hai video."""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 14: Số đặc trưng đo xu thế trung tâm",
        chan="Bài giảng điện tử Toán 10  •  Chương V: Các số đặc trưng của mẫu số liệu không ghép nhóm",
        so_trang=19, hinh="hinh_xu_the")

# n, m là biến như PPT; tên lớp A, B, số chương V, VFF, IQ là chữ thường, không in nghiêng
khung_ppt._BIEN = re.compile(khung_ppt._BIEN.pattern.replace("|[abcd", "|n|m|[abcd"))
_nghieng = khung_ppt.khoang_nghieng
khung_ppt.khoang_nghieng = lambda s: [(a, b) for a, b in _nghieng(s) if s[a:b] not in ("A", "B", "V", "VFF", "IQ")]

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"
X = "{~:x}"
Q1, Q2, Q3 = "Q{_:1}", "Q{_:2}", "Q{_:3}"


def nb(s):
    """Số hàng nghìn không bị ngắt dòng."""
    return re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "\u00a0", s)


def muc(d, ds):
    return [(d, c, nb(s)) for c, s in ds]


def luoi(o, hang, mau):
    """Lưới số không có dòng tiêu đề (ô o tính bằng pt)."""
    x, y, w, h = pt(*o)
    g = VGroup()
    for i, dong in enumerate(hang):
        for j, v in enumerate(dong):
            cw, ch = w / len(dong), h / len(hang)
            g.add(hop(x + j * cw, y + i * ch, cw, ch, mau, WHITE, 1, 1.5),
                  chu(str(v), x + (j + 0.5) * cw, y + (i + 0.5) * ch, 19))
    return g


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG V: CÁC SỐ ĐẶC TRƯNG CỦA MẪU SỐ LIỆU KHÔNG GHÉP NHÓM", "BÀI 14 – PHẦN 1",
                     "CÁC SỐ ĐẶC TRƯNG ĐO\nXU THẾ TRUNG TÂM", "Nguồn: SGK Toán 10 Tập 1, trang 78 – 83",
                     ["Tính số trung bình, trung vị, tứ phân vị, mốt.",
                      "Giải thích ý nghĩa của các số đặc trưng.",
                      "Chọn số đặc trưng phù hợp với mẫu số liệu.", "Rút ra kết luận từ số liệu thực tiễn."],
                     "h1", "chương năm", "bài mười bốn",
                     cum_muc_tieu=["tính được số trung bình", "giải thích được", "chọn được", "rút ra được"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Phương pháp học nào hiệu quả hơn?", XANH))]
    for x, ten, mau in ((40, "LỚP A", XANH), (309, "LỚP B", NGOC)):
        ev += the((x, 94, 256, 100), ten, mau, [(0, "điểm khảo sát của hai mươi lăm",
                                                "Điểm khảo sát của 25 học sinh:")], 19)
    ev.append((0, "Lớp A: hai", luoi((40, 206, 256, 200), [[2, 7, 6, 3, 9], [8, 6, 7, 9, 2], [5, 7, 5, 9, 8],
                                                           [8, 7, 4, 3, 5], [5, 4, 5, 7, 7]], XANH)))
    ev.append((0, "Lớp B: sáu", luoi((309, 206, 256, 200), [[6, 7, 6, 4, 7], [9, 3, 8, 7, 5], [5, 6, 8, 7, 4],
                                                            [5, 3, 10, 7, 9], [6, 7, 6, 7, 5]], NGOC)))
    ev += the((578, 94, 342, 209), "TÌNH HUỐNG", CAM, [(0, "Hai phương pháp",
        "Hai phương pháp học tiếng Anh khác nhau được áp dụng cho hai lớp A và B có trình độ tương đương. "
        "Sau hai tháng, điểm khảo sát được cho như hình.")], 20)
    ev += the((578, 316, 342, 185), "CÂU HỎI", TIM, [
        (0, "Câu hỏi", "Quan sát hai mẫu số liệu, có thể đánh giá được phương pháp nào hiệu quả hơn không?"),
        (0, "Gợi ý", GY + "nhìn từng con số có so sánh được cả lớp không?"),
        (1, "Đáp án", "Cần tính các {t:số đặc trưng} rồi so sánh.")], 20)
    return ev


def s3():
    ev = [(0, "Một, số", khung(3, H2, "1. Số trung bình", NGOC))]
    ev += the((40, 94, 434, 210), "HĐ1. HĐ2", XANH, muc(0, [
        ("Tính trung bình", "Tính trung bình cộng điểm khảo sát của mỗi lớp và cho biết phương pháp nào hiệu quả hơn."),
        ("Gợi ý", GY + "cộng điểm cả lớp rồi chia số học sinh.")]) + muc(1, [
        ("Lớp A", "• Lớp A: {f:148|25} = 5,92."),
        ("Lớp B", "• Lớp B: {f:157|25} = 6,28."),
        ("Dựa trên", "Phương pháp của {b:lớp B} hiệu quả hơn.")]), 18)
    ev += the((486, 94, 434, 210), "SỐ TRUNG BÌNH", NGOC, muc(2, [
        ("Số trung bình", f"{{n:Số trung bình}} (số trung bình cộng) của mẫu số liệu x{{_:1}}, x{{_:2}}, ..., x{{_:n}}, kí hiệu là {X}:"),
        ("x ngang bằng", f"{X} = {{f:x{{_:1}} + x{{_:2}} + ... + x{{_:n}}|n}}")]), 20)
    ev += the((40, 312, 881, 100), "DẠNG BẢNG TẦN SỐ", CAM, muc(3, [
        ("x ngang bằng", f"{X} = {{f:m{{_:1}}x{{_:1}} + m{{_:2}}x{{_:2}} + ... + m{{_:k}}x{{_:k}}|n}}"),
        ("Trong đó", "trong đó m{_:k} là tần số của giá trị x{_:k} và n = m{_:1} + m{_:2} + ... + m{_:k}.")]), 18)
    ev += the((40, 420, 881, 81), "Ý NGHĨA", TIM, muc(4, [
        ("Số trung bình", "Số trung bình là giá trị trung bình cộng của các số trong mẫu số liệu, nó cho biết vị trí trung tâm của mẫu số liệu và có thể dùng để đại diện cho mẫu số liệu.")]), 17)
    return ev


def s4():
    ev = [(0, "Ví dụ một", khung(4, H2, "Ví dụ 1 và Luyện tập 1", NGOC))]
    for d, x, ten, mau, cum, de, gy in (
            (0, 40, "VÍ DỤ 1", XANH, "Số cuốn sách",
             "Số cuốn sách mỗi bạn trong lớp đã đọc trong năm 2021 được cho trong bảng. Trung bình mỗi bạn đọc bao nhiêu cuốn?",
             "dùng công thức dạng bảng tần số."),
            (2, 486, "LUYỆN TẬP 1", NGOC, "Thời gian chạy",
             "Thời gian chạy cự li 100 m của các bạn trong lớp (giây) được cho trong bảng. Tính thời gian chạy trung bình.",
             "tìm tổng số bạn trước.")):
        ev += the((x, 94, 434, 158), ten, mau, muc(d, [(cum, de), ("Gợi ý", GY + gy)]), 20)
    for d, x, mau, cum, dau, hang, w in (
            (0, 40, XANH, "Số sách:", ["Số sách", 1, 2, 3, 4, 5], ["Số bạn", 3, 5, 15, 10, 7], [134] + [60] * 5),
            (2, 486, NGOC, "Thời gian: mười hai", ["Thời gian", 12, 13, 14, 15, 16], ["Số bạn", 5, 7, 10, 8, 6], [134] + [60] * 5)):
        tieu, ds = bang(*pt(x, 260), pt(*w), [str(v) for v in dau], [[str(v) for v in hang]], 19, None, mau)
        ev.append((d, cum, VGroup(tieu, *[VGroup(*c) for c in ds[0]])))
    ev += the((40, 340, 434, 161), "LỜI GIẢI", LUC, muc(1, [
        ("Số bạn", "Số bạn: n = 3 + 5 + 15 + 10 + 7 = 40."),
        ("x ngang", f"{X} = {{f:3·1 + 5·2 + 15·3 + 10·4 + 7·5|40}} = 3,325 (cuốn).")]), 20)
    ev += the((486, 340, 434, 161), "LỜI GIẢI", LUC, muc(3, [
        ("n bằng", "n = 5 + 7 + 10 + 8 + 6 = 36."),
        ("x ngang", f"{X} = {{f:5·12 + 7·13 + 10·14 + 8·15 + 6·16|36}}"),
        ("bằng năm trăm", "= {f:507|36} ≈ 14,08 (giây).")]), 20)
    return ev


def s5a():
    ev = [(0, "Trung vị", khung(5, H2, "Trung vị", NGOC))]
    ev += the((40, 94, 881, 228), "HĐ3", XANH, muc(0, [
        ("Một công ty", "Một công ty nhỏ gồm 1 giám đốc và 5 nhân viên. Thu nhập mỗi tháng của giám đốc là 20 triệu đồng, của mỗi nhân viên là 4 triệu đồng."),
        ("Câu a", "a) Tính thu nhập trung bình của các thành viên trong công ty."),
        ("Câu b", "b) Thu nhập trung bình có phản ánh đúng thu nhập của nhân viên công ty không?"),
        ("Gợi ý", GY + "tính số trung bình của sáu người, rồi so với 4 triệu đồng.")]), 22)
    ev += the((40, 334, 881, 167), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) Thu nhập trung bình: {f:20 + 5·4|6} ≈ 6,67 (triệu đồng)."),
        ("Câu b", "b) Số này {b:không} phản ánh đúng thu nhập của nhân viên, vì 20 là giá trị {b:bất thường}.")]), 22)
    return ev


def s5b():
    ev = [(0, "Cách tìm", khung(5, H2, "Trung vị", NGOC))]
    ev += the((40, 94, 881, 180), "CÁCH TÌM TRUNG VỊ", NGOC, muc(0, [
        ("Sắp xếp", "• Sắp xếp các giá trị theo thứ tự {n:không giảm}."),
        ("Nếu số giá trị là số lẻ", "• Nếu số giá trị là {n:số lẻ} thì giá trị chính giữa là trung vị."),
        ("Nếu số giá trị là số chẵn", "• Nếu số giá trị là {n:số chẵn} thì trung vị là trung bình cộng của hai giá trị chính giữa.")]), 21)
    ev += the((486, 286, 434, 125), "VÍ DỤ 2", XANH, muc(1, [
        ("Tìm trung vị", "Tìm trung vị của mẫu số liệu về lương trong HĐ3."),
        ("Gợi ý", GY + "sắp xếp rồi nhìn vào giữa dãy.")]) + muc(2, [
        ("Hai giá trị", "Hai giá trị chính giữa cùng bằng 4 nên trung vị bằng {b:4} (triệu đồng).")]), 19)
    ev.append(hinh_o(2, "Dãy đã", "h5", (40, 286, 434, 125)))
    ev += the((40, 420, 881, 81), "Ý NGHĨA", TIM, muc(3, [
        ("Trung vị chia", "Trung vị chia đôi mẫu số liệu đã sắp xếp. Trung vị {t:không bị ảnh hưởng} bởi giá trị bất thường, trong khi số trung bình bị ảnh hưởng.")]), 17)
    return ev


def s6():
    ev = [(0, "Luyện tập hai", khung(6, H3, "Luyện tập 2. Chiều dài của cá voi", LUC))]
    ev += the((40, 94, 881, 134), "ĐỀ BÀI", XANH, muc(0, [
        ("Chiều dài", "Chiều dài (đơn vị feet) của 7 con cá voi trưởng thành được cho như sau: 48; 53; 51; 31; 53; 112; 52."),
        ("Tìm số trung bình", "Tìm số trung bình và trung vị. Trong hai số đó, số nào phù hợp hơn để đại diện cho chiều dài của 7 con cá voi trưởng thành này?"),
        ("Gợi ý", GY + "sắp xếp dãy số, để ý giá trị khác hẳn.")]), 19)
    ev.append(hinh_o(1, "Sắp xếp", "h6", (40, 236, 881, 125)))
    ev += the((40, 370, 881, 131), "LỜI GIẢI", LUC, muc(1, [
        ("Số trung bình", f"• Số trung bình: {X} = {{f:400|7}} ≈ 57,14 (feet)."),
        ("Sắp xếp", "• Sắp xếp lại, n = 7 là số lẻ nên trung vị là giá trị thứ tư: {g:52} (feet)."),
        ("Có giá trị", "• Có giá trị bất thường (112) nên {g:trung vị} phù hợp hơn.")]), 19)
    return ev


def s7():
    ev = [(0, "Hai, tứ phân vị", khung(7, H2, "2. Tứ phân vị", NGOC))]
    ev += the((40, 94, 881, 162), "HĐ4", XANH, muc(0, [
        ("Điểm của", "Điểm của 12 thí sinh cao nhất: 58; 74; 92; 81; 97; 88; 75; 69; 87; 69; 75; 77. Ban tổ chức trao các giải Nhất, Nhì, Ba, Tư, mỗi giải cho 25% số thí sinh. Xác định các ngưỡng điểm."),
        ("Gợi ý", GY + "sắp xếp rồi chia thành bốn nhóm bằng nhau.")]) + muc(1, [
        ("Các ngưỡng", "{b:Trả lời.} Các ngưỡng: 71,5; 76; 87,5 (trung bình cộng của hai điểm liền kề giữa các nhóm).")]), 19)
    ev.append(hinh_o(1, "Mỗi nhóm", "h7", (40, 262, 881, 104)))
    ev += the((40, 372, 881, 129), "CÁCH TÌM CÁC TỨ PHÂN VỊ", NGOC, muc(2, [
        ("Sắp xếp", f"• Sắp xếp mẫu số liệu theo thứ tự không giảm. Tìm trung vị, giá trị này là {Q2}."),
        ("nửa số liệu bên trái", f"• Tìm trung vị của nửa số liệu bên trái {Q2} (không bao gồm {Q2} nếu n lẻ), giá trị này là {Q1}."),
        ("nửa số liệu bên phải", f"• Tìm trung vị của nửa số liệu bên phải {Q2} (không bao gồm {Q2} nếu n lẻ), giá trị này là {Q3}.")]), 19)
    return ev


def s8():
    ev = [(0, "Ý nghĩa của", khung(8, H2, "Ý nghĩa của các tứ phân vị", NGOC))]
    ev.append(hinh_o(0, "Ý nghĩa của", "h8", (40, 94, 881, 152)))
    ev += the((40, 254, 434, 135), "Ý NGHĨA", TIM, muc(0, [
        ("Các điểm", f"Các điểm {Q1}, {Q2}, {Q3} chia mẫu số liệu đã sắp xếp theo thứ tự từ nhỏ đến lớn thành {{t:bốn phần}}, mỗi phần đều chứa {{t:25%}} giá trị.")]), 19)
    ev += the((486, 254, 434, 135), "TÊN GỌI", CAM, muc(1, [
        ("Q một là", f"• {Q1}: tứ phân vị thứ nhất hay tứ phân vị dưới."),
        ("Q hai là", f"• {Q2}: trung vị."),
        ("Q ba là", f"• {Q3}: tứ phân vị thứ ba hay tứ phân vị trên.")]), 18)
    ev += the((40, 396, 881, 105), "CÂU HỎI NHANH", XANH, muc(2, [
        ("Có bao nhiêu", f"Có bao nhiêu phần trăm giá trị của mẫu số liệu nằm giữa {Q1} và {Q3}?"),
        ("Gợi ý", GY + f"giữa {Q1} và {Q3} có mấy phần?")]) + muc(3, [
        ("Khoảng", "Khoảng {b:50%} giá trị.")]), 18)
    return ev


def s9():
    ev = [(0, "Ví dụ ba", khung(9, H2, "Ví dụ 3. Hàm lượng Natri trong ngũ cốc", NGOC))]
    ev += the((40, 94, 881, 126), "ĐỀ BÀI", XANH, muc(0, [
        ("Hàm lượng", "Hàm lượng Natri (mg) trong 100 g một số loại ngũ cốc: 0; 340; 70; 140; 200; 180; 210; 150; 100; 130; 140; 180; 190; 160; 290; 50; 220; 180; 200; 210. Tìm các tứ phân vị."),
        ("Gợi ý", GY + f"sắp xếp, tìm {Q2} trước rồi tìm trung vị mỗi nửa.")]), 19)
    ev.append(hinh_o(1, "Lời giải", "h9a", (40, 226, 881, 76)))
    ev += the((40, 308, 376, 193), "LỜI GIẢI", LUC, muc(1, [
        ("n bằng", f"• n = 20 chẵn: {Q2} = (180 + 180):2 = 180."),
        ("Nửa bên trái", f"• Nửa bên trái: {Q1} = (130 + 140):2 = 135."),
        ("Nửa bên phải", f"• Nửa bên phải: {Q3} = (200 + 210):2 = 205.")]), 20)
    ev.append(hinh_o(2, "Thông tin", "h9b", (429, 308, 492, 81)))
    ev += the((429, 395, 492, 106), "THÔNG TIN", CAM, muc(2, [
        ("Q hai trừ", f"{Q2} − {Q1} = 45, {Q3} − {Q2} = 25: số liệu tập trung mật độ cao ở bên phải {Q2}, thấp ở bên trái {Q2}.")]), 19)
    return ev


def s10():
    ev = [(0, "Luyện tập ba", khung(10, H3, "Luyện tập 3. Số lần học tiếng Anh trên Internet", LUC))]
    ev += the((40, 94, 881, 115), "ĐỀ BÀI", XANH, muc(0, [
        ("Bảng sau", "Bảng sau cho biết số lần học tiếng Anh trên Internet trong một tuần của một số học sinh lớp 10. Tìm các tứ phân vị cho mẫu số liệu này."),
        ("Gợi ý", GY + "cộng dồn số học sinh để biết giá trị ở mỗi vị trí.")]), 19)
    tieu, ds = bang(*pt(40, 217), pt(185, *[116] * 6), ["Số lần", "0", "1", "2", "3", "4", "5"],
                    [["Số học sinh", "2", "4", "6", "12", "8", "3"],
                     ["Cộng dồn"] + ["{r:%d}" % v for v in (2, 6, 12, 24, 32, 35)]], 20, 40, NGOC)
    ev.append((0, "Số lần:", VGroup(tieu, *[VGroup(*c) for c in ds[0]],
                                    VGroup(*ds[1][0]), *[c[0] for c in ds[1][1:]])))
    ev.append((1, "Lời giải", VGroup(*[c[1] for c in ds[1][1:]])))
    ev += the((40, 345, 881, 156), "LỜI GIẢI", LUC, muc(1, [
        ("n bằng", f"• n = 2 + 4 + 6 + 12 + 8 + 3 = 35 là số lẻ. Trung vị là giá trị thứ 18: {Q2} = 3."),
        ("Nửa bên trái", f"• Nửa bên trái gồm 17 giá trị, {Q1} là giá trị thứ 9: {Q1} = 2."),
        ("Nửa bên phải", f"• Nửa bên phải gồm 17 giá trị, {Q3} là giá trị thứ 18 + 9 = 27: {Q3} = 4.")]), 21)
    return ev


# ---------- Phần 2 ----------
def s11():
    ev = [(0, "Ba, mốt", khung(11, H2, "3. Mốt", NGOC))]
    ev += the((40, 94, 550, 275), "HĐ5", XANH, muc(0, [
        ("Một cửa hàng", "Một cửa hàng thống kê cỡ giày của 15 khách hàng nam: 38; 39; 39; 38; 40; 41; 39; 39; 38; 39; 39; 39; 40; 39; 39."),
        ("Câu a", "a) Tính cỡ giày trung bình. Số này có ý nghĩa gì với cửa hàng không?"),
        ("Câu b", "b) Nên nhập cỡ giày nào nhiều nhất?"),
        ("Gợi ý", GY + "đếm số lần xuất hiện của mỗi cỡ.")]) + muc(1, [
        ("Câu a", f"a) {X} ≈ 39,07. Không có cỡ giày này nên số trung bình {{b:ít ý nghĩa}} với cửa hàng."),
        ("Câu b", "b) Nên nhập cỡ {b:39} nhiều nhất.")]), 19)
    ev.append(hinh_o(1, "Lời giải", "h11", (602, 94, 318, 275)))
    ev += the((40, 379, 434, 122), "ĐỊNH NGHĨA", NGOC, muc(2, [
        ("Mốt của", "{n:Mốt} của mẫu số liệu là giá trị xuất hiện với {n:tần số lớn nhất}.")]), 20)
    ev += the((486, 379, 434, 122), "Ý NGHĨA", TIM, muc(3, [
        ("Có thể dùng", "Có thể dùng mốt để đo xu thế trung tâm của mẫu số liệu khi mẫu số liệu có nhiều giá trị trùng nhau.")]), 20)
    return ev


def s12():
    ev = [(0, "Ví dụ bốn", khung(12, H2, "Ví dụ 4 và nhận xét về mốt", NGOC))]
    ev += the((40, 94, 434, 170), "VÍ DỤ 4", XANH, muc(0, [
        ("Thời gian", "Thời gian truy cập Internet (giờ) trong một ngày của một số học sinh lớp 10: 0; 0; 1; 1; 1; 3; 4; 4; 5; 6. Tìm mốt."),
        ("Gợi ý", GY + "giá trị nào lặp lại nhiều nhất?")]) + muc(1, [
        ("Số học sinh", "Số học sinh truy cập 1 giờ mỗi ngày là lớn nhất (3 học sinh) nên mốt là {b:1}.")]), 18)
    ev += the((486, 94, 434, 170), "NHẬN XÉT", CAM, muc(2, [
        ("Mốt có thể", "• Mốt có thể {o:không duy nhất}. Mẫu 8; 7; 10; 9; 7; 5; 7; 8; 8 có hai mốt là 7 và 8."),
        ("Khi các giá trị", "• Khi các giá trị xuất hiện với tần số như nhau thì mẫu số liệu {o:không có mốt}.")]), 18)
    ev += the((40, 272, 881, 88), "MỐT CỦA DỮ LIỆU ĐỊNH TÍNH", NGOC, muc(3, [
        ("Báo Tuổi trẻ", "Báo Tuổi trẻ thăm dò: “VFF nên chọn huấn luyện viên ngoại hay nội dẫn dắt đội tuyển bóng đá nam Việt Nam?” (21 giờ ngày 27-4-2021).")]), 18)
    tieu, ds = bang(*pt(40, 368), pt(221, 250, 260, 150),
                    ["Lựa chọn", "Huấn luyện viên nội", "Huấn luyện viên ngoại", "Ý kiến khác"],
                    [["Số lượt bình chọn", nb("1 897"), nb("3 781"), "747"]], 18, None, NGOC)
    ev.append((3, "Số liệu lúc", VGroup(tieu, *[VGroup(*c) for c in ds[0]])))
    ev += the((40, 432, 881, 69), "KẾT LUẬN", LUC, muc(4, [
        ("Lựa chọn", "Lựa chọn {g:“huấn luyện viên ngoại”} có nhiều người bình chọn nhất, được gọi là mốt.")]), 18)
    return ev


def s13():
    ev = [(0, "Vận dụng", khung(13, H4, "Vận dụng. So sánh hai phương pháp học tập", CAM))]
    ev += the((40, 94, 881, 101), "ĐỀ BÀI", XANH, muc(0, [
        ("Dựa vào", "Dựa vào điểm khảo sát của lớp A và lớp B, hãy tính số trung bình, các tứ phân vị, mốt của mỗi lớp, rồi cho biết phương pháp nào hiệu quả hơn."),
        ("Gợi ý", GY + "đếm số chấm ở mỗi mức điểm.")]), 19)
    ev.append(hinh_o(0, "biểu diễn", "h13a", (40, 199, 434, 112)))
    ev.append(hinh_o(0, "biểu diễn", "h13b", (486, 199, 434, 112)))
    tieu, ds = bang(*pt(40, 315), pt(125, 189, 126, 189, 126, 126),
                    ["Lớp", "Số trung bình", Q1, f"Trung vị {Q2}", Q3, "Mốt"],
                    [["Lớp A"] + ["{r:%s}" % v for v in ("5,92", "4,5", "6", "7,5", "7")],
                     ["Lớp B"] + ["{r:%s}" % v for v in ("6,28", "5", "6", "7", "7")]], 18, None, XANH)
    ev.append((0, "biểu diễn", VGroup(tieu, *[VGroup(*d[0]) for d in ds], *[c[0] for d in ds for c in d[1:]])))
    ev.append((1, "Lớp A", VGroup(*[c[1] for c in ds[0][1:]])))
    ev.append((1, "Lớp B", VGroup(*[c[1] for c in ds[1][1:]])))
    ev += the((40, 409, 881, 92), "NHẬN XÉT", LUC, muc(2, [
        ("Trung vị và mốt", "• Trung vị và mốt của hai lớp bằng nhau; số trung bình của lớp B cao hơn lớp A."),
        ("Căn cứ", "• Căn cứ vào số trung bình, phương pháp học tập của lớp B {g:hiệu quả hơn} (chênh lệch không lớn).")]), 18)
    return ev


def s14():
    ev = [(0, "Bài tập năm chấm bảy", khung(14, H3, "Bài tập 5.7 (SGK trang 82)", XANH))]
    ev += the((40, 94, 881, 205), "ĐỀ BÀI", XANH, muc(0, [
        ("Tìm số trung bình", "Tìm số trung bình, trung vị, mốt và tứ phân vị của mỗi mẫu số liệu:"),
        ("Câu a", "a) Số điểm năm vận động viên bóng rổ ghi được: 9; 8; 15; 8; 20."),
        ("Câu b", "b) Giá của một số loại giày (nghìn đồng): 350; 300; 650; 300; 450; 500; 300; 250."),
        ("Câu c", "c) Số kênh được chiếu của một số hãng truyền hình cáp: 36; 38; 33; 34; 32; 30; 34; 35."),
        ("Gợi ý", GY + "sắp xếp mỗi mẫu theo thứ tự không giảm.")]), 20)
    ev += bang_giai(0, (40, 307, [401, 120, 90, 90, 90, 90]),
                    ["Mẫu (đã sắp xếp)", "Trung bình", Q1, Q2, Q3, "Mốt"],
                    [("Gợi ý", "Câu a", ["a) 8; 8; 9; 15; 20"] + ["{r:%s}" % v for v in ("12", "8", "9", "17,5", "8")]),
                     ("Gợi ý", "Câu b", ["b) 250; 300; 300; 300; 350; 450; 500; 650"]
                      + ["{r:%s}" % v for v in ("387,5", "300", "325", "475", "300")]),
                     ("Gợi ý", "Câu c", ["c) 30; 32; 33; 34; 34; 35; 36; 38"]
                      + ["{r:%s}" % v for v in ("34", "32,5", "34", "35,5", "34")])],
                    0, 19, XANH, 44)
    return ev


def s15():
    ev = [(0, "Bài tập năm chấm tám", khung(15, H3, "Bài tập 5.8 (SGK trang 82)", XANH))]
    ev += the((40, 94, 881, 108), "ĐỀ BÀI", XANH, muc(0, [
        ("Chọn số", "Chọn số đặc trưng đo xu thế trung tâm của mỗi mẫu số liệu. Giải thích và tính giá trị của số đặc trưng đó."),
        ("Gợi ý", GY + "xem mẫu có giá trị bất thường hay chênh lệch quá lớn không.")]), 19)
    ev += bang_giai(0, (40, 210, [396, 323, 162]), ["Mẫu số liệu", "Số đặc trưng phù hợp", "Giá trị"],
                    [("Câu a", "Câu a", ["a) Số mặt trăng đã biết của 8 hành tinh: 0; 0; 1; 2; 63; 34; 27; 13",
                                         "{r:Trung vị, vì số liệu chênh lệch rất lớn (63 so với 0)}", "{r:(2 + 13):2 = 7,5}"]),
                     ("Câu b", "Câu b", ["b) Số đường chuyền thành công: 32; 24; 20; 14; 23",
                                         "{r:Số trung bình, vì không có giá trị bất thường}", "{r:22,6}"]),
                     ("Câu c", "Câu c", ["c) Chỉ số IQ: 60; 72; 63; 83; 68; 74; 90; 86; 74; 80",
                                         "{r:Số trung bình, vì không có giá trị bất thường}", "{r:75}"]),
                     ("Câu d", "Câu d", ["d) Các sai số trong một phép đo: 10; 15; 18; 15; 14; 13; 42; 15; 12; 14; 42",
                                         "{r:Trung vị (hoặc mốt), vì có giá trị bất thường 42}", "{r:15}"])],
                    1, 19, NGOC, 56)
    return ev


def s16():
    ev = [(0, "Bài tập năm chấm chín", khung(16, H3, "Bài tập 5.9 và 5.10 (SGK trang 83)", XANH))]
    ev += the((40, 94, 347, 407), "BÀI 5.9", XANH, muc(0, [
        ("Số học sinh giỏi", "Số học sinh giỏi Quốc gia của 10 trường: 0; 0; 4; 0; 0; 0; 10; 0; 6; 0."),
        ("Câu a", "a) Tìm số trung bình, mốt, các tứ phân vị."),
        ("Câu b", "b) Giải thích tại sao tứ phân vị thứ nhất và trung vị trùng nhau."),
        ("Gợi ý", GY + "sắp xếp và đếm số số 0.")]) + muc(1, [
        ("Câu a", f"a) {X} = 2; mốt là 0; {Q1} = 0, {Q2} = 0, {Q3} = 4."),
        ("Câu b", f"b) Có 7 trong 10 giá trị bằng 0 nên các giá trị ở vị trí của {Q1} và {Q2} đều bằng 0.")]), 20)
    ev += the((400, 94, 521, 142), "BÀI 5.10", NGOC, muc(2, [
        ("Số chỗ ngồi", "Số chỗ ngồi (gần đúng) của một số sân vận động được cho trong bảng. Số trung bình, trung vị, mốt bị ảnh hưởng thế nào nếu bỏ số liệu của sân Mỹ Đình?"),
        ("Gợi ý", GY + "tính ba số khi có và khi không có Mỹ Đình.")]), 18)
    tieu, ds = bang(*pt(400, 244), pt(104, 104, 104, 104, 105),
                    ["Cẩm Phả", "Thiên Trường", "Hàng Đẫy", "Thanh Hoá", "Mỹ Đình"],
                    [[nb(v) for v in ("20 120", "21 315", "23 405", "20 120", "37 546")]], 17, None, NGOC)
    ev.append((2, "Cẩm Phả", VGroup(tieu, *[VGroup(*c) for c in ds[0]])))
    tieu, ds = bang(*pt(400, 356), pt(152, 152, 217), ["Số đặc trưng", "Đủ 5 sân", "Bỏ Mỹ Đình"],
                    [["Số trung bình", nb("{r:24 501,2}"), nb("{r:21 240} (giảm nhiều)")],
                     ["Trung vị", nb("{r:21 315}"), nb("{r:20 717,5} (giảm ít)")],
                     ["Mốt", nb("{r:20 120}"), nb("{r:20 120} (không đổi)")]], 18, None, CAM)
    ev.append((2, "Gợi ý", VGroup(tieu, *[VGroup(*d[0]) for d in ds], *[c[0] for d in ds for c in d[1:]])))
    for cum, d in zip(("Số trung bình giảm", "Trung vị giảm", "Mốt không"), ds):
        ev.append((3, cum, VGroup(*[c[1] for c in d[1:]])))
    return ev


def s17():
    ev = [(0, "Em có biết", khung(17, "MỞ RỘNG", "Em có biết? John Graunt", CAM))]
    ev.append(hinh_o(0, "Em có biết", "h17", (40, 94, 289, 407)))
    ev += the((342, 94, 579, 407), "NGƯỜI ĐẦU TIÊN SUY LUẬN VỀ TỔNG THỂ TỪ MẪU", NGOC, muc(0, [
        ("là một nhà buôn", "• John Graunt là một nhà buôn người Anh, được xem là người đầu tiên đưa ra suy luận về tổng thể dựa trên thông tin của một phần (mẫu)."),
        ("Năm một nghìn", "• Năm 1662, ông nhận ra rằng trung bình mỗi năm trong 11 gia đình có 3 người mất. Một năm ở London có 13 000 người mất."),
        ("Ông ước lượng số hộ", "• Ông ước lượng số hộ gia đình ở London khoảng {n:48 000}."),
        ("Với giả thiết", "• Với giả thiết trung bình mỗi gia đình có 8 người, ông ước lượng dân số London khoảng {n:384 000} người.")]), 22)
    return ev


def s18():
    ev = [(0, "Sơ đồ", khung(18, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("ĐO XU THẾ TRUNG TÂM", [
        ("Số trung bình", "SỐ TRUNG BÌNH", XANH, [f"• {X} = {{f:x{{_:1}} + x{{_:2}} + ... + x{{_:n}}|n}}",
                                                  "• Bị ảnh hưởng bởi giá trị bất thường."]),
        ("Trung vị:", "TRUNG VỊ", NGOC, ["• Giá trị chính giữa của mẫu đã sắp xếp.",
                                         "• Không bị ảnh hưởng bởi giá trị bất thường."]),
        ("Tứ phân vị:", "TỨ PHÂN VỊ", CAM, [f"• {Q1}, {Q2}, {Q3} chia mẫu thành 4 phần, mỗi phần 25%."]),
        ("Mốt:", "MỐT", TIM, ["• Giá trị có tần số lớn nhất.", "• Có thể có nhiều mốt hoặc không có mốt."])],
        "Sơ đồ")


def s19():
    return trang_ket([
        ("Một, học", "{b:1.} Học thuộc cách tính số trung bình, trung vị, tứ phân vị, mốt."),
        ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 5.7 đến 5.10 (SGK trang 82, 83)."),
        ("Ba, thống", "{b:3.} Thống kê số giờ tự học mỗi ngày trong tuần của em rồi tính các số đặc trưng."),
        ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Bài 15. Các số đặc trưng đo độ phân tán.")])


class XuThe1(BaiGiang):
    slide = [s1, s2, s3, s4, s5a, s5b, s6, s7, s8, s9, s10]
    so_doan = [1, 2, 5, 4, 2, 4, 2, 3, 4, 3, 2]
    loi_doc, giong = "loi_doc_xu_the_p1_toan10.md", "giong_xu_the_p1"
    ket, hieu_ung = False, True


class XuThe2(BaiGiang):
    slide = [s11, s12, s13, s14, s15, s16, s17, s18, s19]
    so_doan = [4, 5, 3, 2, 2, 4, 1, 1, 1]
    loi_doc, giong = "loi_doc_xu_the_p2_toan10.md", "giong_xu_the_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 11
