"""Bài 5 Giá trị lượng giác của một góc từ 0° đến 180° (Toán 10 KNTT), theo 16 slide PowerPoint."""

from khung_ppt import *

cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài 5: Giá trị lượng giác của một góc từ 0° đến 180°",
        chan="Bài giảng điện tử Toán 10  •  Chương III: Hệ thức lượng trong tam giác", so_trang=16,
        hinh="hinh_gtlg")

H2 = "HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC"
H3 = "HOẠT ĐỘNG 3: LUYỆN TẬP"
CAM2 = "#EA580C"


# ---------- Hình vẽ ----------
def doan(a, b, mau=MUC, day=3):
    return Line(P(*a), P(*b), color=mau, stroke_width=day)


def net_dut(a, b):
    return DashedLine(P(*a), P(*b), color=XAM, stroke_width=2, dash_length=0.07)


def cham(x, y, mau=DO):
    return Dot(P(x, y), radius=D(6), color=mau)


def cung(x, y, r, tu, den, mau=CAM2):
    return Arc(radius=D(r), start_angle=tu * DEGREES, angle=(den - tu) * DEGREES, arc_center=P(x, y),
               color=mau, stroke_width=2.5)


def nua(cx, cy, R):
    """Trục toạ độ và nửa đường tròn đơn vị."""
    return VGroup(
        Arrow(P(cx - R - 40, cy), P(cx + R + 45, cy), buff=0, color=MUC, stroke_width=2, tip_length=0.1),
        Arrow(P(cx, cy + 20), P(cx, cy - R - 38), buff=0, color=MUC, stroke_width=2, tip_length=0.1),
        cung(cx, cy, R, 0, 180, XANH).set_stroke(width=4),
        chu("x", cx + R + 45, cy + 17, 17, nghieng=True), chu("y", cx + 15, cy - R - 36, 17, nghieng=True),
        chu("O", cx - 12, cy + 16, 16, nghieng=True), chu("1", cx - 11, cy - R - 10, 15),
        chu("−1", cx - R, cy + 17, 15), chu("1", cx + R, cy + 17, 15))


def diem(cx, cy, R, goc, ten="M", mau=DO, hc=True, nhan_goc="α", r_goc=30, chu_x="x₀", chu_y="y₀"):
    """Điểm trên nửa đường tròn ứng với góc (độ), kèm đường chiếu."""
    x, y = cx + R * np.cos(goc * DEGREES), cy - R * np.sin(goc * DEGREES)
    g = VGroup(doan((cx, cy), (x, y), mau), cham(x, y, mau),
               chu(ten, x + (18 if goc <= 90 else -18), y - 12, 18, nghieng=True))
    if hc:
        g.add(net_dut((x, y), (x, cy)), net_dut((x, y), (cx, y)),
              chu(chu_x, x, cy + 18, 16, CAM2), chu(chu_y, cx + (-18 if goc < 90 else 18), y, 16, CAM2))
    if nhan_goc:
        nua_goc = goc / 2 * DEGREES
        g.add(cung(cx, cy, r_goc, 0, goc),
              chu(nhan_goc, cx + (r_goc + 14) * np.cos(nua_goc), cy - (r_goc + 14) * np.sin(nua_goc), 17, CAM2))
    return g


def hinh_don_vi(o, goc, **k):
    x, y, w, h = pt(*o)
    R = min(w / 2 - 70, h - 90)
    cx, cy = x + w / 2, y + h / 2 + R / 2 + 4
    return VGroup(khung_hinh(o), nua(cx, cy, R), diem(cx, cy, R, goc, **k))


def dong_bang(x, y, cot, dau, hang, co=19, cao=None):
    """Bảng với ô đáp án để hiện sau: trả về (khung bảng, chữ từng ô)."""
    tieu, ds = bang(x, y, cot, dau, hang, co, cao)
    nen = VGroup(tieu, *[VGroup(*[o[0] for o in d], d[0][1]) for d in ds])
    return nen, [[o[1].set_color(DO) for o in d[1:]] for d in ds]


# ---------- Phần 1: slide 1 - 10 ----------
def the_cot(o, ten, mau, muc, co=20):
    """Thẻ có các dòng đặt theo cột. muc = [(đoạn, cụm, chữ, x, y, rộng)]."""
    ra = []
    for k, (d, cum, s, x, y, rong) in enumerate(muc):
        m = dat(khoi(s, co, rong), x, y)
        if k == 0:
            m = VGroup(hop(*pt(*o), mau, NEN[mau]), nhan(ten, o[0] * 4 / 3 + 12, o[1] * 4 / 3 + 7, mau, 15), m)
        ra.append((d, cum, m))
    return ra


