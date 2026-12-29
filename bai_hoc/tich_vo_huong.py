"""Bài 11 Tích vô hướng của hai vectơ (Toán 10 KNTT), theo 15 slide PowerPoint, chia hai video.

Trong chữ, ⟨AB⟩ là vectơ AB (khung tự vẽ mũi tên), {^:BAC} là góc có mũ. Hình "*_de" là bản chưa lộ đáp án.
"""

from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 11: Tích vô hướng của hai vectơ",
        chan="Bài giảng điện tử Toán 10  •  Chương IV: Vectơ",
        so_trang=15, hinh="hinh_tich_vo_huong")

H1 = "HOẠT ĐỘNG 1: MỞ ĐẦU"
H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
H4 = "HOẠT ĐỘNG 4: VẬN DỤNG"


def muc(d, ds):
    return [(d, c, s) for c, s in ds]


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG IV: VECTƠ", "BÀI 11 – PHẦN 1", "TÍCH VÔ HƯỚNG\nCỦA HAI VECTƠ",
                     "Nguồn: SGK Toán 10 Tập 1, Bài 11, trang 66 – 70",
                     ["Xác định góc giữa hai vectơ.", "Tính tích vô hướng của hai vectơ.",
                      "Vận dụng các tính chất của tích vô hướng.", "Liên hệ với công của lực trong Vật lí."],
                     "h1", "hôm nay", "bài mười một",
                     cum_muc_tieu=["xác định được", "tính được", "vận dụng được", "liên hệ được"])


def s2():
    ev = [(0, "Hoạt động một", khung(2, H1, "Kéo thùng hàng: công sinh ra bằng bao nhiêu?", XANH))]
    ev.append(hinh_o(0, "Hoạt động một", "h2", (40, 94, 376, 407)))
    ev += the((429, 94, 492, 163), "TÌNH HUỐNG", CAM, muc(0, [
        ("Một người", "Một người dùng lực ⟨F⟩ không đổi kéo thùng hàng, điểm đặt của lực chuyển động thẳng từ M tới N."),
        ("Trong Vật lí", "Trong Vật lí, công A của lực ⟨F⟩ được tính theo công thức"),
        ("bằng độ dài", "A = |⟨F⟩| · |⟨MN⟩| · cos (⟨F⟩, ⟨MN⟩)")]), 20)
    ev += the((429, 268, 492, 122), "THẢO LUẬN", XANH, muc(0, [
        ("Câu hỏi", "• Công phụ thuộc vào những yếu tố nào?"),
        ("Gợi ý", GY + "nhìn vào từng thừa số trong công thức.")]) + muc(1, [
        ("Đáp án", "Độ lớn của lực, độ dài quãng đường và {b:góc} giữa lực với hướng chuyển động.")]), 19)
    ev += the((429, 401, 492, 100), "DẪN DẮT", NGOC, muc(1, [
        ("Toán học", "Toán học gọi giá trị A (không kể đơn vị đo) là {n:tích vô hướng} của hai vectơ ⟨F⟩ và ⟨MN⟩.")]), 19)
    return ev


def s3():
    ev = [(0, "Một, góc", khung(3, H2, "1. Góc giữa hai vectơ", NGOC))]
    ev.append(hinh_o(0, "Một, góc", "h3a", (40, 94, 347, 236)))
    ev += the((400, 94, 521, 236), "HĐ1", XANH, muc(0, [
        ("Trong hình", "Trong hình, số đo góc {^:BAC} cũng được gọi là số đo góc giữa hai vectơ ⟨AB⟩ và ⟨AC⟩."),
        ("Tìm số đo", "Tìm số đo các góc giữa ⟨BC⟩ và ⟨BD⟩, ⟨DA⟩ và ⟨DB⟩."),
        ("Gợi ý", GY + "hai vectơ mỗi cặp đã chung điểm đầu; dùng góc ngoài của tam giác BCD.")]) + muc(1, [
        ("Góc giữa vectơ B C", "• (⟨BC⟩, ⟨BD⟩) = {^:CBD} = 30°."),
        ("Góc giữa vectơ D A", "• (⟨DA⟩, ⟨DB⟩) = {^:ADB} = {^:ACB} − {^:CBD} = 80° − 30° = 50°.")]), 20)
    ev.append(hinh_o(2, "Định nghĩa", "h3b", (602, 341, 319, 160)))
    ev += the((40, 341, 550, 160), "ĐỊNH NGHĨA", NGOC, muc(2, [
        ("Cho hai vectơ", "Cho hai vectơ ⟨u⟩, ⟨v⟩ khác ⟨0⟩. Từ một điểm A tuỳ ý, vẽ ⟨AB⟩ = ⟨u⟩, ⟨AC⟩ = ⟨v⟩."),
        ("Khi đó", "Khi đó, số đo của góc {^:BAC} được gọi là {n:góc giữa hai vectơ} ⟨u⟩ và ⟨v⟩, kí hiệu là (⟨u⟩, ⟨v⟩).")]), 21)
    return ev


