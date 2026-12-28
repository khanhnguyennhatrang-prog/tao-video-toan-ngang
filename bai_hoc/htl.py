"""Bài 6 Hệ thức lượng trong tam giác (Toán 10 KNTT), theo 16 slide PowerPoint, chia hai video."""

from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 6: Hệ thức lượng trong tam giác",
        chan="Bài giảng điện tử Toán 10  •  Chương III: Hệ thức lượng trong tam giác",
        so_trang=16, hinh="hinh_htl")

H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"


def hinh_o(d, cum, tep, o):
    """Khung hình và ảnh trong ô o."""
    x, y, w, h = o
    return (d, cum, Group(khung_hinh(o), hinh(tep, (x + 3, y + 3, w - 6, h - 6))))


# ---------- Phần 1 ----------
def s1():
    return trang_bia("CHƯƠNG III: HỆ THỨC LƯỢNG TRONG TAM GIÁC", "BÀI 6 – PHẦN 1",
                     "HỆ THỨC LƯỢNG\nTRONG TAM GIÁC", "Nguồn: SGK Toán 10 Tập 1, Bài 6, trang 38 – 43",
                     ["Hiểu và vận dụng định lí côsin.", "Hiểu và vận dụng định lí sin.",
                      "Nắm các công thức tính diện tích tam giác.", "Tính cạnh, góc, R, r, S của tam giác."],
                     "h1", "Chương ba", "Bài sáu")


def s2():
    ev = [(0, "Hoạt động một", khung(2, "HOẠT ĐỘNG 1: MỞ ĐẦU", "Tàu biển cách cảng bao xa?", XANH))]
    ev += the((40, 94, 477, 156), "HĐ1", XANH, [
        (0, "Một tàu", "Một tàu xuất phát từ cảng Vân Phong (Khánh Hoà) theo hướng đông với vận tốc 20 km/h. Sau {b:1 giờ}, tàu chuyển sang hướng {b:đông nam}, giữ nguyên vận tốc và đi tiếp."),
        (0, "Hỏi sau", "Sau 1,5 giờ kể từ khi xuất phát, tàu cách cảng bao nhiêu kilômét?")], 18)
    ev.append(hinh_o(0, "Một tàu", "h2", (530, 94, 391, 407)))
    ev += the((40, 262, 477, 137), "SUY NGHĨ", NGOC, [
        (0, "Suy nghĩ", "• Vẽ sơ đồ (1 km ứng với 1 cm) rồi đo: khoảng {n:28 km}."),
        (0, "Nếu tàu rẽ", "• Nếu tàu rẽ sang hướng {n:nam}, ta dùng được định lí Pythagore."),
        (0, "Nhưng tàu", "• Rẽ sang hướng đông nam: tam giác {n:không vuông}.")], 18)
    ev += the((40, 412, 477, 89), "ĐẶT VẤN ĐỀ", CAM, [
        (0, "Vấn đề", "Có hay không một “kiểu định lí Pythagore” cho {o:tam giác tuỳ ý}?")], 18)
    return ev


def s3():
    ev = [(0, "Phần một", khung(3, H2, "1. Định lí côsin: Hình thành", NGOC))]
    ev += the((40, 94, 881, 108), "QUY ƯỚC KÍ HIỆU TRONG TAM GIÁC ABC", NGOC, [
        (0, "Quy ước", "A, B, C: các góc tại đỉnh tương ứng;  a, b, c: độ dài các cạnh đối diện A, B, C;"),
        (0, "p là nửa", "p: nửa chu vi;  S: diện tích;  R, r: bán kính đường tròn ngoại tiếp, nội tiếp.")], 21)
    ev += the((40, 212, 506, 289), "HĐ2. THIẾT LẬP CÔNG THỨC (GÓC A TÙ)", XANH, [
        (0, "Hoạt động hai", "Kẻ BD ⊥ AC tại D."),
        (0, "Hãy biểu diễn", "Hãy biểu diễn a² theo b, c và góc A."),
        (0, "Gợi ý", GY + "dùng Pythagore cho hai tam giác vuông BDC và BDA."),
        (1, "Câu a", "a) a² = BD² + CD²"),
        (1, "Câu b", "b) a² = (c² − DA²) + (b + DA)² = b² + c² + 2b·DA"),
        (1, "Câu c", "c) DA = c·cos α = c·cos(180° − A) = −c·cos A"),
        (1, "Câu d", "d) Suy ra {b:a² = b² + c² − 2bc·cos A}.")], 21)
    ev.append(hinh_o(0, "Hoạt động hai", "h3", (559, 212, 362, 289)))
    return ev


