"""Bài 23 Ba đường conic (Toán 10 KNTT), theo 23 slide PowerPoint, chia hai video."""

import re

import khung_ppt
from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 23: Ba đường conic",
        chan="Bài giảng điện tử Toán 10  •  Chương VII: Phương pháp toạ độ trong mặt phẳng",
        so_trang=23, hinh="hinh_conic")

# tên lục giác ABCDEF và tích 2px in nghiêng như PPT; "c.g.c", "VII", "SGK", số hình đứng thẳng
_nghieng = khung_ppt.khoang_nghieng
_THEM = re.compile(r"ABCDEF|(?<=\d)px(?![^\W\d_])|(?<=đi qua )A")


def _them(s):
    ra = set(_nghieng(s))
    ra |= {(a, b) for a, b in (x.span() for x in _THEM.finditer(s)) if not any(c < b and a < d for c, d in ra)}
    cgc = [x.span() for x in re.finditer(r"c\.g\.c", s)]
    return sorted((a, b) for a, b in ra
                  if s[a:b] not in ("VII", "SGK") and not any(c <= a < d for c, d in cgc))


khung_ppt.khoang_nghieng = _them

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"

E = "{f:x²|a²} + {f:y²|b²} = 1"
HY = "{f:x²|a²} − {f:y²|b²} = 1"
F1, F2, FF = "F{_:1}", "F{_:2}", "F{_:1}F{_:2}"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