def s4():
    ev = [(0, "Chú ý", khung(4, H2, "Chú ý về góc giữa hai vectơ", NGOC))]
    ev += the((40, 94, 881, 130), "CHÚ Ý", CAM, muc(0, [
        ("Quy ước", "• Quy ước: góc giữa hai vectơ ⟨u⟩ và ⟨0⟩ có thể nhận một giá trị tuỳ ý từ 0° đến 180°."),
        ("Nếu góc", "• Nếu (⟨u⟩, ⟨v⟩) = 90° thì ⟨u⟩ và ⟨v⟩ {o:vuông góc} với nhau, kí hiệu ⟨u⟩ ⊥ ⟨v⟩ hoặc ⟨v⟩ ⊥ ⟨u⟩."),
        ("Đặc biệt", "Đặc biệt, ⟨0⟩ vuông góc với mọi vectơ.")]), 20)
    for i, (ten, cum) in enumerate([("h4a", "Quy ước"), ("h4b", "Nếu góc"), ("h4c", "Đặc biệt")]):
        ev.append(hinh_o(0, cum, ten, (40 + i * 297.7, 233, 285, 135)))
    ev += the((40, 377, 881, 124), "CÂU HỎI", TIM, muc(0, [
        ("Câu hỏi", "Khi nào thì góc giữa hai vectơ bằng 0°, bằng 180°?"),
        ("Gợi ý", GY + "xét hướng của hai vectơ.")]) + muc(1, [
        ("Đáp án", "Bằng 0° khi hai vectơ {t:cùng hướng}; bằng 180° khi hai vectơ {t:ngược hướng}.")]), 20)
    return ev


def s5():
    ev = [(0, "Ví dụ một", khung(5, H2, "Ví dụ 1 và Luyện tập 1", NGOC))]
    ev += the((40, 94, 434, 270), "VÍ DỤ 1", XANH, muc(0, [
        ("Tam giác A B C", "Tam giác ABC vuông tại A và {^:B} = 30°. Tính\n(⟨AB⟩, ⟨AC⟩), (⟨CA⟩, ⟨CB⟩), (⟨AB⟩, ⟨BC⟩)."),
        ("Gợi ý", GY + "vẽ thêm vectơ bằng vectơ đã cho để đưa về chung điểm đầu.")]) + muc(1, [
        ("Góc giữa vectơ A B", "• (⟨AB⟩, ⟨AC⟩) = {^:BAC} = 90°"),
        ("Góc giữa vectơ C A", "• (⟨CA⟩, ⟨CB⟩) = {^:ACB} = 60°"),
        ("Vẽ vectơ", "• Vẽ ⟨BD⟩ = ⟨AB⟩:"),
        ("Khi đó", "(⟨AB⟩, ⟨BC⟩) = (⟨BD⟩, ⟨BC⟩) = {^:DBC} = 150°")]), 19)
    ev.append(hinh_o(0, "Ví dụ một", "h5b_de", (40, 374, 434, 127)))
    ev.append(hinh_o(1, "Vẽ vectơ", "h5b", (40, 374, 434, 127)))
    ev += the((486, 94, 434, 200), "LUYỆN TẬP 1", NGOC, muc(2, [
        ("Cho tam giác đều", "Cho tam giác đều ABC. Tính (⟨AB⟩, ⟨BC⟩)."),
        ("Gợi ý", GY + "đưa hai vectơ về chung điểm đầu B.")]) + muc(3, [
        ("Vẽ vectơ", "Vẽ ⟨BD⟩ = ⟨AB⟩."),
        ("Góc giữa vectơ A B", "(⟨AB⟩, ⟨BC⟩) = (⟨BD⟩, ⟨BC⟩) = {^:DBC}"),
        ("một trăm tám mươi độ trừ", "= 180° − 60° = 120°.")]), 19)
    ev.append(hinh_o(2, "Luyện tập một", "h5a_de", (486, 303, 434, 112)))
    ev.append(hinh_o(3, "Vẽ vectơ", "h5a", (486, 303, 434, 112)))
    ev += the((486, 423, 434, 78), "LƯU Ý", CAM, muc(3, [
        ("Lưu ý", "Đưa hai vectơ về {o:chung điểm đầu}.")]), 19)
    return ev