def s4():
    ev = [(0, "Định lí côsin", khung(4, H2, "Định lí côsin", NGOC))]
    ev += the((40, 94, 434, 252), "ĐỊNH LÍ CÔSIN", NGOC, [
        (0, "Trong tam giác", "Trong tam giác ABC:"),
        (0, "a bình phương bằng", "a² = b² + c² − 2bc·cos A"),
        (0, "b bình phương bằng", "b² = c² + a² − 2ca·cos B"),
        (0, "c bình phương bằng", "c² = a² + b² − 2ab·cos C")], 25)
    ev += the((486, 94, 434, 252), "KHÁM PHÁ: TÍNH GÓC KHI BIẾT BA CẠNH", CAM, [
        (0, "Côsin A bằng", "cos A = (b² + c² − a²) / (2bc)"),
        (0, "Côsin B bằng", "cos B = (c² + a² − b²) / (2ca)"),
        (0, "Côsin C bằng", "cos C = (a² + b² − c²) / (2ab)")], 25)
    ev += the((40, 359, 881, 142), "CÂU HỎI", TIM, [
        (0, "Câu hỏi", "Định lí Pythagore có phải là một trường hợp đặc biệt của định lí côsin không?"),
        (0, "Gợi ý", GY + "thử cho góc A bằng 90°."),
        (1, "có", "{t:Có.} Khi A = 90° thì cos A = 0, định lí côsin trở thành a² = b² + c².")], 22)
    return ev


def s5():
    ev = [(0, "Ví dụ một", khung(5, H2, "Ví dụ 1 và Luyện tập 1", NGOC))]
    ev += the((40, 94, 434, 262), "VÍ DỤ 1", XANH, [
        (0, "Tam giác", "Tam giác ABC có A = 120°, AB = 5, AC = 8. Tính BC."),
        (0, "Gợi ý", GY + "biết hai cạnh và góc xen giữa."),
        (1, "B C bình", "BC² = AB² + AC² − 2·AB·AC·cos 120°"),
        (1, "Bằng năm", "= 5² + 8² − 2·5·8·(−1/2) = 129"),
        (1, "Vậy B C", "Vậy {g:BC = √129}.")], 20)
    ev.append(hinh_o(0, "Tam giác", "h5a", (40, 366, 434, 135)))
    ev += the((486, 94, 434, 262), "LUYỆN TẬP 1", NGOC, [
        (2, "Tam giác", "Tam giác ABC có AB = 5, AC = 8, A = 45°. Tính cạnh và các góc còn lại."),
        (2, "Gợi ý", GY + "tính BC, rồi cos C, rồi dùng tổng ba góc."),
        (3, "B C bình", "BC² = 25 + 64 − 80·cos 45° = 89 − 40√2"),
        (3, "Suy ra", "BC ≈ 5,69"),
        (3, "Côsin C", "cos C = (BC² + AC² − AB²) / (2·BC·AC) ≈ 0,784"),
        (3, "Góc C xấp", "{g:C ≈ 38°23′}"),
        (3, "Góc B bằng", "{g:B = 180° − A − C ≈ 96°37′}")], 20)
    ev.append(hinh_o(2, "Tam giác", "h5b", (486, 366, 434, 135)))
    return ev


