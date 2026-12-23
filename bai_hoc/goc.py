"""Góc giữa AB và CD trong tứ diện (lớp 11), khớp 8 đoạn giọng đọc trong giong_goc/. Cần LaTeX."""

import json
from contextlib import contextmanager

import numpy as np
from manim import *

FONT = "DejaVu Sans"
MOC = json.load(open("giong_goc/moc.json"))


def chu(s, size=28, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8)


def ct(s, size=40, color=WHITE):
    return MathTex(s, font_size=size, color=color)


def diem(x, y):
    """Đổi toạ độ điểm ảnh của hình trong đề sang toạ độ khung hình."""
    return np.array([3.9 + (x - 932) / 46, -0.4 - (y - 295) / 46, 0])


A, B, C, D = diem(870, 180), diem(826, 322), diem(911, 409), diem(1038, 322)
M, N, I = (B + C) / 2, (A + D) / 2, (A + C) / 2
TRAI = LEFT * 3.4


class Goc(Scene):
    @contextmanager
    def doan(self, so, nghi=0.5):
        self.tt, self.t0 = MOC[so - 1], self.time
        self.add_sound(f"giong_goc/{so:02d}.wav")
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
        self.play(FadeIn(m), run_time=0.6)

    def construct(self):
        ten = {}
        for k, p, huong in (("A", A, UP), ("B", B, LEFT), ("C", C, DOWN), ("D", D, RIGHT),
                            ("M", M, DOWN + LEFT), ("N", N, UP + RIGHT), ("I", I, LEFT)):
            ten[k] = VGroup(Dot(p, radius=0.07), ct(k, 36).next_to(p, huong, buff=0.15))
        canh = VGroup(*[Line(p, q) for p, q in ((A, B), (A, C), (A, D), (B, C), (C, D))],
                      DashedLine(B, D, dash_length=0.18))
        mn = DashedLine(M, N, dash_length=0.18)
        hinh = VGroup(canh, *[ten[k] for k in "ABCD"])

        ab, cd = Line(A, B, color=YELLOW, stroke_width=8), Line(C, D, color=GREEN, stroke_width=8)
        im, in_ = Line(I, M, color=YELLOW, stroke_width=8), Line(I, N, color=GREEN, stroke_width=8)
        goc_tu = Angle(Line(I, M), Line(I, N), radius=0.35, color=RED)
        so_tu = ct(r"120^\circ", 30, RED).move_to(I + np.array([0.98, -0.25, 0]))

        dau = chu("GÓC GIỮA HAI ĐƯỜNG THẲNG · Lớp 11", 30, BLUE).to_edge(UP)
        de = VGroup(
            chu("Tứ diện ABCD"),
            chu("M, N: trung điểm BC, AD"),
            ct(r"AB = CD = 2a"),
            ct(r"MN = a\sqrt{3}"),
            ct(r"(AB, CD) = \ ?", 46, YELLOW),
        ).arrange(DOWN, buff=0.4).move_to(TRAI)

        with self.doan(1):
            self.hien(dau)
            self.play(Create(canh), *[FadeIn(ten[k]) for k in "ABCD"], run_time=2)
            self.hien(de[0])
            self.luc(0.3)
            self.play(FadeIn(de[1], ten["M"], ten["N"]), Create(mn), run_time=1)
            self.viet(de[2], 0.55)
            self.viet(de[3], 0.7)
            self.viet(de[4], 0.82)
        with self.doan(2, nghi=5):
            dung = chu("Tạm dừng video và thử làm trước", 28, YELLOW).to_edge(DOWN, buff=0.35)
            self.hien(dung)
        self.play(FadeOut(dung, de), run_time=0.5)

        with self.doan(3):
            y1 = chu("AB và CD chéo nhau", 30).move_to(TRAI + UP * 1.6)
            self.play(FadeIn(y1), Create(ab), Create(cd), run_time=1.2)
            y2 = chu("Tìm một điểm, từ đó kẻ\nsong song với AB và CD").move_to(TRAI)
            self.hien(y2, 0.4)
            y3 = chu("Lấy I là trung điểm AC", 30, YELLOW).move_to(TRAI + DOWN * 1.6)
            self.luc(0.8)
            self.play(FadeIn(y3, ten["I"]), run_time=0.8)
        self.play(FadeOut(y1, y2, y3), run_time=0.5)

        y4 = VGroup(
            chu("ΔABC: IM là đường trung bình", 26),
            ct(r"IM \parallel AB, \quad IM = \frac{AB}{2} = a", 40, YELLOW),
            chu("ΔACD: IN là đường trung bình", 26),
            ct(r"IN \parallel CD, \quad IN = \frac{CD}{2} = a", 40, GREEN),
        ).arrange(DOWN, buff=0.45).move_to(TRAI)
        with self.doan(4):
            self.play(FadeIn(y4[0]), Create(im), run_time=1)
            self.viet(y4[1], 0.2)
            self.luc(0.52)
            self.play(FadeIn(y4[2]), Create(in_), run_time=1)
            self.viet(y4[3], 0.72)
        with self.doan(5):
            ket = ct(r"(AB, CD) = (IM, IN)", 46).move_to(TRAI + DOWN * 2.9)
            self.viet(ket)

        self.play(FadeOut(y4), ket.animate.move_to(TRAI + UP * 2.3), run_time=0.8)
        cos = VGroup(
            ct(r"MN^2 = IM^2 + IN^2 - 2\,IM \cdot IN \cos\widehat{MIN}", 36),
            ct(r"3a^2 = a^2 + a^2 - 2a^2 \cos\widehat{MIN}", 38),
            ct(r"\cos\widehat{MIN} = -\frac{1}{2}", 42),
            ct(r"\widehat{MIN} = 120^\circ", 46, RED),
        ).arrange(DOWN, buff=0.45).move_to(TRAI + DOWN * 1.15)
        with self.doan(6):
            dinh_li = chu("Định lí côsin trong ΔIMN", 28, BLUE).move_to(TRAI + UP * 1.2)
            self.hien(dinh_li)
            self.viet(cos[0], 0.15, t=1.5)
            self.viet(cos[1], 0.3, t=2)
            self.viet(cos[2], 0.65)
            self.luc(0.83)
            self.play(Write(cos[3]), Create(goc_tu), FadeIn(so_tu), run_time=1)

        self.play(FadeOut(dinh_li, cos), run_time=0.5)
        with self.doan(7):
            chu_y = chu("Góc giữa hai đường thẳng\nkhông vượt quá 90°", 28, YELLOW).move_to(TRAI + UP * 0.7)
            self.hien(chu_y)
            tinh = ct(r"(AB, CD) = 180^\circ - 120^\circ", 42).move_to(TRAI + DOWN * 0.8)
            self.viet(tinh, 0.4, t=2)
            dap = ct(r"(AB, CD) = 60^\circ", 56, GREEN).move_to(TRAI + DOWN * 2.2)
            self.viet(dap, 0.72)
            self.play(Create(SurroundingRectangle(dap, color=GREEN, buff=0.2)), run_time=0.6)

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        with self.doan(8, nghi=2):
            self.hien(chu("GHI NHỚ", 48, YELLOW).shift(UP * 1.2))
            self.hien(chu("Hai đường chéo nhau, nhiều trung điểm:\n"
                          "lấy thêm một trung điểm để tạo đường trung bình.", 30).shift(DOWN * 0.6), 0.25)
