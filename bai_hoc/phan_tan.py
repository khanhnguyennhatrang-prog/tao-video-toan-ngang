"""Bài 15 Các số đặc trưng đo độ phân tán (Toán 10 KNTT), theo 17 slide PowerPoint, chia hai video."""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 15: Số đặc trưng đo độ phân tán",
        chan="Bài giảng điện tử Toán 10  •  Chương V: Các số đặc trưng của mẫu số liệu không ghép nhóm",
        so_trang=17, hinh="hinh_phan_tan")

# n, m là biến như PPT; V (chương V), C (độ C) và tên mẫu A, B là chữ thường
khung_ppt._BIEN = re.compile(khung_ppt._BIEN.pattern.replace("|[abcd", "|n|m|s|[abcd"))
_nghieng = khung_ppt.khoang_nghieng


def _loc(s):
    return [(a, b) for a, b in _nghieng(s)
            if s[a:b] not in ("V", "C") and not (s[a:b] in ("A", "B") and re.search(r"(Mẫu|mẫu|liệu|và) $", s[:a]))]


khung_ppt.khoang_nghieng = _loc

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"
X = "{~:x}"
Q1, Q2, Q3 = "Q{_:1}", "Q{_:2}", "Q{_:3}"
DQ = "Δ{_:Q}"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