def anh_o(d, cum, tep, o):
    return hinh_o(d, cum, tep, o)


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG VII: PHƯƠNG PHÁP TOẠ ĐỘ TRONG MẶT PHẲNG", "BÀI 23", "BA ĐƯỜNG CONIC",
                     "Nguồn: SGK Toán 10 Tập 2, Ba đường conic, trang 48 – 57",
                     ["Nhận biết elip, hypebol, parabol bằng hình học.", "Nhận biết phương trình chính tắc.",
                      "Tìm tiêu điểm, tiêu cự, đường chuẩn.", "Giải quyết vấn đề thực tiễn gắn với conic."],
                     "h1", "chương bảy", "bài hai mươi ba",
                     cum_muc_tieu=["nhận biết elip", "nhận biết phương trình", "tìm tiêu điểm", "giải quyết"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Những đường cong quanh ta", XANH))]
    for x, tep, cum in ((40, "h2a", "tia nước"), (338, "h2b", "bàn bida"), (635, "h2c", "tháp giải")):
        ev.append(hinh_o(0, cum, tep, (x, 94, 285, 240)))
    ev += the((40, 346, 434, 155), "QUAN SÁT", CAM,
              muc(0, [("Hình bảy", "Hình 7.17 gợi cho em những đường cong nào?"),
                      ("Gợi ý", GY + "chú ý đường đi của tia nước, mép mặt bàn và đường viền của thân tháp.")])
              + muc(1, [("câu a", "a) {o:Parabol}; b) {o:Elip}; c) {o:Hypebol}. Chúng được gọi chung là {o:ba đường conic}.")]), 21)
    ev += the((486, 346, 434, 155), "DẪN DẮT", NGOC, muc(1, [
        ("Các đường conic được", "Các đường conic được nghiên cứu từ thời Hy Lạp cổ đại. Định luật của {n:Kepler} (1571 – 1630) cho biết các hành tinh trong hệ Mặt Trời chuyển động theo quỹ đạo elip.")]), 21)
    return ev


def s3():
    ev = [(0, "Một, elip", khung(3, H2, "1. Elip: Khám phá (HĐ1)", XANH))]
    ev.append(hinh_o(0, "Hoạt động một", "h3", (40, 94, 318, 407)))
    ev += the((371, 94, 550, 274), "HĐ1", XANH, muc(0, [
        ("Đính hai đầu", f"Đính hai đầu của một sợi dây không đàn hồi vào hai vị trí cố định {F1}, {F2} trên một mặt bàn (độ dài sợi dây lớn hơn {FF}). Kéo căng sợi dây tại M bởi một đầu bút rồi di chuyển để vẽ một đường khép kín."),
        ("Câu a", "a) Đường nhận được liên hệ với hình nào ở Hình 7.17?"),
        ("Câu b", f"b) Tổng các khoảng cách từ đầu bút tới {F1}, {F2} có thay đổi không?"),
        ("Gợi ý", GY + "hai đoạn dây từ đầu bút tới hai điểm cố định ghép lại là gì?")])
        + muc(1, [("Câu a", "a) Hình b) (mặt bàn bida)."),
                  ("Câu b", "b) {b:Không đổi}, luôn bằng độ dài sợi dây.")]), 19)
    ev += the((371, 376, 550, 125), "ĐỊNH NGHĨA", NGOC, muc(1, [
        ("Định nghĩa", f"Cho hai điểm cố định, phân biệt {F1}, {F2}; {FF} = 2c > 0; số thực a > c. Tập hợp các điểm M sao cho MF{{_:1}} + MF{{_:2}} = 2a được gọi là {{n:đường elip}}. {F1}, {F2} là hai {{n:tiêu điểm}}, {FF} = 2c là {{n:tiêu cự}}.")]), 19)
    return ev


def s4a():
    ev = [(0, "Câu hỏi", khung(4, H2, "Ví dụ 1 và Luyện tập 1", XANH))]
    ev += the((40, 94, 881, 130), "CÂU HỎI", CAM, muc(0, [
        ("tại sao", "Tại sao trong định nghĩa elip cần điều kiện a > c?"),
        ("Gợi ý", GY + "xét tam giác tạo bởi điểm M và hai tiêu điểm.")])
        + muc(1, [("Với điểm", f"Với điểm M không thuộc đường thẳng {FF}, tam giác MF{{_:1}}F{{_:2}} có MF{{_:1}} + MF{{_:2}} > {FF}, tức là 2a > 2c.")]), 21)
    ev.append(hinh_o(2, "Ví dụ một", "h4a", (40, 236, 330, 265)))
    ev += the((382, 236, 539, 265), "VÍ DỤ 1", XANH, muc(2, [
        ("Cho lục giác", "Cho lục giác đều ABCDEF. Chứng minh B, C, E, F cùng thuộc một elip có hai tiêu điểm A và D."),
        ("Gợi ý", GY + "so sánh tổng khoảng cách từ mỗi điểm đến A và D.")])
        + muc(3, [("Các tam giác", "• Các tam giác ABC, BCD, DEF, EFA bằng nhau (c.g.c) nên AC = BD = DF = AE."),
                  ("Suy ra", "• Suy ra BA + BD = CA + CD = EA + ED = FA + FD > AD."),
                  ("Vậy bốn", "Vậy bốn điểm thuộc một elip.")]), 20)
    return ev


def s4b():
    ev = [(0, "Luyện tập một", khung(4, H2, "Ví dụ 1 và Luyện tập 1", XANH))]
    ev.append(hinh_o(0, "Luyện tập một", "h4b", (40, 94, 362, 407)))
    ev += the((414, 94, 507, 407), "LUYỆN TẬP 1", NGOC, muc(0, [
        ("Trên bàn", "Trên bàn bida hình elip có lỗ thu bi tại một tiêu điểm, bi đặt tại tiêu điểm còn lại."),
        ("Độ dài", "Độ dài quãng đường bi lăn tới lỗ thu có phụ thuộc vào đường đi của bi không?"),
        ("Gợi ý", GY + "bi chạm thành bàn tại một điểm thuộc elip rồi mới bật về lỗ thu.")])
        + muc(1, [("Không", "{n:Không}, vì tổng khoảng cách từ điểm chạm thành bàn tới hai tiêu điểm luôn bằng 2a.")]), 23)
    return ev


def s5():
    ev = [(0, "Phương trình chính tắc", khung(5, H2, "Phương trình chính tắc của elip", XANH))]
    ev.append(hinh_o(0, "Phương trình chính tắc", "h5", (40, 94, 318, 250)))
    ev += the((370, 94, 551, 250), "HĐ2", XANH, muc(0, [
        ("Chọn hệ", f"Chọn hệ trục Oxy có gốc O là trung điểm của {FF}, tia Ox trùng tia OF{{_:2}}."),
        ("Câu a", "a) Tìm toạ độ các tiêu điểm.   b) Viết điều kiện để M thuộc (E)."),
        ("Gợi ý", GY + "nửa tiêu cự bằng c, điều kiện thuộc elip lấy từ định nghĩa.")])
        + muc(1, [("Câu a", "a) F{_:1}(−c; 0), F{_:2}(c; 0)."),
                  ("Câu b", "b) M ∈ (E) ⇔ MF{_:1} + MF{_:2} = 2a"),
                  ("khi và chỉ khi căn", "⇔ {c:(x + c)² + y²} + {c:(x − c)² + y²} = 2a."),
                  ("Biến đổi", f"Biến đổi về dạng {E} với b = {{c:a² − c²}}.")]), 19)
    ev += the((40, 352, 881, 149), "KẾT LUẬN", NGOC, muc(2, [
        ("Kết luận", "Elip có hai tiêu điểm thuộc trục hoành sao cho O là trung điểm của đoạn nối hai tiêu điểm đó thì có {n:phương trình chính tắc}"),
        ("thì có phương trình", f"                    {E}, với a > b > 0."),
        ("Hai tiêu điểm ép một", "Hai tiêu điểm F{_:1}(−{c:a² − b²}; 0), F{_:2}({c:a² − b²}; 0); tiêu cự 2c = 2{c:a² − b²}; tổng các khoảng cách từ mỗi điểm thuộc elip tới hai tiêu điểm bằng 2a.")]), 19)
    return ev


def s6():
    ev = [(0, "Ví dụ hai", khung(6, H2, "Ví dụ 2 và Luyện tập 2", XANH))]
    ev += the((40, 94, 463, 407), "VÍ DỤ 2", XANH, muc(0, [
        ("Cho elip", "Cho elip {f:x²|25} + {f:y²|16} = 1. Tìm các tiêu điểm và tiêu cự. Tính tổng các khoảng cách từ mỗi điểm trên elip tới hai tiêu điểm."),
        ("Gợi ý", GY + "đọc a² và b² rồi tính c.")])
        + muc(1, [("Lời giải", "• a² = 25, b² = 16 nên c = {c:a² − b²} = 3."),
                  ("Hai tiêu điểm", "• Hai tiêu điểm F{_:1}(−3; 0), F{_:2}(3; 0); tiêu cự 2c = 6."),
                  ("a bằng năm", "• a = 5 nên tổng các khoảng cách bằng 2a = 10.")]), 21)
    ev.append(hinh_o(0, "Cho elip", "h6", (515, 94, 406, 190)))
    ev += the((515, 292, 406, 209), "LUYỆN TẬP 2", NGOC, muc(2, [
        ("Cho elip", "Cho elip {f:x²|100} + {f:y²|64} = 1. Tìm các tiêu điểm và tiêu cự."),
        ("Gợi ý", GY + "làm tương tự Ví dụ 2.")])
        + muc(3, [("Lời giải", "• c = {c:100 − 64} = 6."),
                  ("Ép một", "• F{_:1}(−6; 0), F{_:2}(6; 0); tiêu cự 2c = 12.")]), 20)
    return ev


def s7():
    ev = [(0, "Vận dụng một", khung(7, H4, "Vận dụng 1. Vòm của ô thoáng", CAM))]
    ev.append(hinh_o(0, "Vận dụng một", "h7", (40, 94, 362, 407)))
    ev += the((414, 94, 507, 185), "ĐỀ BÀI", CAM, muc(0, [
        ("Trong bản vẽ", "Trong bản vẽ thiết kế, vòm của ô thoáng là nửa nằm phía trên trục hoành của elip {f:x²|16} + {f:y²|4} = 1."),
        ("Biết một", "Biết 1 đơn vị trên bản vẽ ứng với 30 cm trên thực tế. Tính chiều cao h của ô thoáng tại điểm cách điểm chính giữa của đế ô thoáng 75 cm."),
        ("Gợi ý", GY + "đổi ra đơn vị trên bản vẽ rồi tìm tung độ.")]), 19)
    ev += the((414, 285, 507, 216), "LỜI GIẢI", LUC, muc(1, [
        ("Lời giải", "• 75 cm ứng với 75 : 30 = 2,5 đơn vị trên bản vẽ."),
        ("Thay", "• Thay x = 2,5: {f:6,25|16} + {f:y²|4} = 1 ⇔ y² = {f:39|16},"),
        ("do y dương", "  do y > 0 nên y = {f:{c:39}|4} ≈ 1,56."),
        ("Hát bằng", "• h = 30 · {f:{c:39}|4} ≈ 46,8 (cm)."),
        ("Vậy chiều", "Vậy chiều cao h khoảng {g:46,8 cm}.")]), 19)
    return ev


def s8():
    ev = [(0, "Hai, hypebol", khung(8, H2, "2. Hypebol", XANH))]
    ev.append(hinh_o(0, "Hai, hypebol", "h8", (40, 94, 318, 407)))
    ev += the((370, 94, 551, 119), "ĐẶT VẤN ĐỀ", XANH, muc(0, [
        ("Đặt vấn đề", f"Hai thiết bị đặt tại {F1}, {F2} nhận một tín hiệu âm thanh. Nếu nhận {{b:cùng lúc}} thì vị trí phát nằm trên đường trung trực của {FF}. Nếu nhận {{b:không cùng lúc}} thì vị trí phát nằm trên đường nào?")]), 19)
    ev += the((370, 219, 551, 131), "ĐỊNH NGHĨA", NGOC, muc(0, [
        ("Định nghĩa", f"Cho hai điểm phân biệt cố định {F1}, {F2}; {FF} = 2c; số thực dương a < c. Tập hợp các điểm M sao cho ∣MF{{_:1}} − MF{{_:2}}∣ = 2a được gọi là {{n:đường hypebol}}. {F1}, {F2} là hai {{n:tiêu điểm}}, {FF} = 2c là {{n:tiêu cự}}.")]), 19)
    ev += the((370, 356, 551, 145), "CHÚ Ý", CAM, muc(0, [
        ("Chú ý", f"• Cần a < c vì trong tam giác MF{{_:1}}F{{_:2}}: ∣MF{{_:1}} − MF{{_:2}}∣ < {FF}."),
        ("Hypebol có", "• Hypebol có {o:hai nhánh}: một nhánh gồm các điểm thoả mãn MF{_:1} − MF{_:2} = 2a, nhánh kia gồm các điểm thoả mãn MF{_:1} − MF{_:2} = −2a.")]), 19)
    return ev


def s9a():
    ev = [(0, "Ví dụ ba", khung(9, H2, "Ví dụ 3 và Luyện tập 3", XANH))]
    ev.append(hinh_o(0, "Ví dụ ba", "h9a", (40, 94, 318, 407)))
    ev += the((370, 94, 551, 407), "VÍ DỤ 3", XANH, muc(0, [
        ("Trên biển", "Trên biển có hai đảo hình tròn bán kính khác nhau. Đường ranh giới cách đều hai đảo có thuộc một nhánh của hypebol không?"),
        ("Gợi ý", GY + "khoảng cách đến đảo bằng khoảng cách đến tâm đảo trừ bán kính.")])
        + muc(1, [("Đảo thứ nhất", "• Đảo thứ nhất có tâm O{_:1}, bán kính R{_:1}; đảo thứ hai có tâm O{_:2}, bán kính R{_:2}; O{_:1}O{_:2} > R{_:1} + R{_:2}."),
                  ("cách đều hai đảo:", "• M cách đều hai đảo: MO{_:1} − R{_:1} = MO{_:2} − R{_:2}"),
                  ("khi và chỉ khi M O", "  ⇔ MO{_:1} − MO{_:2} = R{_:1} − R{_:2}."),
                  ("Vậy ranh giới", "• Vậy ranh giới thuộc {b:một nhánh của hypebol} với hai tiêu điểm O{_:1}, O{_:2}; 2c = O{_:1}O{_:2}; 2a = ∣R{_:1} − R{_:2}∣.")]), 21)
    return ev


def s9b():
    ev = [(0, "Luyện tập ba", khung(9, H2, "Ví dụ 3 và Luyện tập 3", XANH))]
    ev.append(hinh_o(0, "Luyện tập ba", "h9b", (40, 94, 347, 407)))
    ev += the((399, 94, 522, 407), "LUYỆN TẬP 3", NGOC, muc(0, [
        ("Hình chữ nhật", "Hình chữ nhật ABCD có M, N là trung điểm của AB, CD. Chứng minh A, B, C, D cùng thuộc một hypebol có hai tiêu điểm M, N."),
        ("Gợi ý", GY + "so sánh hiệu các khoảng cách từ mỗi đỉnh đến M và N.")])
        + muc(1, [("Lời giải", "• AN = BN = CM = DM và AM = BM = CN = DN."),
                  ("Giá trị tuyệt đối của A N", "• ∣AN − AM∣ = ∣BN − BM∣ = ∣CM − CN∣ = ∣DM − DN∣ < MN."),
                  ("Suy ra", "Suy ra điều phải chứng minh.")]), 22)
    return ev


def s10():
    ev = [(0, "Phương trình chính tắc", khung(10, H2, "Phương trình chính tắc của hypebol", XANH))]
    ev.append(hinh_o(0, "Phương trình chính tắc", "h10", (40, 94, 318, 250)))
    ev += the((370, 94, 551, 250), "HĐ3", XANH, muc(0, [
        ("Chọn hệ", f"Chọn hệ trục Oxy có gốc O là trung điểm của {FF}, tia Ox trùng tia OF{{_:2}}."),
        ("Hãy viết", "Viết toạ độ các tiêu điểm và điều kiện để M thuộc (H)."),
        ("Gợi ý", GY + "làm như với elip, nhưng dùng giá trị tuyệt đối của hiệu.")])
        + muc(1, [("Lời giải", "• Toạ độ các tiêu điểm: F{_:1}(−c; 0), F{_:2}(c; 0)."),
                  ("thuộc hát khi", "• M ∈ (H) ⇔ ∣MF{_:1} − MF{_:2}∣ = 2a"),
                  ("khi và chỉ khi giá trị tuyệt đối của căn", "⇔ ∣{c:(x + c)² + y²} − {c:(x − c)² + y²}∣ = 2a."),
                  ("Biến đổi", f"Biến đổi về dạng {HY} với b = {{c:c² − a²}}.")]), 19)
    ev += the((40, 352, 881, 149), "KẾT LUẬN", NGOC, muc(2, [
        ("Kết luận", "Hypebol có hai tiêu điểm thuộc trục hoành sao cho O là trung điểm của đoạn nối hai tiêu điểm đó thì có {n:phương trình chính tắc}"),
        ("thì có phương trình", f"                    {HY}, với a, b > 0."),
        ("Hai tiêu điểm ép một", "Hai tiêu điểm F{_:1}(−{c:a² + b²}; 0), F{_:2}({c:a² + b²}; 0); tiêu cự 2c = 2{c:a² + b²}; giá trị tuyệt đối của hiệu các khoảng cách từ mỗi điểm thuộc hypebol đến hai tiêu điểm bằng 2a.")]), 19)
    return ev


def s11():
    ev = [(0, "Ví dụ bốn", khung(11, H2, "Ví dụ 4 và Luyện tập 4", XANH))]
    ev += the((40, 94, 463, 407), "VÍ DỤ 4", XANH, muc(0, [
        ("Cho hypebol", "Cho hypebol {f:x²|9} − {f:y²|16} = 1. Tìm các tiêu điểm và tiêu cự. Hiệu các khoảng cách từ một điểm nằm trên hypebol tới hai tiêu điểm có giá trị tuyệt đối bằng bao nhiêu?"),
        ("Gợi ý", GY + "với hypebol, c² = a² + b².")])
        + muc(1, [("Lời giải", "• a² = 9, b² = 16 nên c = {c:a² + b²} = 5."),
                  ("Hai tiêu điểm", "• Hai tiêu điểm F{_:1}(−5; 0), F{_:2}(5; 0); tiêu cự 2c = 10."),
                  ("Giá trị tuyệt đối của hiệu", "• Giá trị tuyệt đối của hiệu các khoảng cách bằng 2a = 6.")]), 21)
    ev.append(hinh_o(0, "Cho hypebol", "h11", (515, 94, 406, 190)))
    ev += the((515, 292, 406, 209), "LUYỆN TẬP 4", NGOC, muc(2, [
        ("Cho", "Cho (H): {f:x²|144} − {f:y²|25} = 1. Tìm các tiêu điểm và tiêu cự của (H)."),
        ("Gợi ý", GY + "làm tương tự Ví dụ 4.")])
        + muc(3, [("Lời giải", "• c = {c:144 + 25} = 13."),
                  ("Ép một", "• F{_:1}(−13; 0), F{_:2}(13; 0); tiêu cự 2c = 26.")]), 20)
    return ev


# ---------- Phần 2 ----------
def s12():
    ev = [(0, "Ba, parabol", khung(12, H2, "3. Parabol", XANH))]
    ev.append(hinh_o(0, "Hoạt động bốn", "h12", (40, 94, 318, 407)))
    ev += the((370, 94, 551, 224), "HĐ4", XANH, muc(0, [
        ("Cho parabol", "Cho parabol (P): y = {f:1|4}x², F(0; 1) và Δ: y + 1 = 0."),
        ("Chứng minh", "Chứng minh rằng MF = d(M, Δ) ⇔ M(x; y) thuộc (P)."),
        ("Gợi ý", GY + "viết MF và d(M, Δ) theo toạ độ.")])
        + muc(1, [("Lời giải", "• MF = {c:x² + (y − 1)²}; d(M, Δ) = ∣y + 1∣."),
                  (("M F bằng khoảng cách", 40), "• MF = d(M, Δ) ⇔ x² + (y − 1)² = (y + 1)²"),
                  ("khi và chỉ khi ích bình phương bằng bốn", "  ⇔ x² = 4y ⇔ y = {f:1|4}x².")]), 19)
    ev += the((370, 325, 551, 176), "ĐỊNH NGHĨA", NGOC, muc(1, [
        ("Định nghĩa", "Cho một điểm F cố định và một đường thẳng Δ cố định không đi qua F. Tập hợp các điểm M {n:cách đều F và Δ} được gọi là {n:đường parabol}."),
        ("là tiêu điểm", "• F là {n:tiêu điểm}, Δ là {n:đường chuẩn}."),
        ("Khoảng cách từ F đến", "• Khoảng cách từ F đến Δ là {n:tham số tiêu}.")]), 19)
    return ev


def s13():
    ev = [(0, "Phương trình chính tắc", khung(13, H2, "Phương trình chính tắc của parabol", XANH))]
    ev.append(hinh_o(0, "Phương trình chính tắc", "h13", (40, 94, 304, 407)))
    ev += the((356, 94, 565, 260), "HĐ5", XANH, muc(0, [
        ("Gọi", "Gọi p là tham số tiêu, H là hình chiếu vuông góc của F trên Δ. Chọn hệ trục Oxy có O là trung điểm của HF, tia Ox trùng tia OF."),
        ("Câu a", "a) Tìm toạ độ F và phương trình Δ."),
        ("Câu b", "b) Viết điều kiện để M cách đều F và Δ."),
        ("Gợi ý", GY + "đoạn HF dài bằng tham số tiêu, O nằm chính giữa.")])
        + muc(1, [("Câu a", "a) F({f:p|2}; 0), Δ: x = −{f:p|2}."),
                  ("Câu b", "b) MF = d(M, Δ) ⇔ {c:(x − {f:p|2})² + y²} = ∣x + {f:p|2}∣."),
                  ("Bình phương", "Bình phương và rút gọn: y² = 2px.")]), 19)
    ev += the((356, 362, 565, 139), "KẾT LUẬN", NGOC, muc(1, [
        ("Kết luận", "{n:Phương trình chính tắc của parabol} (P):"),
        (("y bình phương bằng hai pê ích với", 0), "                    y² = 2px (với p > 0)"),
        (("Tiêu điểm", 0), "Tiêu điểm F({f:p|2}; 0), đường chuẩn Δ: x = −{f:p|2}.")]), 20)
    return ev


def s14():
    ev = [(0, "Ví dụ năm", khung(14, H2, "Ví dụ 5 (SGK trang 53)", XANH))]
    ev += the((40, 94, 347, 407), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho parabol", "Cho parabol (P): y² = x."),
        ("Câu a", "a) Tìm tiêu điểm F, đường chuẩn Δ của (P)."),
        ("Câu b", "b) Tìm những điểm trên (P) có khoảng cách tới F bằng 3."),
        ("Gợi ý", GY + "sử dụng tính chất M cách đều F và Δ.")]), 22)
    ev += the((400, 94, 521, 407), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) 2p = 1 nên p = {f:1|2}. Tiêu điểm F({f:1|4}; 0), đường chuẩn Δ: x = −{f:1|4}."),
        ("Câu b", "b) Điểm M(x{_:0}; y{_:0}) ∈ (P) nên x{_:0} = y{_:0}² ≥ 0 và"),
        ("và M F bằng", "   MF = d(M, Δ) = ∣x{_:0} + {f:1|4}∣ = x{_:0} + {f:1|4}."),
        ("M F bằng ba", "MF = 3 ⇔ x{_:0} + {f:1|4} = 3 ⇔ x{_:0} = {f:11|4}; y{_:0} = ±{f:{c:11}|2}."),
        ("Vậy có hai", "Vậy có hai điểm: ({f:11|4}; {f:{c:11}|2}) và ({f:11|4}; −{f:{c:11}|2}).")]), 21)
    return ev