def s1():
    ev = [(0, "Chào các em", VGroup(
        Circle(radius=D(330), stroke_width=0, fill_color="#DBEAFE", fill_opacity=0.6).move_to(P(1215, 130)),
        Rectangle(width=D(27), height=D(720), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(13, 360)),
        Rectangle(width=D(9), height=D(720), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(31, 360))))]
    ev.append((0, "Chương ba", nhan("CHƯƠNG III: HỆ THỨC LƯỢNG TRONG TAM GIÁC", 91, 82, NGOC, 14)))
    ev.append((0, "Bài năm", VGroup(dat(khoi("BÀI 5", 34, 300, CAM, True), 91, 140),
                                    dat(khoi("GIÁ TRỊ LƯỢNG GIÁC CỦA\nMỘT GÓC TỪ 0° ĐẾN 180°", 38, 700, XANH, True), 91, 200))))
    ev.append((0, "môn Toán", VGroup(
        Rectangle(width=D(115), height=D(5), stroke_width=0, fill_color=VANG, fill_opacity=1).move_to(P(148, 415)),
        dat(khoi("Môn Toán 10 – Bộ sách Kết nối tri thức với cuộc sống", 18, 700, MUC, True), 91, 428),
        dat(khoi("Nguồn: SGK Toán 10 Tập 1, trang 33 – 37", 17, 690, XAM), 91, 466))))
    ev.append((0, "môn Toán", hinh_don_vi((590, 65, 324, 295), 125)))
    for i, (s, mau, cum) in enumerate([
            ("Nhận biết giá trị lượng giác của góc từ 0° đến 180°.", XANH, "Mục tiêu một"),
            ("Liên hệ giữa hai góc phụ nhau, bù nhau.", NGOC, "Mục tiêu hai"),
            ("Dùng máy tính cầm tay tính giá trị lượng giác.", CAM, "Mục tiêu ba"),
            ("Vận dụng vào bài toán thực tiễn.", LUC, "Mục tiêu bốn")]):
        ev += the((68 + i * 216.3, 392, 203, 118), f"MỤC TIÊU {i + 1}", mau, [(0, cum, s)], 20)
    return ev


def s2():
    ev = [(0, "Hoạt động một", khung(2, "HOẠT ĐỘNG 1: MỞ ĐẦU", "Từ góc nhọn đến góc tù", XANH))]
    ev += the((40, 94, 506, 218), "NHẮC LẠI LỚP 9", XANH, [
        (0, "Nhắc lại", "Cho tam giác ABC vuông tại A, ∠B = α là góc nhọn:"),
        (0, "Sin anpha", "sin α = b/a"), (0, "Côsin anpha", "cos α = c/a"),
        (0, "Tang anpha", "tan α = b/c"), (0, "Côtang anpha", "cot α = c/b")], 26)
    A, B, C = (815, 520), (815, 215), (1180, 520)
    ev.append((0, "cho tam giác", VGroup(
        khung_hinh((559, 94, 362, 407)),
        Polygon(P(*A), P(*B), P(*C), color=XANH, stroke_width=4, fill_color="#DBEAFE", fill_opacity=0.5),
        VGroup(doan((815, 498), (837, 498), DO), doan((837, 498), (837, 520), DO)),
        cung(*B, 48, -90, -40), chu("α", 832, 285, 20, CAM2),
        chu("A", 795, 535, 22, nghieng=True), chu("B", 795, 205, 22, nghieng=True),
        chu("C", 1203, 525, 22, nghieng=True), chu("c", 795, 368, 21, NGOC, True),
        chu("b", 995, 545, 21, NGOC, True), chu("a", 1015, 350, 21, NGOC, True))))
    ev += the((40, 324, 506, 176), "ĐẶT VẤN ĐỀ", CAM, [
        (0, "Các em đã biết", "Bạn đã biết tỉ số lượng giác của một góc nhọn."),
        (0, "Vậy đối với", "{o:Đối với góc tù thì sao?}"),
        (0, "Góc tù không", "Góc tù không nằm trong tam giác vuông, nên cần một cách định nghĩa mới.")], 24)
    return ev