def day_so(o, so, ten):
    """Dãy số trong khung trắng, chưa đánh dấu tứ phân vị (hình gốc có đáp án hiện đè sau)."""
    x, y, w, h = pt(*o)
    g = VGroup(khung_hinh(o))
    cw = (w - 40) / len(so)
    for i, v in enumerate(so):
        g.add(hop(x + 20 + i * cw + 3, y + 20, cw - 6, 46, "#CBD5E1", "#F1F5F9", 1, 1.5),
              chu(str(v), x + 20 + (i + 0.5) * cw, y + 43, 20))
    g.add(chu(ten, x + w / 2, y + h - 22, 16, XAM))
    return g


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG V: CÁC SỐ ĐẶC TRƯNG CỦA MẪU SỐ LIỆU KHÔNG GHÉP NHÓM", "BÀI 15 – PHẦN 1",
                     "CÁC SỐ ĐẶC TRƯNG\nĐO ĐỘ PHÂN TÁN", "Nguồn: SGK Toán 10 Tập 1, trang 84 – 88",
                     ["Tính khoảng biến thiên, khoảng tứ phân vị.", "Tính phương sai, độ lệch chuẩn.",
                      "Hiểu ý nghĩa của các số đo độ phân tán.",
                      "Phát hiện giá trị bất thường bằng biểu đồ hộp."],
                     "h1", "chương năm", "bài mười lăm",
                     cum_muc_tieu=["tính được khoảng biến thiên", "tính được phương sai", "hiểu ý nghĩa",
                                   "phát hiện được"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Ai học đều hơn?", XANH))]
    mon = ["", "Toán", "Vật lí", "Hoá học", "Ngữ văn", "Lịch sử", "Địa lí", "Tin học", "Tiếng Anh"]
    tieu, ds = bang(*pt(40, 94), pt(89, *[99] * 8), mon,
                    [["An", "9,2", "8,7", "9,5", "6,8", "8,0", "8,0", "7,3", "6,5"],
                     ["Bình", "8,2", "8,1", "8,0", "7,8", "8,3", "7,9", "7,6", "8,1"]], 20, 44, XANH)
    ev.append((0, "theo thứ tự", tieu))
    for cum, d in zip(("An: chín", "Bình: tám"), ds):
        ev.append((0, cum, VGroup(*[VGroup(*c) for c in d])))
    ev.append(hinh_o(1, "Điểm trung bình", "h2", (40, 240, 434, 260)))
    ev += the((486, 240, 434, 260), "VẤN ĐỀ", CAM, muc(1, [
        ("Điểm trung bình", "Điểm trung bình môn học kì của An và Bình đều là {o:8,0}, nhưng rõ ràng Bình “học đều” hơn An."),
        ("Có thể dùng", "Có thể dùng những số đặc trưng nào để đo mức độ “học đều”?"),
        ("Để trả lời", "Ta cần các số đo {o:độ phân tán} của mẫu số liệu.")]), 22)
    return ev


def s3():
    ev = [(0, "Một, khoảng", khung(3, H2, "1. Khoảng biến thiên", NGOC))]
    ev += the((40, 94, 535, 271), "HĐ1", XANH, muc(0, [
        ("Hoạt động một", "Điểm số của hai câu lạc bộ trong 5 mùa giải Ngoại hạng Anh (2014 – 2015 đến 2018 – 2019):"),
        ("Leicester City: bốn", "• Leicester City: 41; 81; 44; 47; 52."),
        ("Everton: bốn", "• Everton: 47; 47; 61; 49; 54."),
        ("Có thể nói", "Có thể nói Everton thi đấu ổn định hơn Leicester City không? Vì sao?"),
        ("Gợi ý", GY + "xem điểm của mỗi đội trải từ số nào đến số nào.")]) + muc(1, [
        ("Đồng ý", "{b:Đồng ý.} Leicester City có điểm từ 41 đến 81; Everton chỉ từ 47 đến 61.")]), 20)
    ev.append(hinh_o(1, "Đồng ý", "h3", (588, 94, 333, 271)))
    ev += the((40, 378, 434, 122), "ĐỊNH NGHĨA", NGOC, muc(2, [
        ("Định nghĩa", "{n:Khoảng biến thiên}, kí hiệu là R, là hiệu số giữa giá trị lớn nhất và giá trị nhỏ nhất trong mẫu số liệu.")]), 20)
    ev += the((486, 378, 434, 122), "Ý NGHĨA", TIM, muc(2, [
        ("Ý nghĩa:", "Khoảng biến thiên dùng để đo độ phân tán của mẫu số liệu. Khoảng biến thiên càng lớn thì mẫu số liệu càng phân tán.")]), 20)
    return ev


def s4():
    ev = [(0, "Ví dụ một", khung(4, H2, "Ví dụ 1 và Luyện tập 1", NGOC))]
    ev += the((40, 94, 434, 200), "VÍ DỤ 1", XANH, muc(0, [
        ("Điểm kiểm tra", "Điểm kiểm tra học kì môn Toán:"),
        ("Tổ một", "• Tổ 1: 7; 8; 8; 9; 8; 8; 8."),
        ("Tổ hai", "• Tổ 2: 10; 6; 8; 9; 9; 7; 8; 7; 8."),
        ("Câu a", "a) Điểm trung bình của hai tổ có như nhau không? b) Tổ nào học đồng đều hơn?"),
        ("Gợi ý", GY + "tính số trung bình rồi khoảng biến thiên mỗi tổ.")]), 20)
    ev += the((40, 307, 434, 193), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) Điểm trung bình của hai tổ đều bằng 8."),
        ("Câu b", "b) R{_:1} = 9 − 7 = 2; R{_:2} = 10 − 6 = 4."),
        ("Do R", "Do R{_:2} > R{_:1} nên các bạn {g:Tổ 1} học đều hơn.")]), 20)
    ev += the((486, 94, 434, 200), "LUYỆN TẬP 1", NGOC, muc(2, [
        ("Chiều cao", "Chiều cao (cm) của các bạn trong tổ: 163; 159; 172; 167; 165; 168; 170; 161. Tính khoảng biến thiên."),
        ("Gợi ý", GY + "tìm bạn cao nhất và bạn thấp nhất.")]) + muc(3, [
        ("Đáp số", "R = 172 − 159 = 13 (cm).")]), 20)
    ev += the((486, 307, 434, 193), "NHẬN XÉT", CAM, muc(4, [
        ("Ưu điểm", "• Ưu điểm: đơn giản, dễ tính toán."),
        ("Hạn chế", "• Hạn chế: chỉ sử dụng giá trị lớn nhất và nhỏ nhất, bỏ qua thông tin từ tất cả các giá trị khác nên rất {o:dễ bị ảnh hưởng} bởi các giá trị bất thường.")]), 20)
    return ev


