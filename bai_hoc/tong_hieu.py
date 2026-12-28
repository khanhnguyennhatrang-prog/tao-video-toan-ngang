"""Bài 9 Tổng và hiệu của hai vectơ (Toán 10 KNTT), theo 18 slide PowerPoint, chia hai video.

Trong chữ, ⟨AB⟩ là vectơ AB (khung tự vẽ mũi tên).
"""

from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 9: Tổng và hiệu của hai vectơ",
        chan="Bài giảng điện tử Toán 10  •  Chương IV: Vectơ",
        so_trang=18, hinh="hinh_tong_hieu")

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG IV: VECTƠ", "BÀI 9 – PHẦN 1",
                     "TỔNG VÀ HIỆU\nCỦA HAI VECTƠ",
                     "Nguồn: SGK Toán 10 Tập 1, trang 51 – 54",
                     ["Thực hiện phép cộng, phép trừ vectơ.",
                      "Quy tắc ba điểm, hình bình hành, quy tắc hiệu.",
                      "Mô tả trung điểm, trọng tâm bằng vectơ.", "Tổng hợp lực, tổng hợp vận tốc."],
                     "h1", "bài chín", "tổng và hiệu",
                     cum_muc_tieu=["thực hiện được", "vận dụng quy tắc", "mô tả được", "biết tổng hợp"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Lái tàu thế nào để sang sông nhanh nhất?", CAM))]
    ev.append(hinh_o(0, "Hoạt động một", "h2", (40, 94, 376, 407)))
    ev += the((429, 94, 492, 127), "TÌNH HUỐNG", CAM, muc(0, [
        ("Một con tàu", "Một con tàu chuyển động từ bờ bên này sang bờ bên kia của một dòng sông với vận tốc riêng không đổi. Vận tốc dòng nước không đổi và đáng kể.")]), 19)
    ev += the((429, 234, 492, 127), "CÂU HỎI", XANH, muc(0, [
        ("Nếu không quan tâm", "Nếu không quan tâm đến điểm đến, cần giữ lái cho tàu tạo với bờ sông một góc bao nhiêu để tàu sang bờ bên kia {b:nhanh nhất}?")]), 19)
    ev += the((429, 373, 492, 128), "DẪN DẮT", NGOC, muc(0, [
        ("Vận tốc thực tế", "Vận tốc thực tế của tàu phụ thuộc vào vận tốc riêng của tàu và vận tốc dòng nước."),
        ("Ta cần", "Ta cần một phép toán “gộp” hai vectơ: {n:phép cộng vectơ}.")]), 19)
    return ev


def s3():
    ev = [(0, "Một, tổng", khung(3, H2, "1. Tổng của hai vectơ", NGOC))]
    ev.append(hinh_o(0, "Một, tổng", "h3", (40, 94, 477, 252)))
    ev += the((530, 94, 391, 252), "HĐ1", XANH, muc(0, [
        ("Với hai vectơ", "Với hai vectơ ⟨a⟩, ⟨b⟩ cho trước, vẽ ⟨AB⟩ = ⟨a⟩, ⟨BC⟩ = ⟨b⟩."),
        ("Lấy điểm A", "Lấy điểm A′ khác, vẽ ⟨A′B′⟩ = ⟨a⟩, ⟨B′C′⟩ = ⟨b⟩."),
        ("Hai vectơ A C và", "Hai vectơ ⟨AC⟩ và ⟨A′C′⟩ có mối quan hệ gì?"),
        ("Gợi ý", GY + "so sánh hướng và độ dài trên lưới ô vuông.")]) + muc(1, [
        ("Vectơ A C bằng", "{b:Lời giải.} ⟨AC⟩ = ⟨A′C′⟩."),
        ("Như vậy", "Kết quả không phụ thuộc vào cách chọn điểm A.")]), 19)
    ev += the((40, 359, 881, 142), "ĐỊNH NGHĨA", NGOC, muc(2, [
        ("Lấy một điểm", "Lấy một điểm A tuỳ ý, vẽ ⟨AB⟩ = ⟨a⟩, ⟨BC⟩ = ⟨b⟩."),
        ("Khi đó", "Khi đó ⟨AC⟩ được gọi là {n:tổng của hai vectơ} ⟨a⟩ và ⟨b⟩, kí hiệu ⟨a⟩ + ⟨b⟩."),
        ("Phép lấy tổng", "Phép lấy tổng của hai vectơ được gọi là {n:phép cộng vectơ}.")]), 22)
    return ev


def s4():
    ev = [(0, "Quy tắc ba điểm", khung(4, H2, "Quy tắc ba điểm và quy tắc hình bình hành", NGOC))]
    ev.append(hinh_o(0, "Quy tắc ba điểm", "h4a", (40, 94, 434, 194)))
    ev += the((40, 301, 434, 109), "QUY TẮC BA ĐIỂM", NGOC, muc(0, [
        ("Với ba điểm", "Với ba điểm bất kì A, B, C, ta có"),
        ("ta có vectơ", "{b:⟨AB⟩ + ⟨BC⟩ = ⟨AC⟩}")]), 22)
    ev.append(hinh_o(0, "Quy tắc hình bình hành", "h4b", (486, 94, 434, 194)))
    ev += the((486, 301, 434, 109), "QUY TẮC HÌNH BÌNH HÀNH", NGOC, muc(0, [
        ("Nếu A B C D", "Nếu ABCD là hình bình hành thì"),
        ("thì vectơ", "{b:⟨AB⟩ + ⟨AD⟩ = ⟨AC⟩}")]), 22)
    ev += the((40, 423, 881, 78), "HĐ2. VÌ SAO CÓ QUY TẮC HÌNH BÌNH HÀNH?", XANH, muc(0, [
        ("Gợi ý", GY + "thay ⟨AD⟩ bằng một vectơ bằng nó, rồi dùng quy tắc ba điểm.")]) + muc(1, [
        ("A B C D là hình", "{b:Lời giải.} ⟨AD⟩ = ⟨BC⟩ nên ⟨AB⟩ + ⟨AD⟩ = ⟨AB⟩ + ⟨BC⟩ = ⟨AC⟩.")]), 20)
    return ev


def s5():
    ev = [(0, "Tính chất", khung(5, H2, "Tính chất của phép cộng vectơ", NGOC))]
    ev.append(hinh_o(0, "Trên hình a", "h5a", (40, 94, 256, 229)))
    ev.append(hinh_o(0, "Trên hình b", "h5b", (309, 94, 271, 229)))
    ev += the((593, 94, 328, 229), "HĐ3", XANH, muc(0, [
        ("Trên hình a", "a) Chỉ ra ⟨a⟩ + ⟨b⟩ và ⟨b⟩ + ⟨a⟩."),
        ("Trên hình b", "b) Chỉ ra (⟨a⟩ + ⟨b⟩) + ⟨c⟩ và ⟨a⟩ + (⟨b⟩ + ⟨c⟩)."),
        ("Gợi ý", GY + "đi theo các mũi tên nối đuôi nhau.")]) + muc(1, [
        ("Trên hình a", "{b:Lời giải.} a) Đều bằng ⟨AC⟩."),
        ("cả hai tổng", "b) Đều bằng ⟨AD⟩.")]), 19)
    ev += the((40, 336, 434, 165), "TÍNH CHẤT", NGOC, muc(2, [
        ("Giao hoán", "• Giao hoán: ⟨a⟩ + ⟨b⟩ = ⟨b⟩ + ⟨a⟩"),
        ("Kết hợp", "• Kết hợp: (⟨a⟩ + ⟨b⟩) + ⟨c⟩ = ⟨a⟩ + (⟨b⟩ + ⟨c⟩)"),
        ("Vectơ không:", "• Vectơ-không: ⟨a⟩ + ⟨0⟩ = ⟨0⟩ + ⟨a⟩ = ⟨a⟩")]), 21)
    ev += the((486, 336, 434, 165), "CHÚ Ý", CAM, muc(2, [
        ("Chú ý", "Ta viết ⟨a⟩ + ⟨b⟩ + ⟨c⟩ và gọi là {o:tổng của ba vectơ}."),
        ("Tổng của nhiều", "Tổng của nhiều vectơ cũng viết được mà không cần dùng dấu ngoặc.")]), 21)
    return ev


def s6():
    ev = [(0, "Ví dụ một", khung(6, H2, "Ví dụ 1 và Luyện tập 1", NGOC))]
    ev += the((40, 94, 434, 271), "VÍ DỤ 1", XANH, muc(0, [
        ("Cho hình vuông", "Hình vuông ABCD cạnh 1. Tính độ dài của ⟨AB⟩ + ⟨CB⟩ và ⟨AB⟩ + ⟨DC⟩ + ⟨BD⟩."),
        ("Gợi ý", GY + "thay bằng vectơ bằng nó, hoặc đổi thứ tự, để dùng quy tắc ba điểm.")]) + muc(1, [
        ("Vectơ A B bằng", "{b:Lời giải.} ⟨AB⟩ = ⟨DC⟩ nên ⟨AB⟩ + ⟨CB⟩ = ⟨DC⟩ + ⟨CB⟩ = ⟨DB⟩."),
        ("Độ dài của nó", "Vậy |⟨AB⟩ + ⟨CB⟩| = DB = {g:√2}."),
        ("Tổng thứ hai", "⟨AB⟩ + ⟨DC⟩ + ⟨BD⟩ = (⟨AB⟩ + ⟨BD⟩) + ⟨DC⟩ = ⟨AD⟩ + ⟨DC⟩ = ⟨AC⟩."),
        ("Do đó", "Độ dài cần tìm: AC = {g:√2}.")]), 19)
    ev.append(hinh_o(1, "Lời giải", "h6b", (40, 372, 434, 129)))
    ev += the((486, 94, 434, 271), "LUYỆN TẬP 1", NGOC, muc(2, [
        ("Cho hình thoi", "Hình thoi ABCD cạnh 1, góc BAD = 120°. Tính độ dài của ⟨CB⟩ + ⟨CD⟩ và ⟨DB⟩ + ⟨CD⟩ + ⟨BA⟩."),
        ("Gợi ý", GY + "quy tắc hình bình hành; đổi thứ tự; chú ý tam giác ABC.")]) + muc(3, [
        ("Vectơ C B cộng", "{b:Lời giải.} ⟨CB⟩ + ⟨CD⟩ = ⟨CA⟩."),
        ("Tam giác A B C", "Tam giác ABC đều nên độ dài bằng CA = {g:1}."),
        ("Tổng thứ hai", "⟨DB⟩ + ⟨CD⟩ + ⟨BA⟩ = (⟨CD⟩ + ⟨DB⟩) + ⟨BA⟩"),
        ("Kết quả", "= ⟨CB⟩ + ⟨BA⟩ = ⟨CA⟩."),
        ("Do đó", "Độ dài cần tìm bằng {g:1}.")]), 19)
    ev.append(hinh_o(3, "Lời giải", "h6a", (486, 372, 434, 129)))
    return ev


def s7():
    ev = [(0, "Hai, hiệu", khung(7, H2, "2. Hiệu của hai vectơ", NGOC))]
    ev.append(hinh_o(0, "Hai, hiệu", "h7", (40, 94, 391, 205)))
    ev += the((443, 94, 477, 205), "HĐ4", XANH, muc(0, [
        ("Thế nào là", "Thế nào là hai lực cân bằng?"),
        ("Nếu dùng hai", "Nếu dùng hai vectơ để biểu diễn hai lực cân bằng thì hai vectơ này có quan hệ gì?"),
        ("Gợi ý", GY + "xét phương, hướng và độ lớn của hai lực kéo.")]) + muc(1, [
        ("Hai lực cân bằng là", "{b:Lời giải.} Cùng tác dụng vào một vật, cùng phương, ngược hướng, cùng độ lớn."),
        ("Hai vectơ biểu diễn", "Hai vectơ đó có cùng độ dài và {g:ngược hướng}.")]), 19)
    ev += the((40, 311, 434, 190), "VECTƠ ĐỐI", NGOC, muc(2, [
        ("Vectơ đối", "• Vectơ cùng độ dài, ngược hướng với ⟨a⟩ gọi là {n:vectơ đối} của ⟨a⟩, kí hiệu −⟨a⟩."),
        ("Vectơ không là", "• ⟨0⟩ là vectơ đối của chính nó."),
        ("Hai vectơ đối nhau", "• Hai vectơ đối nhau khi và chỉ khi tổng của chúng bằng ⟨0⟩.")]), 20)
    ev += the((486, 311, 434, 190), "HIỆU CỦA HAI VECTƠ", CAM, muc(2, [
        ("Hiệu của hai", "Vectơ ⟨a⟩ + (−⟨b⟩) gọi là {o:hiệu} của hai vectơ ⟨a⟩ và ⟨b⟩, kí hiệu ⟨a⟩ − ⟨b⟩."),
        ("Phép lấy hiệu", "Phép lấy hiệu gọi là {o:phép trừ vectơ}."),
        ("Nếu b cộng", "Nếu ⟨b⟩ + ⟨c⟩ = ⟨a⟩ thì ⟨a⟩ − ⟨b⟩ = ⟨c⟩.")]), 20)
    return ev


def s8():
    ev = [(0, "Quy tắc hiệu", khung(8, H2, "Quy tắc hiệu và Ví dụ 2", NGOC))]
    ev.append(hinh_o(0, "Quy tắc hiệu", "h8", (40, 94, 289, 217)))
    ev += the((342, 94, 579, 217), "QUY TẮC HIỆU", NGOC, muc(0, [
        ("Với ba điểm", "Với ba điểm O, M, N, ta có"),
        ("ta có vectơ", "{b:⟨MN⟩ = ⟨ON⟩ − ⟨OM⟩}"),
        ("Mẹo nhớ", "Mẹo nhớ: {o:điểm cuối trừ điểm đầu}."),
        ("Vì sao", "{n:Vì sao?} ⟨MN⟩ = ⟨MO⟩ + ⟨ON⟩"),
        ("mà vectơ M O", "= (−⟨OM⟩) + ⟨ON⟩ = ⟨ON⟩ − ⟨OM⟩.")]), 22)
    ev += the((40, 323, 434, 178), "VÍ DỤ 2", XANH, muc(1, [
        ("Cho hình bình hành", "Cho hình bình hành ABCD và một điểm O bất kì. Chứng minh rằng ⟨OB⟩ − ⟨OA⟩ = ⟨OC⟩ − ⟨OD⟩."),
        ("Gợi ý", GY + "áp dụng quy tắc hiệu cho từng vế.")]), 20)
    ev += the((486, 323, 434, 178), "LỜI GIẢI", LUC, muc(2, [
        ("Theo quy tắc", "• ⟨OB⟩ − ⟨OA⟩ = ⟨AB⟩"),
        ("còn vectơ", "• ⟨OC⟩ − ⟨OD⟩ = ⟨DC⟩"),
        ("Mà A B C D", "• ABCD là hình bình hành nên ⟨AB⟩ = ⟨DC⟩."),
        ("Vậy hai vế", "• Vậy {g:⟨OB⟩ − ⟨OA⟩ = ⟨OC⟩ − ⟨OD⟩}.")]), 20)
    return ev


def s9():
    ev = [(0, "Ví dụ ba", khung(9, H2, "Ví dụ 3. Trung điểm và trọng tâm", NGOC))]
    ev.append(hinh_o(0, "Câu a", "h9a", (559, 94, 362, 142)))
    ev += the((40, 94, 506, 142), "CÂU a", XANH, muc(0, [
        ("Chứng minh", "Chứng minh: nếu I là trung điểm của đoạn thẳng AB thì ⟨IA⟩ + ⟨IB⟩ = ⟨0⟩."),
        ("Gợi ý", GY + "so sánh độ dài và hướng của ⟨IA⟩, ⟨IB⟩.")]) + muc(1, [
        ("Hai vectơ I A", "{b:Lời giải.} ⟨IA⟩, ⟨IB⟩ cùng độ dài, ngược hướng nên đối nhau."),
        ("Suy ra", "Suy ra {g:⟨IA⟩ + ⟨IB⟩ = ⟨0⟩}.")]), 19)
    ev.append(hinh_o(2, "Câu b", "h9b", (559, 248, 362, 253)))
    ev += the((40, 248, 506, 253), "CÂU b", NGOC, muc(2, [
        ("Chứng minh", "Chứng minh: nếu G là trọng tâm tam giác ABC thì ⟨GA⟩ + ⟨GB⟩ + ⟨GC⟩ = ⟨0⟩."),
        ("Gợi ý", GY + "gọi AI là trung tuyến, lấy D đối xứng với G qua I.")]) + muc(3, [
        ("Ta có G A", "{b:Lời giải.} GA = 2GI."),
        ("Vì D đối xứng", "GBDC là hình bình hành và GA = GD."),
        ("Hai vectơ G A", "⟨GA⟩, ⟨GD⟩ đối nhau nên ⟨GA⟩ + ⟨GD⟩ = ⟨0⟩."),
        ("Trong hình bình hành G B D C", "Trong hình bình hành GBDC: ⟨GB⟩ + ⟨GC⟩ = ⟨GD⟩."),
        ("Vậy vectơ", "Vậy {g:⟨GA⟩ + ⟨GB⟩ + ⟨GC⟩} = ⟨GA⟩ + ⟨GD⟩ = {g:⟨0⟩}.")]), 19)
    return ev


# ---------- Phần 2 ----------
def s10():
    ev = [(0, "Luyện tập hai", khung(10, H3, "Luyện tập 2", XANH))]
    ev.append(hinh_o(0, "Luyện tập hai", "h10", (40, 94, 347, 407)))
    ev += the((400, 94, 521, 155), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho tứ giác", "Cho tứ giác ABCD. Gọi M, N lần lượt là trung điểm của các cạnh AB, CD và O là trung điểm của MN."),
        ("Chứng minh", "Chứng minh rằng ⟨OA⟩ + ⟨OB⟩ + ⟨OC⟩ + ⟨OD⟩ = ⟨0⟩."),
        ("Gợi ý", GY + "chèn điểm M vào ⟨OA⟩, ⟨OB⟩; chèn điểm N vào ⟨OC⟩, ⟨OD⟩.")]), 20)
    ev += the((400, 261, 521, 240), "LỜI GIẢI", LUC, muc(1, [
        ("Do M", "Do M, N, O là trung điểm của AB, CD, MN nên"),
        ("tổng hai vectơ M A", "⟨MA⟩ + ⟨MB⟩ = ⟨0⟩,  ⟨NC⟩ + ⟨ND⟩ = ⟨0⟩,  ⟨OM⟩ + ⟨ON⟩ = ⟨0⟩."),
        ("Ta viết", "⟨OA⟩ + ⟨OB⟩ + ⟨OC⟩ + ⟨OD⟩"),
        ("vectơ O B bằng", "= (⟨OM⟩+⟨MA⟩) + (⟨OM⟩+⟨MB⟩) + (⟨ON⟩+⟨NC⟩) + (⟨ON⟩+⟨ND⟩)"),
        ("Cộng lại", "= 2(⟨OM⟩+⟨ON⟩) + (⟨MA⟩+⟨MB⟩) + (⟨NC⟩+⟨ND⟩) = {g:⟨0⟩}.")]), 19)
    return ev