def s3():
    ev = [(0, "Phần một", khung(3, H2, "1. Nửa đường tròn đơn vị", NGOC))]
    ev += the((40, 94, 434, 208), "KHÁI NIỆM", NGOC, [
        (0, "Trong mặt phẳng", "Trong mặt phẳng Oxy, nửa đường tròn tâm O, bán kính R = 1 nằm phía trên trục hoành gọi là {n:nửa đường tròn đơn vị}."),
        (0, "Với mỗi góc", "Với mỗi góc α (0° ≤ α ≤ 180°) có duy nhất điểm M(x₀; y₀) trên nửa đường tròn đơn vị để ∠xOM = α.")])
    ev += the((486, 94, 434, 208), "HĐ1", XANH, [
        (0, "Hoạt động một", "a) α = 90°: M trùng điểm C(0; 1)."),
        (0, "Khi anpha nhỏ", "α < 90°: M thuộc cung bên {b:phải} trục tung."),
        (0, "Khi anpha lớn", "α > 90°: M thuộc cung bên {b:trái} trục tung."),
        (0, "Với góc nhọn", "b) 0° < α < 90°: cos α = x₀, sin α = y₀.")])
    for o, goc, c, cum in (((40, 315, 434, 186), 40, "α < 90°", "Khi anpha nhỏ"),
                           ((486, 315, 434, 186), 135, "α > 90°", "Khi anpha lớn")):
        x, y, w, h = pt(*o)
        cx, cy, R = x + w / 2, y + h - 55, 135
        ev.append((0, cum, VGroup(khung_hinh(o), nua(cx, cy, R), diem(cx, cy, R, goc),
                                  chu(c, cx, y + h - 14, 16, XAM, nghieng=True))))
    return ev


def s4():
    ev = [(0, "Định nghĩa", khung(4, H2, "Định nghĩa giá trị lượng giác của một góc", NGOC))]
    ev += the((40, 94, 535, 303), "ĐỊNH NGHĨA", XANH, [
        (0, "Với anpha", "Với 0° ≤ α ≤ 180°, M(x₀; y₀) trên nửa đường tròn đơn vị sao cho ∠xOM = α:"),
        (0, "Sin của góc", "• {b:sin} của góc α là tung độ: sin α = y₀;"),
        (0, "Côsin của góc", "• {n:côsin} của góc α là hoành độ: cos α = x₀;"),
        (0, "Tang anpha bằng y", "• {n:tang}: tan α = y₀/x₀ khi α ≠ 90°;"),
        (0, "Côtang anpha bằng x", "• {n:côtang}: cot α = x₀/y₀ khi α ≠ 0° và α ≠ 180°.")], 26)
    ev.append((0, "lấy điểm M", hinh_don_vi((588, 94, 333, 303), 130)))
    ev += the_cot((40, 410, 881, 90), "HỆ QUẢ", CAM, [
        (0, "Hệ quả", "tan α = sin α / cos α\n(α ≠ 90°)", 75, 590, 330),
        (0, "Côtang anpha bằng côsin", "cot α = cos α / sin α\n(α ≠ 0°, 180°)", 450, 590, 330),
        (0, "Và tang anpha", "tan α = 1 / cot α\n(α ≠ 0°, 90°, 180°)", 825, 590, 360)], 21)
    return ev


def s5():
    ev = [(0, "Bảng giá trị", khung(5, H2, "Bảng giá trị lượng giác của một số góc đặc biệt", NGOC))]
    nen, o = dong_bang(53, 130, [180, 147, 182, 182, 182, 147, 155], ["α", "0°", "30°", "45°", "60°", "90°", "180°"], [
        ["sin α", "0", "1/2", "√2/2", "√3/2", "1", "0"],
        ["cos α", "1", "√3/2", "√2/2", "1/2", "0", "−1"],
        ["tan α", "0", "√3/3", "1", "√3", "||", "0"],
        ["cot α", "||", "√3", "1", "√3/3", "0", "||"]], 24, 70)
    ev.append((0, "Bảng giá trị", nen))
    for d, cum in zip(o, ("Hàng sin", "Hàng côsin", "Hàng tang", "Hàng côtang")):
        ev.append((0, cum, VGroup(*d)))
    ev += the((40, 409, 881, 92), "", CAM, [
        (0, "Các em hãy", "Kí hiệu || chỉ giá trị lượng giác tương ứng {o:không xác định}. Hãy tự điền trước khi xem từng hàng.")])
    return ev


def hinh_135(o, goc):
    x, y, w, h = pt(*o)
    cx, cy, R = x + w / 2, y + h - 30, min(130, h - 78)
    mx, my = cx + R * np.cos(goc * DEGREES), cy - R * np.sin(goc * DEGREES)
    return VGroup(khung_hinh(o), nua(cx, cy, R), diem(cx, cy, R, goc, chu_x="N", chu_y="P"),
                  cham(mx, cy, MUC), cham(cx, my, MUC))


