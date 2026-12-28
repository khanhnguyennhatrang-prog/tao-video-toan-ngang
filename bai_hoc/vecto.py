"""Bài 8 Các khái niệm mở đầu về vectơ (Toán 10 KNTT), theo 20 slide PowerPoint, chia hai video.

Trong chữ, ⟨AB⟩ là vectơ AB (khung tự vẽ mũi tên).
"""

from khung_ppt import *
from khung_ppt import _phuong_an

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 8: Các khái niệm mở đầu về vectơ",
        chan="Bài giảng điện tử Toán 10  •  Chương IV: Vectơ",
        so_trang=20, hinh="hinh_vecto")

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


def bang_giai(d, o, dau, hang, so_cot_de, co=19, mau=XANH, cao=40):
    """Bảng tại (x, y, các cột) tính bằng pt. Đề hiện ở đoạn d, các ô đáp án hiện ở đoạn d + 1.

    hang = [(cụm đề, cụm giải, [chữ các ô])].
    """
    x, y, cot = o
    tieu, ds = bang(*pt(x, y), pt(*cot), dau, [h[2] for h in hang], co, cao, mau)
    ev = [(d, hang[0][0], tieu)]
    for (cum_de, cum_giai, _), o_hang in zip(hang, ds):
        nen = VGroup(*[VGroup(*c) for c in o_hang[:so_cot_de]], *[c[0] for c in o_hang[so_cot_de:]])
        ev.append((d, cum_de, nen))
        ev.append((d + 1, cum_giai, VGroup(*[c[1] for c in o_hang[so_cot_de:]])))
    return ev


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG IV: VECTƠ", "BÀI 8 – PHẦN 1",
                     "CÁC KHÁI NIỆM MỞ ĐẦU\nVỀ VECTƠ",
                     "Nguồn: SGK Toán 10 Tập 1, Các khái niệm mở đầu, trang 46 – 50",
                     ["Nhận biết vectơ, độ dài, vectơ-không.",
                      "Nhận biết hai vectơ cùng phương, cùng hướng, bằng nhau.",
                      "Biểu thị lực, vận tốc bằng vectơ.", "Dùng vectơ diễn đạt quan hệ hình học."],
                     "h1", "Chương bốn", "Bài tám")


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Chỉ đường: cần biết những gì?", CAM))]
    ev.append(hinh_o(0, "Hoạt động một", "h2", (40, 94, 391, 407)))
    ev += the((443, 94, 477, 135), "TÌNH HUỐNG", CAM, muc(0, [
        ("Tình huống", "Ga An Cựu cách Hoàng cung Huế {o:3,01 km} về hướng {o:đông nam}."),
        ("Bản tin", "Bản tin thời tiết: nhiệt độ 30°C; gió {o:đông nam}, vận tốc {o:18 km/h}.")]), 20)
    ev += the((443, 239, 477, 144), "THẢO LUẬN", XANH, muc(0, [
        ("Thảo luận", "• Nếu chỉ nói “cách 3,01 km” thì có tìm được ga An Cựu không?"),
        ("Nhiệt độ và gió", "• Nhiệt độ và gió khác nhau ở điểm nào?"),
        ("Gợi ý", GY + "mỗi thông tin cần mấy yếu tố mới đủ để hiểu đúng?")]), 19)
    ev += the((443, 393, 477, 108), "LỜI GIẢI", LUC, muc(1, [
        ("Không tìm được", "• Không, cần biết thêm {g:hướng}."),
        ("Nhiệt độ chỉ", "• Nhiệt độ chỉ có độ lớn; gió có cả {g:độ lớn} và {g:hướng}."),
        ("Đối tượng", "• Đối tượng biểu diễn cả hai yếu tố đó là {g:vectơ}.")]), 18)
    return ev