def s15():
    ev = [(0, "Vận dụng hai", khung(15, H4, "Vận dụng 2. Đường ranh giới trên biển", CAM))]
    o = (40, 94, 347, 407)
    ev += [hinh_o(0, "Vận dụng hai", "h15_de", o), hinh_o(1, "Kẻ đường", "h15", o)]
    ev += the((400, 94, 521, 160), "ĐỀ BÀI", CAM, muc(0, [
        ("Tại một", "Tại một vùng biển giữa đất liền và một đảo, người ta phân định một đường ranh giới cách đều đất liền và đảo. Coi bờ biển vùng đất liền là một đường thẳng và đảo là hình tròn. Hỏi đường ranh giới có hình gì? Vì sao?"),
        ("Gợi ý", GY + "đổi về khoảng cách đến tâm đảo, rồi thử dời đường bờ biển.")]), 19)
    ev += the((400, 261, 521, 240), "LỜI GIẢI", LUC, muc(1, [
        ("Đảo có", "• Đảo có tâm O, bán kính R. Gọi M là điểm thuộc ranh giới, MH là khoảng cách từ M đến bờ biển. Ta có MH = MA = MO − R, tức là MO = MH + R."),
        ("Kẻ đường", "• Kẻ đường thẳng Δ′ nằm phía đất liền, song song và cách bờ biển một khoảng R. Khi đó d(M, Δ′) = MH + R = MO."),
        (("cách đều điểm", 0), "• M cách đều điểm O và đường thẳng Δ′ nên ranh giới thuộc {g:đường parabol} có tiêu điểm O, đường chuẩn Δ′.")]), 19)
    return ev


