"""Bài 10 Tích của một vectơ với một số (Toán 10 KNTT), theo 18 slide PowerPoint, chia hai video.

Trong chữ, ⟨AB⟩ là vectơ AB (khung tự vẽ mũi tên). Hình "*_de" là bản chưa lộ đáp án.
"""

from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 10: Tích của một vectơ với một số",
        chan="Bài giảng điện tử Toán 10  •  Chương IV: Vectơ",
        so_trang=18, hinh="hinh_tich_vecto")

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG IV: VECTƠ", "BÀI 10 – PHẦN 1",
                     "TÍCH CỦA MỘT VECTƠ\nVỚI MỘT SỐ",
                     "Nguồn: SGK Toán 10 Tập 1, trang 55 – 59",
                     ["Thực hiện phép nhân vectơ với một số.", "Mô tả quan hệ cùng phương, cùng hướng.",
                      "Phân tích một vectơ theo hai vectơ không cùng phương.", "Ứng dụng: trọng tâm, khối tâm, lực."],
                     "h1", "hôm nay", "bài mười",
                     cum_muc_tieu=["thực hiện được", "mô tả được", "phân tích được", "ứng dụng vào"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Đặt trụ đỡ ở đâu để đòn bẩy cân bằng?", CAM))]
    ev.append(hinh_o(0, "Hoạt động một", "h2_de", (40, 94, 463, 258)))
    ev += the((515, 94, 406, 258), "TÌNH HUỐNG", CAM, muc(0, [
        ("Với mỗi cặp", "Với mỗi cặp vật đặt trên hai đầu của cánh tay đòn AB, luôn có duy nhất một điểm M thuộc AB để nếu đặt trụ đỡ tại M thì cánh tay đòn cân bằng."),
        ("Trong Vật lí", "Trong Vật lí, M được gọi là điểm {o:khối tâm} của hệ chất điểm.")]), 20)
    ev += the((40, 365, 434, 136), "DỰ ĐOÁN", XANH, muc(0, [
        ("Hãy dự đoán", "Điểm M gần vật nặng hay vật nhẹ hơn?"),
        ("Gợi ý", GY + "người nặng ngồi ở đâu thì bập bênh thăng bằng?")]) + muc(1, [
        ("Đáp án", "{b:Đáp án.} Gần vật {b:nặng} hơn.")]), 20)
    ev.append(hinh_o(1, "Đáp án", "h2", (40, 94, 463, 258)))
    ev += the((486, 365, 434, 136), "VẤN ĐỀ", NGOC, muc(1, [
        ("Vậy làm thế nào", "Làm thế nào để xác định chính xác vị trí của M khi biết khối lượng hai vật? Bài học này sẽ cho ta câu trả lời.")]), 20)
    return ev


def s3():
    ev = [(0, "Một, tích", khung(3, H2, "1. Tích của một vectơ với một số dương", NGOC))]
    ev.append(hinh_o(0, "Một, tích", "h3a_de", (559, 94, 362, 216)))
    ev += the((40, 94, 506, 216), "HĐ1", XANH, muc(0, [
        ("Cho vectơ", "Cho ⟨AB⟩ = ⟨a⟩. Xác định điểm C sao cho ⟨BC⟩ = ⟨a⟩."),
        ("Câu a", "a) Tìm mối quan hệ giữa ⟨AC⟩ và ⟨a⟩ + ⟨a⟩."),
        ("Câu b", "b) ⟨a⟩ + ⟨a⟩ quan hệ thế nào về hướng và độ dài với ⟨a⟩?"),
        ("Gợi ý", GY + "đặt tiếp vectơ bằng ⟨a⟩ sau B, dùng quy tắc ba điểm.")]) + muc(1, [
        ("Câu a", "{b:Lời giải.} a) ⟨a⟩ + ⟨a⟩ = ⟨AB⟩ + ⟨BC⟩ = ⟨AC⟩."),
        ("Câu b", "b) Cùng hướng với ⟨a⟩, độ dài bằng 2|⟨a⟩|.")]), 19)
    ev.append(hinh_o(1, "Lời giải", "h3a", (559, 94, 362, 216)))
    ev.append(hinh_o(2, "Định nghĩa", "h3b", (559, 322, 362, 179)))
    ev += the((40, 322, 506, 179), "ĐỊNH NGHĨA (k > 0)", NGOC, muc(2, [
        ("Tích của", "Tích của vectơ ⟨a⟩ ≠ ⟨0⟩ với số thực k > 0 là một vectơ, kí hiệu k⟨a⟩, {n:cùng hướng} với ⟨a⟩ và có độ dài bằng k|⟨a⟩|."),
        ("Câu hỏi", "{b:Câu hỏi.} 1⟨a⟩ và ⟨a⟩ có bằng nhau không?"),
        ("Gợi ý", GY + "kiểm tra cả hướng và độ dài.")]) + muc(3, [
        ("Đáp án", "{g:Có}, vì cùng hướng và cùng độ dài.")]), 20)
    return ev


def s4():
    ev = [(0, "Tích của một vectơ", khung(4, H2, "Tích của một vectơ với một số âm", NGOC))]
    ev.append(hinh_o(0, "Hoạt động hai", "h4a", (559, 94, 362, 226)))
    ev += the((40, 94, 506, 226), "HĐ2", XANH, muc(0, [
        ("Trên trục số", "Trên trục số, O, A, M, N biểu thị các số 0; 1; √2; −√2."),
        ("Hãy so sánh", "So sánh hướng và độ dài của ⟨OM⟩, ⟨ON⟩ với ⟨a⟩ = ⟨OA⟩."),
        ("Gợi ý", GY + "M, N cùng phía hay khác phía với A so với O, cách O bao xa?")]) + muc(1, [
        ("Vectơ O M cùng", "{b:Lời giải.} ⟨OM⟩ cùng hướng ⟨a⟩, |⟨OM⟩| = √2|⟨a⟩| nên ⟨OM⟩ = √2⟨OA⟩."),
        ("Vectơ O N ngược", "⟨ON⟩ ngược hướng ⟨a⟩, |⟨ON⟩| = √2|⟨a⟩|."),
        ("Ta viết", "Ta viết ⟨ON⟩ = −√2⟨OA⟩.")]), 19)
    ev.append(hinh_o(2, "Định nghĩa", "h4b", (559, 333, 362, 168)))
    ev += the((40, 333, 506, 168), "ĐỊNH NGHĨA (k < 0)", NGOC, muc(2, [
        ("Tích của", "Tích của vectơ ⟨a⟩ ≠ ⟨0⟩ với số thực k < 0 là một vectơ, kí hiệu k⟨a⟩, {n:ngược hướng} với ⟨a⟩ và có độ dài bằng (−k)|⟨a⟩|."),
        ("Quy ước", "Quy ước: k⟨a⟩ = ⟨0⟩ nếu ⟨a⟩ = ⟨0⟩ hoặc k = 0.")]), 20)
    return ev


def s5():
    ev = [(0, "Minh họa", khung(5, H2, "Nhận xét và Ví dụ 1", NGOC))]
    ev.append(hinh_o(0, "Minh họa", "h5", (40, 94, 318, 235)))
    ev += the((371, 94, 550, 92), "MINH HOẠ", NGOC, muc(0, [
        ("Hai trung tuyến", "Hai trung tuyến AM, BN của tam giác ABC cắt nhau tại G."),
        ("Ta có vectơ", "Ta có ⟨GA⟩ = −2⟨GM⟩, ⟨MN⟩ = −1/2 ⟨AB⟩.")]), 19)
    ev += the((371, 198, 550, 144), "NHẬN XÉT", CAM, muc(0, [
        ("Nhận xét", "k⟨a⟩ có độ dài |k|·|⟨a⟩|; cùng hướng ⟨a⟩ nếu k ≥ 0, ngược hướng nếu ⟨a⟩ ≠ ⟨0⟩ và k < 0."),
        ("Câu hỏi", "{b:Câu hỏi.} −⟨a⟩ và (−1)⟨a⟩ có quan hệ gì?"),
        ("Gợi ý", GY + "so sánh hướng và độ dài với ⟨a⟩.")]) + muc(1, [
        ("Đáp án", "{g:Hai vectơ bằng nhau.}")]), 19)
    ev += the((40, 354, 881, 147), "VÍ DỤ 1. ĐIỀU KIỆN CÙNG PHƯƠNG", XANH, muc(2, [
        ("Chứng minh", "Chứng minh: ⟨a⟩ và ⟨b⟩ (⟨b⟩ ≠ ⟨0⟩) cùng phương khi và chỉ khi có số k để ⟨a⟩ = k⟨b⟩."),
        ("Gợi ý", GY + "chứng minh hai chiều; chiều ngược lại chọn k theo tỉ số hai độ dài.")]) + muc(3, [
        ("Nếu a bằng", "• Nếu ⟨a⟩ = k⟨b⟩ thì ⟨a⟩ và ⟨b⟩ cùng phương."),
        ("Ngược lại", "• Ngược lại, lấy k = |⟨a⟩| : |⟨b⟩| nếu cùng hướng,"),
        ("số đối", "k = −|⟨a⟩| : |⟨b⟩| nếu ngược hướng. Khi đó ⟨a⟩ = k⟨b⟩.")]), 19)
    return ev


def s6():
    ev = [(0, "Luyện tập một", khung(6, H3, "Luyện tập 1", XANH))]
    ev.append(hinh_o(0, "Luyện tập một", "h6", (559, 94, 362, 174)))
    ev += the((40, 94, 506, 174), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho đường thẳng", "Cho đường thẳng d đi qua hai điểm phân biệt A và B. Những khẳng định nào sau đây là đúng?"),
        ("Gợi ý", GY + "xét ⟨AM⟩ và ⟨AB⟩ cùng phương, cùng hướng hay ngược hướng.")]), 20)
    ev += bang_giai(0, (40, 281, [500, 80, 301]), ["Khẳng định", "Đ/S", "Giải thích"], [
        ("Câu a", "Câu a đúng",
         ["a) M thuộc đường thẳng d khi và chỉ khi có số t để ⟨AM⟩ = t⟨AB⟩.", "{g:Đúng}", "⟨AM⟩, ⟨AB⟩ cùng phương"]),
        ("Câu b", "Câu b sai",
         ["b) Với điểm M bất kì, ta luôn có ⟨AM⟩ = (AM : AB)·⟨AB⟩.", "{r:Sai}", "Chỉ đúng khi M thuộc tia AB"]),
        ("Câu c", "Câu c đúng",
         ["c) M thuộc tia đối của tia AB khi và chỉ khi có số t ≤ 0 để ⟨AM⟩ = t⟨AB⟩.", "{g:Đúng}",
          "⟨AM⟩ ngược hướng ⟨AB⟩ hoặc ⟨AM⟩ = ⟨0⟩"])], 1, 19, XANH, 60)
    return ev


