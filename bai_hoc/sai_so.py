"""Bài 13 Số gần đúng và sai số (Toán 10 KNTT), theo 17 slide PowerPoint, chia hai video.

Trong chữ, {~:a} là số đúng a ngang (gạch trên đầu), {k:7} là căn bậc ba.
"""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 13: Số gần đúng và sai số",
        chan="Bài giảng điện tử Toán 10  •  Chương V: Các số đặc trưng của mẫu số liệu không ghép nhóm",
        so_trang=17, hinh="hinh_sai_so")

# π, δ, Δ viết bằng font công thức như PPT; "dây chuyền A, B" là tên, không in nghiêng
khung_ppt._BIEN = re.compile(khung_ppt._BIEN.pattern.replace("|[abcd", "|π|δ|Δ|[abcd"))
_nghieng = khung_ppt.khoang_nghieng
khung_ppt.khoang_nghieng = lambda s: [(a, b) for a, b in _nghieng(s)
                                      if not (s[a:b] in ("A", "B") and re.search(r"(chuyền|của|chuyền A và)\s+$", s[:a], re.I))]

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"
A = "{~:a}"


def muc(d, ds):
    """Các dòng của đoạn d; số hàng nghìn không bị ngắt dòng."""
    return [(d, c, re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "\u00a0", s)) for c, s in ds]


# ---------- Phần 1 ----------
def s1():
    ev = trang_bia("CHƯƠNG V: CÁC SỐ ĐẶC TRƯNG CỦA MẪU SỐ LIỆU KHÔNG GHÉP NHÓM", "BÀI 13 – PHẦN 1",
                     "SỐ GẦN ĐÚNG\nVÀ SAI SỐ", "Nguồn: SGK Toán 10 Tập 1, trang 73 – 77",
                     ["Hiểu khái niệm số gần đúng, sai số tuyệt đối.",
                      "Xác định số gần đúng với độ chính xác cho trước.",
                      "Xác định sai số tương đối, số quy tròn.", "Dùng máy tính cầm tay với số gần đúng."],
                     "h1", "hôm nay", "bài mười ba",
                     cum_muc_tieu=["hiểu khái niệm", "xác định được số gần đúng", "xác định được sai số",
                                   "dùng được máy tính"])
    # tên chương dài: thu nhỏ nhãn để không chạm logo
    d, cum, _ = ev[1]
    ev[1] = (d, cum, nhan("CHƯƠNG V: CÁC SỐ ĐẶC TRƯNG CỦA MẪU SỐ LIỆU KHÔNG GHÉP NHÓM", 91, 82, NGOC, 12))
    return ev


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Đỉnh Everest cao bao nhiêu mét?", XANH))]
    ev.append(hinh_o(0, "Hoạt động một", "h2", (40, 94, 376, 407)))
    ev += the((429, 94, 492, 147), "TÌNH HUỐNG", CAM, muc(0, [
        ("Đỉnh Everest được", "Đỉnh Everest được mệnh danh là “nóc nhà của thế giới”. Có rất nhiều con số khác nhau đã từng được công bố về chiều cao của đỉnh Everest:"),
        ("tám nghìn tám trăm bốn mươi tám mét", "8 848 m; 8 848,13 m; 8 844,43 m; 8 850 m;...")]), 20)
    ev += the((429, 251, 492, 118), "CÂU HỎI", XANH, muc(0, [
        ("Câu hỏi", "Vì sao lại có nhiều kết quả khác nhau như vậy và đâu là con số chính xác?"),
        ("Gợi ý", GY + "người ta đo bằng cách nào, vào lúc nào?")]), 19)
    ev += the((429, 379, 492, 122), "TRẢ LỜI", NGOC, muc(1, [
        ("Mỗi lần", "• Mỗi lần đo dùng dụng cụ, phương pháp và thời điểm khác nhau."),
        ("Mọi phép đo", "• Mọi phép đo đều chỉ cho {n:giá trị gần đúng}. Vậy sai số được đánh giá thế nào?")]), 19)
    return ev