def s6():
    ev = [(0, "Vận dụng một", khung(6, "VẬN DỤNG", "Vận dụng 1: Trở lại bài toán tàu biển", CAM))]
    ev += the((40, 94, 391, 216), "ĐỀ BÀI", CAM, [
        (0, "Tàu đi từ", "Tàu đi từ cảng A theo hướng đông, vận tốc 20 km/h. Sau 1 giờ đến B, tàu chuyển sang hướng đông nam, giữ nguyên vận tốc."),
        (0, "Sau một phẩy", "Sau 1,5 giờ kể từ khi xuất phát, tàu đến C. Tính AC."),
        (0, "Gợi ý", GY + "tính AB, BC, góc ABC rồi dùng định lí côsin.")], 18)
    ev.append(hinh_o(0, "Tàu đi từ", "h6", (40, 318, 391, 183)))
    ev += the((443, 94, 477, 407), "LỜI GIẢI", LUC, [
        (1, "Sau một giờ", "• Sau 1 giờ: AB = 20 km."),
        (1, "Đi tiếp", "• Đi tiếp 0,5 giờ: BC = 10 km."),
        (1, "Hướng đông nam", "• Hướng đông nam tạo với hướng đông góc 45° nên góc ABC = 180° − 45° = 135°."),
        (1, "A C bình", "• AC² = 20² + 10² − 2·20·10·cos 135° = 500 + 200√2"),
        (1, "A C bằng căn", "• AC = √(500 + 200√2) ≈ 28 (km)."),
        (1, "Vậy tàu", "Vậy tàu cách cảng Vân Phong khoảng {g:28 km}.")], 22)
    return ev


def s7():
    ev = [(0, "Phần hai", khung(7, H2, "2. Định lí sin", NGOC))]
    ev.append(hinh_o(0, "Cho tam giác", "h7a", (40, 94, 249, 271)))
    ev.append(hinh_o(0, "Trường hợp góc A tù", "h7b", (302, 94, 249, 271)))
    ev += the((564, 94, 356, 271), "HĐ3. TÍNH R", XANH, [
        (0, "Kẻ đường kính", "Kẻ đường kính BM = 2R thì góc BCM = 90°."),
        (0, "Trường hợp góc A nhọn", "a) Góc A = góc BMC nên a = 2R·sin A."),
        (0, "Trường hợp góc A tù", "b) Góc BMC = 180° − A nên sin BMC = sin A, ta cũng có a = 2R·sin A.")], 20)
    ev += the((40, 378, 434, 123), "ĐỊNH LÍ SIN", NGOC, [
        (0, "Định lí sin", "Trong tam giác ABC:"),
        (0, "a chia sin A", "{n:a/sin A = b/sin B = c/sin C = 2R}")], 23)
    ev += the((486, 378, 434, 123), "HỆ QUẢ", CAM, [
        (0, "Hệ quả", "• a = 2R·sin A;  b = 2R·sin B;  c = 2R·sin C."),
        (0, "R bằng a", "• R = a / (2·sin A);  sin A = a / (2R).")], 20)
    return ev


def s8():
    ev = [(0, "Ví dụ hai", khung(8, H2, "Ví dụ 2 và Luyện tập 2", NGOC))]
    ev += the((40, 94, 434, 278), "VÍ DỤ 2", XANH, [
        (0, "Tam giác", "Tam giác ABC có A = 135°, C = 15°, b = 12. Tính a, c, R và góc B."),
        (0, "Gợi ý", GY + "tính góc B trước, rồi dùng định lí sin."),
        (1, "Góc B bằng", "B = 180° − (135° + 15°) = 30°"),
        (1, "Theo định lí", "a/sin 135° = 12/sin 30° = c/sin 15° = 2R"),
        (1, "a bằng mười hai", "{g:a = 12√2}"),
        (1, "c bằng hai mươi", "{g:c = 24·sin 15° ≈ 6,21}"),
        (1, "và R bằng", "{g:R = 12}")], 20)
    ev.append(hinh_o(0, "Tam giác", "h8a", (40, 381, 434, 120)))
    ev += the((486, 94, 434, 278), "LUYỆN TẬP 2", NGOC, [
        (2, "Tam giác", "Tam giác ABC có b = 8, c = 5, B = 80°. Tính các góc, R và cạnh còn lại."),
        (2, "Gợi ý", GY + "tính 2R từ b và góc B, rồi sin C. Chú ý c < b."),
        (3, "Hai R bằng", "2R = 8/sin 80° nên {g:R ≈ 4,06}."),
        (3, "Sin C bằng", "sin C = 5·sin 80°/8 ≈ 0,6155"),
        (3, "Vì c nhỏ", "Vì c < b nên C nhọn: {g:C ≈ 37°59′}."),
        (3, "Góc A xấp", "{g:A ≈ 62°1′}"),
        (3, "a bằng hai R", "{g:a = 2R·sin A ≈ 7,17}")], 20)
    ev.append(hinh_o(2, "Tam giác", "h8b", (486, 381, 434, 120)))
    return ev