def s7():
    ev = [(0, "Hai, các", khung(7, H2, "2. Các tính chất của phép nhân vectơ với một số", NGOC))]
    ev += the((40, 94, 410, 251), "HĐ3", XANH, muc(0, [
        ("Với vectơ u", "Với ⟨u⟩ ≠ ⟨0⟩ và hai số thực k, t, khẳng định nào đúng?"),
        ("Câu a", "a) k(t⟨u⟩) và (kt)⟨u⟩ cùng độ dài |kt|·|⟨u⟩|."),
        ("Câu b", "b) Nếu kt ≥ 0 thì cả hai cùng hướng với ⟨u⟩."),
        ("Câu c", "c) Nếu kt < 0 thì cả hai ngược hướng với ⟨u⟩."),
        ("Câu d", "d) Hai vectơ đó bằng nhau."),
        ("Gợi ý", GY + "xét độ dài rồi đến hướng.")]) + muc(1, [
        ("Đáp án", "{g:Đáp án. Cả bốn đều đúng.}")]), 19)
    ev.append(hinh_o(2, "Hoạt động bốn", "h7", (685, 94, 236, 251)))
    ev += the((462, 94, 211, 251), "HĐ4", NGOC, muc(2, [
        ("Trên hình", "Chỉ ra trên hình hai vectơ 3(⟨u⟩ + ⟨v⟩) và 3⟨u⟩ + 3⟨v⟩."),
        ("Gợi ý", GY + "tìm vectơ bằng ⟨u⟩ + ⟨v⟩, 3⟨u⟩, 3⟨v⟩.")]) + muc(3, [
        ("u cộng v bằng", "⟨u⟩ + ⟨v⟩ = ⟨OM⟩ nên 3(⟨u⟩ + ⟨v⟩) = 3⟨OM⟩ = ⟨OC⟩."),
        ("Còn ba u", "3⟨u⟩ + 3⟨v⟩ = ⟨OA⟩ + ⟨OB⟩ = ⟨OC⟩."),
        ("Vậy hai", "{g:Vậy hai vectơ bằng nhau.}")]), 18)
    ev += the((40, 358, 881, 143), "TÍNH CHẤT", NGOC, muc(4, [
        ("Với hai vectơ", "Với hai vectơ ⟨a⟩, ⟨b⟩ và hai số thực k, t:"),
        ("k nhân t a", "k(t⟨a⟩) = (kt)⟨a⟩;     (k + t)⟨a⟩ = k⟨a⟩ + t⟨a⟩"),
        ("k nhân tổng", "k(⟨a⟩ + ⟨b⟩) = k⟨a⟩ + k⟨b⟩;     k(⟨a⟩ − ⟨b⟩) = k⟨a⟩ − k⟨b⟩"),
        ("Một nhân a", "1⟨a⟩ = ⟨a⟩;     (−1)⟨a⟩ = −⟨a⟩")]), 20)
    return ev


