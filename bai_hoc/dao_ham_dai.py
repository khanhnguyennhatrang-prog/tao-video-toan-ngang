"""Video đạo hàm bản dài, khớp 41 đoạn giọng đọc. Cần LaTeX.

    python3 cat_giong.py
    manim -qm dao_ham_dai.py DaoHamDai
"""

import json
from contextlib import contextmanager

from manim import *

FONT = "DejaVu Sans"
MOC = json.load(open("giong_dai/moc.json"))


def chu(s, size=32, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8)


def ct(s, size=44, color=WHITE):
    return MathTex(s, font_size=size, color=color)


def cot(*m, buff=0.45):
    return VGroup(*m).arrange(DOWN, buff=buff)


def he_truc(x_range, y_range, x_length, y_length, nhan_x, nhan_y, ten_x, ten_y):
    truc = Axes(x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length, tips=False)
    truc.to_edge(LEFT, buff=0.8).shift(DOWN * 0.4)
    nhan = VGroup(
        *[chu(str(v), 18).next_to(truc.c2p(v, 0), DOWN, buff=0.12) for v in nhan_x],
        *[chu(str(v), 18).next_to(truc.c2p(0, v), LEFT, buff=0.12) for v in nhan_y],
        chu(ten_x, 22).next_to(truc.x_axis, RIGHT, buff=0.12),
        chu(ten_y, 22).next_to(truc.y_axis, UP, buff=0.12),
    )
    return truc, nhan