def s16():
    ev = [(0, "Bốn, tính chất", khung(16, H2, "4. Tính chất quang học của ba đường conic", XANH))]
    for x, tep, cum in ((40, "h16a", "Với gương elip"), (338, "h16b", "Với gương hypebol"), (635, "h16c", "Với gương parabol")):
        ev.append(hinh_o(0, cum, tep, (x, 94, 285, 206)))
    ev += the((40, 312, 285, 189), "ELIP", XANH, muc(0, [
        ("tia sáng phát ra từ một", "Tia sáng phát ra từ một tiêu điểm, sau khi gặp gương elip sẽ bị hắt lại theo tia {b:đi qua tiêu điểm còn lại}.")]), 21)
    ev += the((338, 312, 285, 189), "HYPEBOL", CAM, muc(0, [
        ("tia phản xạ", "Tia phản xạ nằm trên đường thẳng {o:đi qua tiêu điểm còn lại}.")]), 21)
    ev += the((635, 312, 285, 189), "PARABOL", NGOC, muc(0, [
        (("tia sáng phát ra từ tiêu điểm", 0), "Tia sáng phát ra từ tiêu điểm bị hắt lại theo tia {n:vuông góc với đường chuẩn}."),
        ("Ngược lại", "Ngược lại, tia tới vuông góc với đường chuẩn thì tia phản xạ đi qua tiêu điểm.")]), 21)
    return ev