def s3():
    ev = [(0, "Một, số", khung(3, H2, "1. Số gần đúng", NGOC))]
    ev += the((40, 94, 579, 176), "HĐ1", XANH, muc(0, [
        ("Ngày tám", f"Ngày 8-12-2020, Trung Quốc và Nepal ra thông cáo chung khẳng định chiều cao mới đo được của đỉnh Everest là 8 848,86 m."),
        ("Trong các số", "Trong các số ở tình huống mở đầu, số nào gần nhất với số này?"),
        ("Gợi ý", GY + "tính khoảng cách từ mỗi số đến số mới công bố.")]) + muc(1, [
        ("Đáp án", "{b:Trả lời.} 8 848,13 m (lệch 0,73 m).")]), 19)
    ev += the((40, 278, 579, 122), "HĐ2", XANH, muc(2, [
        ("Người ta đo", "Đo thể tích một cốc nước bằng hai ống đong. Cho biết số đo trên mỗi ống."),
        ("Gợi ý", GY + "quan sát mực nước và độ chia của từng ống.")]) + muc(3, [
        ("Đáp án", "{b:Trả lời.} Ống thứ nhất: 13 cm³. Ống thứ hai: 13,1 cm³.")]), 19)
    ev.append(hinh_o(0, "Một, số", "h3", (631, 94, 289, 306)))
    ev += the((40, 409, 881, 92), "KHÁI NIỆM", NGOC, muc(4, [
        ("Trong nhiều", f"Trong nhiều trường hợp, ta không biết hoặc khó biết {{n:số đúng}} (kí hiệu {A}) mà chỉ tìm được giá trị khác xấp xỉ nó."),
        ("Giá trị này", "Giá trị này được gọi là {n:số gần đúng}, kí hiệu là a.")]), 19)
    return ev


def s4():
    ev = [(0, "Ví dụ một", khung(4, H2, "Ví dụ 1 và Luyện tập 1", NGOC))]
    ev += the((40, 94, 434, 188), "VÍ DỤ 1", XANH, muc(0, [
        ("Gọi d", "Gọi d là độ dài đường chéo của hình vuông cạnh bằng 1. Trong hai số {c:2} và 1,41, số nào là số đúng, số nào là số gần đúng của d?"),
        ("Gợi ý", GY + "dùng định lí Pythagore.")]) + muc(1, [
        ("d bằng một", "d = 1 · {c:2} = {c:2}."),
        ("Vậy căn hai", "Vậy {c:2} là {b:số đúng}, 1,41 là {b:số gần đúng} của d.")]), 19)
    ev.append(hinh_o(0, "Ví dụ một", "h4", (40, 290, 246, 211)))
    ev += the((486, 94, 434, 188), "LUYỆN TẬP 1", NGOC, muc(2, [
        ("Gọi P", "Gọi P là chu vi của đường tròn bán kính 1 cm. Tìm một giá trị gần đúng của P."),
        ("Gợi ý", GY + "viết công thức chu vi, thay π bằng giá trị gần đúng.")]) + muc(3, [
        ("P bằng hai pi", "P = 2π · 1 = 2π (cm)."),
        ("Lấy pi", "Lấy π ≈ 3,14 thì P ≈ 6,28 (cm).")]), 19)
    ev += the((298, 290, 622, 211), "SỬ DỤNG MÁY TÍNH CẦM TAY", CAM, muc(4, [
        ("Ta dùng", "Dùng máy tính để tìm giá trị gần đúng của các biểu thức chứa số vô tỉ như π, {c:a}, {k:a},..."),
        ("Chẳng hạn", "Chẳng hạn, tính 2⁹{c:3} với ba chữ số thập phân: nhập biểu thức, đặt chế độ làm tròn Fix 3."),
        ("Kết quả", "Kết quả: 2⁹{c:3} ≈ 886,810.")]), 21)
    return ev


def s5():
    ev = [(0, "Hai, sai", khung(5, H2, "2. Sai số tuyệt đối", NGOC))]
    ev += the((40, 94, 550, 253), "HĐ3", XANH, muc(0, [
        ("Hòa dùng", "Hoà dùng kính lúp quan sát mực nước trên ống đong thứ hai."),
        ("Kí hiệu", f"Kí hiệu {A} (cm³) là số đo thể tích của nước."),
        ("So sánh", f"So sánh |13 − {A}| và |13,1 − {A}|. Số đo nào gần với thể tích của cốc nước hơn?"),
        ("Gợi ý", GY + f"xem {A} nằm gần vạch 13 hay vạch 13,1.")]) + muc(1, [
        ("Lời giải", f"{{b:Trả lời.}} |13,1 − {A}| < |13 − {A}|"),
        ("Vậy mười ba", "nên {b:13,1 cm³} gần với thể tích của cốc nước hơn.")]), 20)
    ev.append(hinh_o(0, "Hai, sai", "h5", (602, 94, 318, 253)))
    ev += the((40, 357, 881, 144), "SAI SỐ TUYỆT ĐỐI", NGOC, muc(2, [
        ("Giá trị tuyệt đối", f"Giá trị |a − {A}| phản ánh mức độ sai lệch giữa số đúng {A} và số gần đúng a,"),
        ("Nó được gọi", "được gọi là {n:sai số tuyệt đối} của số gần đúng a, kí hiệu là Δ{_:a}:"),
        ("Vậy đen ta", f"Δ{{_:a}} = |a − {A}|")]), 22)
    return ev