class DaoHamDai(Scene):
    @contextmanager
    def doan(self, so, nghi=0.5):
        """Phát đoạn giọng `so`; hết khối lệnh thì chờ đọc xong rồi nghỉ `nghi` giây."""
        self.tt, self.t0 = MOC[so - 1], self.time
        self.add_sound(f"giong_dai/{so:02d}.wav")
        yield
        self.cho_toi(self.tt["dai"] + nghi)

    def cho_toi(self, giay):
        con = self.t0 + giay - self.time
        if con > 1 / config.frame_rate:
            self.wait(con)

    def cau(self, k):
        """Chờ tới đầu câu thứ k (đếm từ 0) của đoạn đang đọc."""
        c = self.tt["cau"]
        self.cho_toi(c[k] if k < len(c) else self.tt["dai"] * 0.75)

    def hien(self, m, k=None, t=0.6):
        if k is not None:
            self.cau(k)
        self.play(FadeIn(m, shift=UP * 0.15), run_time=t)

    def viet(self, m, k=None, t=1.2):
        if k is not None:
            self.cau(k)
        self.play(Write(m), run_time=t)

    def xoa(self):
        if self.mobjects:
            for m in self.mobjects:
                m.clear_updaters()
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)

    def tieu_de(self, s):
        self.hien(chu(s, 30, BLUE).to_edge(UP), t=0.4)

    def construct(self):
        self.toc_do()
        self.thu_nho()
        self.dai_so()
        self.tiep_tuyen()
        self.cong_thuc()
        self.bai_tap()
        self.tong_ket()

    # Đoạn 1-5
    def toc_do(self):
        with self.doan(1):
            a = chu("ĐẠO HÀM", 72, GREEN).shift(UP)
            self.viet(a)
            self.hien(chu("Bạn đang chạy nhanh bao nhiêu?", 36, YELLOW).shift(DOWN), 3)
        self.xoa()
        self.tieu_de("Tốc độ trung bình và tốc độ tức thời")
        with self.doan(2):
            de = chu("Xe máy đi 60 km trong 2 giờ").shift(UP * 1.5)
            self.hien(de)
            phep = ct(r"v = \frac{60}{2} = 30 \ \text{km/h}", 60)
            self.viet(phep, 1)
        with self.doan(3):
            ten = chu("30 km/h là TỐC ĐỘ TRUNG BÌNH", 34, YELLOW).shift(DOWN * 1.6)
            self.hien(ten)
            self.hien(chu("kể về cả chuyến đi, không kể về từng lúc", 28).next_to(ten, DOWN), 1)
        self.xoa()
        self.tieu_de("Tốc độ trung bình và tốc độ tức thời")
        with self.doan(4):
            so = cot(chu("Lúc chạy: 40 km/h"), chu("Đèn đỏ: 0 km/h", color=RED)).shift(UP)
            self.hien(so[0])
            self.hien(so[1])
            self.hien(chu("Tốc độ TỨC THỜI: tốc độ ngay tại một thời điểm", 30, YELLOW).shift(DOWN * 1.3), 2)
        self.xoa()
        with self.doan(5):
            hoi = chu("Tính tốc độ tức thời thế nào?", color=YELLOW).shift(UP * 1.8)
            self.hien(hoi)
            self.viet(ct(r"\frac{0}{0} \ ?", 96, RED), 2)
        self.xoa()

    # Đoạn 6-13
    def thu_nho(self):
        truc, nhan = he_truc([0, 5, 1], [0, 25, 5], 5.6, 5, range(1, 6), range(5, 26, 5), "t (giây)", "s (m)")
        duong = truc.plot(lambda t: t**2, x_range=[0, 5], color=BLUE)
        ben = RIGHT * 3.6

        def diem(t, color):
            return Dot(truc.c2p(t, t**2), color=color)

        with self.doan(6):
            self.hien(chu("Sau t giây, vật đi được", 28).move_to(ben + UP * 2.6))
            self.viet(ct(r"s(t) = t^2", 56).move_to(ben + UP * 1.7))
            self.play(Create(truc), FadeIn(nhan), run_time=1)
            self.play(Create(duong), run_time=1.5)
            bang = cot(*[ct(rf"s({t}) = {t * t}\ \text{{m}}") for t in (1, 2, 3)], buff=0.3).move_to(ben)
            for i, t in enumerate((1, 2, 3)):
                self.cau(2 + i)
                self.play(FadeIn(bang[i], diem(t, WHITE)), run_time=0.4)
        a = diem(3, RED)
        with self.doan(7):
            self.play(FadeIn(a), Flash(a), run_time=1)
            self.hien(chu("Tại giây thứ 3,\nvật chạy nhanh bao nhiêu?", 28, YELLOW).move_to(ben + DOWN * 1.8), 1)
        # giữ lại tiêu đề công thức, dọn bảng
        giu = [truc, nhan, duong, a]
        self.play(*[FadeOut(m) for m in self.mobjects if m not in giu], run_time=0.5)

        h = ValueTracker(1.0)

        def cat_tuyen():
            k = 6 + h.get_value()
            return truc.plot(lambda t: 9 + k * (t - 3), x_range=[2, 4.8], color=YELLOW)

        day = always_redraw(cat_tuyen)
        b = always_redraw(lambda: diem(3 + h.get_value(), YELLOW))
        with self.doan(8):
            self.hien(chu("Tính trên một khoảng thời gian", 28).move_to(ben + UP * 2.6))
            self.cau(2)
            self.play(Create(day), FadeIn(b), run_time=1)
            p = ct(r"\frac{16 - 9}{1} = 7\ \text{m/s}").move_to(ben + UP * 1.4)
            self.viet(p, 3)
        with self.doan(9, nghi=4):
            self.hien(chu("Từ giây 3 đến giây 3,1 ?", 30, YELLOW).move_to(ben), 1)
            self.play(h.animate.set_value(0.1), run_time=2)
            self.hien(chu("Bạn thử tính xem!", 28, YELLOW).move_to(ben + DOWN * 1), 2)
        self.play(*[FadeOut(m) for m in self.mobjects if m not in giu + [day, b]], run_time=0.5)
        with self.doan(10):
            self.viet(ct(r"3{,}1^2 = 9{,}61").move_to(ben + UP * 2))
            self.viet(ct(r"\frac{9{,}61 - 9}{0{,}1} = 6{,}1\ \text{m/s}").move_to(ben + UP * 0.6), 1, t=2)
        self.play(*[FadeOut(m) for m in self.mobjects if m not in giu + [day, b]], run_time=0.5)
        bang = cot(
            ct(r"[3;\ 4] \longrightarrow 7"),
            ct(r"[3;\ 3{,}1] \longrightarrow 6{,}1"),
            ct(r"[3;\ 3{,}01] \longrightarrow 6{,}01"),
            ct(r"[3;\ 3{,}001] \longrightarrow 6{,}001"),
        ).move_to(ben + UP * 0.25)
        with self.doan(11):
            self.hien(bang[:2])
            self.play(h.animate.set_value(0.01), run_time=1.5)
            self.hien(bang[2])
            self.cau(1)
            self.play(h.animate.set_value(0.001), run_time=1)
            self.hien(bang[3])
        with self.doan(12):
            self.hien(chu("Khoảng càng nhỏ,\ntốc độ càng gần 6", 30, GREEN).move_to(ben + DOWN * 2), 1)
        with self.doan(13):
            self.hien(chu("Chắc chắn tiến về 6?", 30, YELLOW).move_to(ben + UP * 2.7), 1)
            self.hien(chu("Gọi độ dài khoảng thời gian là h", 24).move_to(ben + DOWN * 3.1), 2)
        self.xoa()

    # Đoạn 14-21
    def dai_so(self):
        self.tieu_de("Gọi độ dài khoảng thời gian là h")
        d1 = ct(r"\frac{s(3+h) - s(3)}{h} = \frac{(3+h)^2 - 9}{h}").shift(UP * 1.8)
        d2 = ct(r"= \frac{6h + h^2}{h}").shift(UP * 0.2)
        d3 = ct(r"= 6 + h \qquad (h \neq 0)").shift(DOWN * 1.2)
        with self.doan(14):
            self.viet(d1, t=3)
        with self.doan(15):
            self.viet(d2)
            self.viet(d3, 1)
        with self.doan(16):
            self.hien(ct(r"h \to 0 \ \Rightarrow\ 6 + h \to 6", 48, YELLOW).shift(DOWN * 2.4), 1)
            self.hien(chu("h tiến về 0, nhưng h không bằng 0", 28, RED).to_edge(DOWN, buff=0.3), 3)
        self.xoa()
        with self.doan(17):
            gh = ct(r"\lim_{h \to 0} (6 + h) = 6", 72).shift(UP * 0.6)
            self.viet(gh, t=2)
            self.hien(chu("Tốc độ tức thời tại giây thứ 3 là 6 m/s", 32, GREEN).shift(DOWN * 1.5), 1)
        self.xoa()
        self.tieu_de("Định nghĩa đạo hàm")
        with self.doan(18):
            self.viet(ct(r"y = f(x), \quad x_0, \quad x_0 + h").shift(UP * 2), 1)
        with self.doan(19):
            self.viet(ct(r"\Delta y = f(x_0 + h) - f(x_0)").shift(UP * 0.7))
            self.viet(ct(r"\frac{\Delta y}{h} = \frac{f(x_0 + h) - f(x_0)}{h}").shift(DOWN * 0.8), 1)
        self.play(*[FadeOut(m) for m in self.mobjects[1:]], run_time=0.5)
        with self.doan(20):
            dn = ct(r"f'(x_0) = \lim_{h \to 0} \frac{f(x_0 + h) - f(x_0)}{h}", 60)
            self.viet(dn, t=3)
            self.play(Create(SurroundingRectangle(dn, color=GREEN, buff=0.35)))
            self.hien(chu("(khi giới hạn này tồn tại và hữu hạn)", 26).shift(DOWN * 2), 1)
        with self.doan(21):
            self.hien(chu("Đạo hàm: hàm số đang thay đổi nhanh đến mức nào,\nngay tại một điểm", 28, YELLOW)
                      .to_edge(DOWN, buff=0.4))
        self.xoa()

    # Đoạn 22-28
    def tiep_tuyen(self):
        truc, nhan = he_truc([-4, 4, 1], [-4, 16, 4], 6.4, 6, [-3, -2, -1, 1, 2, 3], [4, 8, 12, 16], "x", "y")
        VGroup(truc, nhan).shift(UP * 0.3)
        duong = truc.plot(lambda x: x**2, x_range=[-4, 4], color=BLUE)
        ben = RIGHT * 4

        def diem(x, color):
            return Dot(truc.c2p(x, x**2), color=color)

        m = diem(3, RED)
        ten_m = ct("M", 34, RED).next_to(m, LEFT, buff=0.1)
        with self.doan(22):
            self.hien(ct(r"y = x^2", 56, BLUE).move_to(ben + UP * 3), 1)
            self.play(Create(truc), FadeIn(nhan), run_time=1)
            self.play(Create(duong), run_time=1.5)
            self.play(FadeIn(m, ten_m), Flash(m), run_time=0.8)

        xn = ValueTracker(4.0)

        def qua_m():
            k = 3 + xn.get_value()
            return truc.plot(lambda x: 9 + k * (x - 3), x_range=[1.8, 4], color=YELLOW)

        cat = always_redraw(qua_m)
        n = always_redraw(lambda: diem(xn.get_value(), YELLOW))
        ten_n = always_redraw(lambda: ct("N", 34, YELLOW).next_to(n, RIGHT, buff=0.1))
        with self.doan(23):
            self.play(FadeIn(n, ten_n), Create(cat), run_time=1)
            loai = chu("MN: cát tuyến", 30, YELLOW).move_to(ben + UP * 1.5)
            self.hien(loai, 1)
            self.hien(chu("độ dốc = tốc độ thay đổi\ntrung bình", 26).move_to(ben + UP * 0.4), 2)
        with self.doan(24):
            self.cho_toi(0.3)
            self.play(xn.animate.set_value(3.001), run_time=4)
            ten_n.clear_updaters()
            self.play(FadeOut(ten_n, n), run_time=0.4)
            self.hien(chu("tiếp tuyến tại M", 30, GREEN).move_to(ben + DOWN * 1), 2)
            cat.clear_updaters()
            self.play(cat.animate.set_color(GREEN))
        with self.doan(25):
            self.viet(ct(r"k = f'(3) = 6").move_to(ben + DOWN * 2))
            self.viet(ct(r"y = 6x - 9", 48, GREEN).move_to(ben + DOWN * 3), 2)
        self.play(*[FadeOut(o) for o in self.mobjects if o not in (truc, nhan, duong)], run_time=0.5)

        x0 = ValueTracker(3.0)

        def tiep():
            a = x0.get_value()
            return truc.plot(lambda x: a * a + 2 * a * (x - a),
                             x_range=[max(a - 1.1, -4), min(a + 1.1, 4)], color=GREEN)

        tt = always_redraw(tiep)
        p = always_redraw(lambda: diem(x0.get_value(), RED))
        so = DecimalNumber(6, num_decimal_places=1, font_size=56)
        so.add_updater(lambda d: d.set_value(2 * x0.get_value()))
        nhan_so = ct(r"f'(x_0) =", 48).move_to(ben + LEFT * 0.7 + UP * 1.5)
        so.next_to(nhan_so, RIGHT)
        with self.doan(26):
            self.play(FadeIn(tt, p, nhan_so, so), run_time=0.6)
            self.play(x0.animate.set_value(-3), run_time=2.5)
            self.play(x0.animate.set_value(-1.5), run_time=2)
            self.hien(chu("f'(x) < 0: hàm số giảm", 28, RED).move_to(ben), 1)
        with self.doan(27):
            self.play(x0.animate.set_value(0), run_time=2)
            self.hien(chu("f'(0) = 0: nằm ngang,\nđiểm thấp nhất", 28, YELLOW).move_to(ben + DOWN * 1.2))
        with self.doan(28):
            self.play(x0.animate.set_value(2.8), run_time=3)
            self.hien(chu("f'(x) > 0: hàm số tăng", 28, GREEN).move_to(ben + DOWN * 2.4))
        so.clear_updaters()
        self.xoa()

    # Đoạn 29-32
    def cong_thuc(self):
        self.tieu_de("Đạo hàm của x² tại mọi điểm x")
        with self.doan(29):
            self.hien(chu("Tính một lần cho mọi x", color=YELLOW).shift(UP * 2.2), 1)
        with self.doan(30):
            self.viet(ct(r"\frac{(x+h)^2 - x^2}{h}").shift(UP * 0.7), t=2)
            self.viet(ct(r"= \frac{2xh + h^2}{h} = 2x + h").shift(DOWN * 0.8), 1, t=2)
        with self.doan(31):
            kq = ct(r"(x^2)' = 2x", 72, GREEN).shift(DOWN * 2.5)
            self.viet(kq, 1)
            self.play(Create(SurroundingRectangle(kq, color=GREEN, buff=0.2)))
        self.xoa()
        self.tieu_de("Thử lại")
        with self.doan(32):
            self.viet(ct(r"f'(3) = 2 \cdot 3 = 6", 56).shift(UP * 0.7), 1)
            self.viet(ct(r"f'(5) = 2 \cdot 5 = 10", 56).shift(DOWN * 0.9), 3)
        self.xoa()

    # Đoạn 33-38
    def bai_tap(self):
        self.tieu_de("Câu 1")
        with self.doan(33, nghi=8):
            self.viet(ct(r"f(x) = x^2, \quad f'(-2) = \ ?", 56).shift(UP), 2)
            self.hien(chu("Tạm dừng video và làm thử", 28, YELLOW).shift(DOWN * 1.5), 3)
        with self.doan(34):
            self.viet(ct(r"f'(-2) = 2 \cdot (-2) = -4", 52, GREEN).shift(DOWN * 0.3))
            self.hien(chu("Dấu âm: đồ thị đang đi xuống", 28).shift(DOWN * 2.6), 1)
        self.xoa()
        self.tieu_de("Câu 2")
        with self.doan(35, nghi=6):
            self.viet(ct(r"f(x) = 3x + 1, \quad f'(x) = \ ?", 56).shift(UP * 1.8))
            self.hien(chu("Dùng định nghĩa", 28, YELLOW).shift(UP * 0.8))
        with self.doan(36):
            self.viet(ct(r"\frac{f(x+h) - f(x)}{h} = \frac{3h}{h} = 3", 52).shift(DOWN * 0.5), t=2)
            self.viet(ct(r"f'(x) = 3", 56, GREEN).shift(DOWN * 2), 1)
            self.hien(chu("Đường thẳng có độ dốc không đổi", 28).to_edge(DOWN, buff=0.4), 2)
        self.xoa()
        self.tieu_de("Câu 3")
        with self.doan(37, nghi=8):
            self.hien(chu("Viết phương trình tiếp tuyến của đồ thị", 30).shift(UP * 2))
            self.viet(ct(r"y = x^2, \quad x_0 = 1", 56).shift(UP))
        with self.doan(38):
            self.viet(ct(r"y_0 = 1, \quad k = f'(1) = 2").shift(DOWN * 0.3), t=2)
            self.viet(ct(r"y = 2(x - 1) + 1 = 2x - 1", 52, GREEN).shift(DOWN * 1.8), 1, t=2)
        self.xoa()

    # Đoạn 39-41
    def tong_ket(self):
        self.tieu_de("Tổng kết")
        with self.doan(39):
            self.viet(ct(r"f'(x_0) = \lim_{h \to 0} \frac{f(x_0 + h) - f(x_0)}{h}", 52).shift(UP * 1.2), 2, t=2)
        with self.doan(40):
            self.hien(chu("Chuyển động: tốc độ tức thời", 32, YELLOW).shift(DOWN * 0.8))
            self.hien(chu("Hình học: hệ số góc của tiếp tuyến", 32, GREEN).shift(DOWN * 1.8), 1)
        self.xoa()
        with self.doan(41, nghi=3):
            self.viet(ct(r"(x^3)' = \ ?", 96, YELLOW), 1)
            self.hien(chu("Hẹn gặp lại!", 32).shift(DOWN * 2), 3)