def s11():
    ev = [(0, "Tổng hợp lực", khung(11, H2, "Tổng hợp lực, tổng hợp vận tốc", NGOC))]
    ev.append(hinh_o(0, "Tổng hợp lực", "h11", (40, 94, 318, 292)))
    ev += the((371, 94, 550, 137), "TỔNG HỢP LỰC", NGOC, muc(0, [
        ("Nếu hai lực", "Nếu hai lực cùng tác động vào chất điểm A, biểu diễn bởi ⟨u_1⟩, ⟨u_2⟩, thì hợp lực tác động vào A được biểu diễn bởi {n:⟨u_1⟩ + ⟨u_2⟩}.")]), 20)
    ev += the((371, 244, 550, 142), "TỔNG HỢP VẬN TỐC", XANH, muc(0, [
        ("Nếu vận tốc", "Nếu vận tốc riêng của thuyền (so với dòng nước) là ⟨v_r⟩, vận tốc dòng nước (so với bờ) là ⟨v_n⟩"),
        ("thì vận tốc thực", "thì vận tốc thực tế của thuyền (so với bờ) là {b:⟨v_r⟩ + ⟨v_n⟩}.")]), 20)
    ev += the((40, 399, 881, 102), "EM CÓ BIẾT?", CAM, muc(0, [
        ("Em có biết", "Trong Vật lí, trọng tâm của một vật là điểm đặt của trọng lực tác dụng lên vật đó."),
        ("Với một vật", "Với một vật mỏng hình đa giác A₁A₂…Aₙ, trọng tâm là điểm G thoả mãn ⟨GA_1⟩ + ⟨GA_2⟩ + … + ⟨GA_n⟩ = ⟨0⟩.")]), 20)
    return ev


