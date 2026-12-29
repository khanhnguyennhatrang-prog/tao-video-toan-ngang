"""Bài 7 Giải tam giác và ứng dụng thực tế (Toán 10 KNTT), theo 15 slide PowerPoint, chia hai video."""

from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 7: Giải tam giác và ứng dụng thực tế",
        chan="Bài giảng điện tử Toán 10  •  Chương III: Hệ thức lượng trong tam giác",
        so_trang=15, hinh="hinh_gtg")

H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
GY = "{o:Gợi ý:} "


def vi_du(so, hd, ten, mau, anh_, o_de, nhan_de, de, o_giai, giai, cum_dau, co=21):
    """Trang một bài: hình bên trái, đề (đoạn 0) và lời giải (đoạn 1) bên phải."""
    ev = [(0, cum_dau, khung(so, hd, ten, mau))]
    ev.append(hinh_o(0, cum_dau, anh_, (40, 94, 362, 407)))
    ev += the(o_de, nhan_de, XANH, [(0, c, s) for c, s in de], co)
    ev += the(o_giai, "LỜI GIẢI", LUC, [(1, c, s) for c, s in giai], co)
    return ev


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG III: HỆ THỨC LƯỢNG TRONG TAM GIÁC", "BÀI 7 – PHẦN 1",
                     "GIẢI TAM GIÁC VÀ\nỨNG DỤNG THỰC TẾ",
                     "Nguồn: SGK Toán 10 Tập 1, Bài 6 (mục 3, bài tập), tr. 38 – 43",
                     ["Hiểu thế nào là giải tam giác.", "Giải tam giác khi biết ba yếu tố.",
                      "Đo khoảng cách không tới được trực tiếp.", "Giải bài toán hàng hải, xây dựng, giao thông."],
                     "h1", "Chương ba", "Bài bảy")


def s2():
    ev = [(0, "Hoạt động một", khung(2, "HOẠT ĐỘNG 1: MỞ ĐẦU", "Đo khoảng cách tới Tháp Rùa từ trên bờ", XANH))]
    ev.append(hinh_o(0, "Tháp Rùa nằm", "h2", (40, 94, 376, 407)))
    ev += the((429, 94, 492, 198), "TÌNH HUỐNG", XANH, [
        (0, "Tình huống", "Ngắm Tháp Rùa từ bờ, chỉ với những {b:dụng cụ đơn giản}, ta cũng có thể xác định được khoảng cách từ vị trí ta đứng tới Tháp Rùa. Em có biết vì sao?")], 23)
    ev += the((429, 304, 492, 197), "ÔN LẠI CÔNG CỤ", NGOC, [
        (0, "Định lí côsin", "• Định lí côsin: a² = b² + c² − 2bc·cos {^:A}."),
        (0, "Định lí sin", "• Định lí sin: {f:a|sin {^:A}} = {f:b|sin {^:B}} = {f:c|sin {^:C}} = 2R."),
        (0, "Tổng ba góc", "• Tổng ba góc: {^:A} + {^:B} + {^:C} = 180°.")], 22)
    return ev


def s3():
    ev = [(0, "Phần một", khung(3, H2, "1. Giải tam giác", NGOC))]
    ev += the((40, 94, 881, 93), "KHÁI NIỆM", NGOC, [
        (0, "Khái niệm", "Việc tính độ dài {n:các cạnh} và số đo {n:các góc} của một tam giác khi biết một số yếu tố của tam giác đó gọi là {n:giải tam giác}.")], 21)
    ev += the((40, 199, 285, 197), "HAI CẠNH, GÓC XEN GIỮA", XANH, [
        (0, "Trường hợp một", "• Tính cạnh thứ ba bằng định lí {b:côsin}."),
        (0, "tính một góc", "• Tính một góc bằng hệ quả định lí côsin."),
        (0, "góc còn lại lấy", "• Góc còn lại: lấy 180° trừ tổng hai góc.")], 19)
    ev += the((338, 199, 285, 197), "BIẾT BA CẠNH", NGOC, [
        (0, "Trường hợp hai", "• Tính hai góc bằng hệ quả của định lí {n:côsin}."),
        (0, "rồi suy ra góc", "• Suy ra góc còn lại.")], 19)
    ev += the((636, 199, 285, 197), "MỘT CẠNH, HAI GÓC", CAM, [
        (0, "Trường hợp ba", "• Tính góc thứ ba."),
        (0, "rồi tính hai cạnh", "• Tính hai cạnh còn lại bằng định lí {o:sin}.")], 19)
    ev += the((40, 408, 881, 93), "CHÚ Ý", CAM, [
        (0, "Chú ý", "Khi tìm góc từ sin, cần xét cả góc nhọn và góc tù vì sin x = sin(180° − x). Nên ưu tiên tính góc bằng {o:côsin}.")], 21)
    return ev