def s3():
    ev = [(0, "Phần một", khung(3, H2, "1. Khái niệm vectơ", NGOC))]
    ev.append(hinh_o(0, "Phần một", "h3", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 215), "HĐ1", XANH, muc(0, [
        ("Tàu từ đảo", "Tàu từ đảo A đi 10 km về hướng đông rồi 10 km về hướng nam thì tới đảo B."),
        ("Nếu đi thẳng", "Nếu đi thẳng từ A tới B, tàu phải đi hướng nào, bao nhiêu kilômét?"),
        ("Gợi ý", GY + "nối A với B, ta được một tam giác vuông cân.")]) + muc(1, [
        ("Tàu đi theo", "{b:Lời giải.} Hướng đông nam."),
        ("Quãng đường", "AB = √(10² + 10²) = 10√2 ≈ {g:14,14} (km).")]), 20)
    ev += the((414, 319, 506, 182), "KHÁI NIỆM", NGOC, muc(1, [
        ("Khái niệm", "• {n:Vectơ} là một đoạn thẳng có hướng, nghĩa là trong hai điểm mút đã chỉ rõ điểm đầu, điểm cuối."),
        ("Độ dài của vectơ", "• {n:Độ dài của vectơ} là khoảng cách giữa điểm đầu và điểm cuối của vectơ đó.")]), 20)
    return ev


def s4():
    ev = [(0, "Kí hiệu vectơ", khung(4, H2, "Kí hiệu vectơ", NGOC))]
    ev.append(hinh_o(0, "Hình bên trái", "h4a", (40, 94, 325, 184)))
    ev.append(hinh_o(0, "Hình bên phải", "h4b", (378, 94, 542, 184)))
    ev += the((40, 290, 881, 211), "CHÚ Ý", CAM, muc(0, [
        ("Chú ý", "• Vectơ có điểm đầu A, điểm cuối B kí hiệu là ⟨AB⟩, đọc là vectơ AB."),
        ("Để vẽ", "• Vẽ đoạn thẳng nối điểm đầu và điểm cuối, rồi đánh dấu mũi tên ở {o:điểm cuối}."),
        ("Vectơ còn được", "• Vectơ còn được kí hiệu là ⟨a⟩, ⟨b⟩, ⟨x⟩, ⟨y⟩, ..."),
        ("Độ dài của vectơ", "• Độ dài của các vectơ ⟨AB⟩, ⟨a⟩ được kí hiệu là |⟨AB⟩|, |⟨a⟩|.")]), 22)
    return ev


def s5():
    ev = [(0, "Ví dụ một", khung(5, H2, "Ví dụ 1 và Luyện tập 1", NGOC))]
    ev.append(hinh_o(0, "Ví dụ một", "h5a", (40, 344, 434, 157)))
    ev += the((40, 94, 434, 240), "VÍ DỤ 1", XANH, muc(0, [
        ("Cho hình vuông", "Cho hình vuông ABCD với cạnh có độ dài bằng 1. Tính độ dài các vectơ ⟨AC⟩, ⟨CA⟩, ⟨BD⟩."),
        ("Gợi ý", GY + "độ dài vectơ là độ dài đoạn thẳng nối hai đầu mút.")]) + muc(1, [
        ("Đường chéo", "{b:Lời giải.} Đường chéo hình vuông dài √2."),
        ("Vậy độ dài", "|⟨AC⟩| = |⟨CA⟩| = |⟨BD⟩| = {g:√2}.")]), 19)
    ev.append(hinh_o(2, "Luyện tập một", "h5b", (486, 344, 434, 157)))
    ev += the((486, 94, 434, 240), "LUYỆN TẬP 1", NGOC, muc(2, [
        ("Cho tam giác", "Cho tam giác đều ABC cạnh a. Hãy chỉ ra các vectơ có độ dài bằng a và có điểm đầu, điểm cuối là các đỉnh của tam giác."),
        ("Gợi ý", GY + "mỗi cạnh cho ta hai vectơ.")]) + muc(3, [
        ("Có sáu", "{b:Lời giải.} Sáu vectơ:"),
        ("A B, B A", "⟨AB⟩, ⟨BA⟩, ⟨BC⟩, ⟨CB⟩, ⟨CA⟩, ⟨AC⟩.")]), 19)
    return ev