def s6():
    ev = [(0, "Ví dụ một", khung(6, H2, "Ví dụ 1 và Luyện tập 1", NGOC))]
    ev += the((40, 94, 434, 270), "VÍ DỤ 1", XANH, [
        (0, "Tìm các", "Tìm các giá trị lượng giác của góc 135°."),
        (0, "Gợi ý", "{o:Gợi ý:} lấy M trên nửa đường tròn đơn vị, gọi N, P là hình chiếu của M trên Ox, Oy. M nằm bên trái trục tung."),
        (1, "Góc M O N", "∠MON = ∠MOP = 45°; OM = 1 nên ON = OP = √2/2."),
        (1, "Vì M", "M(−√2/2; √2/2)."),
        (1, "Vậy sin", "sin 135° = √2/2"), (1, "Côsin bằng", "cos 135° = −√2/2"),
        (1, "Tang và", "tan 135° = cot 135° = −1")])
    ev.append((0, "lấy điểm M", hinh_135((40, 372, 434, 134), 135)))
    ev += the((486, 94, 434, 270), "LUYỆN TẬP 1", NGOC, [
        (2, "Luyện tập", "Tìm các giá trị lượng giác của góc 120°."),
        (2, "Gợi ý", "{o:Gợi ý:} làm tương tự Ví dụ 1, chú ý ∠MON = 60°."),
        (3, "Góc M O N", "∠MON = 60° nên ON = 1/2, MN = √3/2."),
        (3, "Điểm M", "M(−1/2; √3/2)."),
        (3, "Vậy sin", "sin 120° = √3/2"), (3, "Côsin bằng", "cos 120° = −1/2"),
        (3, "Tang bằng", "tan 120° = −√3"), (3, "Côtang bằng", "cot 120° = −√3/3")])
    ev.append((2, "Gợi ý", hinh_135((486, 372, 434, 134), 120)))
    return ev


def s7():
    ev = [(0, "Sử dụng", khung(7, H2, "Sử dụng máy tính cầm tay", NGOC))]
    ev += the((40, 94, 881, 100), "CHUẨN BỊ", XANH, [
        (0, "Chuẩn bị", "Mở máy, bấm {b:SHIFT MODE} (SETUP) rồi bấm phím {b:3} để chọn đơn vị đo góc là “độ”.")])
    nen, o = dong_bang(53, 275, [330, 530, 315], ["Tính", "Bấm phím", "Kết quả"], [
        ["sin 48°50′40″", "sin  48  °’”  50  °’”  40  °’”  =", "≈ 0,7529256291"],
        ["cos 112°12′45″", "cos  112  °’”  12  °’”  45  °’”  =", "≈ −0,3780427715"],
        ["tan 15°", "tan  15  =", "2 − √3"],
        ["Tìm x biết sin x = 0,3456", "SHIFT  sin  0,3456  =  °’”", "x ≈ 20°13′6″"]], 19, 40)
    # cột "Bấm phím" hiện cùng đáp án để người xem tự bấm trước
    ev.append((0, "hãy tính", nen))
    for d, cum in zip(o, ("Sin bốn", "Côsin một", "Tang mười", "Còn x")):
        ev.append((1, cum, VGroup(*[m.set_color(MUC) for m in d[:1]], d[1])))
    ev.append((0, "Gợi ý", dat(khoi("{o:Gợi ý:} nhập độ, phút, giây bằng phím °’”; tìm góc thì bấm SHIFT trước phím sin.", 19, 1150), 53, 500)))
    ev += the((40, 409, 881, 92), "CHÚ Ý", CAM, [
        (1, "Chú ý", "• Khi tìm x biết sin x, máy chỉ đưa ra giá trị x ≤ 90°."),
        (1, "Muốn tìm x", "• Tìm x khi biết cos x, tan x: thay phím sin bởi phím cos, tan.")], 19)
    return ev


def s8():
    ev = [(0, "Phần hai", khung(8, H2, "2. Hai góc bù nhau", NGOC))]
    ev += the((40, 94, 506, 255), "HĐ2", XANH, [
        (0, "Hoạt động hai", "M, M′ ứng với hai góc bù nhau α và 180° − α."),
        (0, "M và M phẩy đối", "• M và M′ đối xứng nhau qua trục Oy."),
        (0, "Chúng có tung", "• Tung độ bằng nhau: sin(180° − α) = sin α."),
        (0, "Chúng có hoành", "• Hoành độ đối nhau: cos(180° − α) = −cos α.")], 24)
    cx, cy, R = 987, 395, 195
    ev.append((0, "hai điểm", VGroup(khung_hinh((559, 94, 362, 255)), nua(cx, cy, R),
                                     diem(cx, cy, R, 40, chu_y="", r_goc=35),
                                     diem(cx, cy, R, 140, "M′", TIM, nhan_goc="", chu_x="−x₀", chu_y=""),
                                     cung(cx, cy, 58, 0, 140, TIM), chu("180° − α", cx, cy - 75, 15, TIM))))
    ev += the_cot((40, 362, 881, 139), "TÍNH CHẤT", NGOC, [
        (0, "nên sin", "sin(180° − α) = sin α", 75, 524, 500),
        (0, "nên côsin", "cos(180° − α) = −cos α", 650, 524, 500),
        (0, "Tang của góc bù", "tan(180° − α) = −tan α  (α ≠ 90°)", 75, 564, 560),
        (0, "Côtang của góc bù", "cot(180° − α) = −cot α  (0° < α < 180°)", 650, 564, 560),
        (0, "Ghi nhớ", "{r:Ghi nhớ:} hai góc bù nhau có sin bằng nhau; côsin, tang, côtang đối nhau.", 75, 618, 1140)])
    return ev