def s5():
    ev = [(0, "Khoảng tứ phân vị", khung(5, H2, "Khoảng tứ phân vị: Khám phá", NGOC))]
    ev += the((40, 94, 881, 140), "HĐ2", XANH, muc(0, [
        ("Nhiệt độ", "Nhiệt độ cao nhất trong ngày (°C) trong một tuần. Hà Nội: 23; 25; 28; 28; 32; 33; 35. Điện Biên: 16; 24; 26; 26; 26; 27; 28."),
        ("Câu a", f"a) Tính các khoảng biến thiên. b) Nhận xét ảnh hưởng của giá trị 16. c) Tính các tứ phân vị và hiệu {Q3} − {Q1}. Có thể dùng hiệu này để đo độ phân tán không?"),
        ("Gợi ý", GY + "bỏ số 16 rồi tính lại; tìm trung vị, rồi trung vị mỗi nửa.")]), 18)
    ev.append((0, "Hà Nội", day_so((40, 246, 434, 121), [23, 25, 28, 28, 32, 33, 35], "Hà Nội")))
    ev.append((0, "Điện Biên", day_so((486, 246, 434, 121), [16, 24, 26, 26, 26, 27, 28], "Điện Biên")))
    ev.append(hinh_o(1, "Câu c", "h5a", (40, 246, 434, 121)))
    ev.append(hinh_o(1, "Câu c", "h5b", (486, 246, 434, 121)))
    ev += the((40, 374, 881, 127), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) Hai khoảng biến thiên bằng nhau: 35 − 23 = 12; 28 − 16 = 12."),
        ("Câu b", "b) Giá trị 16 làm khoảng biến thiên của Điện Biên lớn lên nhiều (nếu bỏ 16 thì chỉ còn 4)."),
        ("Câu c", f"c) Hà Nội: {Q3} − {Q1} = 33 − 25 = 8. Điện Biên: {Q3} − {Q1} = 27 − 24 = 3."),
        ("Vậy", "{g:Có thể} dùng hiệu này để đo độ phân tán.")]), 18)
    return ev


def s6a():
    ev = [(0, "Định nghĩa", khung(6, H2, "Khoảng tứ phân vị", NGOC))]
    ev += the((40, 94, 434, 150), "ĐỊNH NGHĨA", NGOC, muc(0, [
        ("Định nghĩa", f"{{n:Khoảng tứ phân vị}}, kí hiệu là {DQ}, là hiệu số giữa tứ phân vị thứ ba và tứ phân vị thứ nhất:"),
        ("đen ta Q bằng", f"{DQ} = {Q3} − {Q1}")]), 20)
    ev += the((486, 94, 434, 150), "Ý NGHĨA", TIM, muc(0, [
        ("Ý nghĩa:", "• Khoảng tứ phân vị càng lớn thì mẫu số liệu càng phân tán."),
        ("Về bản chất", "• Về bản chất, đó là khoảng biến thiên của {t:50% số liệu chính giữa} của mẫu đã sắp xếp.")]), 19)
    ev += the((40, 256, 434, 245), "VÍ DỤ 2", XANH, muc(1, [
        ("Số ghế", "Số ghế trống tại một rạp chiếu phim trong 9 ngày: 7; 8; 22; 20; 15; 18; 19; 13; 11. Tìm khoảng tứ phân vị."),
        ("Gợi ý", GY + f"sắp xếp không giảm, rồi tìm {Q2} trước.")]), 21)
    ev += the((486, 256, 434, 245), "LỜI GIẢI", LUC, muc(2, [
        ("Sắp xếp", f"• Sắp xếp: 7; 8; 11; 13; 15; 18; 19; 20; 22. {Q2} = 15."),
        ("Q một bằng", f"• {Q1} = (8 + 11):2 = 9,5."),
        ("Q ba bằng", f"• {Q3} = (19 + 20):2 = 19,5."),
        ("Đen ta Q", f"• {DQ} = 19,5 − 9,5 = 10.")]), 21)
    return ev


def s6b():
    ev = [(0, "Luyện tập hai", khung(6, H2, "Khoảng tứ phân vị", NGOC))]
    ev += the((40, 94, 434, 300), "LUYỆN TẬP 2", NGOC, muc(0, [
        ("Số bài hát", "Số bài hát ở mỗi album của An: 12; 7; 10; 9; 12; 9; 10; 11; 10; 14. Tìm khoảng tứ phân vị."),
        ("Gợi ý", GY + "mẫu có 10 số, chia thành hai nửa, mỗi nửa 5 số.")]), 23)
    ev += the((486, 94, 434, 300), "LỜI GIẢI", LUC, muc(1, [
        ("Sắp xếp", "• Sắp xếp: 7; 9; 9; 10; 10; 10; 11; 12; 12; 14."),
        ("Q một bằng", f"• {Q1} = 9; {Q2} = 10; {Q3} = 12."),
        ("Đen ta Q", f"• {DQ} = 12 − 9 = 3.")]), 23)
    ev += the((40, 410, 881, 91), "CHÚ Ý", CAM, muc(2, [
        ("Chú ý", "Một số tài liệu gọi khoảng biến thiên là {o:biên độ} và khoảng tứ phân vị là {o:độ trải giữa}.")]), 21)
    return ev