def s4():
    return vi_du(4, H2, "Ví dụ 3. Biết một cạnh và hai góc", NGOC, "h4",
                 (414, 94, 506, 127), "ĐỀ BÀI",
                 [("Giải tam giác", "Giải tam giác ABC, biết c = 14, {^:A} = 60°, {^:B} = 40°."),
                  ("Gợi ý", GY + "tính góc {^:C} trước, rồi dùng định lí sin.")],
                 (414, 233, 506, 268),
                 [("Góc C bằng", "• {^:C} = 180° − (60° + 40°) = 80°."),
                  ("Theo định lí", "• Định lí sin: {f:a|sin 60°} = {f:b|sin 40°} = {f:14|sin 80°}."),
                  ("Vậy a bằng", "• a = {f:14·sin 60°|sin 80°} ≈ {g:12,31}."),
                  ("b bằng mười", "• b = {f:14·sin 40°|sin 80°} ≈ {g:9,14}.")], "Ví dụ ba")


def s5():
    return vi_du(5, H2, "Luyện tập 3. Biết hai cạnh và góc xen giữa", NGOC, "h5",
                 (414, 94, 506, 127), "ĐỀ BÀI",
                 [("Giải tam giác", "Giải tam giác ABC, biết b = 32, c = 45, {^:A} = 87°."),
                  ("Gợi ý", GY + "tính cạnh a bằng định lí côsin,\nrồi tính cos {^:B}.")],
                 (414, 233, 506, 268),
                 [("a bình phương", "• a² = 32² + 45² − 2·32·45·cos 87°, suy ra {g:a\u00a0≈\u00a053,8}."),
                  ("Côsin B bằng", "• cos {^:B} = {f:a² + c² − b²|2ac} ≈ 0,805,\nsuy ra {g:{^:B} ≈ 36°25′}."),
                  ("Góc C bằng", "• {^:C} = 180° − {^:A} − {^:B} ≈ {g:56°35′}.")], "Luyện tập ba")


def s6():
    return vi_du(6, H2, "Trường hợp biết ba cạnh", NGOC, "h6",
                 (414, 94, 506, 127), "VÍ DỤ BỔ SUNG",
                 [("Giải tam giác", "Giải tam giác ABC, biết a = 7, b = 6, c = 4."),
                  ("Gợi ý", GY + "tính {^:A} và {^:B} bằng hệ quả định lí côsin, rồi suy ra {^:C}.")],
                 (414, 233, 506, 268),
                 [("Côsin A bằng", "• cos {^:A} = {f:6² + 4² − 7²|2·6·4} = {f:1|16}, {g:{^:A} ≈ 86°25′}."),
                  ("Côsin B bằng", "• cos {^:B} = {f:7² + 4² − 6²|2·7·4} = {f:29|56}, {g:{^:B} ≈ 58°49′}."),
                  ("Góc C xấp", "• {^:C} ≈ 180° − 86°25′ − 58°49′ = {g:34°46′}.")], "Ví dụ bổ sung")


def s7():
    ev = [(0, "Phần hai", khung(7, H2, "2. Đo khoảng cách tới Tháp Rùa (Ví dụ 4)", NGOC))]
    ev.append(hinh_o(0, "Phần hai", "h7", (40, 94, 290, 237)))
    ev += the((342, 94, 260, 237), "ĐỀ BÀI", XANH, [
        (0, "Ví dụ bốn", "Đo khoảng cách từ điểm A trên bờ tới Tháp Rùa giữa hồ, khi không thể đo trực tiếp."),
        (0, "Gợi ý", GY + "chọn thêm điểm B trên bờ để tạo thành một tam giác.")], 19)
    ev += the((614, 94, 307, 237), "VÌ SAO TÍNH ĐƯỢC?", LUC, [
        (1, "Vì sao tính", "Tam giác ABC đã biết cạnh AB và hai góc {^:A}, {^:B}:"),
        (1, "Góc C bằng", "• {^:C} = 180° − ({^:A} + {^:B})"),
        (1, "A C chia sin B", "• {f:AC|sin {^:B}} = {f:AB|sin {^:C}}"),
        (1, "Suy ra A C", "• {g:AC = {f:AB·sin {^:B}|sin({^:A} + {^:B})}}")], 19)
    cum = ["Bước một", "Bước hai", "Bước ba", "Bước bốn"]
    nd = ["Đặt cọc tiêu tại A và tại B trên bờ. Đo khoảng cách AB.",
          "Đứng tại A, ngắm Tháp Rùa và cọc tiêu B, đo góc {^:A}.",
          "Đứng tại B, ngắm cọc tiêu A và Tháp Rùa, đo góc {^:B}.",
          "Gọi C là vị trí Tháp Rùa. Dùng định lí sin tính AC."]
    for i, mau in enumerate([XANH, NGOC, CAM, TIM]):
        ev += the((40 + i * 227.7, 344, 198, 157), f"BƯỚC {i + 1}", mau, [(1, cum[i], nd[i])], 19)
    return ev