def s9():
    ev = [(0, "Ví dụ hai", khung(9, H2, "Ví dụ 2. Giá trị lượng giác của các góc 120°, 135°, 150°", NGOC))]
    ev += the((40, 94, 881, 62), "", XANH, [
        (0, "Tìm các", "Tìm các giá trị lượng giác của các góc 120°, 135°, 150°.")], 22)
    nen, o = dong_bang(53, 224, [214, 320, 320, 320], ["α", "120°", "135°", "150°"], [
        ["sin α", "√3/2", "√2/2", "1/2"], ["cos α", "−1/2", "−√2/2", "−√3/2"],
        ["tan α", "−√3", "−1", "−√3/3"], ["cot α", "−√3/3", "−1", "−√3"]], 24, 76)
    ev.append((0, "Tìm các", nen))
    ev.append((0, "Gợi ý", dat(khoi("{o:Gợi ý:} 120°, 135°, 150° lần lượt bù với 60°, 45°, 30°.", 22, 1150), 53, 610)))
    for k, cum in enumerate(("Góc một trăm hai", "Góc một trăm ba", "Góc một trăm năm")):
        ev.append((1, cum, VGroup(*[d[k] for d in o])))
    return ev


def s10():
    ev = [(0, "Luyện tập hai", khung(10, H2, "Luyện tập 2. Hai góc phụ nhau", NGOC))]
    ev += the((40, 94, 506, 145), "ĐỀ BÀI", XANH, [
        (0, "M và N", "M, N ứng với hai góc phụ nhau: ∠xOM = α, ∠xON = 90° − α."),
        (0, "Gọi P", "P là hình chiếu của M trên Ox, Q là hình chiếu của N trên Oy."),
        (0, "Chứng minh", "Chứng minh ΔMOP = ΔNOQ. Nêu quan hệ giữa cos α và sin(90° − α)."),
        (0, "Gợi ý", "{o:Gợi ý:} so sánh cạnh huyền và góc nhọn.")], 20)
    cx, cy, R = 955, 560, 255
    mx, my = cx + R * np.cos(32 * DEGREES), cy - R * np.sin(32 * DEGREES)
    nx, ny = cx + R * np.cos(58 * DEGREES), cy - R * np.sin(58 * DEGREES)
    ev.append((0, "M và N", VGroup(
        khung_hinh((559, 94, 362, 407)), nua(cx, cy, R),
        diem(cx, cy, R, 32, hc=False, r_goc=55), diem(cx, cy, R, 58, "N", TIM, hc=False, nhan_goc=""),
        net_dut((mx, my), (mx, cy)), net_dut((nx, ny), (cx, ny)),
        chu("P", mx, cy + 18, 18, nghieng=True), chu("Q", cx - 18, ny, 18, nghieng=True))))
    ev += the((40, 251, 506, 145), "LỜI GIẢI", LUC, [
        (1, "O M bằng", "OM = ON = 1."),
        (1, "Góc N O Q", "∠NOQ = 90° − (90° − α) = α = ∠MOP."),
        (1, "Hai tam giác", "ΔMOP = ΔNOQ (cạnh huyền, góc nhọn)."),
        (1, "Suy ra", "Suy ra OP = OQ, tức là cos α = sin(90° − α).")], 20)
    ev += the((40, 410, 506, 91), "GHI NHỚ", CAM, [
        (1, "Ghi nhớ", "Hai góc {o:phụ nhau} có sin góc này bằng côsin góc kia, tang góc này bằng côtang góc kia.")], 19)
    return ev