def s6():
    ev = [(0, "Phần hai", khung(6, H2, "2. Hai vectơ cùng phương", NGOC))]
    ev.append(hinh_o(0, "Phần hai", "h6", (40, 94, 231, 407)))
    ev += the((284, 94, 636, 225), "HĐ2. NHẬN XÉT NÀO ĐÚNG?", XANH, muc(0, [
        ("Câu a", "a) Các làn đường song song với nhau."),
        ("Câu b", "b) Các xe chạy theo cùng một hướng."),
        ("Câu c", "c) Hai xe bất kì đều chạy theo cùng một hướng hoặc hai hướng ngược nhau."),
        ("Gợi ý", GY + "nhìn mũi tên chỉ chiều chạy của từng xe.")]) + muc(1, [
        ("Câu a đúng", "{b:Lời giải.} a) Đúng. b) Sai. c) Đúng.")]), 20)
    ev += the((284, 329, 636, 172), "KHÁI NIỆM", NGOC, muc(1, [
        ("Khái niệm", "• Đường thẳng đi qua điểm đầu và điểm cuối của một vectơ gọi là {n:giá} của vectơ đó."),
        ("Hai vectơ được", "• Hai vectơ được gọi là {n:cùng phương} nếu chúng có giá song song hoặc trùng nhau.")]), 21)
    return ev


def s7():
    ev = [(0, "Hai vectơ cùng hướng", khung(7, H2, "Hai vectơ cùng hướng, ngược hướng", NGOC))]
    ev.append(hinh_o(0, "Hai vectơ cùng hướng", "h7", (40, 94, 376, 407)))
    ev += the((429, 94, 492, 210), "HĐ3", XANH, muc(0, [
        ("Trong hình", "Trong hình, ⟨AB⟩, ⟨a⟩, ⟨x⟩, ⟨y⟩, ⟨z⟩ cùng phương với nhau, còn ⟨b⟩ không cùng phương với chúng."),
        ("Hãy chỉ ra", "Hãy chỉ ra các vectơ cùng hướng, ngược hướng với ⟨a⟩."),
        ("Gợi ý", GY + "so chiều mũi tên của từng vectơ với ⟨a⟩.")]) + muc(1, [
        ("Cùng hướng với", "• Cùng hướng với ⟨a⟩: {g:⟨AB⟩, ⟨y⟩}."),
        ("Ngược hướng với", "• Ngược hướng với ⟨a⟩: {g:⟨x⟩, ⟨z⟩}.")]), 19)
    ev += the((429, 314, 492, 90), "KẾT LUẬN", NGOC, muc(1, [
        ("Kết luận", "Hai vectơ {n:cùng phương} thì chúng {n:cùng hướng} hoặc {n:ngược hướng}.")]), 19)
    ev += the((429, 411, 492, 90), "LƯU Ý", CAM, muc(1, [
        ("Lưu ý", "Chỉ khi hai vectơ cùng phương, ta mới nói tới chúng cùng hướng hay ngược hướng.")]), 19)
    return ev


def s8():
    ev = [(0, "Hai vectơ bằng nhau", khung(8, H2, "Hai vectơ bằng nhau. Vectơ-không", NGOC))]
    ev += the((40, 94, 434, 137), "HAI VECTƠ BẰNG NHAU", NGOC, muc(0, [
        ("hai vectơ a và b", "Hai vectơ ⟨a⟩ và ⟨b⟩ {n:bằng nhau}, kí hiệu ⟨a⟩ = ⟨b⟩, nếu chúng có {n:cùng độ dài} và {n:cùng hướng}.")]), 21)
    ev += the((40, 244, 434, 257), "VECTƠ-KHÔNG", CAM, muc(0, [
        ("Vectơ không: vectơ có", "• Vectơ có điểm đầu và điểm cuối trùng nhau (như ⟨AA⟩, ⟨BB⟩) gọi là {o:vectơ-không}."),
        ("Vectơ không có độ dài", "• Vectơ-không có độ dài bằng 0, cùng hướng (do đó cùng phương) với mọi vectơ."),
        ("Các vectơ không", "• Các vectơ-không bằng nhau, kí hiệu chung là ⟨0⟩.")]), 20)
    ev.append(hinh_o(0, "Nhận xét", "h8", (486, 94, 434, 289)))
    ev += the((486, 395, 434, 106), "NHẬN XÉT", XANH, muc(0, [
        ("Nhận xét", "Với mỗi điểm O và vectơ ⟨a⟩ cho trước, có {b:duy nhất} điểm A sao cho ⟨OA⟩ = ⟨a⟩.")]), 20)
    return ev