def s8():
    ev = [(0, "Ví dụ hai", khung(8, H2, "Ví dụ 2 và Luyện tập 2", NGOC))]
    ev += the((40, 94, 434, 257), "VÍ DỤ 2", XANH, muc(0, [
        ("Cho đoạn thẳng", "Cho đoạn thẳng AB có trung điểm I. Với điểm O tuỳ ý, chứng minh ⟨OA⟩ + ⟨OB⟩ = 2⟨OI⟩."),
        ("Gợi ý", GY + "chèn điểm I vào từng vectơ.")]) + muc(1, [
        ("I là trung điểm", "{b:Lời giải.} ⟨IA⟩ + ⟨IB⟩ = ⟨0⟩."),
        ("Ta viết", "⟨OA⟩ + ⟨OB⟩ = (⟨OI⟩ + ⟨IA⟩) + (⟨OI⟩ + ⟨IB⟩)"),
        ("Cộng lại", "= 2⟨OI⟩ + (⟨IA⟩ + ⟨IB⟩) = 2⟨OI⟩.")]), 20)
    ev.append(hinh_o(0, "Ví dụ hai", "h8", (40, 364, 318, 137)))
    ev += the((486, 94, 434, 257), "LUYỆN TẬP 2", NGOC, muc(2, [
        ("Cho tam giác", "Cho tam giác ABC có trọng tâm G. Với điểm O tuỳ ý, chứng minh ⟨OA⟩ + ⟨OB⟩ + ⟨OC⟩ = 3⟨OG⟩."),
        ("Gợi ý", GY + "chèn điểm G vào từng vectơ.")]) + muc(3, [
        ("G là trọng tâm nên", "{b:Lời giải.} ⟨GA⟩ + ⟨GB⟩ + ⟨GC⟩ = ⟨0⟩."),
        ("Chèn điểm", "⟨OA⟩ + ⟨OB⟩ + ⟨OC⟩"),
        ("cộng lại", "= 3⟨OG⟩ + (⟨GA⟩ + ⟨GB⟩ + ⟨GC⟩) = 3⟨OG⟩.")]), 20)
    ev += the((371, 364, 550, 137), "NHẬN XÉT", CAM, muc(3, [
        ("Nhận xét", "• I là trung điểm của AB ⇔ ⟨IA⟩ + ⟨IB⟩ = ⟨0⟩."),
        ("G là trọng tâm của", "• G là trọng tâm tam giác ABC ⇔ ⟨GA⟩ + ⟨GB⟩ + ⟨GC⟩ = ⟨0⟩.")]), 20)
    return ev