def s7():
    ev = [(0, "Hai, phương sai", khung(7, H2, "2. Phương sai và độ lệch chuẩn", NGOC))]
    ev += the((40, 94, 881, 130), "ĐẶT VẤN ĐỀ", XANH, muc(0, [
        ("Khoảng biến thiên", f"Khoảng biến thiên chỉ dùng giá trị lớn nhất, nhỏ nhất; khoảng tứ phân vị chỉ dùng 50% số liệu chính giữa. {{b:Phương sai}} và {{b:độ lệch chuẩn}} sử dụng thông tin của {{b:tất cả}} các giá trị, thông qua độ lệch x{{_:i}} − {X}.")]), 20)
    d2 = lambda i: f"(x{{_:{i}}} − {X})²"
    ev += the((40, 236, 535, 265), "ĐỊNH NGHĨA", NGOC, muc(1, [
        ("Phương sai là", "• {n:Phương sai} là giá trị"),
        ("bằng tổng", f"s² = {{f:{d2(1)} + {d2(2)} + ... + {d2('n')}|n}}"),
        ("Căn bậc hai", "• Căn bậc hai của phương sai, s = {c:s²}, được gọi là {n:độ lệch chuẩn}.")]), 21)
    ev += the((587, 236, 333, 108), "Ý NGHĨA", TIM, muc(2, [
        ("Ý nghĩa:", "Số liệu càng phân tán thì phương sai và độ lệch chuẩn càng lớn.")]), 19)
    ev += the((587, 355, 333, 146), "CHÚ Ý", CAM, muc(2, [
        ("Chú ý", "Người ta còn dùng"),
        ("cũng là tổng", f"{{^:s}}² = {{f:{d2(1)} + ... + {d2('n')}|n − 1}}"),
        ("để đo", "để đo độ phân tán.")]), 18)
    return ev


def s8():
    ev = [(0, "Ví dụ ba", khung(8, H2, "Ví dụ 3. Sĩ số của 5 lớp khối 10", NGOC))]
    tieu, ds = bang(*pt(40, 100), pt(100, 148, 157), ["Giá trị", "Độ lệch", "Bình phương độ lệch"],
                    [["43", "{r:43 − 43 = 0}", "{r:0}"], ["45", "{r:45 − 43 = 2}", "{r:4}"],
                     ["46", "{r:46 − 43 = 3}", "{r:9}"], ["41", "{r:41 − 43 = −2}", "{r:4}"],
                     ["40", "{r:40 − 43 = −3}", "{r:9}"], ["Tổng", "", "{r:26}"]], 19, 58, XANH)
    ev.append((0, "Sĩ số", tieu))
    ev.append((0, "Sĩ số", VGroup(*[VGroup(*d[0]) for d in ds[:5]], *[c[0] for d in ds[:5] for c in d[1:]])))
    ev.append((0, "Gợi ý", VGroup(VGroup(*ds[5][0]), ds[5][1][0], ds[5][2][0])))
    ev.append((1, "Các độ lệch", VGroup(*[d[1][1] for d in ds[:5]])))
    ev.append((1, "Bình phương độ lệch là", VGroup(*[d[2][1] for d in ds[:5]])))
    ev.append((1, "tổng bằng", ds[5][2][1]))
    ev += the((458, 94, 463, 155), "ĐỀ BÀI", XANH, muc(0, [
        ("Sĩ số", "Sĩ số của 5 lớp khối 10 tại một trường Trung học: 43; 45; 46; 41; 40. Tìm phương sai và độ lệch chuẩn."),
        ("Gợi ý", GY + "tính số trung bình, rồi lập bảng độ lệch.")]), 19)
    ev += the((458, 257, 463, 164), "LỜI GIẢI", LUC, muc(1, [
        ("Số trung bình", f"• Số trung bình: {X} = {{f:43 + 45 + 46 + 41 + 40|5}} = 43."),
        ("Phương sai:", "• Phương sai: s² = {f:26|5} = 5,2."),
        ("Độ lệch chuẩn", "• Độ lệch chuẩn: s = {c:5,2} ≈ 2,28.")]), 19)
    ev += the((458, 427, 463, 78), "MÁY TÍNH", CAM, muc(1, [
        ("Các em có thể", "Có thể dùng máy tính cầm tay hoặc bảng tính.")]), 16)
    return ev