def s12():
    ev = [(0, "Ví dụ bốn", khung(12, "VẬN DỤNG", "Ví dụ 4. Giải bài toán con tàu sang sông", CAM))]
    ev.append(hinh_o(0, "Ví dụ bốn", "h2", (40, 94, 376, 407)))
    ev += the((429, 94, 492, 407), "ĐỀ BÀI", XANH, muc(0, [
        ("Một con tàu", "Một con tàu chuyển động từ bờ bên này sang bờ bên kia của một dòng sông với vận tốc riêng không đổi, vận tốc dòng nước không đổi và đáng kể."),
        ("Cần giữ lái", "Cần giữ lái cho tàu tạo với bờ một góc bao nhiêu để tàu sang bờ bên kia {b:nhanh nhất}?"),
        ("Gợi ý", GY + "biểu diễn vận tốc thực tế là tổng của hai vận tốc, rồi tính thời gian sang sông theo đoạn đường của vận tốc riêng.")]), 22)
    # hình và thẻ lời giải vẽ đè lên đề khi hết 2 giây
    ev.append(hinh_o(1, "Lời giải", "h12", (40, 94, 376, 407)))
    ev += the((429, 94, 492, 407), "LỜI GIẢI", LUC, muc(1, [
        ("Hai bờ sông", "• Hai bờ là hai đường thẳng song song d₁, d₂. Tàu xuất phát từ A ∈ d₁, giữ lái tạo với bờ góc α."),
        ("Vẽ vectơ", "• Vẽ ⟨AM⟩ = ⟨v_r⟩, ⟨MN⟩ = ⟨v_n⟩."),
        ("Vận tốc thực tế", "• Vận tốc thực tế: ⟨v⟩ = ⟨v_r⟩ + ⟨v_n⟩ = ⟨AN⟩."),
        ("Đường thẳng A N", "• AN, AM cắt d₂ tại B, C."),
        ("Thời gian sang", "• Thời gian sang sông: AB/AN = AC/AM."),
        ("Vì A M", "• AM không đổi nên thời gian nhỏ nhất ⇔ AC nhỏ nhất ⇔ AC ⊥ d₂."),
        ("Vậy để tàu", "Vậy cần giữ lái để tàu luôn {g:vuông góc với bờ}.")]), 20)
    return ev