def s9():
    ev = [(0, "Phân tích một vectơ", khung(9, H3, "Phân tích theo hai vectơ không cùng phương", XANH))]
    ev.append(hinh_o(0, "Luyện tập ba", "h9a", (40, 94, 434, 216)))
    ev += the((486, 94, 434, 216), "LUYỆN TẬP 3", XANH, muc(0, [
        ("Trên hình", "Biểu thị mỗi vectơ ⟨u⟩, ⟨v⟩ theo ⟨a⟩, ⟨b⟩:"),
        ("tức là", "tìm x, y, z, t để ⟨u⟩ = x⟨a⟩ + y⟨b⟩, ⟨v⟩ = t⟨a⟩ + z⟨b⟩."),
        ("Gợi ý", GY + "đi theo đường lưới, đếm số bước theo ⟨a⟩ và ⟨b⟩.")]) + muc(1, [
        ("u bằng a", "{b:Lời giải.} ⟨u⟩ = ⟨a⟩ + 2⟨b⟩, vậy x = 1, y = 2."),
        ("v bằng hai", "⟨v⟩ = 2⟨a⟩ − 3⟨b⟩, vậy t = 2, z = −3.")]), 20)
    ev.append(hinh_o(2, "Chú ý", "h9b", (40, 323, 362, 178)))
    ev += the((414, 323, 506, 178), "CHÚ Ý QUAN TRỌNG", CAM, muc(2, [
        ("Cho hai vectơ", "Cho hai vectơ {o:không cùng phương} ⟨a⟩, ⟨b⟩."),
        ("Khi đó", "Mọi vectơ ⟨u⟩ đều phân tích được {o:duy nhất} theo ⟨a⟩ và ⟨b⟩,"),
        ("nghĩa là", "nghĩa là có duy nhất cặp số (x; y) sao cho ⟨u⟩ = x⟨a⟩ + y⟨b⟩.")]), 20)
    return ev


