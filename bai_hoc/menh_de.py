"""Bài 1 Mệnh đề (Toán 10 KNTT), khớp 30 đoạn giọng đọc trong giong_menh_de/ (loi_doc_menh_de_toan10.md)."""

import json
from contextlib import contextmanager

from manim import *

FONT = "DejaVu Sans"
THU_MUC = "giong_menh_de"
MOC = json.load(open(f"{THU_MUC}/moc.json"))


def chu(s, size=30, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8)


def ct(s, size=44, color=WHITE):
    return MathTex(s, font_size=size, color=color)


def anh(duong_dan, cao):
    """Hình lấy từ file PowerPoint, co theo chiều cao (đơn vị khung hình)."""
    m = ImageMobject(duong_dan).scale_to_fit_height(cao)
    if m.width > 12:
        m.scale_to_fit_width(12)
    return m


def khung(tieu, *dong, size=30):
    """Một tấm thẻ có tiêu đề và các dòng chữ bên dưới."""
    nhom = VGroup(chu(tieu, 40, BLUE), *[chu(d, size) for d in dong])
    nhom.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    return nhom.move_to(ORIGIN + DOWN * 0.2)


class MenhDe(Scene):
    def setup(self):
        self.khung_da_ghi = []
        # Logo góc phải trên, dưới logo là tên kênh (theo quy ước các video)
        logo = ImageMobject("logo/logo_thay_khanh.png").scale_to_fit_height(1.1)
        logo.to_corner(UR, buff=0.25)
        ten = chu("Thầy Khánh Nguyên", 20, WHITE).next_to(logo, DOWN, buff=0.1)
        self.logo = Group(logo, ten)
        self.add(self.logo)

    @contextmanager
    def doan(self, so, nghi=0.5):
        """Phát đoạn giọng `so`; hết khối lệnh thì chờ đọc xong rồi nghỉ `nghi` giây."""
        self.tt, self.t0 = MOC[so - 1], self.time
        self.add_sound(f"{THU_MUC}/{so:02d}.wav")
        yield
        self.cho_toi(self.tt["dai"] + nghi)
        self.khung_da_ghi.append(round(self.time, 2))
        with open("khung.json", "w") as f:
            json.dump(self.khung_da_ghi, f)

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

    def viet(self, m, k=None, t=1.2):
        if k is not None:
            self.cau(k)
        self.play(Write(m), run_time=t)

    def xoa(self):
        cac = [m for m in self.mobjects if m is not self.logo]
        if cac:
            self.play(*[FadeOut(m) for m in cac], run_time=0.5)

    def construct(self):
        with self.doan(1):
            self.viet(chu("BÀI 1. MỆNH ĐỀ", 60, GREEN))
        self.xoa()

        with self.doan(2):
            self.hien(anh("hinh_menh_de/an_khoa_con_vat.png", 6.5))
        self.xoa()

        with self.doan(3):
            self.hien(chu("Tạm dừng video và tự trả lời trước!", 34, YELLOW))
        self.xoa()

        with self.doan(4):
            self.hien(khung("Đáp án",
                            "Khoa: đúng",
                            "An: sai",
                            "Câu hỏi: không xác định được tính đúng sai"))
        self.xoa()

        with self.doan(5):
            self.hien(khung("Mệnh đề",
                            "Là khẳng định có tính đúng hoặc sai.",
                            "Câu không xác định được tính đúng sai thì không phải mệnh đề."))
        self.xoa()

        with self.doan(6):
            self.hien(khung("Quy tắc",
                            "Mỗi mệnh đề hoặc đúng, hoặc sai.",
                            "Không thể vừa đúng vừa sai."))
        self.xoa()

        with self.doan(7):
            self.hien(khung("Mệnh đề toán học",
                            "Là mệnh đề liên quan đến toán học."))
        self.xoa()

        with self.doan(8):
            self.hien(khung("Ví dụ",
                            "a) Trung Quốc là nước đông dân nhất thế giới",
                            "b) Bạn học trường nào?",
                            "c) Không được làm việc riêng",
                            "d) Tôi sẽ sút bóng trúng xà ngang"))
        self.xoa()

        with self.doan(9):
            self.hien(khung("Kết luận",
                            "a) là mệnh đề",
                            "b) là câu hỏi, c) là câu cầu khiến",
                            "d) chưa xác định được tính đúng sai"))
        self.xoa()

        with self.doan(10):
            self.hien(khung("Phủ định của P",
                            "Thêm 'không' hoặc 'không phải là' vào vị ngữ.",
                            "Nếu P đúng thì phủ định sai; P sai thì phủ định đúng."))
        self.xoa()

        with self.doan(11):
            self.hien(khung("Ví dụ 17",
                            'P: "17 là số chính phương" (sai)',
                            'Phủ định: "17 không phải là số chính phương" (đúng)'))
        self.xoa()

        with self.doan(12):
            self.hien(khung("Ví dụ hình hộp",
                            'Q: "Hình hộp không phải là hình lăng trụ" (sai)',
                            'Phủ định: "Hình hộp là hình lăng trụ" (đúng)'))
        self.xoa()

        with self.doan(13):
            self.hien(khung("Ví dụ 2022",
                            '"2022 chia hết cho 5" (sai)',
                            '"2022 không chia hết cho 5" (đúng)'))
        self.xoa()

        with self.doan(14):
            self.hien(VGroup(anh("hinh_menh_de/an_suy_nghi.png", 2.6),
                             anh("hinh_menh_de/mai_suy_nghi.png", 2.6)).arrange(RIGHT, buff=1.0).to_edge(UP, buff=0.9))
            self.hien(khung("Mọi số tự nhiên nhân với 1",
                            'Mệnh đề gốc: "Mọi số tự nhiên nhân với 1 đều bằng chính nó" (đúng)',
                            'Phủ định: "Có một số tự nhiên nhân với 1 không bằng chính nó" (sai)').scale(0.8).to_edge(DOWN, buff=0.4))
        self.xoa()

        with self.doan(15):
            self.hien(khung("Mệnh đề kéo theo P ⇒ Q",
                            'Nếu P thì Q.',
                            'Sai khi P đúng nhưng Q sai. Đúng trong các trường hợp còn lại.'))
        self.xoa()

        with self.doan(16):
            self.hien(anh("hinh_menh_de/tu_giac_noi_tiep.png", 3.4).to_edge(LEFT, buff=0.8))
            self.hien(chu("Tổng hai góc đối bằng 180 độ ⇒ tứ giác nội tiếp đường tròn (đúng)", 26).to_edge(RIGHT, buff=0.6))
        self.xoa()

        with self.doan(17):
            self.hien(khung("Định lí",
                            "P là giả thiết, Q là kết luận.",
                            "P là điều kiện đủ để có Q; Q là điều kiện cần để có P."))
        self.xoa()

        with self.doan(18):
            self.hien(khung("Ví dụ tam giác đều",
                            "Tam giác đều ⇒ tam giác cân (đúng)"))
        self.xoa()

        with self.doan(19):
            self.hien(khung("Mệnh đề đảo",
                            "Đổi vai trò P và Q: Q ⇒ P.",
                            "Mệnh đề đảo của một mệnh đề đúng không nhất thiết đúng."))
        self.xoa()

        with self.doan(20):
            self.hien(khung("Đảo của tam giác đều ⇒ cân",
                            "Tam giác cân ⇒ tam giác đều (sai)"))
        self.xoa()

        with self.doan(21):
            self.hien(khung("Ví dụ chữ số tận cùng",
                            "n có chữ số tận cùng là 5 ⇒ n chia hết cho 5 (đúng)",
                            "Đảo: n chia hết cho 5 ⇒ chữ số tận cùng là 5 (sai, ví dụ 10)"))
        self.xoa()

        with self.doan(22):
            self.hien(khung("Mệnh đề tương đương",
                            "P ⇔ Q: P nếu và chỉ nếu Q.",
                            "Đúng khi cả P ⇒ Q và Q ⇒ P đều đúng."))
        self.xoa()

        with self.doan(23):
            self.hien(khung("Ví dụ hình vuông",
                            "ABCD là hình vuông ⇔ ABCD là hình chữ nhật có hai đường chéo vuông góc (đúng)"))
        self.xoa()

        with self.doan(24):
            self.hien(khung("Ví dụ số chia hết cho 2",
                            "n chia hết cho 2 ⇔ chữ số tận cùng của n là số chẵn (đúng)"))
        self.xoa()

        with self.doan(25):
            self.hien(khung("Mệnh đề chứa biến",
                            '"x lớn hơn 5"',
                            "x = 7: đúng.   x = −7: sai."))
        self.xoa()

        with self.doan(26):
            self.hien(khung("Kí hiệu",
                            "∀: với mọi     ∃: tồn tại"))
        self.xoa()

        with self.doan(27):
            self.hien(khung("Ví dụ ∀ và ∃",
                            "∀x ∈ ℝ, x² ≥ 0 (đúng)",
                            "∃x ∈ ℚ, x² = 2 (sai)"))
        self.xoa()

        with self.doan(28):
            self.hien(khung("Phủ định của ∃",
                            "P: ∃x ∈ ℝ, x² + 1 = 0 (sai)",
                            "Phủ định: ∀x ∈ ℝ, x² + 1 ≠ 0 (đúng)"))
        self.xoa()

        with self.doan(29):
            self.hien(khung("Ý chính",
                            "Mệnh đề: khẳng định đúng hoặc sai.",
                            "Phủ định đổi tính đúng sai.",
                            "P ⇒ Q chỉ sai khi P đúng, Q sai.",
                            "Tương đương: cả hai chiều đều đúng."))
        self.xoa()

        with self.doan(30):
            self.hien(chu("Cảm ơn các bạn đã xem video.", 36))
            self.hien(chu("Hãy cho một like và theo dõi kênh Thầy Khánh Nguyên", 30, YELLOW), t=0.8)
        self.xoa()