def s6():
    ev = [(0, "Hai, tích", khung(6, H2, "2. Tích vô hướng của hai vectơ", NGOC))]
    ev += the((40, 94, 881, 108), "ĐỊNH NGHĨA", NGOC, muc(0, [
        ("Tích vô hướng của hai", "{n:Tích vô hướng} của hai vectơ ⟨u⟩ và ⟨v⟩ là một {n:số}, kí hiệu là ⟨u⟩ · ⟨v⟩:"),
        ("bằng độ dài", "⟨u⟩ · ⟨v⟩ = |⟨u⟩| · |⟨v⟩| · cos (⟨u⟩, ⟨v⟩)")]), 22)
    ev += the((40, 212, 434, 170), "CÂU HỎI 1", TIM, muc(0, [
        ("Câu hỏi một", "Khi nào thì ⟨u⟩ · ⟨v⟩ là số dương? Là số âm?\n(⟨u⟩, ⟨v⟩ ≠ ⟨0⟩)"),
        ("Gợi ý", GY + "xét dấu của côsin.")]) + muc(1, [
        ("Đáp án", "• Dương khi (⟨u⟩, ⟨v⟩) < 90°."),
        ("và âm khi", "• Âm khi (⟨u⟩, ⟨v⟩) > 90°.")]), 20)
    ev += the((486, 212, 434, 170), "CHÚ Ý", CAM, muc(2, [
        ("u vuông góc", "• ⟨u⟩ ⊥ ⟨v⟩ ⇔ ⟨u⟩ · ⟨v⟩ = 0."),
        ("Tích u chấm u", "• ⟨u⟩ · ⟨u⟩ được viết là ⟨u⟩², gọi là {o:bình phương vô hướng} của ⟨u⟩:"),
        ("và bằng bình phương", "⟨u⟩² = |⟨u⟩| · |⟨u⟩| · cos 0° = |⟨u⟩|².")]), 20)
    ev += the((40, 392, 881, 109), "CÂU HỎI 2", TIM, muc(3, [
        ("Câu hỏi hai", "Khi nào thì (⟨u⟩ · ⟨v⟩)² = ⟨u⟩² · ⟨v⟩²?"),
        ("Gợi ý", GY + "thay định nghĩa tích vô hướng vào vế trái.")]) + muc(4, [
        ("Vế trái", "(⟨u⟩ · ⟨v⟩)² = ⟨u⟩² · ⟨v⟩² · cos² (⟨u⟩, ⟨v⟩), xảy ra khi cos (⟨u⟩, ⟨v⟩) = ±1: ⟨u⟩, ⟨v⟩ {t:cùng phương}.")]), 19)
    return ev


def s7():
    ev = [(0, "Ví dụ hai", khung(7, H2, "Ví dụ 2 và Luyện tập 2", NGOC))]
    ev += the((40, 94, 434, 254), "VÍ DỤ 2", XANH, muc(0, [
        ("Cho hình vuông", "Cho hình vuông ABCD cạnh bằng a. Tính\n⟨AB⟩ · ⟨AD⟩, ⟨AB⟩ · ⟨AC⟩, ⟨AB⟩ · ⟨BD⟩."),
        ("Gợi ý", GY + "xác định góc, độ dài rồi áp dụng định nghĩa.")]) + muc(1, [
        ("Góc giữa", "• (⟨AB⟩, ⟨AD⟩) = 90° nên ⟨AB⟩ · ⟨AD⟩ = 0."),
        ("Tích thứ hai", "• ⟨AB⟩ · ⟨AC⟩ = a · a{c:2} · cos 45° = a²."),
        ("Tích thứ ba", "• ⟨AB⟩ · ⟨BD⟩ = a · a{c:2} · cos 135° = −a².")]), 20)
    ev.append(hinh_o(0, "Ví dụ hai", "h7a", (40, 357, 434, 144)))
    ev += the((486, 94, 434, 278), "LUYỆN TẬP 2", NGOC, muc(2, [
        ("Cho tam giác", "Cho tam giác ABC có BC = a, CA = b, AB = c. Tính ⟨AB⟩ · ⟨AC⟩ theo a, b, c."),
        ("Gợi ý", GY + "tính cos {^:A} bằng định lí côsin.")]) + muc(3, [
        ("Vectơ A B chấm", "⟨AB⟩ · ⟨AC⟩ = AB · AC · cos {^:A} = bc cos {^:A}"),
        ("Theo định lí", "Theo định lí côsin: cos {^:A} = {f:b² + c² − a²|2bc}."),
        ("Vậy tích", "Vậy ⟨AB⟩ · ⟨AC⟩ = {f:b² + c² − a²|2}.")]), 20)
    ev.append(hinh_o(2, "Luyện tập hai", "h7b", (486, 381, 434, 120)))
    return ev


