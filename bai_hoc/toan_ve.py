"""Vẽ phân số (tử trên mẫu) và dấu căn có gạch ngang trong đoạn chữ của khung_ppt, không cần LaTeX.

Cú pháp: ⟨tử¦mẫu⟩ là phân số, √⟨biểu thức⟩ là căn. Cả hai lồng nhau được và đặt được trong {g:...}.
"""

import re

from manim import BOLD, NORMAL, Line, VGroup, VMobject

from khung_ppt import FONT, MUC, TO, D, Text, rong_px

_DO = {}


def _so_do(co):
    """(cao chữ hoa, độ cao trục phân số, độ thấp chân chữ) tính bằng px ở cỡ co."""
    if not _DO:
        t = Text("H−p", font=FONT, font_size=96)
        chan = t[0].get_bottom()[1]
        _DO.update(hoa=t[0].height * 90 / 96, truc=(t[1].get_center()[1] - chan) * 90 / 96,
                   duoi=(chan - t[2].get_bottom()[1]) * 90 / 96)
    return _DO["hoa"] * co, _DO["truc"] * co, _DO["duoi"] * co


class Hop:
    """Một mảnh đã vẽ: gốc ở (0, 0) trên đường chân chữ; len_ / xuong tính bằng px."""

    def __init__(self, hinh, rong, len_, xuong):
        self.hinh, self.rong, self.len_, self.xuong = hinh, rong, len_, xuong

    def doi(self, dx, dy):
        """Dời sang phải dx px, lên trên dy px."""
        self.hinh.shift([D(dx), D(dy), 0])
        return self


def _chu(s, co, mau, dam):
    hoa, _, duoi = _so_do(co)
    t = Text("H" + s, font=FONT, font_size=96, color=mau, weight=BOLD if dam else NORMAL).scale(co / 96)
    moc = t[0]
    lui = rong_px("H", co, dam)
    than = VGroup(*t[1:])
    than.shift([-moc.get_left()[0] - D(lui), -moc.get_bottom()[1], 0])
    return Hop(than, rong_px(s, co, dam), hoa * 1.05, duoi)


def _noi(cac):
    g, x = VGroup(), 0
    for h in cac:
        g.add(h.doi(x, 0).hinh)
        x += h.rong
    return Hop(g, x, max(h.len_ for h in cac), max(h.xuong for h in cac))


def _net(cac_diem, mau, dam):
    v = VMobject(color=mau, stroke_width=2.4 if dam else 1.8, fill_opacity=0)
    return v.set_points_as_corners([[D(x), D(y), 0] for x, y in cac_diem])


def _phan_so(tu, mau_so, co, mau, dam):
    hoa, truc, _ = _so_do(co)
    ho, le = hoa * 0.28, hoa * 0.18
    rong = max(tu.rong, mau_so.rong) + 2 * le
    y_tu = truc + ho + tu.xuong
    y_mau = truc - ho - mau_so.len_
    tu.doi((rong - tu.rong) / 2, y_tu)
    mau_so.doi((rong - mau_so.rong) / 2, y_mau)
    gach = _net([(0, truc), (rong, truc)], mau, dam)
    le_ngoai = hoa * 0.1
    g = VGroup(tu.hinh, mau_so.hinh, gach).shift([D(le_ngoai), 0, 0])
    return Hop(g, rong + 2 * le_ngoai, y_tu + tu.len_, mau_so.xuong - y_mau)


def _can(trong, co, mau, dam):
    hoa, truc, _ = _so_do(co)
    moc = hoa * 0.85
    dinh = trong.len_ + hoa * 0.22
    day = -max(trong.xuong * 0.6, hoa * 0.05)
    net = _net([(0, truc * 0.9), (moc * 0.2, truc * 1.1), (moc * 0.55, day), (moc * 0.95, dinh),
                (moc + trong.rong + hoa * 0.2, dinh)], mau, dam)
    trong.doi(moc + hoa * 0.08, 0)
    return Hop(VGroup(net, trong.hinh), moc + trong.rong + hoa * 0.3, dinh + 2, max(trong.xuong, -day))