def s6():
    ev = [(0, "Độ chính xác của", khung(6, H2, "Độ chính xác của số gần đúng", NGOC))]
    ev += the((40, 94, 881, 150), "CHÚ Ý", CAM, muc(0, [
        ("trên thực tế", f"• Trên thực tế, nhiều khi ta không biết {A} nên cũng không biết Δ{{_:a}}. Tuy nhiên, ta có thể đánh giá được Δ{{_:a}} không vượt quá một số dương d nào đó."),
        ("Nếu đen ta", f"• Nếu Δ{{_:a}} ≤ d thì a − d ≤ {A} ≤ a + d. Khi đó ta viết {A} = a ± d và hiểu là số đúng {A} nằm trong đoạn [a − d; a + d]."),
        ("d càng nhỏ", f"• d càng nhỏ thì a càng gần {A} nên d được gọi là {{o:độ chính xác}} của số gần đúng.")]), 19)
    ev.append(hinh_o(0, "Nếu đen ta", "h6", (40, 252, 881, 125)))
    ev += the((40, 387, 881, 114), "TRONG PHÉP ĐO", XANH, muc(1, [
        ("Trong phép đo", "Độ chính xác d của số gần đúng bằng {b:một nửa đơn vị} của thước đo."),
        ("Chẳng hạn", "Chẳng hạn, thước có chia vạch đến xentimét thì mọi giá trị đo nằm giữa 6,5 cm và 7,5 cm đều được coi là 7 cm."),
        ("Thước có thang", "Thước có thang đo càng nhỏ thì cho giá trị đo càng chính xác.")]), 19)
    return ev


def s7():
    ev = [(0, "Ví dụ hai", khung(7, H2, "Ví dụ 2 và Luyện tập 2", NGOC))]
    ev.append(hinh_o(0, "Ví dụ hai", "h7", (40, 94, 217, 270)))
    ev += the((270, 94, 651, 270), "VÍ DỤ 2", XANH, muc(0, [
        ("Dây chuyền A đóng", "Dây chuyền A đóng gạo với khối lượng mong muốn 5 kg."),
        ("Trên bao bì", f"Trên bao bì ghi 5 ± 0,2 kg. Gọi {A} là khối lượng thực của một bao gạo."),
        ("Câu a", "a) Xác định số đúng, số gần đúng và độ chính xác."),
        ("Câu b", f"b) Giá trị của {A} nằm trong đoạn nào?"),
        ("Gợi ý", GY + "so cách ghi trên bao bì với dạng a ± d.")]) + muc(1, [
        ("Câu a", f"a) Số đúng là {A}; số gần đúng là 5; độ chính xác là d = 0,2 (kg)."),
        ("Câu b", f"b) {A} ∈ [5 − 0,2; 5 + 0,2] hay [4,8; 5,2].")]), 21)
    ev += the((40, 373, 881, 128), "LUYỆN TẬP 2", NGOC, muc(2, [
        ("Một phép đo", "Một phép đo đường kính nhân tế bào cho kết quả là 5 ± 0,3 µm. Đường kính thực của nhân tế bào thuộc đoạn nào?"),
        ("Gợi ý", GY + "xác định a và d, rồi làm như Ví dụ 2.")]) + muc(3, [
        ("Đường kính thực", "Đường kính thực thuộc đoạn [5 − 0,3; 5 + 0,3] hay [4,7; 5,3] (µm).")]), 20)
    return ev