def s13():
    ev = [(0, "Vận dụng", khung(13, H4, "Vận dụng. Kéo pháo lên dốc", CAM))]
    ev.append(hinh_o(0, "Vận dụng", "h13", (40, 94, 347, 407)))
    ev += the((400, 94, 521, 170), "ĐỀ BÀI", CAM, muc(0, [
        ("Tính lực kéo", "Tính lực kéo cần thiết để kéo một khẩu pháo"),
        ("có trọng lượng", "có trọng lượng 22 148 N lên một con dốc nghiêng 30° so với phương nằm ngang."),
        ("Nếu lực kéo", "Nếu lực kéo của mỗi người bằng 100 N thì cần tối thiểu bao nhiêu người?"),
        ("Gợi ý", GY + "phân tích trọng lực theo phương dọc dốc và phương vuông góc với dốc.")]), 20)
    ev += the((400, 276, 521, 225), "LỜI GIẢI", LUC, muc(1, [
        ("Khẩu pháo chịu", "• Ba lực: trọng lực ⟨P⟩, phản lực ⟨w⟩ và lực kéo ⟨F⟩."),
        ("Độ lớn phản lực", "• |⟨w⟩| = |⟨P⟩|·cos 30°."),
        ("Để kéo được", "• Lực kéo cân bằng với thành phần của trọng lực dọc theo dốc:"),
        ("Vậy độ lớn", "|⟨F⟩| = |⟨P⟩|·sin 30° = 11 074 (N)."),
        ("Lấy kết quả", "• Số người: 11 074 : 100 = 110,74."),
        ("Vậy cần", "• Cần tối thiểu {g:111 người}.")]), 20)
    return ev