# ---------- Phần 2: slide 11 - 16 ----------
def s11():
    ev = [(0, "Chào các em", khung(11, H3, "Bài tập 3.1 và 3.2 (SGK trang 37)", LUC))]
    ev += the((40, 94, 434, 215), "BÀI 3.1", XANH, [
        (0, "Bài ba chấm một", "Không dùng máy tính, tính giá trị:"),
        (0, "Câu a", "a) (2 sin 30° + cos 135° − 3 tan 150°)·(cos 180° − cot 60°)"),
        (0, "Câu b", "b) sin² 90° + cos² 120° + cos² 0° − tan² 60° + cot² 135°"),
        (0, "Câu c", "c) cos 60°·sin 30° + cos² 30°"),
        (0, "Gợi ý", "{o:Gợi ý:} đưa góc tù về góc bù, dùng bảng giá trị đặc biệt.")], 20)
    ev += the((486, 94, 434, 215), "LỜI GIẢI", LUC, [
        (1, "Câu a", "a) (1 − √2/2 + √3)·(−1 − √3/3)"),
        (1, "Câu b", "b) 1 + 1/4 + 1 − 3 + 1 = 1/4"),
        (1, "Câu c", "c) 1/2 · 1/2 + 3/4 = 1")], 24)
    ev += the((40, 321, 434, 179), "BÀI 3.2. ĐƠN GIẢN BIỂU THỨC", XANH, [
        (2, "Bài ba chấm hai", "a) sin 100° + sin 80° + cos 16° + cos 164°"),
        (2, "Câu b", "b) 2 sin(180° − α) cot α − cos(180° − α) tan α cot(180° − α), với 0° < α < 90°"),
        (2, "Gợi ý", "{o:Gợi ý:} tìm các cặp góc bù nhau.")], 20)
    ev += the((486, 321, 434, 179), "LỜI GIẢI", LUC, [
        (3, "Câu a", "a) = sin 80° + sin 80° + cos 16° − cos 16° = 2 sin 80°"),
        (3, "Câu b", "b) = 2 sin α cot α − (−cos α) tan α (−cot α)"),
        (3, "Kết quả", "= 2 cos α − cos α = cos α")], 20)
    return ev


def s12():
    ev = [(0, "Bài ba chấm ba", khung(12, H3, "Bài tập 3.3 và 3.4 (SGK trang 37)", LUC))]
    ev += the((40, 94, 434, 178), "BÀI 3.3. CHỨNG MINH", XANH, [
        (0, "câu a", "a) sin² α + cos² α = 1"),
        (0, "Câu b", "b) 1 + tan² α = 1/cos² α  (α ≠ 90°)"),
        (0, "Câu c", "c) 1 + cot² α = 1/sin² α  (0° < α < 180°)"),
        (0, "Gợi ý", "{o:Gợi ý:} a) dùng điểm M; b, c) viết tan, cot theo sin, cos.")], 20)
    ev += the((40, 285, 434, 216), "LỜI GIẢI", LUC, [
        (1, "Câu a", "a) M(x₀; y₀) thuộc nửa đường tròn đơn vị nên x₀² + y₀² = OM² = 1."),
        (1, "Câu b", "b) 1 + sin² α / cos² α = (cos² α + sin² α) / cos² α = 1 / cos² α."),
        (1, "Câu c", "c) 1 + cos² α / sin² α = (sin² α + cos² α) / sin² α = 1 / sin² α.")], 20)
    ev += the((486, 94, 434, 178), "BÀI 3.4", XANH, [
        (2, "Bài ba chấm bốn", "Cho góc α (0° < α < 180°) thoả mãn tan α = 3. Tính"),
        (2, "Tính P", "P = (2 sin α − 3 cos α) / (3 sin α + 2 cos α)"),
        (2, "Gợi ý", "{o:Gợi ý:} chia cả tử và mẫu cho cos α.")], 22)
    ev += the((486, 285, 434, 216), "LỜI GIẢI", LUC, [
        (3, "Vì tang", "Vì tan α = 3 nên cos α ≠ 0."),
        (3, "Chia tử", "Chia tử và mẫu cho cos α:  P = (2 tan α − 3) / (3 tan α + 2)"),
        (3, "Thay tang", "= (2·3 − 3) / (3·3 + 2) = 3/11")], 24)
    return ev