# ---------- Phần 2 ----------
def s9():
    ev = [(0, "Hoạt động ba", khung(9, H3, "Luyện tập 3. Đo thời gian rơi tự do", LUC))]
    ev += the((40, 94, 881, 130), "ĐỀ BÀI", NGOC, muc(0, [
        ("Dùng đồng hồ", "Dùng đồng hồ có độ chia nhỏ nhất đến 0,001 giây để đo 7 lần thời gian rơi tự do của một vật từ điểm A đến điểm B: 0,398; 0,399; 0,408; 0,410; 0,406; 0,405; 0,402. Tính phương sai, độ lệch chuẩn. Em có nhận xét gì về độ chính xác của phép đo?"),
        ("Gợi ý", GY + "tính số trung bình, rồi so độ lệch chuẩn với số trung bình.")]), 19)
    ev.append(hinh_o(0, "không phẩy ba chín tám", "h9", (40, 234, 434, 267)))
    ev += the((486, 234, 434, 267), "LỜI GIẢI", LUC, muc(1, [
        ("x ngang", f"• {X} = {{f:2,828|7}} = 0,404 (giây)."),
        ("Tổng bình phương", "• Tổng bình phương độ lệch: 0,000122."),
        ("s bình phương", "• s² = {f:0,000122|7} ≈ 0,0000174;"),
        ("s xấp xỉ", "  s ≈ 0,0042 (giây)."),
        ("Độ lệch chuẩn rất", "• Độ lệch chuẩn rất nhỏ so với số trung bình nên phép đo có {g:độ chính xác cao}.")]), 21)
    return ev


def s10():
    ev = [(0, "Ba, phát hiện", khung(10, H2, "3. Phát hiện số liệu bất thường bằng biểu đồ hộp", NGOC))]
    ev += the((40, 94, 881, 96), "GIÁ TRỊ BẤT THƯỜNG", XANH, muc(0, [
        ("Trong mẫu", "Trong mẫu số liệu thống kê, có khi gặp những giá trị {b:quá lớn hoặc quá nhỏ} so với đa số các giá trị khác. Chúng có thể xuất hiện do nhầm lẫn hay sai sót nào đó.")]), 19)
    ev.append(hinh_o(1, "Trên biểu đồ", "h10", (40, 198, 881, 174)))
    ev += the((40, 380, 881, 121), "TIÊU CHUẨN", NGOC, muc(2, [
        ("Giá trị được", "Giá trị được xem là bất thường nếu nó:"),
        ("lớn hơn", f"• {{n:lớn hơn}} {Q3} + 1,5·{DQ}, hoặc"),
        ("bé hơn", f"• {{n:bé hơn}} {Q1} − 1,5·{DQ}.")]), 19)
    return ev


def s11a():
    ev = [(0, "Ví dụ bốn", khung(11, H2, "Ví dụ 4", NGOC))]
    ev += the((40, 94, 881, 140), "VÍ DỤ 4", XANH, muc(0, [
        ("Tìm giá trị", "Tìm giá trị bất thường trong mẫu số liệu về hàm lượng Natri (Ví dụ 3, Bài 14)."),
        ("Biết Q một", f"Biết {Q1} = 135, {Q3} = 205, {DQ} = 70."),
        ("Gợi ý", GY + f"tính hai mốc {Q1} − 1,5·{DQ} và {Q3} + 1,5·{DQ}.")]), 21)
    ev += the((501, 246, 419, 255), "LỜI GIẢI", LUC, muc(1, [
        ("Mốc dưới", f"• {Q1} − 1,5·{DQ} = 30."),
        ("mốc trên", f"• {Q3} + 1,5·{DQ} = 310."),
        ("Có hai", "• Hai giá trị bất thường:"),
        ("ba trăm bốn mươi", "{b:340} mg (lớn hơn 310)"),
        ("và không", "và {b:0} mg (bé hơn 30).")]), 22)
    ev.append(hinh_o(1, "Lời giải", "h11", (40, 246, 448, 255)))
    return ev


