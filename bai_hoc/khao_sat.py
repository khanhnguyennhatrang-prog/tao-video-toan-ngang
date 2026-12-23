"""Khảo sát y = x^3 - 3x^2 + 2 (lớp 12), khớp 12 đoạn giọng đọc trong giong_ks/. Cần LaTeX."""

import json
from contextlib import contextmanager

from manim import *

FONT = "DejaVu Sans"
config.tex_template.add_to_preamble(r"\usepackage[T1]{fontenc}")  # để có chữ Đ (\DJ)
MOC = json.load(open("giong_ks/moc.json"))

def chu(s, size=32, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8)


def ct(s, size=44, color=WHITE):
    return MathTex(s, font_size=size, color=color)


class KhaoSat(Scene):
    @contextmanager
    def doan(self, so, nghi=0.5):
        self.tt, self.t0 = MOC[so - 1], self.time
        self.add_sound(f"giong_ks/{so:02d}.wav")
        yield
        self.cho_toi(self.tt["dai"] + nghi)

    def cho_toi(self, giay):
        con = self.t0 + giay - self.time
        if con > 1 / config.frame_rate:
            self.wait(con)

    def luc(self, ti_le):
        """Chờ tới một phần của đoạn đang đọc (giọng AI hay thu âm dài ngắn khác nhau)."""
        self.cho_toi(self.tt["dai"] * ti_le)

    def viet(self, m, ti_le=None, t=1.2):
        if ti_le is not None:
            self.luc(ti_le)
        self.play(Write(m), run_time=t)

    def hien(self, m, ti_le=None):
        if ti_le is not None:
            self.luc(ti_le)
        self.play(FadeIn(m, shift=UP * 0.15), run_time=0.6)

    def xoa(self, giu=()):
        bo = [m for m in self.mobjects if m not in giu]
        if bo:
            self.play(*[FadeOut(m) for m in bo], run_time=0.5)

    def construct(self):
        ham = ct(r"y = x^3 - 3x^2 + 2", 56)
        tieu = chu("Khảo sát và vẽ đồ thị · Toán 12", 30, BLUE).to_edge(UP)
        nho = ct(r"y = x^3 - 3x^2 + 2", 36, GREY_B).to_corner(UL).shift(DOWN * 0.7)

        def buoc(s):
            return chu(s, 30, YELLOW).to_edge(UP)

        with self.doan(1):
            self.hien(tieu)
            self.viet(ham, 0.15, t=2)
            self.hien(chu("Đồ thị đi lên ở đâu, đi xuống ở đâu?", 30, YELLOW).shift(DOWN * 1.8), 0.4)
        self.xoa()
        with self.doan(2):
            self.hien(buoc("Bước 1. Tập xác định"))
            self.add(nho)
            self.viet(ct(r"D = \mathbb{R}", 64), 0.55)
        self.xoa(giu=[nho])
        with self.doan(3):
            self.hien(buoc("Bước 2. Sự biến thiên"))
            self.viet(ct(r"y' = 3x^2 - 6x = 3x(x-2)", 52).shift(UP * 0.8), 0.15, t=2)
            self.viet(ct(r"y' = 0 \iff x = 0 \ \vee\ x = 2", 52).shift(DOWN * 0.8), 0.65)

        # trục số xét dấu
        truc = Line(LEFT * 5, RIGHT * 5).shift(DOWN * 2)
        moc = VGroup()
        for x, s in ((-1.7, "0"), (1.7, "2")):
            moc.add(Line(UP * 0.15, DOWN * 0.15).move_to([x, -2, 0]), ct(s, 38).move_to([x, -2.5, 0]))
        dau = [ct(s, 56, c).move_to([x, -1.55, 0]) for x, s, c in ((-3.4, "+", GREEN), (0, "-", RED), (3.4, "+", GREEN))]
        with self.doan(4):
            self.play(Create(truc), FadeIn(moc), run_time=0.8)
            self.hien(dau[0], 0.2)
            self.hien(dau[2])
            self.hien(dau[1], 0.38)
            self.luc(0.55)
            self.play(*[FadeOut(m) for m in self.mobjects if m not in (nho, truc, moc, *dau)], run_time=0.5)
            self.viet(ct(r"\nearrow:\ (-\infty; 0),\ (2; +\infty)", 52, GREEN).shift(UP * 1.2), 0.6)
            self.viet(ct(r"\searrow:\ (0; 2)", 52, RED).shift(DOWN * 0.1), 0.85)
        self.xoa(giu=[nho])
        with self.doan(5):
            self.hien(buoc("Cực trị"))
            self.viet(ct(r"x = 0:\ y' \text{ : } + \to - \ \Rightarrow\ y_{\text{C\DJ}} = 2", 48, GREEN)
                      .shift(UP * 0.7), 0.1, t=2)
            self.viet(ct(r"x = 2:\ y' \text{ : } - \to + \ \Rightarrow\ y_{\text{CT}} = -2", 48, RED)
                      .shift(DOWN * 0.9), 0.55, t=2)
        self.xoa(giu=[nho])
        with self.doan(6):
            self.hien(buoc("Giới hạn"))
            self.viet(ct(r"\lim_{x \to -\infty} y = -\infty", 56).shift(UP * 0.7), 0.15)
            self.viet(ct(r"\lim_{x \to +\infty} y = +\infty", 56).shift(DOWN * 0.9), 0.55)
        self.xoa()

        # bảng biến thiên
        khung = VGroup(*[Line([-6, y, 0], [6, y, 0]) for y in (2.4, 1.4, 0.4, -2.6)],
                       Line([-4.4, 2.4, 0], [-4.4, -2.6, 0]))

        def o(s, x, y, color=WHITE):
            return ct(s, 40, color).move_to([x, y, 0])

        dong_x = VGroup(o("x", -5.2, 1.9), o(r"-\infty", -3.6, 1.9), o("0", -0.9, 1.9),
                        o("2", 2.1, 1.9), o(r"+\infty", 5.2, 1.9))
        dong_d = VGroup(o("y'", -5.2, 0.9), o("+", -2.3, 0.9, GREEN), o("0", -0.9, 0.9),
                        o("-", 0.6, 0.9, RED), o("0", 2.1, 0.9), o("+", 3.6, 0.9, GREEN))
        gt = [o(r"-\infty", -3.6, -2.1), o("2", -0.9, -0.1, GREEN),
              o("-2", 2.1, -2.1, RED), o(r"+\infty", 5.2, -0.1)]
        ten_y = o("y", -5.2, -1.1)

        def mui(a, b):
            return Arrow(a, b, buff=0.35, stroke_width=4, max_tip_length_to_length_ratio=0.08)

        with self.doan(7):
            self.hien(buoc("Bảng biến thiên"))
            self.play(Create(khung), run_time=1)
            self.play(FadeIn(dong_x), FadeIn(dong_d), FadeIn(ten_y), run_time=0.8)
            self.hien(gt[0], 0.35)
            for i, ti in ((1, 0.45), (2, 0.65), (3, 0.82)):
                self.luc(ti)
                self.play(GrowArrow(mui(gt[i - 1].get_center(), gt[i].get_center())), FadeIn(gt[i]), run_time=0.8)
        self.xoa()

        truc_do = Axes(x_range=[-2, 4, 1], y_range=[-3, 3, 1], x_length=6.6, y_length=6,
                       axis_config={"include_tip": True, "include_numbers": True, "font_size": 24}).shift(LEFT * 3.3 + DOWN * 0.3)
        ten = VGroup(ct("x", 30).next_to(truc_do.x_axis, RIGHT, buff=0.1),
                     ct("y", 30).next_to(truc_do.y_axis, UP, buff=0.05))

        def f(x):
            return x**3 - 3 * x**2 + 2

        def cham(x, color=YELLOW):
            return Dot(truc_do.c2p(x, f(x)), color=color, radius=0.08)

        def ben(s, y, color=WHITE, size=40):
            return ct(s, size, color).move_to([3.6, y, 0])

        duong = truc_do.plot(f, x_range=[-1.1, 3.1], color=BLUE, stroke_width=5)
        with self.doan(8):
            tb = chu("Bước 3. Vẽ đồ thị", 30, YELLOW).move_to([3.6, 3.4, 0])
            self.hien(tb)
            self.play(Create(truc_do), FadeIn(ten), run_time=1.2)
            self.viet(ben(r"Oy:\ (0; 2)", 2.3), 0.1)
            self.play(FadeIn(cham(0), scale=2), run_time=0.5)
            self.viet(ben(r"y = 0 \iff x^3 - 3x^2 + 2 = 0", 0.9, size=36), 0.3)
            self.viet(ben(r"\iff (x-1)(x^2 - 2x - 2) = 0", -0.1, size=36), 0.55)
            self.viet(ben(r"x = 1,\quad x = 1 \pm \sqrt{3}", -1.3), 0.8)
            self.play(*[FadeIn(cham(x, WHITE), scale=2) for x in (1 - 3**0.5, 1, 1 + 3**0.5)], run_time=0.6)
        self.xoa(giu=[truc_do, ten, *[m for m in self.mobjects if isinstance(m, Dot)]])
        with self.doan(9):
            self.hien(ben(r"\text{C\DJ}:\ (0; 2)", 2.3, GREEN))
            self.hien(ben(r"\text{CT}:\ (2; -2)", 1.4, RED), 0.2)
            self.play(FadeIn(cham(2), scale=2), run_time=0.5)
            self.hien(ben(r"(-1; -2),\ (3; 2)", 0.5), 0.45)
            self.play(FadeIn(cham(-1), scale=2), FadeIn(cham(3), scale=2), run_time=0.6)
            self.luc(0.65)
            self.play(Create(duong), run_time=2.5)
        with self.doan(10):
            tam = Dot(truc_do.c2p(1, 0), color=ORANGE, radius=0.12)
            self.play(FadeIn(tam, scale=2), FadeIn(ct("I", 36, ORANGE).next_to(tam, UR, buff=0.05)), run_time=0.6)
            self.hien(ben(r"I(1; 0)", -0.7, ORANGE, 48), 0.25)
            noi = DashedLine(truc_do.c2p(0, 2), truc_do.c2p(2, -2), color=ORANGE)
            self.luc(0.55)
            self.play(Create(noi), run_time=1)
        giu = [truc_do, ten, duong]
        self.xoa(giu=giu)
        with self.doan(11, nghi=6):
            self.hien(chu("Đến lượt em", 34, YELLOW).move_to([3.6, 2.6, 0]))
            self.viet(ben(r"x^3 - 3x^2 + 2 = m", 1.2, size=44), 0.2)
            self.hien(chu("Tìm m để phương trình có\n3 nghiệm phân biệt", 28).move_to([3.6, -0.2, 0]), 0.4)
            self.hien(chu("Tạm dừng video và suy nghĩ", 26, YELLOW).move_to([3.6, -2, 0]), 0.8)
        self.xoa(giu=giu)

        m = ValueTracker(3)

        def giao():
            v = m.get_value()
            g = VGroup(truc_do.plot(lambda x: v, x_range=[-2, 4], color=YELLOW))
            for r in np.roots([1, -3, 0, 2 - v]):
                if abs(r.imag) < 1e-6 and -1.2 < r.real < 3.2:
                    g.add(Dot(truc_do.c2p(r.real, v), color=RED, radius=0.09))
            return g

        ngang = always_redraw(giao)
        with self.doan(12, nghi=4):
            self.hien(ben(r"y = m", 2.6, YELLOW, 48))
            m.set_value(2.8)
            self.play(FadeIn(ngang), run_time=0.5)
            self.play(m.animate.set_value(-2.8), run_time=3)
            self.play(m.animate.set_value(0.8), run_time=2)
            self.hien(chu("Có 3 nghiệm khi m nằm giữa\ncực tiểu và cực đại", 28).move_to([3.6, 1, 0]), 0.45)
            self.viet(ben(r"-2 < m < 2", -0.6, GREEN, 60), 0.62)
            self.hien(chu("Nếu m = 2 thì có mấy nghiệm?", 28, YELLOW).move_to([3.6, -2.2, 0]), 0.8)
            self.play(m.animate.set_value(2), run_time=1.5)