def s17():
    ev = [(0, "Một số ứng dụng", khung(17, H2, "Một số ứng dụng của ba đường conic", XANH))]
    for x, tep, cum in ((40, "h17a", "nhà vòm"), (263, "h17b", "công viên"), (486, "h17c", "anten"), (710, "h17d", "đèn pha")):
        ev.append(hinh_o(0, cum, tep, (x, 94, 210, 152)))
    ev += the((40, 258, 285, 243), "ELIP", XANH, muc(0, [
        ("Về elip", "• Quỹ đạo các hành tinh trong hệ Mặt Trời (định luật Kepler)."),
        ("gương trong", "• Gương trong máy tán sỏi thận."),
        ("mặt nước", "• Mặt nước trong cốc tròn khi nghiêng.")]), 21)
    ev += the((338, 258, 285, 243), "HYPEBOL", CAM, muc(0, [
        ("Về hypebol", "• Tháp giải nhiệt của nhà máy điện."),
        ("vệt sáng", "• Vệt sáng của bóng đèn trên tường."),
        ("hệ thống định vị", "• Hệ thống định vị LORAN.")]), 21)
    ev += the((635, 258, 285, 243), "PARABOL", NGOC, muc(0, [
        ("Về parabol", "• Tia nước, đường đi bổng của quả bóng."),
        ("anten vệ tinh thu", "• Anten vệ tinh thu tín hiệu tại tiêu điểm."),
        ("đèn pha ô tô", "• Đèn pha ô tô, gương kính thiên văn.")]), 21)
    return ev