# ---------- Phần 2 ----------
def s8():
    ev = [(0, "Chào các em", khung(8, H2, "3. Tính chất của tích vô hướng", NGOC))]
    ev += the((40, 94, 881, 158), "TÍNH CHẤT", NGOC, muc(0, [
        ("Với ba vectơ", "Với ba vectơ ⟨u⟩, ⟨v⟩, ⟨w⟩ bất kì và mọi số thực k, ta có:"),
        ("giao hoán", "• ⟨u⟩ · ⟨v⟩ = ⟨v⟩ · ⟨u⟩ (tính chất {n:giao hoán});"),
        ("phân phối", "• ⟨u⟩ · (⟨v⟩ + ⟨w⟩) = ⟨u⟩ · ⟨v⟩ + ⟨u⟩ · ⟨w⟩ (tính chất {n:phân phối} đối với phép cộng);"),
        ("Và tích", "• (k⟨u⟩) · ⟨v⟩ = k(⟨u⟩ · ⟨v⟩) = ⟨u⟩ · (k⟨v⟩).")]), 19)
    ev += the((40, 262, 434, 176), "HỆ QUẢ", CAM, muc(1, [
        ("u chấm hiệu", "• ⟨u⟩ · (⟨v⟩ − ⟨w⟩) = ⟨u⟩ · ⟨v⟩ − ⟨u⟩ · ⟨w⟩"),
        ("Bình phương của tổng", "• (⟨u⟩ + ⟨v⟩)² = ⟨u⟩² + 2⟨u⟩ · ⟨v⟩ + ⟨v⟩²"),
        ("Bình phương của hiệu", "• (⟨u⟩ − ⟨v⟩)² = ⟨u⟩² − 2⟨u⟩ · ⟨v⟩ + ⟨v⟩²"),
        ("Tích của tổng", "• (⟨u⟩ + ⟨v⟩) · (⟨u⟩ − ⟨v⟩) = ⟨u⟩² − ⟨v⟩²")]), 20)
    ev += the((486, 262, 434, 176), "VÍ DỤ NHANH", XANH, muc(2, [
        ("Cho độ dài", "Cho |⟨u⟩| = 3, |⟨v⟩| = 2, (⟨u⟩, ⟨v⟩) = 60°. Tính ⟨u⟩ · ⟨v⟩ và |⟨u⟩ + ⟨v⟩|."),
        ("Gợi ý", GY + "bình phương vô hướng của tổng.")]) + muc(3, [
        ("u chấm v bằng", "• ⟨u⟩ · ⟨v⟩ = 3 · 2 · cos 60° = 3."),
        ("Bình phương của u", "• (⟨u⟩ + ⟨v⟩)² = 9 + 2 · 3 + 4 = 19"),
        ("Vậy độ dài", "nên |⟨u⟩ + ⟨v⟩| = {c:19}.")]), 19)
    ev.append((3, "Ghi chú", VGroup(hop(*pt(40, 448, 881, 53), LUC, NEN[LUC]), dat(khoi(
        "{g:Ghi chú:} biểu thức toạ độ (⟨u⟩ · ⟨v⟩ = xx′ + yy′) được trình bày trong {g:Bài 12}.", 19, 1140),
        *[v + d for v, d in zip(pt(40, 448), (16, 20))]))))
    return ev