def vong_quay():
    cx, cy, R = 995, 530, 100
    g = VGroup(khung_hinh((573, 298, 347, 202)),
               Arrow(P(cx - 145, cy), P(cx + 165, cy), buff=0, color=MUC, stroke_width=2, tip_length=0.1),
               Arrow(P(cx, cy + 15), P(cx, cy - R - 28), buff=0, color=MUC, stroke_width=2, tip_length=0.1),
               tron(cx, cy, R, XANH), doan((cx - 130, cy + R + 18), (cx + 130, cy + R + 18), "#92400E", 4),
               chu("x", cx + 165, cy - 15, 17, nghieng=True), chu("y", cx + 14, cy - R - 26, 17, nghieng=True))
    for k in range(12):
        g.add(doan((cx, cy), (cx + R * np.cos(k * PI / 6), cy - R * np.sin(k * PI / 6)), VIEN, 1.5))
    mx, my = cx + R * np.cos(150 * DEGREES), cy - R * np.sin(150 * DEGREES)
    g.add(doan((cx, cy), (mx, my), DO), cham(mx, my), chu("M", mx - 20, my - 8, 18, nghieng=True),
          cham(cx, cy + R, LUC), chu("A", cx + 16, cy + R + 2, 17, nghieng=True), chu("O", cx + 14, cy + 15, 16, nghieng=True),
          cung(cx, cy, 30, -90, 150), chu("240°", cx + 52, cy + 25, 16, CAM2))
    return g


def s13():
    ev = [(0, "Hoạt động bốn", khung(13, "HOẠT ĐỘNG 4: VẬN DỤNG", "Vận dụng: Độ cao trên vòng đu quay", CAM))]
    ev += the((40, 94, 521, 155), "ĐỀ BÀI", CAM, [
        (0, "Một đu quay", "Một đu quay có bán kính 75 m, tâm ở độ cao 90 m, mỗi vòng quay hết 30 phút. Một người vào cabin tại vị trí {o:thấp nhất}."),
        (0, "Sau hai mươi phút", "Sau 20 phút quay, người đó ở độ cao bao nhiêu mét?"),
        (0, "Gợi ý", "{o:Gợi ý:} tính góc đã quay, đặt tâm đu quay làm gốc toạ độ.")], 22)
    ev.append((0, "Một đu quay", Group(hop(*pt(573, 94, 347, 192)), anh("du_quay.png", *pt(580, 98, 333, 156)),
                                       chu("Đu quay (Hình 3.7)", 995, 364, 17, XAM))))
    ev += the((40, 262, 521, 239), "LỜI GIẢI", LUC, [
        (1, "Sau hai mươi", "Sau 20 phút, cabin quay được 20/30 · 360° = 240° từ vị trí thấp nhất A đến M."),
        (1, "Khi đó", "Khi đó ∠xOM = 240° − 90° = 150° nên M nằm phía trên trục Ox."),
        (1, "Tung độ", "Tung độ của M: 75·sin 150° = 37,5 (m)."),
        (1, "Vậy người", "Độ cao của người đó: {g:90 + 37,5 = 127,5 (m).}")], 22)
    ev.append((1, "Sau hai mươi", vong_quay()))
    return ev


def lua_chon(y, ds, mau):
    """Bốn phương án A-D trên một hàng; trả về các thẻ."""
    ra = []
    for k, (chu_, s) in enumerate(zip("ABCD", ds)):
        x = 53 + k * 296
        ra.append(VGroup(hop(x, y, 282, 66), Dot(P(x + 30, y + 33), radius=D(16), color=mau),
                         chu(chu_, x + 30, y + 33, 17, WHITE, True), chu(s, x + 160, y + 33, 20)))
    return ra


def dung(y, k):
    x = 53 + k * 296
    return VGroup(RoundedRectangle(width=D(282), height=D(66), corner_radius=D(12), color=LUC, stroke_width=6,
                                   fill_color="#6EE7B7", fill_opacity=0.35).move_to(P(x + 141, y + 33)))


def s14():
    ev = [(0, "Trắc nghiệm", khung(14, "TRẮC NGHIỆM NHANH", "Trắc nghiệm nhanh", TIM))]
    ev.append((0, "Câu một", VGroup(hop(53, 125, 1174, 46, XANH, NEN[XANH]),
                                    dat(khoi("{b:Câu 1.} Khẳng định nào sau đây là đúng?", 21, 1100), 70, 132))))
    for m, cum in zip(lua_chon(184, ["sin 150° = −1/2", "cos 150° = √3/2", "tan 150° = −√3/3", "cot 150° = √3"], XANH),
                      ("A, sin", "B, côsin", "C, tang", "D, côtang")):
        ev.append((0, cum, m))
    ev.append((0, "Gợi ý", dat(khoi("{o:Gợi ý:} 150° bù với 30°.", 19, 1100), 70, 260)))
    ev.append((1, "Đáp án", dung(184, 2)))
    ev.append((1, "Tang một", VGroup(hop(53, 296, 1174, 62, LUC, NEN[LUC]),
                                     dat(khoi("{g:Giải.} tan 150° = −tan 30° = −√3/3.", 21, 1100), 70, 311))))
    ev.append((2, "Câu hai", VGroup(hop(53, 398, 1174, 58, NGOC, NEN[NGOC]),
                                    dat(khoi("{n:Câu 2.} Cho sin α = 3/5 với 90° < α < 180°. Giá trị của cos α là", 21, 1100), 70, 411))))
    for m, cum in zip(lua_chon(470, ["4/5", "−4/5", "2/5", "−2/5"], NGOC),
                      ("A, bốn", "B, âm", "C, hai", "D, âm")):
        ev.append((2, cum, m))
    ev.append((2, "Gợi ý", dat(khoi("{o:Gợi ý:} dùng sin² α + cos² α = 1, chú ý dấu côsin của góc tù.", 19, 1100), 70, 545)))
    ev.append((3, "Đáp án", dung(470, 1)))
    ev.append((3, "Côsin bình", VGroup(hop(53, 582, 1174, 66, LUC, NEN[LUC]),
                                       dat(khoi("{g:Giải.} cos² α = 1 − 9/25 = 16/25, góc tù có côsin âm nên cos α = −4/5.", 21, 1140), 70, 599))))
    return ev