# ---------- Phần 2 ----------
def s9():
    ev = [(0, "Phần ba", khung(9, H2, "3. Công thức tính diện tích tam giác", NGOC))]
    ev += the((40, 94, 313, 219), "HĐ4. THEO BÁN KÍNH NỘI TIẾP", XANH, [
        (0, "Hoạt động bốn", "Gọi I là tâm đường tròn nội tiếp."),
        (0, "Câu a", "a) S = S(IBC) + S(ICA) + S(IAB)"),
        (0, "Câu b", "b) S = ½ar + ½br + ½cr = (a + b + c)r/2 = pr")], 20)
    ev.append(hinh_o(0, "Hoạt động bốn", "h9", (366, 94, 228, 219)))
    ev += the((607, 94, 313, 219), "HĐ5. HAI CẠNH VÀ GÓC XEN GIỮA", XANH, [
        (0, "Câu a: đường cao", "a) Đường cao BD = AB·sin A = c·sin A."),
        (0, "Câu b: S bằng một phần hai A C", "b) S = ½AC·BD = ½bc·sin A.")], 20)
    ev += the((40, 325, 881, 176), "CÁC CÔNG THỨC TÍNH DIỆN TÍCH TAM GIÁC ABC", NGOC, [
        (1, "S bằng một phần hai b c", "S = ½bc·sin A = ½ca·sin B = ½ab·sin C"),
        (1, "S bằng p r", "S = pr = (a + b + c)r/2"),
        (1, "S bằng a b c", "S = abc/(4R)"),
        (1, "Công thức Heron", "Công thức Heron:  {n:S = √( p(p − a)(p − b)(p − c) )}")], 23)
    return ev


def s10():
    ev = [(0, "Ví dụ năm", khung(10, H2, "Ví dụ 5 và Luyện tập 4", NGOC))]
    ev += the((40, 94, 434, 258), "VÍ DỤ 5", XANH, [
        (0, "Tính diện tích", "Tính diện tích tam giác ABC có c = 4, b = 6, A = 150°."),
        (0, "Gợi ý", GY + "đã biết hai cạnh và góc xen giữa."),
        (1, "S bằng một phần", "S = ½bc·sin A = ½·6·4·sin 150°"),
        (1, "bằng sáu.", "{g:S = 6}")], 21)
    ev.append(hinh_o(0, "Tính diện tích", "h10a", (40, 362, 434, 139)))
    ev += the((486, 94, 434, 258), "LUYỆN TẬP 4", NGOC, [
        (2, "Tính diện tích", "Tính diện tích tam giác ABC có b = 2, B = 30°, C = 45°."),
        (2, "Gợi ý", GY + "tính cạnh c bằng định lí sin, rồi góc A."),
        (3, "c chia sin C", "c/sin C = b/sin B nên c = 2·sin 45°/sin 30° = 2√2"),
        (3, "Góc A bằng", "A = 105°"),
        (3, "S bằng một phần", "S = ½bc·sin A = ½·2·2√2·sin 105°"),
        (3, "bằng một cộng", "{g:S = 1 + √3 ≈ 2,73}")], 21)
    ev.append(hinh_o(2, "Tính diện tích", "h10b", (486, 362, 434, 139)))
    return ev