def s11b():
    ev = [(0, "Luyện tập bốn", khung(11, H2, "Luyện tập 4", NGOC))]
    ev += the((40, 94, 881, 162), "LUYỆN TẬP 4", NGOC, muc(0, [
        ("Một mẫu", "Một mẫu số liệu có tứ phân vị thứ nhất là 56 và tứ phân vị thứ ba là 84. Trong hai giá trị 10 và 100, giá trị nào được xem là giá trị bất thường?"),
        ("Gợi ý", GY + f"tính {DQ} trước, rồi tính hai mốc.")]), 23)
    ev += the((40, 270, 881, 231), "LỜI GIẢI", LUC, muc(1, [
        ("Đen ta Q", f"• {DQ} = 84 − 56 = 28."),
        ("Mốc dưới", "• 56 − 1,5·28 = 14; 84 + 1,5·28 = 126."),
        ("Mười bé", "• 10 < 14 nên {n:10} là giá trị bất thường."),
        ("Một trăm nằm", "• 14 < 100 < 126 nên 100 không phải là giá trị bất thường.")]), 23)
    return ev


def s12a():
    ev = [(0, "Bài tập năm chấm mười một", khung(12, H3, "Bài tập 5.11 (SGK trang 88)", XANH))]
    cau = ["(1) Các giá trị càng tập trung quanh giá trị trung bình thì độ lệch chuẩn càng lớn.",
           "(2) Khoảng biến thiên chỉ sử dụng thông tin của giá trị lớn nhất và bé nhất.",
           "(3) Khoảng tứ phân vị có sử dụng thông tin của giá trị lớn nhất, giá trị bé nhất.",
           "(4) Khoảng tứ phân vị chính là khoảng biến thiên của nửa dưới mẫu số liệu đã sắp xếp.",
           "(5) Các số đo độ phân tán đều không âm."]
    dap = ["Sai", "Đúng", "Sai", "Sai (50% chính giữa)", "Đúng"]
    tieu, ds = bang(*pt(40, 94), pt(691, 190), ["Bài 5.11. Mỗi khẳng định sau đúng hay sai?", "Đ/S"],
                    [[c, "{r:%s}" % d] for c, d in zip(cau, dap)], 20, 58, XANH)
    ev.append((0, "Mỗi khẳng định", tieu))
    for cum, cum_giai, d in zip(("Một, các", "Hai, khoảng", "Ba, khoảng", "Bốn, khoảng", "Năm, các"),
                                ("Một sai", "Hai đúng", "Ba sai", "Bốn sai", "Năm đúng"), ds):
        ev.append((0, cum, VGroup(*d[0], d[1][0])))
        ev.append((1, cum_giai, d[1][1]))
    ev += the((40, 420, 881, 81), "", CAM, muc(0, [("Gợi ý", GY + "đối chiếu từng câu với định nghĩa vừa học.")]), 21)
    return ev


def s12b():
    ev = [(0, "Bài tập năm chấm mười hai", khung(12, H3, "Bài tập 5.12 (SGK trang 88)", XANH))]
    ev += the((40, 94, 881, 140), "BÀI 5.12", NGOC, muc(0, [
        ("Cho hai", "Cho hai mẫu số liệu A và B được biểu diễn bằng biểu đồ chấm như hình."),
        ("Không tính", "Không tính toán: hai mẫu có cùng khoảng biến thiên, số trung bình không? Mẫu nào có phương sai lớn hơn?"),
        ("Gợi ý", GY + "quan sát tính đối xứng, mẫu nào dồn vào giữa nhiều hơn.")]), 20)
    ev.append(hinh_o(0, "Cho hai", "h12a", (40, 248, 235, 253)))
    ev.append(hinh_o(0, "Cho hai", "h12b", (288, 248, 235, 253)))
    ev += the((536, 248, 385, 253), "TRẢ LỜI", LUC, muc(1, [
        ("Hai mẫu cùng", "• Có: cùng R = 6"),
        ("và số trung bình", "và số trung bình 6 (đối xứng qua 6)."),
        ("Mẫu A phân", "• {n:Mẫu A} phân tán hơn nên phương sai lớn hơn.")]), 22)
    return ev