def _cap(s, i):
    """Vị trí dấu ⟩ khớp với ⟨ ở s[i], và vị trí ¦ ngăn tử với mẫu (nếu có)."""
    sau, ngan = 0, None
    for j in range(i, len(s)):
        if s[j] == "⟨":
            sau += 1
        elif s[j] == "⟩":
            sau -= 1
            if not sau:
                return j, ngan
        elif s[j] == "¦" and sau == 1:
            ngan = j
    raise ValueError(f"Thiếu ⟩ trong: {s}")


def _dong_bieu_thuc(s, co, mau, dam):
    """Một biểu thức liền (không xuống dòng)."""
    cac, i, chu_ = [], 0, ""
    while i < len(s):
        can = s.startswith("√⟨", i)
        if can or s[i] == "⟨":
            if chu_:
                cac.append(_chu(chu_, co, mau, dam))
                chu_ = ""
            mo = i + 1 if can else i
            dong, ngan = _cap(s, mo)
            if can:
                trong = s[mo + 1:dong] if ngan is None else s[mo:dong + 1]
                cac.append(_can(_dong_bieu_thuc(trong, co, mau, dam), co, mau, dam))
            else:
                cac.append(_phan_so(_dong_bieu_thuc(s[mo + 1:ngan], co, mau, dam),
                                    _dong_bieu_thuc(s[ngan + 1:dong], co, mau, dam), co, mau, dam))
            i = dong + 1
        else:
            chu_ += s[i]
            i += 1
    if chu_:
        cac.append(_chu(chu_, co, mau, dam))
    return _noi(cac)


def _tach_tu(s):
    """Tách theo dấu cách, không tách bên trong ⟨ ⟩."""
    tu, sau, hien = [], 0, ""
    for c in s:
        sau += (c == "⟨") - (c == "⟩")
        if c == " " and not sau:
            if hien:
                tu.append(hien)
            hien = ""
        else:
            hien += c
    return tu + ([hien] if hien else [])


def _cac_tu(doan, co, mau, dam):
    """[[mảnh của một từ]] -> mỗi từ là một Hop."""
    tu, hien = [], []
    for phan in re.split(r"(\{\w:[^{}]*\})", doan):
        m = re.fullmatch(r"\{(\w):(.*)\}", phan)
        mau_, chu_, d = (TO[m[1]], m[2], True) if m else (mau, phan, dam)
        if not chu_:
            continue
        cac = _tach_tu(chu_)
        if chu_.startswith(" ") and hien:
            tu.append(hien)
            hien = []
        for k, w in enumerate(cac):
            if k and hien:
                tu.append(hien)
                hien = []
            hien.append((w, mau_, d))
        if chu_.endswith(" ") and hien:
            tu.append(hien)
            hien = []
    if hien:
        tu.append(hien)
    return [_noi([_dong_bieu_thuc(w, co, m_, d) for w, m_, d in t]) for t in tu]


def khoi_toan(s, co, rong, mau=MUC, dam=False, giua=False):
    """Như khung_ppt.khoi nhưng có phân số và căn."""
    nhom, y = VGroup(), 0
    cach = rong_px(" ", co, dam)
    for doan in s.split("\n"):
        dong, x = [[]], 0
        for h in _cac_tu(doan, co, mau, dam):
            if dong[-1] and x + cach + h.rong > rong:
                dong.append([])
                x = 0
            x += (cach if dong[-1] else 0) + h.rong
            dong[-1].append(h)
        for cac in dong:
            tren = max([h.len_ - co * 0.95 for h in cac] + [0])
            duoi = max([h.xuong - co * 0.35 for h in cac] + [0])
            g, x = VGroup(), 0
            for h in cac:
                g.add(h.doi(x, 0).hinh)
                x += h.rong + cach
            g.shift([D(rong / 2 - (x - cach) / 2) if giua else 0, -D(y + tren + co), 0])
            nhom.add(g)
            y += co * 1.5 + tren + duoi
    nhom.cao = y + co * 0.15
    return nhom
