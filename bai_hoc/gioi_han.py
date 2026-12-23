"""Giới hạn lớp 11 (vận dụng cao), khớp 9 đoạn giọng đọc trong giong_gh/. Cần LaTeX."""

import json
from contextlib import contextmanager

from manim import *

FONT = "DejaVu Sans"
MOC = json.load(open("giong_gh/moc.json"))
XP = r"\lim_{x \to a^+}"
TU_I = r"\frac{\sqrt{x}-\sqrt{a}}{\sqrt{x^2-a^2}}"
TU_II = r"\frac{\sqrt{x-a}}{\sqrt{x^2-a^2}}"


def chu(s, size=32, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8)


def ct(s, size=44, color=WHITE):
    return MathTex(s, font_size=size, color=color)


class GioiHan(Scene):
    @contextmanager
    def doan(self, so, nghi=0.5):
        self.tt, self.t0 = MOC[so - 1], self.time
        self.add_sound(f"giong_gh/{so:02d}.wav")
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
        de = ct(r"L = " + XP + r"\frac{\sqrt{x}-\sqrt{a}+\sqrt{x-a}}{\sqrt{x^2-a^2}}", 52).shift(UP * 0.8)
        chon = VGroup(
            ct(r"\textbf{A.}\ -\frac{1}{\sqrt{2a}}"), ct(r"\textbf{B.}\ -\frac{1}{\sqrt{a}}"),
            ct(r"\textbf{C.}\ \frac{1}{\sqrt{a}}"), ct(r"\textbf{D.}\ \frac{1}{\sqrt{2a}}"),
        ).arrange(RIGHT, buff=1.2).shift(DOWN * 1.3)

        with self.doan(1):
            self.hien(chu("GIỚI HẠN CỦA HÀM SỐ · Lớp 11 · Vận dụng cao", 30, BLUE).to_edge(UP))
            self.hien(chu("Cho a > 0. Tính:", 30).shift(UP * 2.1), 0.2)
            self.viet(de, 0.33, t=3)
            self.hien(chon, 0.8)
        with self.doan(2, nghi=5):
            dung = chu("Tạm dừng video và chọn đáp án", 30, YELLOW).to_edge(DOWN, buff=0.7)
            self.hien(dung)
        self.play(FadeOut(dung), FadeOut(chon), run_time=0.5)

        tieu = chu("Lời giải", 30, BLUE).to_edge(UP)
        tach = ct(r"L = " + XP + TU_I + r" \;+\; " + XP + TU_II, 48).shift(DOWN * 2)
        with self.doan(3):
            self.xoa(giu=[de])
            self.play(FadeIn(tieu), de.animate.scale(0.85).shift(UP * 1.2), run_time=0.8)
            self.hien(ct(r"x = a:\quad \frac{0}{0}", 56, RED), 0.3)
            self.viet(tach, 0.7, t=2)
        with self.doan(4):
            self.xoa(giu=[tieu])
            mot = ct(r"I = " + XP + TU_I, 52, YELLOW).shift(LEFT * 3)
            hai = ct(r"J = " + XP + TU_II, 52, GREEN).shift(RIGHT * 3)
            self.viet(mot)
            self.viet(hai, 0.4)
            self.hien(chu("L = I + J, cùng chung mẫu", 30).shift(DOWN * 2), 0.75)
        self.xoa(giu=[tieu])

        nhan_i = chu("Phần I: nhân liên hợp", 30, YELLOW).shift(UP * 2.4)
        with self.doan(5):
            self.hien(nhan_i)
            d1 = ct(r"I = " + XP + r"\frac{x-a}{\sqrt{(x-a)(x+a)}\,\left(\sqrt{x}+\sqrt{a}\right)}", 48).shift(UP * 0.8)
            self.viet(d1, 0.35, t=3)
        with self.doan(6):
            d2 = ct(r"I = " + XP + r"\frac{\sqrt{x-a}}{\sqrt{x+a}\,\left(\sqrt{x}+\sqrt{a}\right)}", 48).shift(DOWN * 1)
            self.viet(d2, t=3)
            self.hien(chu("tử → 0, mẫu → một số khác 0", 26).shift(DOWN * 2.3), 0.55)
            self.viet(ct(r"I = 0", 56, YELLOW).shift(DOWN * 3.2), 0.82)
        self.xoa(giu=[tieu])
        with self.doan(7):
            self.hien(chu("Phần J: rút gọn", 30, GREEN).shift(UP * 2.4))
            e1 = ct(r"J = " + XP + r"\frac{\sqrt{x-a}}{\sqrt{(x-a)(x+a)}}", 48).shift(UP * 0.9)
            self.viet(e1, 0.15, t=2)
            self.viet(ct(r"J = " + XP + r"\frac{1}{\sqrt{x+a}}", 48).shift(DOWN * 0.8), 0.45)
            self.viet(ct(r"J = \frac{1}{\sqrt{2a}}", 56, GREEN).shift(DOWN * 2.5), 0.75)
        self.xoa(giu=[tieu])
        with self.doan(8):
            self.viet(ct(r"L = I + J = 0 + \frac{1}{\sqrt{2a}} = \frac{1}{\sqrt{2a}}", 56).shift(UP * 0.8), t=2)
            chon.shift(UP * 0.0)
            self.play(FadeIn(chon), run_time=0.6)
            self.luc(0.7)
            self.play(Create(SurroundingRectangle(chon[3], color=GREEN, buff=0.2)),
                      chon[3].animate.set_color(GREEN), run_time=0.8)
        self.xoa()
        with self.doan(9, nghi=2):
            self.hien(chu("GHI NHỚ", 48, YELLOW).shift(UP * 1.2))
            self.hien(chu("Tử có nhiều căn: tách thành từng nhóm,\nrồi nhân liên hợp cho nhóm cần thiết.", 32)
                      .shift(DOWN * 0.6), 0.25)