def s8():
    ev = [(0, "Vận dụng hai", khung(8, "HOẠT ĐỘNG 4: VẬN DỤNG", "Vận dụng 2: Khoảng cách giữa hai đỉnh núi", CAM))]
    ev.append(hinh_o(0, "Vận dụng hai", "h8", (40, 94, 376, 407)))
    ev += the((429, 94, 492, 150), "THẢO LUẬN", CAM, [
        (0, "Thảo luận", "Từ một khu vực quan sát được hai đỉnh núi C và D, hãy đưa ra các bước ngắm và đo để xác định {o:khoảng cách giữa hai đỉnh núi} đó."),
        (0, "Gợi ý", GY + "chọn hai vị trí quan sát A, B, rồi giải các tam giác.")], 20)
    ev += the((429, 254, 492, 247), "MỘT CÁCH ĐO", LUC, [
        (1, "Chọn A, B", "• Chọn A, B cùng quan sát được C, D; đo AB."),
        (1, "Tại A, B đo", "• Tại A, B đo các góc {^:CAB}, {^:DAB}, {^:CBA}, {^:DBA} và góc {^:CAD}."),
        (1, "Dùng định lí sin", "• Dùng định lí sin trong tam giác ABC, ABD tính AC, AD."),
        (1, "Cuối cùng", "• Dùng định lí côsin trong tam giác ACD:"),
        (1, "C D bình", "{g:CD² = AC² + AD² − 2AC·AD·cos {^:CAD}}")], 20)
    return ev


# ---------- Phần 2 ----------
def s9():
    return vi_du(9, H3, "Bài tập 3.7 (SGK trang 42)", XANH, "h9",
                 (414, 94, 506, 157), "ĐỀ BÀI",
                 [("Giải tam giác", "Giải tam giác ABC và tính diện tích của tam giác đó, biết {^:A} = 15°, {^:B} = 130°, c = 6."),
                  ("Gợi ý", GY + "tính {^:C}, dùng định lí sin tính a, b, rồi tính\nS = {f:1|2}bc·sin {^:A}.")],
                 (414, 263, 506, 238),
                 [("Góc C bằng", "• {^:C} = 180° − (15° + 130°) = 35°."),
                  ("a bằng sáu", "• a = {f:6·sin 15°|sin 35°} ≈ {g:2,71}."),
                  ("b bằng sáu", "• b = {f:6·sin 130°|sin 35°} ≈ {g:8,01}."),
                  ("Diện tích S", "• S = {f:1|2}bc·sin {^:A} ≈ {f:1|2}·8,01·6·sin 15° ≈ {g:6,22}.")], "Bài tập ba")


