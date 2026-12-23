"""Đạo hàm theo kiểu Socrates, có giọng đọc (thư mục giong/). Không cần LaTeX.

Xem nhanh:  manim -ql dao_ham_socrates_giong.py DaoHam
Bản đẹp:    manim -qh dao_ham_socrates_giong.py DaoHam
"""

from manim import *

FONT = "DejaVu Sans"


def chu(s, size=32, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8)


class DaoHam(Scene):
    def noi(self, so, dai):
        """Phát đoạn giọng đọc số `so`, dài `dai` giây."""
        self.bat_dau, self.dai = self.time, dai
        self.add_sound(f"giong/{so:02d}.wav")

    def den(self, giay):
        """Chờ tới giây thứ `giay` tính từ đầu đoạn giọng đọc."""
        con = self.bat_dau + giay - self.time
        if con > 1 / config.frame_rate:
            self.wait(con)

    def het(self, them=0.6):
        self.den(self.dai + them)

    def hien(self, so, dai, dong, moc, them=0.6):
        """Mỗi dòng chữ hiện đúng lúc câu tương ứng được đọc."""
        nhom = VGroup(*dong).arrange(DOWN, buff=0.5)
        self.noi(so, dai)
        for d, t in zip(nhom, moc):
            self.den(t)
            self.play(FadeIn(d, shift=UP * 0.2), run_time=0.6)
        self.het(them)
        self.play(FadeOut(nhom), run_time=0.5)

    def construct(self):
        self.hien(1, 6.9, [
            chu("Bạn chạy xe máy 60 km trong 2 giờ."),
            chu("Bạn chạy nhanh bao nhiêu?", color=YELLOW),
            chu("30 km/h?"),
        ], [0, 3.2, 5.05])
        self.hien(2, 4.55, [
            chu("Kim đồng hồ có luôn chỉ đúng 30 không?", color=YELLOW),
            chu("Lúc dừng đèn đỏ thì sao?"),
        ], [0, 3.05])
        self.hien(3, 7.35, [
            chu("Tốc độ = quãng đường : thời gian"),
            chu("Trong một khoảnh khắc: 0 : 0 ?", color=RED),
            chu("Làm sao thoát khỏi chỗ bí này?", color=YELLOW),
        ], [0, 2.4, 5.4])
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
        self.noi(4, 3.75)
        self.play(Write(tieu_de))
        self.play(Create(truc), FadeIn(nhan))
        self.play(Create(duong), run_time=1.5)
        self.het()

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
        self.noi(5, 10.05)
        self.play(FadeIn(a, b), Create(day), FadeIn(hoi))
        self.den(2.3)
        self.play(h.animate.set_value(1), run_time=2)

        bang = VGroup(
            chu("3 → 4       : 7 m/s", 28),
            chu("3 → 3,1     : ? m/s", 28),
            chu("3 → 3,01    : ? m/s", 28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(hoi, DOWN, buff=0.6)
        self.play(FadeIn(bang))
        self.den(9.0)
        doan = chu("Bạn tính thử đi!", 28, YELLOW).next_to(bang, DOWN, buff=0.6)
        self.play(FadeIn(doan))
        self.het(4)
        self.play(FadeOut(doan))

        for i, (gia_tri, dong) in enumerate(
            [(0.1, "3 → 3,1     : 6,1 m/s"), (0.01, "3 → 3,01    : 6,01 m/s")], start=1
        ):
            self.noi(5 + i, [2.4, 3.15][i - 1])
            moi = chu(dong, 28).move_to(bang[i], aligned_edge=LEFT)
            self.play(h.animate.set_value(gia_tri), run_time=1.5)
            self.play(Transform(bang[i], moi))
            self.het()

        ket = chu("Các số tiến về đâu?", 30, YELLOW).next_to(bang, DOWN, buff=0.6)
        self.noi(8, 3.0)
        self.play(FadeIn(ket))
        self.het(3)
        self.noi(9, 2.2)
        self.play(h.animate.set_value(0.001), run_time=1)
        dap = chu("Tiến về 6 m/s", 34, GREEN).move_to(ket)
        self.play(ReplacementTransform(ket, dap))
        self.het()
        self.play(*[FadeOut(m) for m in self.mobjects])

        self.hien(10, 5.25, [
            chu("Con số mà tốc độ trung bình tiến về"),
            chu("khi khoảng thời gian nhỏ dần đến 0"),
            chu("gọi là ĐẠO HÀM.", 44, GREEN),
        ], [0, 2.1, 4.0])
        self.hien(11, 3.0, [
            chu("Vậy tại giây thứ 5 thì đạo hàm bằng bao nhiêu?", color=YELLOW),
        ], [0], them=3)