def s18a():
    ev = [(0, "Vận dụng ba", khung(18, H4, "Vận dụng 3. Máy tán sỏi thận", CAM))]
    ev.append(hinh_o(0, "Vận dụng ba", "h18", (40, 94, 434, 407)))
    ev += the((486, 94, 435, 407), "VẬN DỤNG 3", CAM, muc(0, [
        ("Gương elip", "Gương elip trong một máy tán sỏi thận ứng với elip {f:x²|400} + {f:y²|76} = 1 (đơn vị cm)."),
        ("Tính khoảng", "Tính khoảng cách từ vị trí đầu phát sóng của máy đến vị trí của sỏi thận cần tán."),
        ("Gợi ý", GY + "đầu phát sóng và viên sỏi được đặt ở những điểm đặc biệt nào của elip?")])
        + muc(1, [("Đầu phát", "Đầu phát sóng và sỏi thận ở hai tiêu điểm:"),
                  ("xê bằng", "c = {c:400 − 76} = 18,"),
                  ("khoảng cách là", "khoảng cách là 2c = {o:36 cm}.")]), 22)
    return ev


def s18b():
    ev = [(0, "Bài tập bảy", khung(18, H3, "Bài tập 7.19 đến 7.21 (SGK trang 56)", NGOC))]
    ev += bang_giai(0, (40, 110, [293, 250, 338]), ["Bài tập", "Tính toán", "Kết quả"], [
        ("Bài tập bảy chấm mười chín", "Bài bảy chấm mười chín",
         ["7.19. Elip {f:x²|36} + {f:y²|9} = 1", "{r:c = {c:36 − 9} = 3{c:3}}", "{r:Tiêu điểm (±3{c:3}; 0), tiêu cự 6{c:3}}"]),
        ("Bài tập bảy chấm hai mươi:", "Bài bảy chấm hai mươi:",
         ["7.20. Hypebol {f:x²|7} − {f:y²|9} = 1", "{r:c = {c:7 + 9} = 4}", "{r:Tiêu điểm (±4; 0), tiêu cự 8}"]),
        ("Bài tập bảy chấm hai mươi mốt", "Bài bảy chấm hai mươi mốt",
         ["7.21. Parabol y² = 8x", "{r:2p = 8 nên p = 4}", "{r:Tiêu điểm F(2; 0), đường chuẩn x = −2}"])], 1, 20, NGOC, cao=72)
    ev += the((40, 380, 881, 77), "", CAM, muc(0, [
        ("Gợi ý", GY + "đối chiếu mỗi phương trình với dạng chính tắc tương ứng.")]), 21)
    return ev