def s9():
    ev = [(0, "Ví dụ bốn", khung(9, H2, "Ví dụ 4. Ứng dụng của vectơ trong hình học", NGOC))]
    ev.append(hinh_o(0, "Ví dụ bốn", "h9", (40, 94, 318, 407)))
    ev += the((371, 94, 550, 140), "ĐỀ BÀI", XANH, muc(0, [
        ("Cho điểm", "Cho điểm M thay đổi trên đường tròn tâm O ngoại tiếp tam giác đều ABC cho trước. Chứng minh rằng MA² + MB² + MC² không đổi."),
        ("Gợi ý", GY + "chèn tâm O rồi khai triển bình phương.")]), 20)
    ev += the((371, 243, 550, 258), "LỜI GIẢI (DÙNG TÍCH VÔ HƯỚNG)", LUC, muc(1, [
        ("Tam giác", "Tam giác ABC đều nên O là trọng tâm, do đó ⟨OA⟩ + ⟨OB⟩ + ⟨OC⟩ = ⟨0⟩."),
        ("Mỗi bình phương", "MA² + MB² + MC² = ⟨MA⟩² + ⟨MB⟩² + ⟨MC⟩²"),
        ("Viết vectơ", "= (⟨MO⟩ + ⟨OA⟩)² + (⟨MO⟩ + ⟨OB⟩)² + (⟨MO⟩ + ⟨OC⟩)²"),
        ("Khai triển", "= 3MO² + 2⟨MO⟩ · (⟨OA⟩ + ⟨OB⟩ + ⟨OC⟩) + 3R²"),
        ("Vì M O", "= 3R² + 0 + 3R² = 6R², không đổi khi M thay đổi trên (O).")]), 19)
    return ev


def s10():
    ev = [(0, "Vận dụng", khung(10, H4, "Vận dụng. Công sinh bởi một lực", CAM))]
    ev.append(hinh_o(0, "Vận dụng", "h10", (40, 94, 362, 407)))
    ev += the((414, 94, 506, 262), "ĐỀ BÀI", CAM, muc(0, [
        ("Lực F không đổi", "Lực ⟨F⟩ không đổi tác động vào một vật, điểm đặt của lực chuyển động thẳng từ A đến B."),
        ("được phân tích", "Lực ⟨F⟩ được phân tích thành ⟨F⟩{_:1} và ⟨F⟩{_:2} (⟨F⟩ = ⟨F⟩{_:1} + ⟨F⟩{_:2})."),
        ("Câu a", "a) Giải thích vì sao công sinh bởi ⟨F⟩ bằng tổng các công sinh bởi ⟨F⟩{_:1} và ⟨F⟩{_:2}."),
        ("Câu b", "b) Giả sử ⟨F⟩{_:1}, ⟨F⟩{_:2} tương ứng cùng phương, vuông góc với phương chuyển động của vật. Tìm mối quan hệ giữa công sinh bởi ⟨F⟩ và ⟨F⟩{_:1}."),
        ("Gợi ý", GY + "viết mỗi công là tích vô hướng với ⟨AB⟩.")]), 19)
    ev += the((414, 366, 506, 135), "LỜI GIẢI", LUC, muc(1, [
        ("Câu a", "a) ⟨F⟩ · ⟨AB⟩ = (⟨F⟩{_:1} + ⟨F⟩{_:2}) · ⟨AB⟩ = ⟨F⟩{_:1} · ⟨AB⟩ + ⟨F⟩{_:2} · ⟨AB⟩ (tính chất phân phối)."),
        ("Câu b", "b) ⟨F⟩{_:2} ⊥ ⟨AB⟩ nên ⟨F⟩{_:2} · ⟨AB⟩ = 0."),
        ("Vậy công", "Do đó ⟨F⟩ · ⟨AB⟩ = ⟨F⟩{_:1} · ⟨AB⟩: hai công {g:bằng nhau}.")]), 19)
    return ev