# ---------- Phần 2 ----------
def s10():
    ev = [(0, "Chào các em", khung(10, H2, "Ví dụ 3. Điểm thoả mãn đẳng thức vectơ", NGOC))]
    ev.append(hinh_o(0, "Ví dụ ba", "h10_de", (40, 94, 347, 407)))
    ev += the((400, 94, 521, 130), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho tam giác", "Cho tam giác ABC. Xác định điểm M để ⟨MA⟩ + 3⟨MB⟩ + 2⟨MC⟩ = ⟨0⟩."),
        ("Gợi ý", GY + "biểu thị ⟨AM⟩ theo ⟨AB⟩ và ⟨AC⟩.")]), 20)
    ev.append(hinh_o(1, "Lời giải", "h10", (40, 94, 347, 407)))
    ev += the((400, 236, 521, 265), "LỜI GIẢI", LUC, muc(1, [
        ("Chèn điểm", "Chèn điểm A vào ⟨MB⟩, ⟨MC⟩:"),
        ("sáu lần", "6⟨MA⟩ + 3⟨AB⟩ + 2⟨AC⟩ = ⟨0⟩"),
        ("Suy ra", "⇔ ⟨AM⟩ = 1/2 ⟨AB⟩ + 1/3 ⟨AC⟩."),
        ("Lấy E", "Lấy E là trung điểm AB, F thuộc cạnh AC với AF = 1/3 AC thì ⟨AM⟩ = ⟨AE⟩ + ⟨AF⟩."),
        ("Vậy M", "{g:Vậy M là đỉnh thứ tư của hình bình hành EAFM.}")]), 20)
    return ev


def s11():
    ev = [(0, "Vận dụng", khung(11, "VẬN DỤNG", "Trở lại bài toán đòn bẩy: điểm khối tâm", CAM))]
    ev += the((40, 94, 881, 124), "CÔNG THỨC KHỐI TÂM", NGOC, muc(0, [
        ("Công thức", "Khối tâm M của hệ chất điểm A₁, A₂, …, Aₙ với khối lượng m₁, m₂, …, mₙ được xác định bởi"),
        ("m một nhân", "m₁⟨MA_1⟩ + m₂⟨MA_2⟩ + … + mₙ⟨MA_n⟩ = ⟨0⟩")]), 21)
    ev += the((40, 230, 434, 151), "ÁP DỤNG", XANH, muc(1, [
        ("Cánh tay đòn", "Cánh tay đòn AB dài 1,2 m. Đầu A treo vật 2 kg, đầu B treo vật 6 kg."),
        ("Phải đặt", "Đặt trụ đỡ M cách A bao xa để cân bằng?"),
        ("Gợi ý", GY + "viết đẳng thức khối tâm, biểu thị ⟨AM⟩ theo ⟨AB⟩.")]), 20)
    ev += the((486, 230, 434, 151), "LỜI GIẢI", LUC, muc(2, [
        ("Ta có hai", "2⟨MA⟩ + 6⟨MB⟩ = ⟨0⟩"),
        ("Chèn điểm", "⇔ 8⟨AM⟩ = 6⟨AB⟩ ⇔ ⟨AM⟩ = 3/4 ⟨AB⟩."),
        ("Vậy A M", "Vậy AM = 3/4 · 1,2 = {g:0,9 m}.")]), 20)
    ev.append(hinh_o(2, "Lời giải", "h11", (40, 390, 881, 111)))
    return ev