def s19a():
    ev = [(0, "Bài bảy", khung(19, H3, "Bài tập 7.22, 7.23 và 7.24 (SGK trang 56)", XANH))]
    ev += the((40, 94, 434, 407), "BÀI 7.22", XANH, muc(0, [
        ("Lập phương trình", "Lập phương trình chính tắc của elip đi qua điểm A(5; 0) và có một tiêu điểm là F{_:2}(3; 0)."),
        ("Gợi ý", GY + "thay toạ độ A để tìm a, tiêu điểm cho ta c.")])
        + muc(1, [("Lời giải", "• A ∈ (E): {f:25|a²} = 1 nên a = 5; c = 3; b² = 25 − 9 = 16."),
                  ("Phương trình:", "• Phương trình: {f:x²|25} + {f:y²|16} = 1.")]), 22)
    ev += the((486, 94, 434, 407), "BÀI 7.23", NGOC, muc(2, [
        ("Lập phương trình", "Lập phương trình chính tắc của parabol đi qua điểm M(2; 4)."),
        ("Gợi ý", GY + "thay toạ độ M vào dạng chính tắc.")])
        + muc(3, [("Lời giải", "• (P): y² = 2px; 16 = 2p · 2 nên 2p = 8."),
                  ("Phương trình:", "• Phương trình: y² = 8x.")]), 22)
    return ev


def s19b():
    ev = [(0, "Bài bảy", khung(19, H3, "Bài tập 7.22, 7.23 và 7.24 (SGK trang 56)", XANH))]
    ev += the((40, 94, 881, 407), "BÀI 7.24", CAM, muc(0, [
        ("Hai trạm", "Hai trạm phát tín hiệu vô tuyến đặt tại A, B cách nhau 300 km, cùng phát tín hiệu với vận tốc 292\u00a0000 km/s. Một tàu thuỷ thu được tín hiệu từ A sớm hơn tín hiệu từ B là 0,0005 s. Viết phương trình chính tắc của hypebol chứa vị trí tàu thuỷ."),
        ("Gợi ý", GY + "độ lệch thời gian cho biết hiệu khoảng cách từ tàu đến hai trạm.")])
        + muc(1, [("Chọn gốc", "• Chọn gốc toạ độ là trung điểm của AB, trục hoành đi qua A, B."),
                  ("trừ M A", "• MB − MA = 292\u00a0000 · 0,0005 = 146 (km)."),
                  ("Tàu thuộc", "• Tàu thuộc hypebol có hai tiêu điểm A, B với 2a = 146, 2c = 300."),
                  (("a bằng bảy mươi ba", 0), "• a = 73, c = 150, b² = 150² − 73² = 17\u00a0171."),
                  ("Phương trình:", "• Phương trình: {f:x²|5\u00a0329} − {f:y²|17\u00a0171} = 1 (tàu ở nhánh gần trạm A).")]), 23)
    return ev


def s20():
    ev = [(0, "Bài bảy", khung(20, H4, "Bài tập 7.25. Khúc cua hình parabol", CAM))]
    o = (40, 94, 318, 407)
    ev += [hinh_o(0, "Bài bảy", "h20_de", o), hinh_o(1, "Câu a", "h20", o)]
    ev += the((371, 94, 550, 235), "ĐỀ BÀI", CAM, muc(0, [
        ("Khúc cua của một", "Khúc cua của một con đường có dạng hình parabol, điểm đầu vào khúc cua là A, điểm cuối là B, AB = 400 m."),
        ("Đỉnh parabol", "Đỉnh parabol (P) của khúc cua cách đường thẳng AB một khoảng 20 m và cách đều A, B."),
        ("Lập phương trình", "Lập phương trình chính tắc của (P) với 1 đơn vị đo trong mặt phẳng toạ độ tương ứng: a) 1 m; b) 1 km trên thực tế."),
        ("Gợi ý", GY + "đặt đỉnh parabol ở gốc toạ độ rồi tìm toạ độ B.")]), 19)
    ev += the((371, 335, 550, 166), "LỜI GIẢI", LUC, muc(1, [
        ("Chọn hệ", "Chọn hệ trục có O là đỉnh, Ox là trục đối xứng của (P); (P): y² = 2px."),
        ("Câu a", "a) B(20; 200): 200² = 2p · 20 nên 2p = 2\u00a0000. Vậy y² = 2\u00a0000x."),
        ("Câu b", "b) B(0,02; 0,2): 0,2² = 2p · 0,02 nên 2p = 2. Vậy y² = 2x.")]), 19)
    return ev