def s11():
    ev = [(0, "Ví dụ sáu", khung(11, H2, "Ví dụ 6. Tính diện tích bằng hai cách", NGOC))]
    ev += the((40, 94, 506, 219), "ĐỀ BÀI", XANH, [
        (0, "Tam giác", "Tam giác ABC có a = 13, b = 14, c = 15."),
        (0, "Câu a", "a) Tính sin A."),
        (0, "Câu b", "b) Tính diện tích S bằng hai cách khác nhau."),
        (0, "Gợi ý", GY + "tính cos A rồi sin A; cách hai dùng Heron.")], 21)
    ev.append(hinh_o(0, "Tam giác", "h11", (559, 94, 362, 219)))
    ev += the((40, 325, 434, 176), "CÂU a", LUC, [
        (1, "côsin A bằng", "cos A = (14² + 15² − 13²)/420 = 0,6"),
        (1, "Sin A bằng", "{g:sin A = √(1 − cos² A) = 0,8}")], 21)
    ev += the((486, 325, 434, 176), "CÂU b", LUC, [
        (1, "Cách một", "{g:Cách 1.}  S = ½bc·sin A = 84."),
        (1, "Cách hai", "{g:Cách 2.}  p = (13 + 14 + 15)/2 = 21,"),
        (1, "S bằng căn", "S = √(21·8·7·6) = 84.")], 21)
    return ev


def s12():
    ev = [(0, "Hoạt động ba", khung(12, "HOẠT ĐỘNG 3: LUYỆN TẬP", "Bài tập 3.5 và 3.6 (SGK trang 42)", XANH))]
    ev += the((40, 94, 434, 170), "BÀI 3.5", XANH, [
        (0, "Cho tam giác", "Cho tam giác ABC có a = 6, b = 5, c = 8. Tính cos A, S, r."),
        (0, "Gợi ý", GY + "hệ quả định lí côsin, Heron, rồi S = pr.")], 20)
    ev += the((40, 276, 434, 225), "LỜI GIẢI", LUC, [
        (1, "Côsin A", "• cos A = (5² + 8² − 6²)/(2·5·8) = 53/80"),
        (1, "p bằng", "• p = 9,5"),
        (1, "S bằng căn", "• S = √(9,5·3,5·4,5·1,5) ≈ 14,98"),
        (1, "r bằng S", "• r = S/p ≈ 1,58")], 21)
    ev += the((486, 94, 434, 170), "BÀI 3.6", NGOC, [
        (2, "Cho tam giác", "Cho tam giác ABC có a = 10, A = 45°, B = 70°. Tính R, b, c."),
        (2, "Gợi ý", GY + "định lí sin và tổng ba góc.")], 20)
    ev += the((486, 276, 434, 225), "LỜI GIẢI", LUC, [
        (3, "R bằng mười", "• R = 10/(2·sin 45°) = 5√2 ≈ 7,07"),
        (3, "b bằng hai R", "• b = 2R·sin 70° ≈ 13,29"),
        (3, "Góc C bằng", "• C = 65°"),
        (3, "nên c bằng", "• c = 2R·sin 65° ≈ 12,82")], 21)
    return ev


def s13():
    ev = [(0, "Hoạt động bốn", khung(13, "HOẠT ĐỘNG 4: VẬN DỤNG", "Vận dụng 3: Diện tích công viên Hoà Bình", CAM))]
    ev += the((40, 94, 481, 150), "ĐỀ BÀI", CAM, [
        (0, "Công viên Hoà Bình ở", "Công viên Hoà Bình (Hà Nội) có dạng ngũ giác ABCDE với các khoảng cách đo trên Google Maps như hình. Tính diện tích công viên."),
        (0, "Gợi ý", GY + "chia thành ba tam giác, dùng công thức Heron.")], 18)
    ev.append(hinh_o(0, "Công viên Hoà Bình ở", "h13", (533, 94, 388, 407)))
    ev += the((40, 252, 481, 249), "LỜI GIẢI", LUC, [
        (1, "Chia ngũ giác", "Chia ngũ giác thành ba tam giác BCD, BDE, ABE:"),
        (1, "Tam giác B C D", "• BCD (575; 441; 538): p = 777, S₁ ≈ 112 268 m²"),
        (1, "Tam giác B D E", "• BDE (538; 217; 476): p = 615,5, S₂ ≈ 51 495 m²"),
        (1, "Tam giác A B E", "• ABE (476; 401; 256): p = 566,5, S₃ ≈ 51 328 m²"),
        (1, "Vậy diện tích", "Diện tích công viên: {g:S ≈ 215 091 m²}.")], 18)
    return ev