def s8():
    ev = [(0, "Sai số tương đối", khung(8, H2, "Sai số tương đối", NGOC))]
    ev += the((40, 94, 881, 150), "HĐ4", XANH, muc(0, [
        ("Công ty", "Công ty cũng sử dụng dây chuyền B để đóng gạo loại 20 kg, trên bao bì ghi 20 ± 0,5 kg."),
        ("Khẳng định", "Khẳng định “Dây chuyền A tốt hơn dây chuyền B” là đúng hay sai?"),
        ("Gợi ý", GY + "sai số được phép chiếm bao nhiêu phần khối lượng mỗi bao?")]) + muc(1, [
        ("Đáp án", "Độ chính xác của A nhỏ hơn, nhưng bao gạo của B nặng hơn nhiều nên không thể chỉ so sánh sai số tuyệt đối.")]), 18)
    ev += the((40, 258, 434, 230), "ĐỊNH NGHĨA", NGOC, muc(2, [
        ("Sai số tương đối của", "{n:Sai số tương đối} của số gần đúng a, kí hiệu là δ{_:a}, là tỉ số giữa sai số tuyệt đối và |a|:"),
        ("là tỉ số", "δ{_:a} = {f:Δ{_:a}||a|}")]), 19)
    ev += the((486, 258, 434, 230), "NHẬN XÉT", CAM, muc(3, [
        ("Nếu a ngang", f"Nếu {A} = a ± d thì Δ{{_:a}} ≤ d, do đó δ{{_:a}} ≤ {{f:d||a|}}."),
        ("Tỉ số này", "{f:d||a|} càng nhỏ thì chất lượng của phép đo hay tính toán càng cao."),
        ("Sai số tương đối thường", "Sai số tương đối thường viết dưới dạng phần trăm.")]), 18)
    return ev


def s8b():
    ev = [(0, "Luyện tập ba", khung(8, H2, "Luyện tập 3. So sánh hai dây chuyền", NGOC))]
    ev += the((40, 94, 881, 108), "NHẮC LẠI", CAM, [(0, "Luyện tập ba", "δ{_:a} ≤ {f:d||a|}")], 24)
    ev += the((40, 216, 881, 285), "LUYỆN TẬP 3. SO SÁNH HAI DÂY CHUYỀN", LUC, muc(0, [
        ("So sánh", "So sánh hai dây chuyền A và B theo sai số tương đối."),
        ("Gợi ý", GY + "lấy độ chính xác chia cho khối lượng ghi trên bao.")]) + muc(1, [
        ("Dây chuyền A", "• Dây chuyền A: δ{_:A} ≤ {f:0,2|5} = 4%."),
        ("Dây chuyền B", "• Dây chuyền B: δ{_:B} ≤ {f:0,5|20} = 2,5%."),
        ("Theo tiêu chí", "• Theo tiêu chí sai số tương đối, dây chuyền {g:B tốt hơn} dây chuyền A.")]), 23)
    return ev


# ---------- Phần 2 ----------
def s9():
    ev = [(0, "Ví dụ ba", khung(9, H2, "Ví dụ 3. Dân số của một tỉnh", NGOC))]
    ev += the((40, 94, 434, 407), "ĐỀ BÀI", XANH, muc(0, [
        ("Trong một cuộc", "Trong một cuộc điều tra dân số, người ta viết dân số của một tỉnh là:"),
        ("ba triệu", "3 574 625 người ± 50 000 người"),
        ("Hãy đánh giá", "Hãy đánh giá sai số tương đối của số gần đúng này."),
        ("Gợi ý", GY + "xác định a và d, rồi đánh giá sai số tương đối.")]), 22)
    ev += the((486, 94, 434, 407), "LỜI GIẢI", LUC, muc(1, [
        ("Ta có", "Ta có a = 3 574 625 và d = 50 000."),
        ("Sai số tương đối", "Sai số tương đối là:"),
        ("tức là", "δ{_:a} ≤ {f:d||a|} = {f:50 000|3 574 625} ≈ 1,4%")]), 22)
    return ev