def s11():
    ev = [(0, "Luyện tập", khung(11, H3, "Bài tập 4.22 và 4.25 (SGK trang 70)", XANH))]
    ev += the((40, 94, 434, 176), "BÀI 4.22", XANH, muc(0, [
        ("Tìm điều kiện", "Tìm điều kiện của ⟨u⟩, ⟨v⟩ để:"),
        ("câu a", "a) ⟨u⟩ · ⟨v⟩ = |⟨u⟩| · |⟨v⟩|"),
        ("câu b", "b) ⟨u⟩ · ⟨v⟩ = −|⟨u⟩| · |⟨v⟩|"),
        ("Gợi ý", GY + "tìm côsin; xét riêng vectơ ⟨0⟩.")]), 20)
    ev += the((40, 280, 434, 221), "LỜI GIẢI", LUC, muc(1, [
        ("Nếu một", "Nếu một trong hai vectơ là ⟨0⟩ thì cả hai đẳng thức đều đúng."),
        ("Xét u", "Xét ⟨u⟩, ⟨v⟩ ≠ ⟨0⟩:"),
        ("Câu a", "a) cos (⟨u⟩, ⟨v⟩) = 1 ⇔ (⟨u⟩, ⟨v⟩) = 0°: hai vectơ {g:cùng hướng}."),
        ("Câu b", "b) cos (⟨u⟩, ⟨v⟩) = −1 ⇔ (⟨u⟩, ⟨v⟩) = 180°: hai vectơ {g:ngược hướng}.")]), 20)
    ev += the((486, 94, 434, 176), "BÀI 4.25", NGOC, muc(2, [
        ("Chứng minh rằng", "Chứng minh rằng với mọi tam giác ABC, ta có:"),
        ("diện tích", "S{_:ABC} = {f:1|2}{c:⟨AB⟩² · ⟨AC⟩² − (⟨AB⟩ · ⟨AC⟩)²}"),
        ("Gợi ý", GY + "đặt AB = c, AC = b.")]), 20)
    ev += the((486, 280, 434, 221), "LỜI GIẢI", LUC, muc(3, [
        ("Vế phải bằng", "Đặt AB = c, AC = b. Vế phải bằng"),
        ("một phần hai căn", "{f:1|2}{c:b²c² − b²c² cos² {^:A}}"),
        ("Rút gọn", "= {f:1|2}bc{c:1 − cos² {^:A}}"),
        ("Vì sin", "= {f:1|2}bc sin {^:A} = S{_:ABC} (vì sin {^:A} > 0).")]), 20)
    return ev


