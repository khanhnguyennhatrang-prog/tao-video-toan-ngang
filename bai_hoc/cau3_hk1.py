"""Câu 3 đề HK1 Toán 10 (THPT A Trần Hưng Đạo, Ninh Bình).

Khung hình theo loi_doc_cau3_hk1_toan10.md. Khi có giọng đọc, đặt giong_cau3_hk1/moc.json
(do cat_giong.py tạo); chưa có thì thời lượng ước lượng theo số ký tự.
"""

import json
import os
import re
from contextlib import contextmanager

import numpy as np
from manim import *

from logo_thay import gan_logo

FONT = "DejaVu Sans"
LOI_DOC = "loi_doc_cau3_hk1_toan10.md"
GIONG = "giong_cau3_hk1"
S = 0.028                      # 1 mét trên hồ = 0.028 đơn vị khung
GOC = np.array([-5.6, -2.2, 0])  # góc A của hồ


def build_moc():
    if os.path.exists(f"{GIONG}/moc.json"):
        return json.load(open(f"{GIONG}/moc.json", encoding="utf-8"))
    van = open(LOI_DOC, encoding="utf-8").read().strip()
    moc = []
    for doan in re.split(r"\n\s*\n", van):
        dai = len(doan) / 15  # khoảng 900 ký tự mỗi phút
        cau, vi_tri = [], 0
        for c in re.split(r"(?<=[.!?])\s+", doan):
            cau.append(round(vi_tri / len(doan) * dai, 2))
            vi_tri += len(c) + 1
        moc.append({"dai": round(dai, 2), "cau": cau})
    return moc


MOC = build_moc()


def P(x, y):
    """Tọa độ mét trên hồ (A = (0,0), B = (200,0), D = (0,180)) đổi sang khung."""
    return GOC + np.array([x * S, y * S, 0])


def chu(s, size=32, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color)


def ct(s, size=40, color=WHITE):
    return MathTex(s, font_size=size, color=color)


