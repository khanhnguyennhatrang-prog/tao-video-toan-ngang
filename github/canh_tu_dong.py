"""Cảnh chung cho video tạo từ tệp trong dau_vao/. Dữ liệu do video_tu_tep.py chuẩn bị."""

import json
import os
import textwrap
from pathlib import Path

from manim import *

FONT = "DejaVu Sans"
THU_MUC = Path(os.environ["THU_MUC_DUNG"]).resolve()


def chu(s, size=28, color=WHITE, rong=58):
    return Text(textwrap.fill(s, rong), font=FONT, font_size=size, color=color, line_spacing=0.8)


def vua(m, rong=12.6, cao=None):
    if m.width > rong:
        m.scale_to_fit_width(rong)
    if cao and m.height > cao:
        m.scale_to_fit_height(cao)
    return m


class TuDong(Scene):
    def construct(self):
        bai = json.loads((THU_MUC / "bai.json").read_text(encoding="utf-8"))
        moc = json.loads((THU_MUC / "giong" / "moc.json").read_text())
        dau = vua(chu(bai["tieu_de"], 32, YELLOW)).to_edge(UP, buff=0.4)
        if bai["tieu_de"]:
            self.add(dau)
        for so, (doan, tt) in enumerate(zip(bai["doan"], moc), 1):
            t0 = self.time
            self.add_sound(str(THU_MUC / "giong" / f"{so:02d}.wav"))
            nghi = doan.get("nghi", 0.5)  # giây im lặng sau đoạn
            if doan["hien"][0][0] == "anh":
                self.hien_anh([s for _, s in doan["hien"]], tt["dai"], t0, bool(bai["tieu_de"]), nghi)
                continue
            dong = [vua(MathTex(s, font_size=44) if loai == "ct" else chu(s)) for loai, s in doan["hien"]]
            nhom = VGroup(*dong).arrange(DOWN, buff=0.45)
            vua(nhom, cao=5.8).move_to(DOWN * 0.5)
            for i, m in enumerate(dong):
                # các dòng hiện dần trong 75% đầu của đoạn đọc
                cho = t0 + tt["dai"] * 0.75 * i / len(dong) - self.time
                if cho > 1 / config.frame_rate:
                    self.wait(cho)
                self.play(FadeIn(m, shift=UP * 0.2), run_time=0.6)
            con = t0 + tt["dai"] + nghi - self.time
            if con > 1 / config.frame_rate:
                self.wait(con)
            self.play(FadeOut(nhom), run_time=0.4)

    def hien_anh(self, tep, dai, t0, co_dau, nghi):
        """Hiện lần lượt các trang ảnh, chia đều thời gian đoạn đọc."""
        for i, t in enumerate(tep):
            anh = ImageMobject(t)
            cao, rong = (6.4, 12.8) if co_dau else (config.frame_height, config.frame_width)
            anh.scale(min(cao / anh.height, rong / anh.width))
            if co_dau:
                anh.move_to(DOWN * 0.4)
            het = t0 + (dai + 0.5) * (i + 1) / len(tep)
            if i == len(tep) - 1:  # phần nghỉ thêm dồn vào trang cuối
                het += nghi - 0.5
            # trang dọc dài: phóng theo bề ngang rồi cuộn từ trên xuống
            cuon = not co_dau and anh.height > anh.width * 0.8
            if cuon:
                anh.scale(10 / anh.width).to_edge(UP, buff=0)
            self.add(anh)
            con = het - self.time
            if cuon and anh.height > config.frame_height and con > 3:
                self.wait(1.5)
                self.play(anh.animate.to_edge(DOWN, buff=0), run_time=con - 3, rate_func=linear)
                con = het - self.time
            if con > 1 / config.frame_rate:
                self.wait(con)
            self.remove(anh)
