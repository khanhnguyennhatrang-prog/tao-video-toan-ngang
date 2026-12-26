"""Câu 20: độ lớn hợp lực của ba lực không đồng phẳng (đáp số 124 N).

Khung hình theo loi_doc_cau20_hop_luc.md. Mốc trong đoạn tính theo vị trí chữ trong lời đọc;
chưa có giong_cau20/moc.json thì thời lượng ước lượng theo số ký tự.
"""

import json
import os
import re
from contextlib import contextmanager

import numpy as np
from manim import *

from logo_thay import gan_logo, gan_tieu_de

FONT = "DejaVu Sans"
GIONG = "giong_cau20"
DOAN = re.split(r"\n\s*\n", open("loi_doc_cau20_hop_luc.md", encoding="utf-8").read().strip())


def build_moc():
    if os.path.exists(f"{GIONG}/moc.json"):
        return json.load(open(f"{GIONG}/moc.json", encoding="utf-8"))
    return [{"dai": round(len(d) / 15, 2)} for d in DOAN]


MOC = build_moc()
M1, M2, M3, MF = BLUE, TEAL, ORANGE, RED


def chu(s, size=28, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color)


def ct(*s, size=40, color=WHITE):
    return MathTex(*s, font_size=size, color=color)


def dong(*s, size=28, color=WHITE, buff=0.22):
    return VGroup(*[chu(x, size, color) for x in s]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def khung(m, color=YELLOW):
    return SurroundingRectangle(m, color=color, buff=0.2, corner_radius=0.1)


def hinh_luc(k=0.052):
    """Hình hộp dựng trên ba lực, đúng số đo; chiếu xiên (x: phân giác của F1, F2)."""
    g = np.radians(40)
    phi = np.arccos(0.5 / np.cos(g))
    v1 = 50 * np.array([np.cos(g), -np.sin(g), 0])
    v2 = 50 * np.array([np.cos(g), np.sin(g), 0])
    v3 = 60 * np.array([np.cos(phi), 0, np.sin(phi)])

    def P(v):
        return k * np.array([v[0] + 0.55 * v[1], 0.5 * v[1] + v[2], 0])

    O = P(0 * v1)
    canh = [(v1, v1 + v2), (v2, v1 + v2), (v3, v3 + v1), (v3, v3 + v2),
            (v3 + v1, v1 + v2 + v3), (v3 + v2, v1 + v2 + v3),
            (v1, v1 + v3), (v2, v2 + v3), (v1 + v2, v1 + v2 + v3)]
    hop = VGroup(*[DashedLine(P(a), P(b), color=GREY, stroke_width=2) for a, b in canh])

    def mui(v, mau):
        return Arrow(O, P(v), buff=0, color=mau, stroke_width=5,
                     max_tip_length_to_length_ratio=0.1)

    def cung(a, b, r, ten, day):
        a, b = a / np.linalg.norm(a), b / np.linalg.norm(b)
        diem = []
        for t in np.linspace(0, 1, 20):
            u = (1 - t) * a + t * b
            diem.append(P(r * u / np.linalg.norm(u)))
        d = VMobject(color=YELLOW, stroke_width=3).set_points_as_corners(diem)
        return VGroup(d, ct(ten, size=24, color=YELLOW).move_to(P(day)))

    f = [mui(v1, M1), mui(v2, M2), mui(v3, M3)]
    nhan = [ct(r"\vec F_1", size=34, color=M1).next_to(P(v1), DOWN, buff=0.1),
            ct(r"\vec F_2", size=34, color=M2).next_to(P(v2), DR, buff=0.05),
            ct(r"\vec F_3", size=34, color=M3).next_to(P(v3), UP, buff=0.1)]
    f12 = VGroup(mui(v1 + v2, PURPLE),
                 ct(r"\vec F_{12}", size=34, color=PURPLE).next_to(P(v1 + v2), DR, buff=0.05))
    tong = VGroup(mui(v1 + v2 + v3, MF),
                  ct(r"\vec F", size=38, color=MF).next_to(P(v1 + v2 + v3), UR, buff=0.05))
    goc = VGroup(cung(v1, v2, 22, r"80^\circ", np.array([31, 0, 0])),
                 cung(v1, v3, 17, r"60^\circ", np.array([17, 0, 11.3])),
                 cung(v2, v3, 26, r"60^\circ", np.array([28, 13, 15])))
    O_ = VGroup(Dot(O, radius=0.06), ct("O", size=28).next_to(O, LEFT, buff=0.1))
    nhom = VGroup(hop, VGroup(*f, *nhan), goc, f12, tong, O_)
    return nhom, hop, VGroup(*f, *nhan), goc, f12, tong, O_


class Cau20(Scene):
    def setup(self):
        self.khung = []
        self.logo = gan_logo(self)
        self.de_tieu = gan_tieu_de(self)

    @contextmanager
    def doan(self, so, nghi=0.6):
        self.so, self.tt, self.t0 = so, MOC[so - 1], self.time
        wav = f"{GIONG}/{so:02d}.wav"
        if os.path.exists(wav):
            self.add_sound(wav)
        yield
        self.cho_toi(self.tt["dai"] + nghi)
        self.khung.append(round(self.time, 2))
        with open("khung_cau20.json", "w") as f:
            json.dump(self.khung, f)

    def cho_toi(self, giay):
        con = self.t0 + giay - self.time
        if con > 1 / config.frame_rate:
            self.wait(con)

    def hien(self, m, tai=None, t=0.6):
        """Hiện `m` khi giọng đọc tới cụm chữ `tai` của đoạn."""
        if tai is not None:
            van = DOAN[self.so - 1]
            self.cho_toi(van.index(tai) / len(van) * self.tt["dai"])
        self.play(FadeIn(m, shift=UP * 0.15), run_time=t)

    def xoa(self):
        bo = [m for m in self.mobjects if m is not self.logo and m is not self.de_tieu]
        if bo:
            self.play(*[FadeOut(m) for m in bo], run_time=0.5)

    def tieu_muc(self, s):
        m = chu(s, 32, YELLOW).to_corner(UL, buff=0.45)
        self.hien(m, t=0.4)
        return m

    def construct(self):
        # 1. Đề bài và gợi ý
        with self.doan(1, nghi=2):
            cau = chu("Câu 20", 34, YELLOW).to_corner(UL, buff=0.45)
            de = dong("Có ba lực cùng tác động vào một chất điểm.",
                      "Hai trong ba lực này tạo với nhau một góc 80°",
                      "và có độ lớn đều bằng 50 N, lực còn lại cùng tạo",
                      "với hai lực kia một góc 60° và có độ lớn bằng 60 N.",
                      "Độ lớn của hợp lực của ba lực trên đạt bao nhiêu",
                      "Niutơn? (làm tròn đến hàng đơn vị).", size=29)
            de.next_to(cau, DOWN, buff=0.35).to_edge(LEFT, buff=0.6)
            self.add(cau)
            self.hien(de)
            g = VGroup(chu("Gợi ý: hợp lực là tổng của ba vectơ.", 28, GREEN),
                       chu("Muốn tìm độ dài của một tổng, hãy bình phương nó", 28, GREEN),
                       chu("để làm xuất hiện các tích vô hướng.", 28, GREEN)
                       ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.9)
            self.hien(VGroup(g, khung(g, GREEN)), "Gợi ý")
        self.xoa()

        # 2. Đặt tên và dựng hình
        with self.doan(2):
            self.tieu_muc("Lời giải")
            ten = VGroup(ct(r"|\vec F_1| = |\vec F_2| = 50\text{ N}"),
                         ct(r"(\vec F_1, \vec F_2) = 80^\circ"),
                         ct(r"|\vec F_3| = 60\text{ N}"),
                         ct(r"(\vec F_3, \vec F_1) = (\vec F_3, \vec F_2) = 60^\circ", size=36),
                         ct(r"\vec F = \vec F_1 + \vec F_2 + \vec F_3", color=MF)
                         ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_edge(LEFT, buff=0.5)
            nhom, hop, luc, goc, f12, tong, o = hinh_luc()
            nhom.move_to([3.2, -0.7, 0])
            self.hien(VGroup(luc, o))
            self.hien(VGroup(*ten[:2]), "tám mươi độ")
            self.hien(VGroup(*ten[2:4], goc), "lực còn lại")
            self.hien(ten[4], "hợp lực là F")
            self.hien(hop, "Ba lực này")
            self.hien(tong, "đường chéo")
        self.xoa()

        # 3 - 5. Cách 1
        with self.doan(3):
            self.tieu_muc("Cách 1: Bình phương vô hướng")
            a = ct(r"|\vec F|^2 = (\vec F_1 + \vec F_2 + \vec F_3)^2", size=44).move_to(UP * 1.5)
            b = ct(r"= F_1^2 + F_2^2 + F_3^2", r"+ 2\left(\vec F_1\cdot\vec F_2 + "
                   r"\vec F_1\cdot\vec F_3 + \vec F_2\cdot\vec F_3\right)", size=40).move_to(UP * 0.3)
            self.hien(a)
            self.hien(b[0], "tổng bình phương")
            self.hien(b[1], "cộng hai lần")
        with self.doan(4):
            c = ct(r"F_1^2 + F_2^2 + F_3^2 = 50^2 + 50^2 + 60^2 = 8600", size=36)
            d = ct(r"\vec F_1\cdot\vec F_2 = 50\cdot 50\cdot\cos 80^\circ \approx 434{,}12", size=36)
            e = ct(r"\vec F_1\cdot\vec F_3 = \vec F_2\cdot\vec F_3 = "
                   r"50\cdot 60\cdot\cos 60^\circ = 1500", size=36)
            VGroup(c, d, e).arrange(DOWN, buff=0.4).move_to(DOWN * 1.8)
            self.hien(c)
            self.hien(d, "Tích vô hướng")
            self.hien(e, "Mỗi tích")
        self.play(FadeOut(c), FadeOut(d), FadeOut(e), run_time=0.4)
        with self.doan(5):
            f = ct(r"|\vec F|^2 = 8600 + 2\,(434{,}12 + 1500 + 1500) \approx 15468{,}24", size=40)
            h = ct(r"|\vec F| \approx \sqrt{15468{,}24} \approx 124{,}37 \text{ (N)}",
                   size=46, color=YELLOW)
            VGroup(f, h).arrange(DOWN, buff=0.7).move_to(DOWN * 1.8)
            self.hien(f)
            self.hien(VGroup(h, khung(h)), "Lấy căn")
        self.xoa()

        # 6 - 7. Cách 2
        with self.doan(6):
            self.tieu_muc("Cách 2: Gộp hai lực bằng nhau")
            nhom, hop, luc, goc, f12, tong, o = hinh_luc(0.038)
            nhom.move_to([4.0, -1.0, 0])
            self.hien(VGroup(hop, luc, o))
            x = ct(r"\vec F_{12} = \vec F_1 + \vec F_2", color=PURPLE)
            y = ct(r"F_{12} = 2\cdot 50\cdot\cos 40^\circ")
            y2 = ct(r"= 100\cos 40^\circ \approx 76{,}60 \text{ (N)}")
            z = ct(r"\vec F_{12}\cdot\vec F_3 = \vec F_1\cdot\vec F_3 + \vec F_2\cdot\vec F_3", size=36)
            z2 = ct(r"= 1500 + 1500 = 3000", size=36)
            VGroup(x, y, y2, z, z2).arrange(DOWN, buff=0.35, aligned_edge=LEFT
                                            ).to_edge(LEFT, buff=0.5).shift(DOWN * 0.4)
            self.hien(VGroup(x, f12), "Hợp lực của")
            self.hien(VGroup(y, y2), "có độ lớn")
            self.hien(VGroup(z, z2), "Tích vô hướng")
        self.play(*[FadeOut(m) for m in (x, y, y2, z, z2)], run_time=0.4)
        with self.doan(7):
            p = ct(r"F^2 = F_{12}^2 + F_3^2 + 2\,\vec F_{12}\cdot\vec F_3", size=36)
            q = ct(r"\approx 76{,}60^2 + 60^2 + 6000", size=36)
            r = ct(r"F \approx 124{,}37 \text{ (N)}", size=46, color=YELLOW)
            VGroup(p, q, r).arrange(DOWN, buff=0.5, aligned_edge=LEFT
                                    ).to_edge(LEFT, buff=0.5).shift(DOWN * 0.4)
            self.hien(VGroup(p, tong))
            self.hien(q, "bằng bảy mươi")
            self.hien(VGroup(r, khung(r)), "Ta lại được")
        self.xoa()

        # 8. Đáp số
        with self.doan(8, nghi=1):
            m = ct(r"|\vec F| \approx 124 \text{ N}", size=90, color=YELLOW)
            self.hien(VGroup(chu("Đáp số", 40, GREEN).next_to(m, UP, buff=0.7), m, khung(m)))
        self.xoa()

        # 9. Bẫy và mẹo
        with self.doan(9):
            self.tieu_muc("Bẫy cần tránh và mẹo bấm máy")
            b1 = chu("1. Để máy tính sai đơn vị góc (phải chọn Độ).", 29)
            b2 = chu("2. Quên nhân 2 trước tổng các tích vô hướng.", 29)
            b3 = chu("3. Làm tròn nhầm 124,37 thành 125.", 29)
            VGroup(b1, b2, b3).arrange(DOWN, buff=0.35, aligned_edge=LEFT
                                       ).move_to(UP * 0.7).to_edge(LEFT, buff=0.8)
            meo = chu("Máy tính cầm tay: chọn Độ, bấm một dòng", 28, GREEN).move_to(DOWN * 1.2)
            bam = ct(r"\sqrt{50^2+50^2+60^2+2\,(2500\cos 80 + 6000\cos 60)} \approx 124{,}37",
                     size=40).move_to(DOWN * 2.2)
            self.hien(b1, "để máy tính")
            self.hien(b2, "quên nhân")
            self.hien(b3, "làm tròn nhầm")
            self.hien(meo, "Trên máy tính")
            self.hien(VGroup(bam, khung(bam)), "bấm cả")
        self.xoa()

        # 10. Câu hỏi mở
        with self.doan(10, nghi=5):
            h = chu("Câu hỏi cho bạn", 40, YELLOW).move_to(UP * 1.8)
            n = dong("Nếu ba lực đôi một vuông góc với nhau,",
                     "độ lớn vẫn là 50 N, 50 N và 60 N,",
                     "thì hợp lực bằng bao nhiêu?", size=34).move_to(DOWN * 0.1)
            self.hien(h)
            self.hien(n, "nếu cả ba")
            self.hien(chu("Viết đáp án của bạn dưới phần bình luận nhé!", 30, GREEN
                          ).move_to(DOWN * 2.3), "Hãy viết")