def s9():
    ev = [(0, "Ví dụ hai", khung(9, H2, "Ví dụ 2. Các vectơ trong hình chữ nhật", NGOC))]
    ev.append(hinh_o(0, "Ví dụ hai", "h9", (559, 94, 362, 219)))
    ev += the((40, 94, 506, 219), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho hình chữ nhật", "Cho hình chữ nhật ABCD. Hãy chỉ ra mối quan hệ về độ dài, phương, hướng giữa các cặp vectơ: ⟨AD⟩ và ⟨BC⟩, ⟨AB⟩ và ⟨CD⟩, ⟨AC⟩ và ⟨BD⟩."),
        ("Những cặp", "Những cặp vectơ nào bằng nhau?"),
        ("Gợi ý", GY + "xét lần lượt độ dài, phương, rồi mới xét hướng.")]), 20)
    ev += bang_giai(0, (40, 326, [170, 156, 199, 156, 200]),
                    ["Cặp vectơ", "Độ dài", "Phương", "Hướng", "Bằng nhau?"], [
        ("A D và B C", "Cặp A D", ["⟨AD⟩ và ⟨BC⟩", "{g:Bằng nhau}", "{g:Cùng phương}", "{g:Cùng hướng}", "{g:Có:} ⟨AD⟩ = ⟨BC⟩"]),
        ("A B và C D", "Cặp A B", ["⟨AB⟩ và ⟨CD⟩", "{g:Bằng nhau}", "{g:Cùng phương}", "{r:Ngược hướng}", "{r:Không}"]),
        ("A C và B D", "Cặp A C", ["⟨AC⟩ và ⟨BD⟩", "{g:Bằng nhau}", "{r:Không cùng phương}", "Không xét", "{r:Không}"])], 1, 18)
    return ev


def s10():
    ev = [(0, "Hoạt động ba", khung(10, H3, "Luyện tập 2. Các vectơ trong hình thang cân", XANH))]
    ev.append(hinh_o(0, "Hoạt động ba", "h10", (559, 94, 362, 243)))
    ev += the((40, 94, 506, 243), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho hình thang", "Cho hình thang cân ABCD với hai đáy AB, CD, AB < CD. Hãy chỉ ra mối quan hệ về độ dài, phương, hướng giữa các cặp vectơ ⟨AD⟩ và ⟨BC⟩, ⟨AB⟩ và ⟨CD⟩, ⟨AC⟩ và ⟨BD⟩."),
        ("Có cặp nào", "Có cặp nào bằng nhau không?"),
        ("Gợi ý", GY + "nhớ tính chất hai cạnh bên và hai đường chéo của hình thang cân.")]), 20)
    ev += bang_giai(0, (40, 350, [195, 212, 294, 180]),
                    ["Cặp vectơ", "Độ dài", "Phương, hướng", "Bằng nhau?"], [
        ("A D và B C", "Cặp A D", ["⟨AD⟩ và ⟨BC⟩", "{g:Bằng nhau}", "{r:Không cùng phương}", "{r:Không}"]),
        ("A B và C D", "Cặp A B", ["⟨AB⟩ và ⟨CD⟩", "|⟨AB⟩| < |⟨CD⟩|", "Cùng phương, ngược hướng", "{r:Không}"]),
        ("A C và B D", "Cặp A C", ["⟨AC⟩ và ⟨BD⟩", "{g:Bằng nhau}", "{r:Không cùng phương}", "{r:Không}"])], 1, 18, NGOC)
    return ev


def s11():
    ev = [(0, "Ví dụ ba", khung(11, H2, "Ví dụ 3. Ba điểm thẳng hàng", NGOC))]
    ev += the((40, 92, 881, 88), "ĐỀ BÀI", XANH, muc(0, [
        ("Chứng minh", "Chứng minh rằng ba điểm A, B, C thẳng hàng khi và chỉ khi hai vectơ ⟨AB⟩, ⟨AC⟩ cùng phương."),
        ("Gợi ý", GY + "chứng minh hai chiều, và xét giá của hai vectơ.")]), 19)
    ev += the((40, 188, 434, 150), "CHIỀU THUẬN", LUC, muc(1, [
        ("Chiều thuận", "Giả sử A, B, C thẳng hàng, cùng thuộc đường thẳng d."),
        ("Hai vectơ A B, A C có", "Hai vectơ ⟨AB⟩, ⟨AC⟩ có cùng giá là d, suy ra chúng cùng phương.")]), 19)
    ev += the((486, 188, 434, 150), "CHIỀU ĐẢO", LUC, muc(1, [
        ("Chiều đảo", "Giả sử ⟨AB⟩, ⟨AC⟩ cùng phương. Khi đó chúng có cùng giá hoặc hai giá song song."),
        ("Giá của hai", "Hai giá đều đi qua A nên chúng trùng nhau. Vậy {g:A, B, C thẳng hàng}.")]), 19)
    ev.append(hinh_o(0, "Ví dụ ba", "h11", (40, 347, 434, 154)))
    ev += the((486, 347, 434, 154), "NHẬN XÉT", CAM, muc(1, [
        ("Nhận xét", "Ba điểm A, B, C thẳng hàng khi và chỉ khi ⟨AB⟩, ⟨AC⟩ cùng phương."),
        ("Ngôn ngữ", "Ngôn ngữ vectơ có thể biểu thị một số quan hệ hình học.")]), 19)
    return ev