def s14():
    ev = [(0, "Bài tập bốn chấm sáu", khung(14, H3, "Bài tập 4.6 và 4.7 (SGK trang 54)", XANH))]
    ev += the((40, 94, 376, 197), "BÀI 4.6", XANH, muc(0, [
        ("Cho bốn điểm", "Cho bốn điểm A, B, C, D. Chứng minh rằng:"),
        ("câu a", "a) ⟨AB⟩ + ⟨BC⟩ + ⟨CD⟩ + ⟨DA⟩ = ⟨0⟩"),
        ("Câu b", "b) ⟨AC⟩ − ⟨AD⟩ = ⟨BC⟩ − ⟨BD⟩"),
        ("Gợi ý", GY + "a) quy tắc ba điểm; b) quy tắc hiệu.")]), 19)
    ev += the((40, 304, 376, 197), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) ⟨AB⟩ + ⟨BC⟩ = ⟨AC⟩, ⟨CD⟩ + ⟨DA⟩ = ⟨CA⟩."),
        ("Tổng của vectơ", "⟨AC⟩ + ⟨CA⟩ = ⟨AA⟩ = {g:⟨0⟩}."),
        ("Câu b", "b) Cả hai vế đều bằng {g:⟨DC⟩}, suy ra điều phải chứng minh.")]), 19)
    ev += the((429, 94, 261, 197), "BÀI 4.7", NGOC, muc(2, [
        ("Cho hình bình hành", "Cho hình bình hành ABCD. Tìm điểm M để ⟨BM⟩ = ⟨AB⟩ + ⟨AD⟩."),
        ("Tìm mối", "Tìm mối quan hệ giữa ⟨CD⟩ và ⟨CM⟩."),
        ("Gợi ý", GY + "thu gọn ⟨AB⟩ + ⟨AD⟩ trước.")]), 19)
    ev.append(hinh_o(3, "Lời giải", "h14", (703, 94, 218, 197)))
    ev += the((429, 304, 492, 197), "LỜI GIẢI", LUC, muc(3, [
        ("Vectơ A B cộng", "• ⟨AB⟩ + ⟨AD⟩ = ⟨AC⟩ nên ⟨BM⟩ = ⟨AC⟩."),
        ("Vậy M", "• M là đỉnh thứ tư của hình bình hành ABMC."),
        ("Khi đó", "• ⟨CM⟩ = ⟨AB⟩ = ⟨DC⟩."),
        ("Do đó", "• ⟨CD⟩ và ⟨CM⟩ {g:đối nhau} (C là trung điểm của DM).")]), 19)
    return ev