def s12():
    ev = [(0, "Bài tập bốn chấm mười một", khung(12, H3, "Bài tập 4.11 và 4.12", XANH))]
    ev.append(hinh_o(0, "Bài tập", "h12a", (40, 94, 434, 214)))
    ev += the((40, 321, 434, 180), "BÀI 4.11", XANH, muc(0, [
        ("Cho hình bình hành", "Cho hình bình hành ABCD, M là trung điểm BC. Biểu thị ⟨AM⟩ theo ⟨AB⟩ và ⟨AD⟩."),
        ("Gợi ý", GY + "đi từ A đến M qua B.")]) + muc(1, [
        ("Vectơ A M", "{b:Lời giải.} ⟨AM⟩ = ⟨AB⟩ + ⟨BM⟩"),
        ("một phần hai vectơ B C", "= ⟨AB⟩ + 1/2 ⟨BC⟩"),
        ("và bằng", "= ⟨AB⟩ + 1/2 ⟨AD⟩.")]), 20)
    ev.append(hinh_o(2, "Bài tập", "h12b", (486, 94, 434, 130)))
    ev += the((486, 234, 434, 267), "BÀI 4.12", NGOC, muc(2, [
        ("Cho tứ giác", "Tứ giác ABCD có M, N là trung điểm AB, CD."),
        ("Chứng minh", "Chứng minh ⟨BC⟩ + ⟨AD⟩ = 2⟨MN⟩ = ⟨AC⟩ + ⟨BD⟩."),
        ("Gợi ý", GY + "viết ⟨MN⟩ theo hai đường đi.")]) + muc(3, [
        ("Vectơ M N bằng", "⟨MN⟩ = ⟨MB⟩ + ⟨BC⟩ + ⟨CN⟩,"),
        ("cũng bằng", "⟨MN⟩ = ⟨MA⟩ + ⟨AD⟩ + ⟨DN⟩."),
        ("Cộng hai", "Cộng lại: 2⟨MN⟩ = ⟨BC⟩ + ⟨AD⟩."),
        ("Mặt khác", "⟨AC⟩ + ⟨BD⟩ = (⟨AD⟩ + ⟨DC⟩) + (⟨BC⟩ + ⟨CD⟩) = ⟨AD⟩ + ⟨BC⟩.")]), 19)
    return ev


def s13():
    ev = [(0, "Bài tập bốn chấm mười ba", khung(13, H3, "Bài tập 4.13 và 4.14", XANH))]
    ev.append(hinh_o(0, "Bài tập", "h13b_de", (40, 365, 434, 136)))
    ev += the((40, 94, 434, 259), "BÀI 4.13", XANH, muc(0, [
        ("Cho hai điểm", "Cho hai điểm phân biệt A, B."),
        ("Câu a", "a) Xác định K để ⟨KA⟩ + 2⟨KB⟩ = ⟨0⟩."),
        ("Câu b", "b) Chứng minh với mọi O: ⟨OK⟩ = 1/3 ⟨OA⟩ + 2/3 ⟨OB⟩."),
        ("Gợi ý", GY + "a) chèn A vào ⟨KB⟩; b) chèn K vào ⟨OA⟩, ⟨OB⟩.")]) + muc(1, [
        ("Câu a", "a) ⟨KA⟩ + 2(⟨KA⟩ + ⟨AB⟩) = ⟨0⟩ ⇔ ⟨AK⟩ = 2/3 ⟨AB⟩."),
        ("Vậy K", "K thuộc đoạn AB, AK = 2/3 AB."),
        ("Câu b", "b) ⟨OA⟩ + 2⟨OB⟩ = 3⟨OK⟩ + (⟨KA⟩ + 2⟨KB⟩) = 3⟨OK⟩."),
        ("Suy ra điều", "Suy ra điều phải chứng minh.")]), 19)
    ev.append(hinh_o(1, "Lời giải", "h13b", (40, 365, 434, 136)))
    ev.append(hinh_o(2, "Bài tập", "h13a_de", (486, 362, 434, 139)))
    ev += the((486, 94, 434, 259), "BÀI 4.14", NGOC, muc(2, [
        ("Cho tam giác", "Cho tam giác ABC."),
        ("Câu a", "a) Xác định M để ⟨MA⟩ + ⟨MB⟩ + 2⟨MC⟩ = ⟨0⟩."),
        ("Câu b", "b) Chứng minh ⟨OA⟩ + ⟨OB⟩ + 2⟨OC⟩ = 4⟨OM⟩ với mọi O."),
        ("Gợi ý", GY + "a) gọi I là trung điểm AB; b) chèn điểm M.")]) + muc(3, [
        ("Câu a", "a) ⟨MA⟩ + ⟨MB⟩ = 2⟨MI⟩, nên ⟨MI⟩ + ⟨MC⟩ = ⟨0⟩:"),
        ("vậy M", "M là trung điểm của CI."),
        ("Câu b", "b) Vế trái = 4⟨OM⟩ + (⟨MA⟩ + ⟨MB⟩ + 2⟨MC⟩) = 4⟨OM⟩.")]), 19)
    ev.append(hinh_o(3, "Lời giải", "h13a", (486, 362, 434, 139)))
    return ev