def s10():
    ev = [(0, "Ba, quy", khung(10, H2, "3. Quy tròn số gần đúng", NGOC))]
    ev += the((40, 94, 881, 97), "KHÁI NIỆM", NGOC, muc(0, [
        ("số thu được", "Số thu được sau khi thực hiện làm tròn số được gọi là {n:số quy tròn}."),
        ("Số quy tròn là", "Số quy tròn là một số gần đúng của số ban đầu.")]), 19)
    ev += the((40, 200, 434, 147), "CHỮ SỐ HÀNG LÀM TRÒN", XANH, muc(1, [
        ("giữ nguyên", "• Giữ nguyên nếu chữ số ngay bên phải nó {b:nhỏ hơn 5}."),
        ("tăng một", "• Tăng 1 đơn vị nếu chữ số ngay bên phải nó {b:lớn hơn hoặc bằng 5}.")]), 19)
    ev += the((486, 200, 434, 147), "CHỮ SỐ SAU HÀNG LÀM TRÒN", XANH, muc(2, [
        ("bỏ đi", "• Bỏ đi nếu ở phần thập phân."),
        ("thay bởi", "• Thay bởi các chữ số 0 nếu ở phần số nguyên.")]), 19)
    ev += the((40, 356, 881, 145), "NHẬN XÉT", CAM, muc(3, [
        ("Khi thay", "• Khi thay số đúng bởi số quy tròn đến một hàng nào đó thì sai số tuyệt đối của số quy tròn không vượt quá {o:nửa đơn vị} của hàng làm tròn."),
        ("Cho số gần đúng", "• Cho số gần đúng a với độ chính xác d. Nếu không nói rõ làm tròn đến hàng nào thì ta làm tròn a đến {o:hàng thấp nhất mà d nhỏ hơn 1 đơn vị} của hàng đó.")]), 19)
    return ev


def s11():
    ev = [(0, "Ví dụ bốn", khung(11, H2, "Ví dụ 4. Làm tròn số", NGOC))]
    ev += the((40, 94, 434, 407), "ĐỀ BÀI", XANH, muc(0, [
        ("Câu a", "a) Làm tròn số 2 395,3 đến hàng chục, số 18,693 đến hàng phần trăm và số đúng d ∈ [5,5; 6,5) đến hàng đơn vị."),
        ("Đánh giá sai", "Đánh giá sai số tuyệt đối của phép làm tròn số đúng d."),
        ("Câu b", "b) Cho số gần đúng a = 2,53 với độ chính xác d = 0,01."),
        ("Số đúng a ngang", f"Số đúng {A} thuộc đoạn nào? Nên làm tròn số a đến hàng nào? Vì sao?"),
        ("Gợi ý", GY + "a) nhìn chữ số bên phải hàng làm tròn; b) so d với đơn vị của từng hàng.")]), 20)
    ev += the((486, 94, 434, 407), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) 2 395,3 ≈ 2 400; 18,693 ≈ 18,69."),
        ("Mọi số d", "Mọi số d ∈ [5,5; 6,5) khi làm tròn đến hàng đơn vị đều được 6, sai số tuyệt đối |d − 6| ≤ 0,5."),
        ("Câu b", f"b) {A} ∈ [2,53 − 0,01; 2,53 + 0,01] = [2,52; 2,54]."),
        ("Nên làm tròn", "Nên làm tròn a đến {g:hàng phần chục} vì chữ số hàng phần trăm của a là chữ số không chắc chắn đúng.")]), 20)
    return ev


def s12():
    ev = [(0, "Ví dụ năm", khung(12, H3, "Ví dụ 5 và Luyện tập 4", XANH))]
    ev += the((40, 94, 362, 268), "VÍ DỤ 5", XANH, muc(0, [
        ("Cho số gần đúng", "Cho số gần đúng a = 581 268 với độ chính xác d = 200. Hãy viết số quy tròn của số a.")]) + muc(1, [
        ("d bằng hai trăm", "100 < d = 200 < 1 000 nên ta làm tròn a đến {b:hàng nghìn}."),
        ("Số quy tròn", "Số quy tròn của a là 581 000.")]), 20)
    for i, (cum, s, mau) in enumerate([("Bước một", "Xác định d.", XANH),
                                      ("Bước hai", "Tìm hàng thấp nhất có 1 đơn vị lớn hơn d.", NGOC),
                                      ("Bước ba", "Làm tròn a đến hàng đó.", CAM)]):
        o = (414 + i * 179, 94, 149, 268)
        the_ = the(o, f"BƯỚC {i + 1}", mau, [(0, cum, s)], 20)
        if i:
            a, b = pt(o[0] - 27, 228), pt(o[0] - 4, 228)
            d_, c_, m = the_[0]
            the_[0] = (d_, c_, VGroup(Arrow(P(*a), P(*b), buff=0, color=XAM, stroke_width=6,
                                            max_tip_length_to_length_ratio=0.5), m))
        ev += the_
    nb = "\u00a0"
    ev += bang_giai(2, (40, 374, [279, 210, 210, 182]),
                    ["Luyện tập 4. Số gần đúng", "Độ chính xác d", "Hàng làm tròn", "Số quy tròn"],
                    [("Câu a", "Câu a", [f"a) 11{nb}251{nb}900 ± 300", f"{{r:300 < 1{nb}000}}", "{r:Hàng nghìn}",
                                         f"{{r:11{nb}252{nb}000}}"]),
                     ("Câu b", "Câu b", ["b) 18,2857 ± 0,01", "{r:0,01 < 0,1}", "{r:Hàng phần chục}", "{r:18,3}"])],
                    1, 19, NGOC, 52)
    return ev


