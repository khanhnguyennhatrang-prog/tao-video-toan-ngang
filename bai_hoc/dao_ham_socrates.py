"""Đạo hàm theo kiểu Socrates. Không cần LaTeX.

Xem nhanh:  manim -ql dao_ham_socrates.py DaoHam
Bản đẹp:    manim -qh dao_ham_socrates.py DaoHam
"""

from manim import *

FONT = "DejaVu Sans"


def chu(s, size=32, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8)


class DaoHam(Scene):
    def hien(self, *dong, cho=3):
        """Hiện các dòng chữ ở giữa màn hình, chờ, rồi xoá."""
        nhom = VGroup(*dong).arrange(DOWN, buff=0.5)
        for d in nhom:
            self.play(FadeIn(d, shift=UP * 0.2), run_time=0.8)
            self.wait(1)
        self.wait(cho)
        self.play(FadeOut(nhom))

    def construct(self):
        self.hien(
            chu("Bạn chạy xe máy 60 km trong 2 giờ."),
            chu("Bạn chạy nhanh bao nhiêu?", color=YELLOW),
            chu("30 km/h?"),
        )
        self.hien(
            chu("Kim đồng hồ có luôn chỉ đúng 30 không?", color=YELLOW),
            chu("Lúc dừng đèn đỏ thì sao?"),
        )
        self.hien(
            chu("Tốc độ = quãng đường : thời gian"),
            chu("Trong một khoảnh khắc: 0 : 0 ?", color=RED),
            chu("Làm sao thoát khỏi chỗ bí này?", color=YELLOW),
        )

        # Đồ thị s = t²
        tieu_de = chu("Giả sử sau t giây, quãng đường là s = t²", 30).to_edge(UP)
        truc = Axes(
            x_range=[0, 5, 1], y_range=[0, 25, 5],
            x_length=6, y_length=5, tips=False,
        ).to_edge(LEFT, buff=0.9).shift(DOWN * 0.4)
        nhan = VGroup(
            *[chu(str(t), 20).next_to(truc.c2p(t, 0), DOWN, buff=0.15) for t in range(1, 6)],
            *[chu(str(s), 20).next_to(truc.c2p(0, s), LEFT, buff=0.15) for s in range(5, 26, 5)],
            chu("t (giây)", 22).next_to(truc.x_axis, RIGHT, buff=0.15),
            chu("s (m)", 22).next_to(truc.y_axis, UP, buff=0.15),
        )
        duong = truc.plot(lambda t: t**2, x_range=[0, 5], color=BLUE)
        self.play(Write(tieu_de))
        self.play(Create(truc), FadeIn(nhan))
        self.play(Create(duong), run_time=2)

        # Cát tuyến từ giây 3 đến giây 3 + h
        h = ValueTracker(1.5)

        def cat_tuyen():
            k = 6 + h.get_value()  # hệ số góc: ((3+h)² - 9) / h
            return truc.plot(lambda t: 9 + k * (t - 3), x_range=[2, 4.8], color=YELLOW)

        a = Dot(truc.c2p(3, 9), color=RED)
        b = always_redraw(
            lambda: Dot(truc.c2p(3 + h.get_value(), (3 + h.get_value()) ** 2), color=YELLOW)
        )
        day = always_redraw(cat_tuyen)
        hoi = chu("Đo quanh giây thứ 3\nbằng một quãng ngắn", 26).to_edge(RIGHT, buff=0.6).shift(UP * 1.6)
        self.play(FadeIn(a, b), Create(day), FadeIn(hoi))
        self.wait(2)
        self.play(h.animate.set_value(1), run_time=2)

        bang = VGroup(
            chu("3 → 4       : 7 m/s", 28),
            chu("3 → 3,1     : ? m/s", 28),
            chu("3 → 3,01    : ? m/s", 28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(hoi, DOWN, buff=0.6)
        self.play(FadeIn(bang))
        doan = chu("Bạn tính thử đi!", 28, YELLOW).next_to(bang, DOWN, buff=0.6)
        self.play(FadeIn(doan))
        self.wait(5)
        self.play(FadeOut(doan))

        for i, (gia_tri, dong) in enumerate(
            [(0.1, "3 → 3,1     : 6,1 m/s"), (0.01, "3 → 3,01    : 6,01 m/s")], start=1
        ):
            moi = chu(dong, 28).move_to(bang[i], aligned_edge=LEFT)
            self.play(h.animate.set_value(gia_tri), run_time=3)
            self.play(Transform(bang[i], moi))
            self.wait(1)

        ket = chu("Các số tiến về đâu?", 30, YELLOW).next_to(bang, DOWN, buff=0.6)
        self.play(FadeIn(ket))
        self.wait(4)
        self.play(h.animate.set_value(0.001), run_time=2)
        dap = chu("Tiến về 6 m/s", 34, GREEN).move_to(ket)
        self.play(ReplacementTransform(ket, dap))
        self.wait(3)
        self.play(*[FadeOut(m) for m in self.mobjects])

        self.hien(
            chu("Con số mà tốc độ trung bình tiến về"),
            chu("khi khoảng thời gian nhỏ dần đến 0"),
            chu("gọi là ĐẠO HÀM.", 44, GREEN),
        )
        self.hien(
            chu("Vậy tại giây thứ 5 thì đạo hàm bằng bao nhiêu?", color=YELLOW),
            cho=4,
        )