def s14():
    ev = [(0, "Bài tập bốn chấm mười lăm", khung(14, H4, "Bài tập 4.15. Ba lực cân bằng", CAM))]
    ev.append(hinh_o(0, "Bài tập", "h14_de", (40, 94, 318, 407)))
    ev += the((371, 94, 550, 165), "ĐỀ BÀI", CAM, muc(0, [
        ("Chất điểm A chịu", "Chất điểm A chịu ba lực ⟨F_1⟩, ⟨F_2⟩, ⟨F_3⟩ như hình (⟨F_1⟩ ⊥ ⟨F_2⟩, góc giữa ⟨F_2⟩ và ⟨F_3⟩ bằng 120°)"),
        ("Chất điểm ở", "và cân bằng: ⟨F_1⟩ + ⟨F_2⟩ + ⟨F_3⟩ = ⟨0⟩."),
        ("Tính độ lớn", "Tính độ lớn của ⟨F_2⟩, ⟨F_3⟩, biết ⟨F_1⟩ có độ lớn 20 N."),
        ("Gợi ý", GY + "hợp lực của ⟨F_2⟩, ⟨F_3⟩ đối với ⟨F_1⟩; tìm tam giác vuông có góc 60°.")]), 19)
    ev.append(hinh_o(1, "Lời giải", "h14", (40, 94, 318, 407)))
    ev += the((371, 271, 550, 230), "LỜI GIẢI", LUC, muc(1, [
        ("F hai cộng", "• ⟨F_2⟩ + ⟨F_3⟩ = −⟨F_1⟩: hợp lực độ lớn 20 N, ngược hướng ⟨F_1⟩."),
        ("Trong tam giác", "• Góc giữa ⟨F_3⟩ và phương nằm ngang bằng 60°."),
        ("Độ lớn của F ba", "• |⟨F_3⟩| = 20 : sin 60° = 40√3/3 ≈ {g:23,09 N}."),
        ("Độ lớn của F hai", "• |⟨F_2⟩| = 20 : tan 60° = 20√3/3 ≈ {g:11,55 N}.")]), 20)
    return ev


def s15():
    ev = [(0, "Mở rộng", khung(15, "MỞ RỘNG", "Em có biết? Thuyền buồm chạy ngược chiều gió", CAM))]
    ev.append(hinh_o(0, "Mở rộng", "h15", (40, 94, 419, 407)))
    ev += the((472, 94, 449, 407), "PHÂN TÍCH LỰC BẰNG VECTƠ", NGOC, muc(0, [
        ("Lực F của gió", "• Lực ⟨F⟩ của gió phân tích thành ⟨p⟩ cùng phương cánh buồm và ⟨q⟩ vuông góc cánh buồm."),
        ("Lực p chỉ", "• Lực ⟨p⟩ chỉ trượt đi."),
        ("Lực q lại", "• ⟨q⟩ lại phân tích thành ⟨a⟩ cùng phương sống thuyền và ⟨b⟩ vuông góc sống thuyền."),
        ("Sống thuyền sâu", "• Sống thuyền sâu nên nước tạo lực cản thắng được ⟨b⟩."),
        ("Kết quả", "• Lực ⟨a⟩ đẩy thuyền tiến lên."),
        ("Đổi hướng", "Đổi hướng liên tục theo đường {n:dích dắc}, thuyền tới được đích ngược hướng gió.")]), 21)
    return ev