def s10():
    ev = [(0, "Bài tập ba", khung(10, H3, "Bài tập 3.8. Tàu đánh cá gặp sự cố", XANH))]
    ev.append(hinh_o(0, "Bài tập ba", "h10", (40, 94, 362, 271)))
    ev += the((40, 378, 362, 123), "QUY ƯỚC HƯỚNG", NGOC, [
        (0, "Quy ước", "Hướng Sα°E tạo với hướng nam góc α° và với hướng đông góc 90° − α°.")], 19)
    ev += the((414, 94, 506, 200), "ĐỀ BÀI", XANH, [
        (0, "Tàu đi từ", "Tàu đi từ cảng A theo hướng S70°E, vận tốc 70 km/h. Sau 90 phút động cơ hỏng, tàu trôi theo hướng nam với vận tốc 8 km/h. Sau 2 giờ, tàu neo vào hòn đảo C. Tính AC và hướng từ A tới đảo."),
        (0, "Gợi ý", GY + "gọi B là nơi động cơ hỏng, tính AB, BC và góc {^:ABC}.")], 18)
    ev += the((414, 305, 506, 196), "LỜI GIẢI", LUC, [
        (1, "A B bằng bảy", "• AB = 70·1,5 = 105 km; BC = 8·2 = 16 km; góc {^:ABC} = 110°."),
        (1, "A C bình", "• AC² = 105² + 16² − 2·105·16·cos 110°, {g:AC ≈ 111,5 km}."),
        (1, "Sin góc B A C", "• sin {^:BAC} = {f:16·sin 110°|AC}, góc {^:BAC} ≈ 7,75°."),
        (1, "Hướng từ A", "• Hướng từ A tới đảo: 70° − 7,75° ≈ 62,25°, tức khoảng {g:S62,25°E}.")], 18)
    return ev


def s11():
    return vi_du(11, H3, "Bài tập 3.9. Chiều cao toà nhà (SGK trang 43)", XANH, "h11",
                 (414, 94, 506, 206), "ĐỀ BÀI",
                 [("Trên nóc", "Trên nóc toà nhà có cột ăng-ten BC cao 5 m. Từ vị trí A cao 7 m so với mặt đất, nhìn đỉnh B và chân C với các góc 50° và 40° so với phương nằm ngang."),
                  ("Câu a", "a) Tính các góc của tam giác ABC. b) Tính chiều cao toà nhà."),
                  ("Gợi ý", GY + "góc {^:BAC} là hiệu hai góc nhìn; dùng định lí sin tính AC.")],
                 (414, 312, 506, 189),
                 [("Câu a: góc", "a) {^:BAC} = 50° − 40° = 10°; {^:ABC} = 90° − 50° = 40°; {^:ACB} = 130°."),
                  ("Câu b: A C", "b) AC = {f:5·sin 40°|sin 10°} ≈ 18,5 (m)."),
                  ("Độ cao của C", "Độ cao của C so với A: AC·sin 40° ≈ 11,9 (m)."),
                  ("Chiều cao toà nhà là", "Chiều cao toà nhà: 11,9 + 7 ≈ {g:18,9 (m)}.")], "Bài tập ba", 18)


def s12a():
    return vi_du(12, H3, "Bài tập 3.10. Đo bề rộng Đảo Yến", XANH, "h12a",
                 (414, 94, 506, 207), "BÀI 3.10",
                 [("Từ bãi biển", "Từ bãi biển Vũng Chùa, Quảng Bình, ta có thể ngắm được Đảo Yến. Hãy đề xuất một cách xác định bề rộng của hòn đảo (theo chiều ta ngắm được)."),
                  ("Gợi ý", GY + "làm giống cách đo khoảng cách giữa hai đỉnh núi.")],
                 (414, 313, 506, 188),
                 [("Trên bờ", "• Trên bờ chọn A, B, đo AB. Gọi C, D là hai đầu của đảo."),
                  ("Tại A, B ngắm", "• Tại A, B ngắm C, D, đo các góc cần thiết."),
                  ("Dùng định lí sin", "• Dùng định lí sin tính AC, AD; dùng định lí côsin tính {g:CD}.")], "Bài tập ba")


def s12b():
    return vi_du(12, H3, "Bài tập 3.11. Đường hầm xuyên núi", XANH, "h12b",
                 (414, 94, 506, 220), "BÀI 3.11",
                 [("Để tránh núi", "Để tránh núi, đường hiện tại phải đi vòng A → B → C → D. Người ta dự định làm đường hầm nối thẳng từ A tới D."),
                  ("Biết A B", "AB = 8, BC = 6, CD = 12 (km); {^:B} = 105°, {^:C} = 135°."),
                  ("Hỏi độ dài", "Hỏi đường mới giảm bao nhiêu kilômét so với đường cũ?"),
                  ("Gợi ý", GY + "tính AC, rồi góc {^:ACD} để tìm AD.")],
                 (414, 326, 506, 175),
                 [("A C bình", "• AC² = 8² + 6² − 2·8·6·cos 105°, AC ≈ 11,17."),
                  ("Góc A C B", "• Góc {^:ACB} ≈ 43,8°, góc {^:ACD} ≈ 91,2°, AD ≈ 16,57."),
                  ("Đường mới", "• Giảm được 8 + 6 + 12 − 16,57 ≈ {g:9,43 (km)}.")], "Bài tập ba", 19)