# ---------- Phần 2 ----------
def s12():
    ev = [(0, "Chào các em", khung(12, H3, "Luyện tập 3 và chú ý", XANH))]
    ev += the((40, 90, 881, 90), "LUYỆN TẬP 3", NGOC, muc(0, [
        ("Chọn điều kiện", "Chọn điều kiện cần và đủ để điểm M nằm giữa hai điểm phân biệt A và B."),
        ("Gợi ý", GY + "vẽ M nằm giữa A, B và M nằm ngoài đoạn AB để so sánh.")]), 19)
    lua = [("A, vectơ A B", "⟨AB⟩ và ⟨AM⟩ ngược hướng"), ("B, vectơ M A", "⟨MA⟩ và ⟨MB⟩ cùng phương"),
           ("C, vectơ A B", "⟨AB⟩ và ⟨AM⟩ cùng hướng"), ("D, vectơ M A", "⟨MA⟩ và ⟨MB⟩ ngược hướng")]

    def o_pa(i, dung=False):
        bx, by, bw, bh = pt(40 + (i % 2) * 444, 189 + (i // 2) * 46, 437, 40)
        mau = LUC if dung else NGOC
        return VGroup(hop(bx, by, bw, bh, LUC if dung else VIEN, "#6EE7B7" if dung else WHITE, day=4 if dung else 2),
                      Dot(P(bx + 28, by + bh / 2), radius=D(15), color=mau),
                      chu("✓" if dung else "ABCD"[i], bx + 28, by + bh / 2, 18, WHITE, True),
                      dat(_phuong_an(lua[i][1], bw - 60), bx + 54, by + 11))
    ev += [(0, c, o_pa(i)) for i, (c, _) in enumerate(lua)]
    ev.append((1, "Chọn", o_pa(3, True)))
    ev += the((40, 282, 881, 85), "GIẢI", LUC, muc(1, [
        ("M nằm giữa", "M nằm giữa A và B thì hai tia MA, MB đối nhau, nên ⟨MA⟩ và ⟨MB⟩ ngược hướng, và ngược lại.")]), 20)
    ev += the((40, 376, 881, 125), "CHÚ Ý", CAM, muc(1, [
        ("Chú ý", "Ta có thể dùng vectơ để biểu diễn các đại lượng như lực, vận tốc, gia tốc."),
        ("Hướng của vectơ chỉ", "{o:Hướng} của vectơ chỉ hướng của đại lượng, {o:độ dài} của vectơ thể hiện cho độ lớn và được lấy tỉ lệ với độ lớn của đại lượng.")]), 20)
    return ev


def s13():
    ev = [(0, "Vận dụng", khung(13, "VẬN DỤNG", "Ví dụ 4. Lực đẩy Archimedes", CAM))]
    ev.append(hinh_o(0, "Vận dụng", "h13", (40, 94, 521, 237)))
    ev += the((573, 94, 347, 237), "ĐỀ BÀI", XANH, muc(0, [
        ("Vật A được", "Vật A được thả chìm hoàn toàn dưới đáy cốc chất lỏng. Trong ba cách biểu diễn lực đẩy Archimedes ⟨F⟩ và trọng lực ⟨P⟩, chỉ có một cách đúng."),
        ("Tìm mối", "Tìm mối quan hệ giữa trọng lượng riêng của vật A và của chất lỏng."),
        ("Gợi ý", GY + "xét phương, hướng của hai lực, rồi so sánh độ dài hai vectơ.")]), 19)
    ev += the((40, 342, 881, 159), "LỜI GIẢI", LUC, muc(1, [
        ("Hai lực đều", "• Hai lực đều theo phương thẳng đứng, ngược hướng nên Hình a không đúng."),
        ("Vật chìm xuống", "• Vật chìm xuống đáy nên |⟨P⟩| > |⟨F⟩|, Hình c không đúng. Vậy {g:Hình b} đúng, |⟨P⟩| = 3|⟨F⟩|."),
        ("Độ lớn của P bằng đê", "• |⟨P⟩| = d′·V, |⟨F⟩| = d·V (V: thể tích vật; d′, d: trọng lượng riêng của vật, chất lỏng)."),
        ("Suy ra", "• Suy ra {g:d′ = 3d}: trọng lượng riêng của vật gấp 3 lần của chất lỏng.")]), 19)
    return ev


def s14():
    ev = [(0, "Hoạt động bốn", khung(14, "HOẠT ĐỘNG 4: VẬN DỤNG", "Vận dụng. Hai ca nô trên sông", CAM))]
    ev += the((40, 94, 881, 195), "ĐỀ BÀI", CAM, muc(0, [
        ("Hai ca nô A", "Hai ca nô A và B có vận tốc riêng cùng độ lớn 15 km/h. Ca nô A chạy xuôi dòng, ca nô B chạy ngược dòng. Vận tốc dòng nước là 3 km/h."),
        ("Câu a", "a) Thể hiện trên hình vẽ vectơ vận tốc ⟨v⟩ của dòng nước và các vectơ vận tốc thực tế ⟨v_a⟩, ⟨v_b⟩ của các ca nô."),
        ("Câu b", "b) Những cặp vectơ nào cùng phương, ngược hướng?"),
        ("Gợi ý", GY + "xuôi dòng thì cộng vận tốc dòng nước, ngược dòng thì trừ.")]), 20)
    ev.append(hinh_o(1, "Độ lớn của v a", "h14", (40, 299, 492, 202)))
    ev += the((544, 299, 376, 202), "LỜI GIẢI", LUC, muc(1, [
        ("Độ lớn của v a", "• |⟨v_a⟩| = 15 + 3 = {g:18} km/h."),
        ("Độ lớn của v b", "• |⟨v_b⟩| = 15 − 3 = {g:12} km/h."),
        ("Cả ba", "• ⟨v⟩, ⟨v_a⟩, ⟨v_b⟩ đôi một {g:cùng phương}."),
        ("Ngược hướng là", "• Ngược hướng: ⟨v⟩ và ⟨v_b⟩; ⟨v_a⟩ và ⟨v_b⟩.")]), 20)
    return ev


def s15():
    ev = [(0, "Bài tập bốn chấm một", khung(15, H3, "Bài tập 4.1 và 4.2 (SGK trang 50)", XANH))]
    ev += bang_giai(0, (40, 92, [616, 265]),
                    ["Bài 4.1. Cho ⟨a⟩, ⟨b⟩, ⟨c⟩ đều khác ⟨0⟩. Khẳng định nào đúng?", "Đ/S"], [
        ("Câu a", "Câu a", ["a) ⟨a⟩, ⟨b⟩, ⟨c⟩ đều cùng hướng với ⟨0⟩", "{g:Đúng}"]),
        ("Câu b", "Câu b", ["b) Nếu ⟨b⟩ không cùng hướng với ⟨a⟩ thì ⟨b⟩ ngược hướng với ⟨a⟩", "{r:Sai (có thể không cùng phương)}"]),
        ("Câu c", "Câu c", ["c) Nếu ⟨a⟩ và ⟨b⟩ đều cùng phương với ⟨c⟩ thì ⟨a⟩ và ⟨b⟩ cùng phương", "{g:Đúng}"]),
        ("Câu d", "Câu d", ["d) Nếu ⟨a⟩ và ⟨b⟩ đều cùng hướng với ⟨c⟩ thì ⟨a⟩ và ⟨b⟩ cùng hướng", "{g:Đúng}"])], 1, 17, cao=30)
    ev.append((0, "Gợi ý", dat(khoi(GY + "nhớ quy ước về vectơ-không; hai vectơ có thể không cùng phương.", 18, 1150), *pt(40, 275))))
    ev.append(hinh_o(2, "Bài tập bốn chấm hai", "h15", (40, 303, 318, 198)))
    ev += the((371, 303, 550, 198), "BÀI 4.2 (HÌNH 4.12)", NGOC, muc(2, [
        ("Trên mặt phẳng", "Chỉ ra các vectơ cùng phương, các cặp vectơ ngược hướng và các cặp vectơ bằng nhau."),
        ("Gợi ý", GY + "xem giá có song song không, rồi xét chiều và độ dài.")]) + muc(3, [
        ("Các vectơ cùng", "• Cùng phương: {g:⟨a⟩, ⟨b⟩, ⟨c⟩}."),
        ("Các cặp ngược", "• Ngược hướng: ⟨a⟩ và ⟨b⟩; ⟨b⟩ và ⟨c⟩."),
        ("Cặp bằng nhau", "• Bằng nhau: {g:⟨a⟩ = ⟨c⟩}.")]), 19)
    return ev


def s16a():
    ev = [(0, "Bài tập bốn chấm ba", khung(16, H3, "Bài tập 4.3", XANH))]
    ev += the((40, 94, 881, 130), "BÀI 4.3", XANH, muc(0, [
        ("Chứng minh", "Chứng minh rằng tứ giác ABCD là hình bình hành khi và chỉ khi ⟨BC⟩ = ⟨AD⟩."),
        ("Gợi ý", GY + "chứng minh hai chiều, dùng cặp cạnh đối song song và bằng nhau.")]), 23)
    ev += the((40, 238, 881, 263), "LỜI GIẢI", LUC, muc(1, [
        ("Nếu A B C D", "• Nếu ABCD là hình bình hành thì BC ∥ AD, BC = AD và ⟨BC⟩, ⟨AD⟩ cùng hướng nên {g:⟨BC⟩ = ⟨AD⟩}."),
        ("Ngược lại", "• Nếu ⟨BC⟩ = ⟨AD⟩ thì BC = AD và BC ∥ AD (do ABCD là tứ giác), ⟨BC⟩, ⟨AD⟩ cùng hướng nên {g:ABCD là hình bình hành}.")]), 23)
    return ev


def s16b():
    ev = [(0, "Bài tập bốn chấm bốn", khung(16, H3, "Bài tập 4.4", XANH))]
    ev.append(hinh_o(0, "Bài tập bốn chấm bốn", "h16", (690, 94, 230, 225)))
    ev += the((40, 94, 638, 225), "BÀI 4.4", XANH, muc(0, [
        ("Cho hình vuông", "Cho hình vuông ABCD tâm O. Tập S gồm các vectơ khác ⟨0⟩ có điểm đầu, điểm cuối thuộc {A; B; C; D; O}."),
        ("Hãy chia", "Chia S thành các nhóm vectơ bằng nhau."),
        ("Gợi ý", GY + "đếm theo các cạnh, các nửa đường chéo, rồi đến các đường chéo.")]), 22)
    ev += the((40, 332, 881, 169), "LỜI GIẢI (20 VECTƠ, 12 NHÓM)", LUC, muc(1, [
        ("Bốn nhóm theo cạnh", "• ⟨AB⟩ = ⟨DC⟩;  ⟨BA⟩ = ⟨CD⟩;  ⟨AD⟩ = ⟨BC⟩;  ⟨DA⟩ = ⟨CB⟩"),
        ("Bốn nhóm theo nửa", "• ⟨AO⟩ = ⟨OC⟩;  ⟨CO⟩ = ⟨OA⟩;  ⟨BO⟩ = ⟨OD⟩;  ⟨DO⟩ = ⟨OB⟩"),
        ("Bốn nhóm chỉ", "• Bốn nhóm một vectơ: ⟨AC⟩; ⟨CA⟩; ⟨BD⟩; ⟨DB⟩")]), 23)
    return ev


def s17():
    ev = [(0, "Bài tập bốn chấm năm", khung(17, H3, "Bài tập 4.5. Vectơ và chuyển động", XANH))]
    ev.append(hinh_o(0, "Bài tập bốn chấm năm", "h17", (40, 94, 333, 407)))
    ev += the((385, 94, 535, 240), "ĐỀ BÀI", XANH, muc(0, [
        ("Trên mặt phẳng", "Trên mặt phẳng toạ độ Oxy, vẽ các vectơ ⟨OA⟩, ⟨MN⟩ với A(1; 2), M(0; −1), N(3; 5)."),
        ("Câu a", "a) Chỉ ra mối quan hệ giữa hai vectơ trên."),
        ("Câu b", "b) Một vật thể khởi hành từ M, chuyển động thẳng đều với vận tốc (tính theo giờ) biểu diễn bởi ⟨v⟩ = ⟨OA⟩. Vật có đi qua N không? Nếu có thì sau bao lâu?"),
        ("Gợi ý", GY + "quan sát phương, hướng và so sánh độ dài hai vectơ.")]), 19)
    ev += the((385, 345, 535, 156), "LỜI GIẢI", LUC, muc(1, [
        ("O A bằng", "• OA = √5,  MN = √(3² + 6²) = 3√5."),
        ("Hai vectơ O A", "• ⟨OA⟩, ⟨MN⟩ {g:cùng hướng} và |⟨MN⟩| = 3|⟨OA⟩|."),
        ("Vật chuyển động", "• Vật đi theo hướng của ⟨OA⟩, từ M tới N, nên có đi qua N."),
        ("Thời gian", "• Thời gian: {g:3 giờ}.")]), 19)
    return ev


def s18():
    ev = [(0, "Trắc nghiệm", khung(18, "TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))]
    return ev + trac_nghiem([
        ("Hai vectơ bằng nhau khi và chỉ khi chúng", "nhớ lại định nghĩa hai vectơ bằng nhau.",
         ["cùng độ dài", "cùng phương và cùng độ dài", "cùng hướng và cùng độ dài", "cùng điểm đầu"], 2,
         "Theo định nghĩa: cùng hướng và cùng độ dài.", "Câu một", "cùng hướng"),
        ("Cho hình bình hành ABCD tâm O. Vectơ nào bằng ⟨AO⟩?", "O là trung điểm của mỗi đường chéo.",
         ["⟨OA⟩", "⟨OC⟩", "⟨CO⟩", "⟨OB⟩"], 1,
         "O là trung điểm của AC nên ⟨AO⟩ = ⟨OC⟩.", "Câu hai", "Vì O")])


def s19():
    ev = [(0, "Tổng kết", khung(19, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("\u2003" * 6 + "VECTƠ" + "\u2003" * 6, [
        ("Khái niệm", "KHÁI NIỆM", XANH, ["• Đoạn thẳng có hướng.", "• Độ dài |⟨AB⟩| = AB."]),
        ("Cùng phương", "CÙNG PHƯƠNG", NGOC, ["• Giá song song hoặc trùng nhau.", "• Khi đó cùng hướng hoặc ngược hướng."]),
        ("Bằng nhau:", "BẰNG NHAU", CAM, ["• Cùng hướng và cùng độ dài.", "• ABCD là hình bình hành: ⟨AB⟩ = ⟨DC⟩."]),
        ("Vectơ không", "VECTƠ-KHÔNG", TIM, ["• ⟨AA⟩ = ⟨BB⟩ = ⟨0⟩, độ dài bằng 0.", "• Cùng hướng với mọi vectơ."])],
        "Tổng kết")


def s20():
    return trang_ket([
        ("Một, học", "{b:1.} Học thuộc các khái niệm: vectơ, giá, cùng phương, cùng hướng, bằng nhau."),
        ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 4.1 đến 4.5 (SGK trang 50)."),
        ("Ba, tìm", "{b:3.} Tìm 3 đại lượng trong Vật lí được biểu diễn bằng vectơ."),
        ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Bài 9. Tổng và hiệu của hai vectơ.")])


class Vecto1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
    so_doan = [1, 2, 2, 1, 4, 2, 2, 1, 2, 2, 2]
    loi_doc, giong = "loi_doc_vecto_p1_toan10.md", "giong_vecto_p1"
    ket, hieu_ung = False, True


class Vecto2(BaiGiang):
    slide = [s12, s13, s14, s15, s16a, s16b, s17, s18, s19, s20]
    so_doan = [2, 2, 2, 4, 2, 2, 2, 4, 1, 1]
    loi_doc, giong = "loi_doc_vecto_p2_toan10.md", "giong_vecto_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 12