def s15():
    ev = [(0, "Sơ đồ", khung(15, "TỔNG KẾT", "Sơ đồ tổng kết bài học", TIM))]
    ev.append((0, "Sơ đồ", VGroup(hop(475, 125, 330, 50, "#0F172A", "#0F172A"),
                                  chu("GIÁ TRỊ LƯỢNG GIÁC", 640, 150, 20, WHITE, True))))
    for k, (ten, mau, cum, dong) in enumerate([
            ("ĐỊNH NGHĨA", XANH, "Định nghĩa", ["sin α = y₀", "cos α = x₀", "tan α = y₀/x₀", "cot α = x₀/y₀"]),
            ("HAI GÓC BÙ NHAU", NGOC, "Hai góc bù", ["sin bằng nhau.", "côsin, tang, côtang đối nhau."]),
            ("HAI GÓC PHỤ NHAU", CAM, "Hai góc phụ", ["sin góc này bằng côsin góc kia.", "tang góc này bằng côtang góc kia."]),
            ("HỆ THỨC CƠ BẢN", TIM, "Hệ thức", ["sin² α + cos² α = 1", "1 + tan² α = 1/cos² α"])]):
        o = (40 + k * 223.3, 166, 210, 335)
        x = pt(*o)[0] + 140
        ev.append((0, cum, doan((640, 175), (x, 221), mau, 3)))
        ev += the(o, ten, mau, [(0, cum, "• " + s) for s in dong], 24)
    return ev


def s16():
    ev = [(0, "Cảm ơn", VGroup(
        Circle(radius=D(300), stroke_width=0, fill_color="#DBEAFE", fill_opacity=0.6).move_to(P(1200, 100)),
        Rectangle(width=D(1280), height=D(14), stroke_width=0, fill_color=XANH, fill_opacity=1).move_to(P(640, 7)),
        Rectangle(width=D(1280), height=D(14), stroke_width=0, fill_color=NGOC, fill_opacity=1).move_to(P(640, 713)),
        hop(*pt(140, 68, 680, 126), XANH), dat(khoi("CẢM ƠN CÁC EM ĐÃ CHÚ Ý LẮNG NGHE!", 31, 940, XANH, True, True), 170, 120),
        dat(khoi("Chúc các em học tốt môn Toán 10!", 21, 940, XAM, False, True), 170, 195)))]
    ev += the((115, 216, 729, 216), "DẶN DÒ VỀ NHÀ", CAM, [
        (0, "Một, học", "{o:1.} Học thuộc bảng giá trị lượng giác của các góc đặc biệt."),
        (0, "Hai, hoàn", "{o:2.} Hoàn thành các bài tập 3.1 đến 3.4 (SGK trang 37)."),
        (0, "Ba, luyện", "{o:3.} Luyện tập sử dụng máy tính cầm tay."),
        (0, "Chuẩn bị bài", "{o:Chuẩn bị bài sau:} Bài 6. Hệ thức lượng trong tam giác.")], 24)
    return ev


class GTLG1(BaiGiang):
    slide = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
    so_doan = [1, 1, 1, 1, 1, 4, 2, 1, 2, 2]
    loi_doc, giong = "loi_doc_gtlg_p1_toan10.md", "giong_gtlg_p1"
    hieu_ung = True


class GTLG2(BaiGiang):
    slide = [s11, s12, s13, s14, s15, s16]
    so_doan = [4, 4, 2, 4, 1, 1]
    trang_dau = 11
    loi_doc, giong = "loi_doc_gtlg_p2_toan10.md", "giong_gtlg_p2"
    hieu_ung = True