class Cau3HK1(Scene):
    def setup(self):
        self.khung = []
        self.logo = gan_logo(self)
        self.pan = None

    @contextmanager
    def doan(self, so, nghi=0.5):
        self.tt, self.t0 = MOC[so - 1], self.time
        wav = f"{GIONG}/{so:02d}.wav"
        if os.path.exists(wav):
            self.add_sound(wav)
        yield
        self.cho_toi(self.tt["dai"] + nghi)
        self.khung.append(round(self.time, 2))
        with open("khung_cau3_hk1.json", "w") as f:
            json.dump(self.khung, f)

    def cho_toi(self, giay):
        con = self.t0 + giay - self.time
        if con > 1 / config.frame_rate:
            self.wait(con)

    def cau(self, k):
        c = self.tt["cau"]
        self.cho_toi(c[k] if k < len(c) else self.tt["dai"] * 0.75)

    def hien(self, m, k=None, t=0.6):
        if k is not None:
            self.cau(k)
        self.play(FadeIn(m, shift=UP * 0.15), run_time=t)

    def xoa(self):
        bo = [m for m in self.mobjects if m is not self.logo]
        if bo:
            self.play(*[FadeOut(m) for m in bo], run_time=0.5)
        self.pan = None

    def panel(self, *muc, k=None):
        """Thay khối công thức/chữ bên phải bằng khối mới."""
        if k is not None:
            self.cau(k)
        nhom = VGroup(*muc).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if nhom.width > 5.9:
            nhom.scale_to_fit_width(5.9)
        nhom.move_to(RIGHT * 3.6 + UP * 0.2)
        anims = [FadeIn(nhom, shift=UP * 0.15)]
        if self.pan is not None:
            anims.insert(0, FadeOut(self.pan))
        self.play(*anims, run_time=0.7)
        self.pan = nhom

    def construct(self):
        # Hồ nước ABCD và các điểm
        ho = Polygon(P(0, 0), P(200, 0), P(200, 180), P(0, 180), color=BLUE)
        nhan_ho = VGroup(
            ct("A", 34).next_to(P(0, 0), DL, buff=0.12),
            ct("B", 34).next_to(P(200, 0), DR, buff=0.12),
            ct("C", 34).next_to(P(200, 180), UR, buff=0.12),
            ct("D", 34).next_to(P(0, 180), UL, buff=0.12),
            ct(r"200\ m", 28).next_to(ho.get_bottom(), DOWN, buff=0.12),
            ct(r"180\ m", 28).next_to(ho.get_left(), LEFT, buff=0.12),
        )
        m1 = Dot(P(20, 0), radius=0.09, color=YELLOW)
        lm1 = ct("M_1", 30, YELLOW).next_to(m1, DOWN, buff=0.1)

        t = ValueTracker(0)  # hoành độ của M4 trên CD

        def m4():
            return P(t.get_value(), 180)

        def m2():
            return (2 * P(20, 0) + m4()) / 3

        def m3():
            return (P(20, 0) + 2 * m4()) / 3

        chuoi = VGroup(
            always_redraw(lambda: Line(P(20, 0), m4(), color=YELLOW, stroke_width=4)),
            always_redraw(lambda: DashedLine(P(0, 180), m2(), color=GREEN)),
            always_redraw(lambda: Dot(m2(), radius=0.09, color=ORANGE)),
            always_redraw(lambda: Dot(m3(), radius=0.09, color=ORANGE)),
            always_redraw(lambda: Dot(m4(), radius=0.09, color=RED)),
            always_redraw(lambda: ct("M_2", 30, ORANGE).next_to(m2(), UP, buff=0.1)),
            always_redraw(lambda: ct("M_3", 30, ORANGE).next_to(m3(), UP, buff=0.1)),
            always_redraw(lambda: ct("M_4", 30, RED).next_to(m4(), UP, buff=0.1)),
        )

        # 1. Tiêu đề
        with self.doan(1):
            tieu = VGroup(
                chu("CÂU 3 - ĐỀ HỌC KỲ 1 - TOÁN 10", 40, GREEN),
                chu("THPT A Trần Hưng Đạo - Ninh Bình", 28, YELLOW),
            ).arrange(DOWN, buff=0.3).move_to(UP * 0.5 + LEFT * 0.7)
            self.hien(tieu)
        self.xoa()

        # 2. Tạm dừng
        with self.doan(2, nghi=4):
            self.hien(chu("Bạn hãy tạm dừng video, thử làm trước nhé!", 34, YELLOW))
        self.xoa()

        # 3. Đề bài: hồ nước
        with self.doan(3):
            self.hien(VGroup(ho, nhan_ho, chu("Hồ nước", 26, BLUE_B).move_to(P(100, 90))))

        # 4. Yêu cầu
        with self.doan(4, nghi=2):
            self.panel(
                chu("Tìm giá trị nhỏ nhất của", 28),
                ct(r"S = DM_2^2 + M_1M_4^2", 42),
                chu("(nghìn m², làm tròn đến hàng phần mười)", 24),
            )

        # 5. Hệ tọa độ, cột M1
        with self.doan(5):
            self.play(FadeIn(m1), FadeIn(lm1), run_time=0.6)
            self.panel(
                ct(r"A(0;0),\ B(200;0)", 34),
                ct(r"C(200;180),\ D(0;180)", 34),
                ct(r"M_1(20;0)", 34, YELLOW),
                chu("Cột M1 cách A hai mươi mét", 26),
            )

        # 6. Cột M4 chạy trên CD, các cột còn lại chia đều
        with self.doan(6):
            self.add(chuoi)
            self.play(t.animate.set_value(14), run_time=2.5)
            self.panel(
                chu("Cột M4 chạy trên CD", 28),
                chu("Bốn cột cách đều nhau, nằm thẳng hàng", 26),
            )

        # 7. Vị trí M2
        with self.doan(7):
            self.panel(
                ct(r"M_2\left(\frac{40+t}{3},\ 60\right)", 36),
                chu("M2 nằm một phần ba đoạn từ M1 đến M4", 24),
            )

        # 8. Bình phương DM2
        with self.doan(8):
            self.panel(ct(r"DM_2^2=\frac{(40+t)^2}{9}+14400", 36))

        # 9. Bình phương M1M4
        with self.doan(9):
            self.panel(ct(r"M_1M_4^2=(t-20)^2+32400", 36))

        # 10. Hàm S(t)
        with self.doan(10):
            self.panel(ct(r"S(t)=\frac{(t+40)^2}{9}+(t-20)^2+46800", 34))

        # 11. Đạo hàm bằng 0
        with self.doan(11):
            self.panel(
                ct(r"S'(t)=\frac{2(t+40)}{9}+2(t-20)=0", 34),
                ct(r"\Rightarrow t=14", 38, YELLOW),
            )

        # 12. Thử hai đầu mút
        with self.doan(12):
            self.panel(
                ct(r"S(0)\approx 47378", 34),
                ct(r"S(200)=85600", 34),
                chu("Hai đầu mút lớn hơn", 26),
            )

        # 13. Thay t = 14
        with self.doan(13):
            self.panel(
                ct(r"S(14)=\frac{54^2}{9}+6^2+46800", 34),
                ct(r"=324+36+46800=47160\ \text{m}^2", 34),
            )

        # 14. Đáp số
        with self.doan(14):
            self.panel(
                ct(r"S_{\min}=47.16\ \text{(nghìn m}^2\text{)}", 34),
                chu("Đáp số: 47,2 nghìn m²", 36, YELLOW),
            )

        # 15. Vị trí M4
        with self.doan(15):
            self.panel(chu("Cột M4 cách D mười bốn mét", 30))

        # 16. Kết thúc
        with self.doan(16, nghi=3):
            self.xoa()
            self.hien(VGroup(
                chu("Cảm ơn các bạn đã xem video.", 34),
                chu("Hãy cho 1 like và theo dõi kênh Thầy Khánh Nguyên", 28),
                chu("để nhận được các video bổ ích.", 28),
            ).arrange(DOWN, buff=0.3))