def s21():
    ev = [(0, "Mở rộng", khung(21, "MỞ RỘNG", "Em có biết? Hệ thống định vị LORAN", CAM))]
    ev.append(hinh_o(0, "Mở rộng", "h21", (40, 94, 362, 407)))
    ev += the((414, 94, 507, 407), "NGUYÊN LÍ HOẠT ĐỘNG", CAM, muc(0, [
        ("Hai trạm", "• Hai trạm phát sóng A, B cùng lúc phát tín hiệu. Tàu thuỷ đo {o:độ lệch thời gian} nhận tín hiệu."),
        ("Từ đó", "• Từ đó tính được hiệu khoảng cách từ tàu đến A và B. Tàu nằm trên một {o:nhánh hypebol} hoàn toàn xác định."),
        ("Với một cặp", "• Với một cặp trạm khác, ví dụ C, D, tàu nằm trên một nhánh hypebol thứ hai."),
        ("Vị trí của tàu", "• Vị trí của tàu là {o:giao điểm} của hai nhánh hypebol."),
        ("Đây chính", "Đây chính là ứng dụng của Bài tập 7.24.")]), 22)
    return ev


def s22():
    ev = [(0, "Sơ đồ", khung(22, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    tieu, ds = bang(*pt(40, 94), pt(176, 235, 235, 235), ["", "Elip", "Hypebol", "Parabol"], [
        ["{b:Định nghĩa}", "MF{_:1} + MF{_:2} = 2a (a > c)", "∣MF{_:1} − MF{_:2}∣ = 2a (a < c)", "MF = d(M, Δ)"],
        ["{b:Phương trình chính tắc}", f"{E} (a > b > 0)", f"{HY} (a, b > 0)", "y² = 2px (p > 0)"],
        ["{b:Hệ thức}", "c = {c:a² − b²}", "c = {c:a² + b²}", "p = d(F, Δ)"],
        ["{b:Tiêu điểm}", "(±c; 0)", "(±c; 0)", "F({f:p|2}; 0)"],
        ["{b:Tiêu cự / đường chuẩn}", "Tiêu cự 2c", "Tiêu cự 2c", "Đường chuẩn x = −{f:p|2}"]], 19, 46, TIM)
    ev.append((0, "Sơ đồ", tieu))
    cum = [("Về định nghĩa", "với elip", "với hypebol", "với parabol"),
           ("Phương trình chính tắc", ("elip", "Phương trình chính tắc"), ("hypebol", "Phương trình chính tắc"),
            ("parabol", "Phương trình chính tắc")),
           ("Hệ thức", ("elip", "Hệ thức"), ("hypebol", "Hệ thức"), ("parabol", "Hệ thức")),
           ("Tiêu điểm", ("elip và", "Tiêu điểm"), ("hypebol là", "Tiêu điểm"), ("parabol là", "Tiêu điểm")),
           (("Elip và hypebol có", 0), ("Elip và hypebol có", 0), ("hypebol có tiêu cự", 0), "còn parabol")]
    loi = Path("loi_doc_conic_p2_toan10.md").read_text(encoding="utf-8")
    doc = next(v for v in loi.split("\n\n") if v.startswith("Sơ đồ"))
    doc = re.sub(r"\[[^\[\]|]+\|([^\[\]|]+)\]", r"\1", doc)
    for hang, cac in zip(ds, cum):
        for o, c in zip(hang, cac):
            if isinstance(c, tuple) and isinstance(c[1], str):  # tìm sau mốc đầu hàng
                c = (c[0], vi_tri(doc, c[1]))
            ev.append((0, c, VGroup(*o)))
    return ev


def s23():
    return trang_ket([("Một, học", "{b:1.} Học thuộc định nghĩa và phương trình chính tắc của ba đường conic."),
                      ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 7.19 đến 7.25 (SGK trang 56)."),
                      ("Ba, ôn", "{b:3.} Ôn lại toàn bộ chương VII, chuẩn bị bài tập cuối chương."),
                      ("Chuẩn bị bài sau", "{o:Chuẩn bị bài sau:} Ôn tập chương 7.")])


class Conic1(BaiGiang):
    slide = [s1, s2, s3, s4a, s4b, s5, s6, s7, s8, s9a, s9b, s10, s11]
    so_doan = [1, 2, 2, 4, 2, 3, 4, 2, 1, 2, 2, 3, 4]
    loi_doc, giong = "loi_doc_conic_p1_toan10.md", "giong_conic_p1"
    ket, hieu_ung = False, True
    chu_chay = True


class Conic2(BaiGiang):
    slide = [s12, s13, s14, s15, s16, s17, s18a, s18b, s19a, s19b, s20, s21, s22, s23]
    so_doan = [2, 2, 2, 2, 1, 1, 2, 2, 4, 2, 2, 1, 1, 1]
    loi_doc, giong = "loi_doc_conic_p2_toan10.md", "giong_conic_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 12
    chu_chay = True