def s13():
    ev = [(0, "Vận dụng", khung(13, H4, "Vận dụng. Tuổi của vũ trụ", CAM))]
    ev.append(hinh_o(0, "Vận dụng", "h13", (40, 94, 347, 407)))
    ev += the((400, 94, 521, 205), "ĐỀ BÀI", CAM, muc(0, [
        ("Các nhà vật", "Các nhà vật lí sử dụng hai phương pháp khác nhau để đo tuổi của vũ trụ (đơn vị tỉ năm), cho kết quả 13,807 ± 0,026 và 13,799 ± 0,021."),
        ("Đánh giá", "Đánh giá sai số tương đối của mỗi phương pháp. Phương pháp nào cho kết quả chính xác hơn?"),
        ("Gợi ý", GY + "chia độ chính xác cho số gần đúng.")]), 20)
    ev += the((400, 307, 521, 194), "LỜI GIẢI", LUC, muc(1, [
        ("Phương pháp thứ nhất", "• Phương pháp thứ nhất: δ{_:1} ≤ {f:0,026|13,807} ≈ 0,19%."),
        ("Phương pháp thứ hai", "• Phương pháp thứ hai: δ{_:2} ≤ {f:0,021|13,799} ≈ 0,15%."),
        ("Căn cứ", "Căn cứ vào sai số tương đối, {g:phương pháp thứ hai} cho kết quả chính xác hơn.")]), 19)
    return ev


def s14():
    ev = [(0, "Bài năm chấm một", khung(14, H3, "Bài tập 5.1, 5.2 và 5.3 (SGK trang 77)", XANH))]
    ev += the((40, 94, 881, 140), "BÀI 5.1", XANH, muc(0, [
        ("Số nào", "Số nào là số gần đúng? a) Cân một túi gạo cho kết quả 10,2 kg."),
        ("Câu b", "b) Bán kính Trái Đất là 6 371 km. c) Trái Đất quay một vòng quanh Mặt Trời mất 365 ngày."),
        ("Gợi ý", GY + "con số đó có được do đo đạc không, có đúng tuyệt đối không?")]) + muc(1, [
        ("Đáp án", "{b:Cả ba số} đều là số gần đúng.")]), 19)
    ev += the((40, 242, 434, 259), "BÀI 5.2", NGOC, muc(2, [
        ("Giải thích", "Giải thích kết quả “Đo độ cao của một ngọn núi cho kết quả là 1 235 ± 5 m” và thực hiện làm tròn số gần đúng."),
        ("Gợi ý", GY + "xác định a và d, rồi tìm hàng làm tròn.")]) + muc(3, [
        ("Độ cao đúng", "• Độ cao đúng thuộc đoạn [1 230; 1 240] (m); số gần đúng là 1 235; độ chính xác d = 5 m."),
        ("Vì năm", "• 1 < 5 < 10 nên làm tròn đến hàng chục: 1 240 m.")]), 19)
    ev += the((486, 242, 434, 259), "BÀI 5.3", NGOC, muc(4, [
        ("Dùng máy", "Dùng máy tính cầm tay tìm số gần đúng cho {k:7} với độ chính xác 0,0005."),
        ("Gợi ý", GY + "0,0005 là nửa đơn vị của hàng nào?")]) + muc(5, [
        ("Căn bậc ba", "{k:7} = 1,912931..."),
        ("Làm tròn đến", "Làm tròn đến hàng phần nghìn: 1,913."),
        ("Sai số tuyệt đối", "Sai số tuyệt đối không vượt quá 0,0005.")]), 20)
    return ev