def s16():
    ev = [(0, "Trắc nghiệm", khung(16, "TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))]
    return ev + trac_nghiem([
        ("Cho ⟨a⟩ ≠ ⟨0⟩. Vectơ −3⟨a⟩", "xét dấu của số nhân; độ dài không âm.",
         ["cùng hướng ⟨a⟩, độ dài 3|⟨a⟩|", "ngược hướng ⟨a⟩, độ dài 3|⟨a⟩|",
          "ngược hướng ⟨a⟩, độ dài −3|⟨a⟩|", "cùng hướng ⟨a⟩, độ dài |⟨a⟩|"], 1,
         "−3⟨a⟩ ngược hướng ⟨a⟩, độ dài 3|⟨a⟩|.", "Câu một", "Vectơ trừ ba a ngược"),
        ("Tam giác ABC có trung tuyến AM, trọng tâm G. Đẳng thức nào đúng?", "dùng hệ thức trung điểm.",
         ["⟨AG⟩ = 1/3 ⟨AM⟩", "⟨AM⟩ = 1/2 (⟨AB⟩ + ⟨AC⟩)", "⟨GA⟩ = 2⟨GM⟩", "⟨AB⟩ + ⟨AC⟩ = ⟨AM⟩"], 1,
         "M là trung điểm BC nên ⟨AB⟩ + ⟨AC⟩ = 2⟨AM⟩.", "Câu hai", "M là trung điểm")])


def s17():
    ev = [(0, "Sơ đồ", khung(17, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("TÍCH CỦA VECTƠ VỚI MỘT SỐ", [
        ("Định nghĩa", "ĐỊNH NGHĨA", XANH, ["• k > 0: k⟨a⟩ cùng hướng ⟨a⟩.", "• k < 0: k⟨a⟩ ngược hướng ⟨a⟩.", "• |k⟨a⟩| = |k|·|⟨a⟩|"]),
        ("Cùng phương", "CÙNG PHƯƠNG", NGOC, ["• ⟨a⟩ = k⟨b⟩ (⟨b⟩ ≠ ⟨0⟩)", "• A, B, C phân biệt thẳng hàng ⇔ ⟨AB⟩ = k⟨AC⟩"]),
        ("Trung điểm, trọng", "TRUNG, TRỌNG TÂM", CAM, ["• ⟨OA⟩ + ⟨OB⟩ = 2⟨OI⟩", "• ⟨OA⟩ + ⟨OB⟩ + ⟨OC⟩ = 3⟨OG⟩"]),
        ("Phân tích", "PHÂN TÍCH VECTƠ", TIM, ["• ⟨u⟩ = x⟨a⟩ + y⟨b⟩ với cặp (x; y) duy nhất."])],
        "Sơ đồ")


def s18():
    return trang_ket([
        ("Học thuộc", "{b:1.} Học thuộc định nghĩa, tính chất và các hệ thức trung điểm, trọng tâm."),
        ("Hoàn thành", "{b:2.} Hoàn thành các bài tập 4.11 đến 4.15 (SGK trang 58, 59)."),
        ("Làm thí nghiệm", "{b:3.} Làm thí nghiệm đòn bẩy với thước kẻ và hai vật nhỏ để kiểm tra công thức khối tâm."),
        ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Bài 11. Tích vô hướng của hai vectơ.")])


class TichVecto1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
    so_doan = [1, 2, 4, 3, 4, 2, 5, 4, 3]
    loi_doc, giong = "loi_doc_tich_vecto_p1_toan10.md", "giong_tich_vecto_p1"
    ket, hieu_ung = False, True


class TichVecto2(BaiGiang):
    slide = [s10, s11, s12, s13, s14, s15, s16, s17, s18]
    so_doan = [2, 3, 4, 4, 2, 1, 4, 1, 1]
    loi_doc, giong = "loi_doc_tich_vecto_p2_toan10.md", "giong_tich_vecto_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 10