def s13a():
    ev = [(0, "Bài tập năm chấm mười ba", khung(13, H3, "Bài tập 5.13 (SGK trang 88)", XANH))]
    ev += the((40, 94, 881, 215), "BÀI 5.13", XANH, muc(0, [
        ("Mẫu số liệu gồm", "Mẫu số liệu gồm 10 số dương không hoàn toàn giống nhau. Các số đo độ phân tán (khoảng biến thiên, khoảng tứ phân vị, độ lệch chuẩn) thay đổi thế nào nếu:"),
        ("câu a", "a) nhân mỗi giá trị với 2;"),
        ("câu b", "b) cộng mỗi giá trị với 2?"),
        ("Gợi ý", GY + "xem khoảng cách giữa các giá trị thay đổi ra sao.")]), 22)
    ev += the((40, 320, 881, 181), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) Khoảng cách giữa các giá trị gấp đôi nên cả ba số đo đều {b:tăng gấp 2 lần}."),
        ("Câu b", "b) Khoảng cách giữa các giá trị không đổi nên cả ba số đo đều {b:không đổi}.")]), 22)
    return ev


def s13b():
    ev = [(0, "Bài tập năm chấm mười bốn", khung(13, H3, "Bài tập 5.14 (SGK trang 88)", XANH))]
    ev += the((40, 94, 881, 215), "BÀI 5.14", NGOC, muc(0, [
        ("Từ mẫu", f"Từ mẫu số liệu về thuế thuốc lá của 51 thành phố: giá trị nhỏ nhất 2,5; {Q1} = 36; {Q2} = 60; {Q3} = 100; giá trị lớn nhất 205."),
        ("Câu a", "a) Tỉ lệ thành phố có thuế lớn hơn 36?"),
        ("Câu b", "b) Chỉ ra hai giá trị sao cho 50% giá trị nằm giữa hai giá trị này."),
        ("Câu c", "c) Tìm khoảng tứ phân vị."),
        ("Gợi ý", GY + "các tứ phân vị chia mẫu thành bốn phần, mỗi phần khoảng 25%.")]), 21)
    ev += the((40, 320, 881, 181), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) Khoảng {n:75%}."),
        ("Câu b", "b) 36 và 100 (hoặc 2,5 và 60; 60 và 205)."),
        ("Câu c", f"c) {DQ} = 100 − 36 = 64.")]), 23)
    return ev


def s14a():
    ev = [(0, "Bài tập năm chấm mười lăm", khung(14, H3, "Bài tập 5.15 (SGK trang 88)", XANH))]
    ev += the((40, 94, 881, 150), "BÀI 5.15", XANH, muc(0, [
        ("Cân nặng", "Cân nặng của 10 trẻ sơ sinh (kg): 2,977; 3,155; 3,920; 3,412; 4,236; 2,593; 3,270; 3,813; 4,042; 3,387. Tính khoảng biến thiên, khoảng tứ phân vị, độ lệch chuẩn."),
        ("Gợi ý", GY + "sắp xếp mẫu trước; độ lệch chuẩn nên dùng máy tính cầm tay.")]), 21)
    ev += the((40, 254, 881, 247), "LỜI GIẢI", LUC, muc(1, [
        ("Sắp xếp", "• Sắp xếp: 2,593; 2,977; 3,155; 3,270; 3,387; 3,412; 3,813; 3,920; 4,042; 4,236."),
        ("R bằng", "• R = 4,236 − 2,593 = 1,643 (kg)."),
        ("Q một bằng", f"• {Q1} = 3,155; {Q3} = 3,920; {DQ} = 0,765 (kg)."),
        ("x ngang", f"• {X} = 3,4805; s ≈ 0,489 (kg).")]), 22)
    return ev


def s14b():
    ev = [(0, "Bài tập năm chấm mười sáu", khung(14, H3, "Bài tập 5.16 (SGK trang 88)", XANH))]
    ev += the((40, 94, 881, 150), "BÀI 5.16", NGOC, muc(0, [
        ("Tỉ lệ thất", "Tỉ lệ thất nghiệp ở một số quốc gia năm 2007 (%): 7,8; 3,2; 7,7; 8,7; 8,6; 8,4; 7,2; 3,6; 5,0; 4,4; 6,7; 7,0; 4,5; 6,0; 5,4. Tìm các giá trị bất thường (nếu có)."),
        ("Gợi ý", GY + f"sắp xếp, tìm {Q1}, {Q3}, rồi tính hai mốc.")]), 21)
    ev += the((40, 254, 881, 247), "LỜI GIẢI", LUC, muc(1, [
        ("Sắp xếp", "• Sắp xếp: 3,2; 3,6; 4,4; 4,5; 5,0; 5,4; 6,0; 6,7; 7,0; 7,2; 7,7; 7,8; 8,4; 8,6; 8,7."),
        ("Q một bằng", f"• {Q1} = 4,5; {Q3} = 7,8; {DQ} = 3,3."),
        ("Mốc dưới", f"• {Q1} − 1,5·{DQ} = −0,45; {Q3} + 1,5·{DQ} = 12,75."),
        ("Vậy mẫu", "• Mẫu số liệu {n:không có} giá trị bất thường.")]), 22)
    return ev