def s13():
    ev = [(0, "Trắc nghiệm", khung(13, "TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))]
    return ev + trac_nghiem([
        ("Để giải tam giác khi biết hai cạnh và góc xen giữa, bước đầu tiên ta nên dùng",
         "công thức nào dùng được hai cạnh và góc xen giữa?",
         ["định lí sin", "định lí côsin", "công thức Heron", "định lí Pythagore"], 1,
         "Định lí côsin cho cạnh thứ ba.", "Câu một", "Định lí côsin cho"),
        ("Hai tàu cùng rời cảng, đi theo hai hướng tạo với nhau góc 60° với vận tốc 30 km/h và 40 km/h. Sau 1 giờ, hai tàu cách nhau khoảng",
         "đó là cạnh thứ ba của một tam giác.", ["36,1 km", "50 km", "60,8 km", "70 km"], 0,
         "d = {c:30² + 40² − 2·30·40·cos 60°} = {c:1300} ≈ 36,1 (km).", "Câu hai", "d bằng")])


def s14():
    ev = [(0, "Tổng kết", khung(14, "TỔNG KẾT", "Sơ đồ tổng kết và Em có biết?", TIM)),
          (0, "giải tam giác", VGroup(hop(*pt(382, 94, 196, 43), "#0F172A", "#0F172A"),
                                      chu("GIẢI TAM GIÁC", 640, 154, 18, WHITE, True)))]
    cot = [("Cạnh, góc, cạnh", "CẠNH – GÓC – CẠNH", XANH, ["• Định lí côsin tìm cạnh.", "• Côsin tìm góc."]),
           ("Ba cạnh", "BA CẠNH", NGOC, ["• Hệ quả định lí côsin tìm các góc."]),
           ("Góc, cạnh, góc", "GÓC – CẠNH – GÓC", CAM, ["• Tìm góc thứ ba.", "• Định lí sin tìm cạnh."]),
           ("Bài toán thực tế", "BÀI TOÁN THỰC TẾ", TIM, ["• Vẽ hình, đặt tên điểm.", "• Đưa về giải tam giác.",
                                                          "• Kết luận, ghi đơn vị."])]
    for i, (cum, ten, mau, dong) in enumerate(cot):
        x = 40 + i * 223.3
        cac = the((x, 166, 210, 199), ten, mau, [(0, cum, s) for s in dong], 19)
        mui = Arrow(P(640 + (i - 1.5) * 75, 183), P(pt(x + 105)[0], 219), buff=0, color=mau,
                    stroke_width=3, tip_length=0.14, max_tip_length_to_length_ratio=0.5)
        ev.append((0, cum, VGroup(mui, *[m for _, _, m in cac])))
    ev += the((40, 377, 694, 124), "EM CÓ BIẾT?", TIM, [
        (0, "Em có biết", "Heron (thành Alexandria) là nhà phát minh, nhà toán học Hy Lạp, sống vào khoảng thế kỉ I."),
        (0, "Ông là người", "Ông là người đầu tiên mô tả một mô hình đơn giản biến hơi nước thành chuyển động quay.")], 19)
    ev.append(hinh_o(0, "Em có biết", "h14", (747, 377, 174, 124)))
    return ev


def s15():
    return trang_ket([
        ("Một, nắm", "{b:1.} Nắm vững ba trường hợp giải tam giác và công cụ dùng trong mỗi trường hợp."),
        ("Hai, hoàn", "{b:2.} Hoàn thành các bài tập 3.7 đến 3.11 (SGK trang 42, 43)."),
        ("Ba, hoạt", "{b:3.} Hoạt động nhóm: đo khoảng cách từ sân trường tới một vật không tới được trực tiếp."),
        ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Ôn tập chương III (Bài tập cuối chương III).")])


class GTG1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6, s7, s8]
    so_doan = [1, 1, 1, 2, 2, 2, 2, 2]
    loi_doc, giong = "loi_doc_gtg_p1_toan10.md", "giong_gtg_p1"
    ket, hieu_ung = False, True


class GTG2(BaiGiang):
    slide = [s9, s10, s11, s12a, s12b, s13, s14, s15]
    so_doan = [2, 2, 2, 2, 2, 4, 1, 1]
    loi_doc, giong = "loi_doc_gtg_p2_toan10.md", "giong_gtg_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 9