def s14():
    ev = [(0, "Trắc nghiệm", khung(14, "TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))]
    cau = trac_nghiem([
        ("Tam giác ABC có a = 7, b = 5, c = 8. Số đo góc A là", "tính cos A từ ba cạnh.",
         ["30°", "45°", "60°", "120°"], 2, "cos A = (25 + 64 − 49)/(2·5·8) = 1/2.", "Câu một", "Côsin A bằng"),
        ("Tam giác ABC có BC = 6, A = 30°. Bán kính đường tròn ngoại tiếp là", "dùng định lí sin.",
         ["3", "6", "12", "3√3"], 1, "R = BC/(2·sin A) = 6/(2·½) = 6.", "Câu hai", "R bằng B C")])
    # khung trắc nghiệm chờ chữ "Chọn"; lời đọc đã duyệt dùng "Đáp án"
    return ev + [(d, "Đáp án" if c == "Chọn" else c, m) for d, c, m in cau]


def s15():
    ev = [(0, "Sơ đồ", khung(15, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    ev.append((0, "Sơ đồ", VGroup(hop(*pt(291, 94, 377, 43), "#0F172A", "#0F172A"),
                                  chu("HỆ THỨC LƯỢNG TRONG TAM GIÁC", 640, 154, 18, WHITE, True))))
    for i, (ten, mau, cum, dong) in enumerate([
            ("ĐỊNH LÍ CÔSIN", XANH, "Định lí côsin:", ["a² = b² + c² − 2bc·cos A", "cos A = (b² + c² − a²)/(2bc)",
                                                        "• Biết hai cạnh và góc xen giữa, hoặc ba cạnh."]),
            ("ĐỊNH LÍ SIN", NGOC, "Định lí sin:", ["a/sin A = b/sin B = c/sin C = 2R", "• Biết một cạnh và hai góc."]),
            ("DIỆN TÍCH", CAM, "Diện tích:", ["S = ½ab·sin C = abc/(4R) = pr", "S = √( p(p − a)(p − b)(p − c) )"])]):
        o = (40 + i * 297.7, 166, 285, 335)
        cac = the(o, ten, mau, [(0, cum, s) for s in dong], 21)
        xm = pt(o[0] + o[2] / 2)[0]
        mui = Arrow(P(640 + (i - 1) * 170, 183), P(xm, 219), buff=0, color=mau, stroke_width=3,
                    tip_length=0.14, max_tip_length_to_length_ratio=0.5)
        ev.append((0, cum, VGroup(mui, *[m for _, _, m in cac])))
    return ev


def s16():
    return trang_ket([
        ("Một,", "{b:1.} Học thuộc định lí côsin, định lí sin và các công thức diện tích."),
        ("Hai,", "{b:2.} Hoàn thành các bài tập 3.5, 3.6 (SGK trang 42)."),
        ("Ba,", "{b:3.} Vẽ một tam giác, đo các cạnh và góc A rồi kiểm tra định lí côsin."),
        ("Chuẩn bị", "{o:Chuẩn bị bài sau:} Bài 7. Giải tam giác và ứng dụng thực tế.")])


class HTL1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6, s7, s8]
    so_doan = [1, 1, 2, 2, 4, 2, 1, 4]
    loi_doc, giong = "loi_doc_htl_p1_toan10.md", "giong_htl_p1"
    ket, hieu_ung = False, True


class HTL2(BaiGiang):
    slide = [s9, s10, s11, s12, s13, s14, s15, s16]
    so_doan = [2, 4, 2, 4, 2, 4, 1, 1]
    loi_doc, giong = "loi_doc_htl_p2_toan10.md", "giong_htl_p2"
    bia, ket, hieu_ung = False, True, True
    trang_dau = 9
