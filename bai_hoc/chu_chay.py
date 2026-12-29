"""Chữ trên slide hiện từng từ theo giọng đọc, từ đang đọc được tô vàng (thay cho ô phụ đề).

Lớp bài đặt `chu_chay = True`. Mốc từng từ lấy ở moc.json ("tu"); giọng không có mốc thì ước theo số ký tự.
"""

import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

from manim import DR, UL, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "github"))
from moc_tu import tach  # noqa: E402

NEN_DOC = "#FDE047"


def chuan(s):
    s = unicodedata.normalize("NFKC", s.translate(str.maketrans("［］", "[]"))).lower()
    return re.sub(r"[.,;:!?()\[\]{}\"“”•…]", "", s).replace("−", "-")


def chu_cua(tu):
    """Một từ của tu_cua() -> chuỗi để so với lời đọc."""
    ra = ""
    for a, _ in tu:
        if isinstance(a, str):
            ra += a
        else:
            phan = ["".join(chu_cua(w) for w in p) for p in a[1:]]
            ra += ("√" if a[0] == "c" else "") + "/".join(phan)
    return ra


def cac_tu(m):
    """[(chuỗi, [nét chữ])] của mọi khối chữ trong m, theo thứ tự đọc."""
    ra = []
    for khoi_ in m.get_family():
        for dong, chuoi, rong, cach in getattr(khoi_, "dong_tu", []):
            net = dong.family_members_with_points()
            tong = sum(rong) + cach * (len(rong) - 1)
            if not net or tong <= 0:
                continue
            trai, ti = dong.get_left()[0], dong.width / tong
            bien, x = [], 0.0
            for r in rong[:-1]:
                x += r + cach
                bien.append(trai + (x - cach / 2) * ti)
            nhom = [[] for _ in chuoi]
            for g in net:
                nhom[sum(g.get_center()[0] > b for b in bien)].append(g)
            ra += [(s, g) for s, g in zip(chuoi, nhom) if g]
    return ra


def moc_doc(goc, tt):
    """Đoạn lời -> [(vị trí trong chữ đọc, giây đầu, giây cuối, chữ hiện)]."""
    doc, chu = tach(goc)
    tu = tt.get("tu") or []
    if len(tu) != len(chu):
        tu = [[tt["dai"] * a / len(doc), tt["dai"] * b / len(doc), c] for c, a, b in chu]
    return [(a, t[0], t[1], c) for (c, a, _), t in zip(chu, tu)]


def giay_cua(moc, vt, dai):
    """Giây bắt đầu đọc ký tự thứ vt của chữ đọc."""
    truoc = [t0 for a, t0, _, _ in moc if a <= vt]
    return truoc[-1] if truoc else 0.0


def canh_gio(tu, moc, dau, cuoi):
    """Giờ hiện của từng từ trên màn hình, trong khoảng [dau, cuoi) của đoạn đọc."""
    doc = []
    for _, t0, t1, c in moc:
        if dau - 0.05 <= t0 < cuoi - 0.01:
            manh = c.split() or [c]
            doc += [(chuan(w), t0 + (t1 - t0) * k / len(manh)) for k, w in enumerate(manh)]
    man = [chuan(s) for s in tu]
    gio = [None] * len(tu)
    for a, b, n in SequenceMatcher(None, man, [w for w, _ in doc], autojunk=False).get_matching_blocks():
        for k in range(n):
            if man[a + k]:
                gio[a + k] = doc[b + k][1]
    # từ không có trong lời đọc: chia đều giữa hai mốc đã khớp
    i = 0
    while i < len(gio):
        if gio[i] is not None:
            i += 1
            continue
        j = i
        while j < len(gio) and gio[j] is None:
            j += 1
        a = gio[i - 1] if i else dau
        b = gio[j] if j < len(gio) else min(cuoi - 0.1, a + 0.3 * (j - i + 1))
        for k in range(i, j):
            gio[k] = a + max(b - a, 0) * (k - i + (1 if i else 0)) / (j - i + (1 if i else 0))
        i = j
    for k in range(1, len(gio)):
        gio[k] = max(gio[k], gio[k - 1])
    return gio


def to_sang(net):
    trai, tren = min(g.get_corner(UL)[0] for g in net), max(g.get_corner(UL)[1] for g in net)
    phai, duoi = max(g.get_corner(DR)[0] for g in net), min(g.get_corner(DR)[1] for g in net)
    le = 0.035
    cao = max(tren - duoi, 0.16)
    o = Rectangle(width=phai - trai + 2 * le, height=cao + 2 * le, stroke_width=0, fill_color=NEN_DOC, fill_opacity=0.95)
    o.move_to([(trai + phai) / 2, (tren + duoi) / 2, 0])
    return o.set_z_index(1)


def chay(canh, su_kien, moc, dai, t0):
    """su_kien = [(giây trong đoạn, phần tử)] đã xếp theo giờ. Đưa phần tử lên màn hình và cho chữ chạy."""
    moc_hien = sorted({t for t, _ in su_kien})
    viec, an = [], {}
    for thu, t in enumerate(moc_hien):
        cac = [m for s, m in su_kien if s == t]
        tu = [x for m in cac for x in cac_tu(m)]
        for _, net in tu:
            for g in net:
                an[id(g)] = (g, g.copy())
                g.set_opacity(0)
                g.set_z_index(2)
        viec.append((t, 0, cac, bool(tu)))
        cuoi = moc_hien[thu + 1] if thu + 1 < len(moc_hien) else dai
        gio = canh_gio([s for s, _ in tu], moc, t, cuoi)
        viec += [(g, 1, net, None) for g, (_, net) in zip(gio, tu)]
    viec.sort(key=lambda v: (v[0], v[1]))
    sang = None
    for t, loai, cac, co_chu in viec:
        canh.cho_toi(t0 + t - 0.05)
        if loai == 0:
            if co_chu:
                canh.add(*cac)
            else:
                canh.play(*[canh.hien(m) for m in cac], run_time=0.2)
        else:
            if sang is not None:
                canh.remove(sang)
            for g in cac:
                g.become(an[id(g)][1]).set_z_index(2)
            sang = to_sang(cac)
            canh.add(sang)
    canh.cho_toi(t0 + dai)
    if sang is not None:
        canh.remove(sang)
