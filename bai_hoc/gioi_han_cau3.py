"""Câu 3: giới hạn tổng khử liên tiếp, khớp 8 đoạn trong giong_cau3/ (giọng AI tạo khi chạy workflow)."""

import json
from contextlib import contextmanager

from manim import *

from logo_thay import gan_logo, gan_tieu_de

FONT = "DejaVu Sans"
MOC = json.load(open("giong_cau3/moc.json"))
TONG = r"\lim_{n \to +\infty}\left(\frac{1}{1\cdot 4}+\frac{1}{2\cdot 5}+\cdots+\frac{1}{n(n+3)}\right)"
TACH = r"\frac{1}{k(k+3)} = \frac{1}{3}\left(\frac{1}{k} - \frac{1}{k+3}\right)"
TONG_N = (r"S_n = \frac{1}{3}\left(1+\frac{1}{2}+\frac{1}{3}"
          r"-\frac{1}{n+1}-\frac{1}{n+2}-\frac{1}{n+3}\right)")


def chu(s, size=32, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8)


def ct(s, size=44, color=WHITE):
    return MathTex(s, font_size=size, color=color)


class Cau3(Scene):
    @contextmanager
    def doan(self, so, nghi=0.5):
        self.tt, self.t0 = MOC[so - 1], self.time
        self.add_sound(f"giong_cau3/{so:02d}.wav")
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
        bo = [m for m in self.mobjects if m not in giu and m is not self.logo and m is not self.tieu_de]
        if bo:
            self.play(*[FadeOut(m) for m in bo], run_time=0.5)

    def construct(self):
        self.logo = gan_logo(self)
        self.tieu_de = gan_tieu_de(self)
        tong = ct(r"L = " + TONG, 40).shift(UP * 0.8)

        with self.doan(1):
            self.hien(chu("CÂU 3 · GIỚI HẠN · Tổng khử liên tiếp", 30, BLUE).to_edge(UP))
            self.viet(tong, 0.3, t=3)
        with self.doan(2, nghi=5):
            dung = chu("Tạm dừng video và thử làm trước", 30, YELLOW).to_edge(DOWN, buff=0.7)
            self.hien(dung)
        self.play(FadeOut(dung), run_time=0.5)

        tieu = chu("Lời giải", 30, BLUE).to_edge(UP)
        tach = ct(TACH, 50).shift(UP * 0.4)
        with self.doan(3):
            self.xoa(giu=[tieu, tong])
            self.play(FadeIn(tieu), tong.animate.scale(0.8).shift(UP * 1.0), run_time=0.8)
            self.viet(tach, 0.35, t=2.5)
        with self.doan(4):
            self.xoa(giu=[tieu])
            self.viet(ct(TONG_N, 46).shift(UP * 0.8), 0.45, t=3)
        with self.doan(5):
            self.hien(chu("Chỉ còn ba số đầu và ba số cuối", 30, GREEN).shift(DOWN * 1.8), 0.1)
            self.hien(ct(r"n \to +\infty", 40, YELLOW).shift(DOWN * 2.8), 0.6)
        self.xoa(giu=[tieu])

        with self.doan(6):
            self.viet(ct(r"L = \frac{1}{3}\left(1+\frac{1}{2}+\frac{1}{3}\right)", 50).shift(UP * 0.8), 0.25, t=2)
            self.hien(chu("ba phân số cuối tiến về 0", 28).shift(DOWN * 0.8), 0.6)
        with self.doan(7):
            self.viet(ct(r"L = \frac{1}{3}\cdot\frac{11}{6} = \frac{11}{18}", 58, GREEN).shift(DOWN * 1.8), 0.5, t=2)
        self.xoa()
        with self.doan(8, nghi=2):
            self.hien(chu("GHI NHỚ", 48, YELLOW).shift(UP * 1.2))
            self.hien(chu("Số hạng dạng một chia tích hai nhị thức bậc nhất,\nhãy tách thành hiệu hai phân số để khử liên tiếp.", 30)
                      .shift(DOWN * 0.6), 0.25)