def s15():
    ev = [(0, "Bài năm chấm bốn", khung(15, H3, "Bài tập 5.4, 5.5 và 5.6 (SGK trang 77)", XANH))]
    ev += bang_giai(0, (40, 94, [323, 558]), ["Bài 5.4. Đo hằng số Hubble", "Đánh giá sai số tương đối"],
                    [("sáu mươi bảy phẩy ba", "Kết quả thứ nhất", ["67,31 ± 0,96", "{r:{f:0,96|67,31} ≈ 1,43%}"]),
                     ("sáu mươi bảy phẩy chín", "Kết quả thứ hai", ["67,90 ± 0,55", "{r:{f:0,55|67,90} ≈ 0,81%}"]),
                     ("và sáu mươi bảy", "Kết quả thứ ba",
                      ["67,74 ± 0,46", "{r:{f:0,46|67,74} ≈ 0,68%: phương pháp chính xác nhất}"])],
                    1, 18, XANH, 42)
    ev += the((40, 262, 487, 239), "BÀI 5.5", NGOC, muc(2, [
        ("Tính chu vi", "Chu vi hình tròn bán kính 2 cm."),
        ("An lấy", "An: S{_:1} ≈ 2 · 3,14 · 2 = 12,56 cm."),
        ("Bình lấy", "Bình: S{_:2} ≈ 2 · 3,1 · 2 = 12,4 cm."),
        ("Hai giá trị", "Hai giá trị có phải là số gần đúng không? Giá trị nào chính xác hơn?"),
        ("Gợi ý", GY + "so với giá trị đúng 4π.")]) + muc(3, [
        ("Cả hai", "Cả hai là số gần đúng của 4π = 12,566...;"),
        ("Kết quả của An", "|S{_:1} − 4π| < |S{_:2} − 4π| nên kết quả của {n:An} chính xác hơn.")]), 19)
    ev += the((539, 262, 382, 239), "BÀI 5.6", NGOC, muc(4, [
        ("Làm tròn số", "Làm tròn số 8 316,4 đến hàng chục và 9,754 đến hàng phần trăm rồi tính sai số tuyệt đối."),
        ("Gợi ý", GY + "lấy giá trị tuyệt đối của hiệu hai số.")]) + muc(5, [
        ("Tám nghìn", "• 8 316,4 ≈ 8 320; sai số |8 320 − 8 316,4| = 3,6."),
        ("Chín phẩy", "• 9,754 ≈ 9,75; sai số |9,75 − 9,754| = 0,004.")]), 20)
    return ev


def s16():
    ev = [(0, "Sơ đồ", khung(16, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("SỐ GẦN ĐÚNG VÀ SAI SỐ", [
        ("Thứ nhất", "SỐ GẦN ĐÚNG", XANH, [f"• a xấp xỉ số đúng {A}.", f"• {A} = a ± d"]),
        ("Thứ hai", "SAI SỐ TUYỆT ĐỐI", NGOC, [f"• Δ{{_:a}} = |a − {A}| ≤ d", "• d: độ chính xác."]),
        ("Thứ ba", "SAI SỐ TƯƠNG ĐỐI", CAM, ["• δ{_:a} = {f:Δ{_:a}||a|} ≤ {f:d||a|}", "• Càng nhỏ thì phép đo càng chất lượng."]),
        ("Thứ tư", "SỐ QUY TRÒN", TIM, ["• Làm tròn đến hàng thấp nhất mà d nhỏ hơn 1 đơn vị của hàng đó."])],
        "Sơ đồ")


def s17():
    return trang_ket([
        ("Một, phân", "{b:1.} Phân biệt sai số tuyệt đối, sai số tương đối và độ chính xác."),
        ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 5.1 đến 5.6 (SGK trang 77)."),
        ("Ba, đo", "{b:3.} Đo chiều dài bàn học bằng thước có vạch chia mm rồi viết kết quả dạng a ± d."),
        ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Bài 14. Các số đặc trưng đo xu thế trung tâm.")])


class SaiSo1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6, s7, s8, s8b]
    so_doan = [1, 2, 5, 5, 3, 2, 4, 4, 2]
    loi_doc, giong = "loi_doc_sai_so_p1_toan10.md", "giong_sai_so_p1"
    ket, hieu_ung = False, True


class SaiSo2(BaiGiang):
    slide = [s9, s10, s11, s12, s13, s14, s15, s16, s17]
    so_doan = [2, 4, 2, 4, 2, 6, 6, 1, 1]
    loi_doc, giong = "loi_doc_sai_so_p2_toan10.md", "giong_sai_so_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 9