def s15a():
    ev = [(0, "Bài tập bốn chấm tám", khung(15, H3, "Bài tập 4.8 và 4.9", XANH))]
    ev += the((40, 94, 881, 190), "BÀI 4.8", XANH, muc(0, [
        ("Cho tam giác", "Cho tam giác đều ABC cạnh a. Tính độ dài của ⟨AB⟩ − ⟨AC⟩ và ⟨AB⟩ + ⟨AC⟩."),
        ("Gợi ý", GY + "quy tắc hiệu cho ý thứ nhất, hình bình hành cho ý thứ hai.")]) + muc(1, [
        ("Vectơ A B trừ", "{b:Lời giải.} ⟨AB⟩ − ⟨AC⟩ = ⟨CB⟩ nên |⟨AB⟩ − ⟨AC⟩| = {g:a}."),
        ("Dựng hình", "Dựng hình bình hành ABDC thì ⟨AB⟩ + ⟨AC⟩ = ⟨AD⟩."),
        ("A D bằng", "AD bằng hai lần đường cao nên |⟨AB⟩ + ⟨AC⟩| = {g:a√3}.")]), 21)
    ev.append(hinh_o(2, "Bài tập bốn chấm chín", "h15a", (707, 296, 214, 205)))
    ev += the((40, 296, 654, 205), "BÀI 4.9", NGOC, muc(2, [
        ("Hai lực F", "Hai lực ⟨F_1⟩, ⟨F_2⟩ cùng tác động lên một vật, tạo với nhau góc 120°, |⟨F_1⟩| = 3 N, |⟨F_2⟩| = 2 N. Tính độ lớn của hợp lực."),
        ("Gợi ý", GY + "quy tắc hình bình hành, rồi định lí côsin.")]) + muc(3, [
        ("Hợp lực là", "{b:Lời giải.} Hợp lực là đường chéo hình bình hành."),
        ("Góc của tam giác", "Góc của tam giác cần xét bằng 60°."),
        ("Theo định lí", "|⟨F_1⟩ + ⟨F_2⟩|² = 3² + 2² − 2·3·2·cos 60° = 7."),
        ("Vậy độ lớn", "Độ lớn hợp lực: {g:√7 N}.")]), 20)
    return ev