def s12():
    ev = [(0, "Bài bốn chấm hai mươi sáu", khung(12, H3, "Bài tập 4.26 và 4.32", XANH))]
    ev += the((40, 94, 376, 200), "BÀI 4.26 (SGK TRANG 70)", XANH, muc(0, [
        ("Tam giác A B C", "Tam giác ABC có trọng tâm G. Chứng minh rằng với mọi điểm M:"),
        ("ta có", "MA² + MB² + MC² =\n3MG² + GA² + GB² + GC²"),
        ("Gợi ý", GY + "chèn điểm G.")]), 20)
    ev += the((429, 94, 492, 200), "LỜI GIẢI", LUC, muc(1, [
        ("M A bình phương", "MA² = (⟨MG⟩ + ⟨GA⟩)² = MG² + 2⟨MG⟩ · ⟨GA⟩ + GA²."),
        ("Làm tương tự", "Tương tự với MB², MC². Cộng lại:"),
        ("Số hạng", "3MG² + 2⟨MG⟩ · (⟨GA⟩ + ⟨GB⟩ + ⟨GC⟩) + GA² + GB² + GC²."),
        ("Tổng này", "Vì ⟨GA⟩ + ⟨GB⟩ + ⟨GC⟩ = ⟨0⟩ nên có điều phải chứng minh.")]), 19)
    x, y, w, h = pt(40, 302, 881, 66)
    ev.append((2, "Bài bốn chấm ba", VGroup(hop(x, y, w, h, NGOC, NEN[NGOC]), dat(khoi(
        "{n:Bài 4.32.} Cho hình vuông ABCD có cạnh a. Khẳng định nào sau đây là đúng?", 20, w - 30), x + 16, y + 14))))
    ev.append((2, "Gợi ý", dat(khoi(GY + "đưa mỗi cặp vectơ về chung điểm đầu.", 19, w - 30), x + 16, y + 52)))
    lua = [("A, góc", "(⟨AB⟩, ⟨BD⟩) = 45°"), ("B, góc", "(⟨AC⟩, ⟨BC⟩) = 45° và ⟨AC⟩ · ⟨BC⟩ = a²"),
           ("C, vectơ", "⟨AC⟩ · ⟨BD⟩ = a²{c:2}"), ("D, vectơ", "⟨BA⟩ · ⟨BD⟩ = −a²")]
    for i, (cum, s) in enumerate(lua):
        bx, by, bw, bh = pt(50 + (i % 2) * 436, 374 + (i // 2) * 43, 425, 38)
        ev.append((2, cum, VGroup(hop(bx, by, bw, bh), Dot(P(bx + 28, by + bh / 2), radius=D(15), color=NGOC),
                                  chu("ABCD"[i], bx + 28, by + bh / 2, 17, WHITE, True),
                                  dat(khoi(s, 21, bw - 60), bx + 54, by + 11))))
        if i == 1:
            ev.append((3, "Chọn", VGroup(hop(bx, by, bw, bh, LUC, "#6EE7B7", day=4),
                Dot(P(bx + 28, by + bh / 2), radius=D(15), color=LUC), chu("✓", bx + 28, by + bh / 2, 20, WHITE, True),
                dat(khoi(s, 21, bw - 60), bx + 54, by + 11))))
    x, y, w, h = pt(40, 461, 881, 43)
    ev.append((3, "Góc giữa", VGroup(hop(x, y, w, h, LUC, NEN[LUC]), dat(khoi(
        "{g:Giải.} (⟨AC⟩, ⟨BC⟩) = (⟨CA⟩, ⟨CB⟩) = 45°; ⟨AC⟩ · ⟨BC⟩ = a{c:2} · a · cos 45° = a².", 20, w - 30),
        x + 16, y + 17))))
    return ev


def s13():
    ev = [(0, "Trắc nghiệm", khung(13, "TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))]
    return ev + trac_nghiem([
        ("Cho tam giác đều ABC cạnh 4. Giá trị của ⟨AB⟩ · ⟨AC⟩ là", "hai vectơ đã chung điểm đầu A.",
         ["16", "8", "8{c:3}", "−8"], 1, "4 · 4 · cos 60° = 8.", "Trắc nghiệm", "Bốn nhân bốn"),
        ("Cho tam giác đều ABC cạnh 4. Giá trị của ⟨AB⟩ · ⟨BC⟩ là", "hai vectơ chưa chung điểm đầu.",
         ["16", "8", "8{c:3}", "−8"], 3, "(⟨AB⟩, ⟨BC⟩) = 120° nên ⟨AB⟩ · ⟨BC⟩ = 4 · 4 · cos 120° = −8.",
         "Câu hai", "Góc giữa")])


def s14():
    ev = [(0, "Tổng kết", khung(14, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    return ev + so_do("TÍCH VÔ HƯỚNG", [
        ("Góc giữa", "GÓC GIỮA HAI VECTƠ", XANH, ["• Đưa về chung điểm đầu.", "• Từ 0° đến 180°."]),
        ("Định nghĩa", "ĐỊNH NGHĨA", NGOC, ["⟨u⟩ · ⟨v⟩ = |⟨u⟩| · |⟨v⟩| · cos (⟨u⟩, ⟨v⟩)", "• Kết quả là một số."]),
        ("Chú ý", "CHÚ Ý", CAM, ["• ⟨u⟩ ⊥ ⟨v⟩ ⇔ ⟨u⟩ · ⟨v⟩ = 0", "• ⟨u⟩² = |⟨u⟩|²"]),
        ("Tính chất", "TÍNH CHẤT", TIM, ["• Giao hoán, phân phối.", "• (k⟨u⟩) · ⟨v⟩ = k(⟨u⟩ · ⟨v⟩)"])],
        "Tổng kết")


def s15():
    return trang_ket([
        ("Một, học", "{b:1.} Học thuộc định nghĩa và các tính chất của tích vô hướng."),
        ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 4.22, 4.25, 4.26 (SGK trang 70)."),
        ("Ba, tìm", "{b:3.} Tìm một ví dụ thực tế mà công của lực bằng 0 dù vật vẫn chuyển động."),
        ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Bài 12. Vectơ trong mặt phẳng toạ độ.")])


class TichVoHuong1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6, s7]
    so_doan = [1, 2, 3, 2, 4, 5, 4]
    loi_doc, giong = "loi_doc_tich_vo_huong_p1_toan10.md", "giong_tich_vo_huong_p1"
    ket, hieu_ung = False, True


class TichVoHuong2(BaiGiang):
    slide = [s8, s9, s10, s11, s12, s13, s14, s15]
    so_doan = [4, 2, 2, 4, 4, 4, 1, 1]
    loi_doc, giong = "loi_doc_tich_vo_huong_p2_toan10.md", "giong_tich_vo_huong_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 8