def s15():
    ev = [(0, "Hoạt động bốn", khung(15, H4, "Trở lại bài toán mở đầu: Ai học đều hơn?", CAM))]
    ev += the((40, 92, 881, 92), "ĐỀ BÀI", XANH, muc(0, [
        ("Hãy tính", f"Tính số trung bình, R, {DQ}, phương sai, độ lệch chuẩn của điểm An và Bình, rồi kết luận."),
        ("Gợi ý", GY + "sắp xếp điểm của mỗi bạn, mỗi mẫu có 8 số.")]), 18)
    tieu, ds = bang(*pt(40, 190), pt(91, 122, 196, 222, 125, 125),
                    ["", "Trung bình", "R", DQ, "s²", "s"],
                    [["An"] + ["{r:%s}" % v for v in ("8,0", "9,5 − 6,5 = 3", "8,95 − 7,05 = 1,9", "1,045", "1,02")],
                     ["Bình"] + ["{r:%s}" % v for v in ("8,0", "8,3 − 7,6 = 0,7", "8,15 − 7,85 = 0,3", "0,045", "0,21")]],
                    19, 40, XANH)
    ev.append((0, "Hãy tính", VGroup(tieu, *[VGroup(*d[0]) for d in ds], *[c[0] for d in ds for c in d[1:]])))
    ev.append((1, "An:", VGroup(*[c[1] for c in ds[0][1:]])))
    ev.append((1, "Bình:", VGroup(*[c[1] for c in ds[1][1:]])))
    ev.append(hinh_o(1, "Tất cả", "h15", (40, 284, 881, 140)))
    ev += the((40, 430, 881, 71), "KẾT LUẬN", LUC, muc(1, [
        ("Tất cả", "Tất cả các số đo độ phân tán của Bình đều nhỏ hơn của An. Vậy {g:Bình học đều hơn} An.")]), 18)
    return ev


def s16():
    ev = [(0, "Sơ đồ", khung(16, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("ĐO ĐỘ PHÂN TÁN", [
        ("Khoảng biến thiên:", "KHOẢNG BIẾN THIÊN", XANH, ["• R bằng giá trị lớn nhất trừ giá trị nhỏ nhất."]),
        ("Khoảng tứ phân vị:", "KHOẢNG TỨ PHÂN VỊ", NGOC, [f"• {DQ} = {Q3} − {Q1}",
                                                           "• Độ phân tán của 50% số liệu chính giữa."]),
        ("Độ lệch chuẩn:", "ĐỘ LỆCH CHUẨN", CAM, ["• s²: trung bình các bình phương độ lệch.", "• s = {c:s²}"]),
        ("Giá trị bất thường:", "GIÁ TRỊ BẤT THƯỜNG", TIM, [f"• Lớn hơn {Q3} + 1,5{DQ}", "hoặc",
                                                             f"• bé hơn {Q1} − 1,5{DQ}"])],
        "Sơ đồ")


def s17():
    return trang_ket([
        ("Một, học", "{b:1.} Học thuộc định nghĩa, ý nghĩa của các số đo độ phân tán."),
        ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 5.11 đến 5.16 (SGK trang 88)."),
        ("Ba, so sánh", "{b:3.} So sánh mức độ “học đều” của em và một người bạn bằng độ lệch chuẩn."),
        ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Ôn tập chương 5.")])


class PhanTan1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6a, s6b, s7, s8]
    so_doan = [1, 2, 3, 5, 2, 3, 3, 3, 2]
    loi_doc, giong = "loi_doc_phan_tan_p1_toan10.md", "giong_phan_tan_p1"
    ket, hieu_ung = False, True


class PhanTan2(BaiGiang):
    slide = [s9, s10, s11a, s11b, s12a, s12b, s13a, s13b, s14a, s14b, s15, s16, s17]
    so_doan = [2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1]
    loi_doc, giong = "loi_doc_phan_tan_p2_toan10.md", "giong_phan_tan_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 9