def s15b():
    ev = [(0, "Bài tập bốn chấm mười", khung(15, H3, "Bài tập 4.10", XANH))]
    ev.append(hinh_o(0, "Bài tập bốn chấm mười", "h15b", (40, 94, 434, 407)))
    ev += the((486, 94, 434, 250), "BÀI 4.10", CAM, muc(0, [
        ("Hai tàu có", "Hai tàu có vận tốc riêng cùng độ lớn, luôn tạo với bờ cùng một góc nhọn, nhưng một tàu hướng xuống hạ lưu, một tàu hướng lên thượng nguồn."),
        ("Tàu nào", "Tàu nào sang bờ bên kia trước?"),
        ("Gợi ý", GY + "so sánh thành phần vận tốc vuông góc với bờ của hai tàu.")]), 21)
    ev += the((486, 356, 434, 145), "LỜI GIẢI", LUC, muc(1, [
        ("Hai tàu sang", "Hai tàu sang bờ bên kia {g:cùng một lúc},"),
        ("vì thành phần", "vì thành phần vận tốc vuông góc với bờ bằng nhau,"),
        ("còn dòng nước", "còn dòng nước chỉ đẩy tàu dọc theo bờ.")]), 21)
    return ev


def s16():
    ev = [(0, "Trắc nghiệm", khung(16, "TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))]
    return ev + trac_nghiem([
        ("Cho ba điểm A, B, C bất kì. Đẳng thức nào đúng?", "nhớ quy tắc hiệu.",
         ["⟨AB⟩ − ⟨AC⟩ = ⟨BC⟩", "⟨AB⟩ − ⟨AC⟩ = ⟨CB⟩", "⟨AB⟩ + ⟨AC⟩ = ⟨BC⟩", "⟨AB⟩ + ⟨CA⟩ = ⟨BC⟩"], 1,
         "Quy tắc hiệu: ⟨AB⟩ − ⟨AC⟩ = ⟨CB⟩.", "Câu một", "Theo quy tắc"),
        ("Hình chữ nhật ABCD có AB = 3, AD = 4. Độ dài của ⟨AB⟩ + ⟨AD⟩ là", "dùng quy tắc hình bình hành.",
         ["7", "1", "5", "25"], 2,
         "|⟨AB⟩ + ⟨AD⟩| = AC = √(3² + 4²) = 5.", "Câu hai", "Vì tổng")])


def s17():
    ev = [(0, "Tổng kết", khung(17, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("TỔNG VÀ HIỆU", [
        ("Phép cộng", "PHÉP CỘNG", XANH, ["• Ba điểm: ⟨AB⟩ + ⟨BC⟩ = ⟨AC⟩", "• Hình bình hành: ⟨AB⟩ + ⟨AD⟩ = ⟨AC⟩"]),
        ("Tính chất", "TÍNH CHẤT", NGOC, ["• Giao hoán, kết hợp.", "• ⟨a⟩ + ⟨0⟩ = ⟨a⟩"]),
        ("Phép trừ", "PHÉP TRỪ", CAM, ["• ⟨a⟩ − ⟨b⟩ = ⟨a⟩ + (−⟨b⟩)", "• ⟨MN⟩ = ⟨ON⟩ − ⟨OM⟩"]),
        ("Ứng dụng", "ỨNG DỤNG", TIM, ["• I là trung điểm AB: ⟨IA⟩ + ⟨IB⟩ = ⟨0⟩", "• G là trọng tâm: ⟨GA⟩ + ⟨GB⟩ + ⟨GC⟩ = ⟨0⟩", "• Tổng hợp lực, vận tốc."])],
        "Tổng kết")


def s18():
    return trang_ket([
        ("Một, học", "{b:1.} Học thuộc quy tắc ba điểm, quy tắc hình bình hành, quy tắc hiệu."),
        ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 4.6 đến 4.10 (SGK trang 54)."),
        ("Ba, vẽ", "{b:3.} Vẽ hình minh hoạ hợp lực của hai lực vuông góc có độ lớn 6 N và 8 N, rồi tính độ lớn hợp lực."),
        ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Bài 10. Tích của một vectơ với một số.")])


class TongHieu1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
    so_doan = [1, 1, 3, 2, 3, 4, 3, 3, 4]
    loi_doc, giong = "loi_doc_tong_hieu_p1_toan10.md", "giong_tong_hieu_p1"
    ket, hieu_ung = False, True


class TongHieu2(BaiGiang):
    slide = [s10, s11, s12, s13, s14, s15a, s15b, s16, s17, s18]
    so_doan = [2, 1, 2, 2, 4, 4, 2, 4, 1, 1]
    loi_doc, giong = "loi_doc_tong_hieu_p2_toan10.md", "giong_tong_hieu_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 10
