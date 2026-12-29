"""Ghép mốc thời gian từng từ của giọng đọc với chữ hiện trên phụ đề.

Trong lời đọc, công thức viết [chữ hiện|chữ đọc], ví dụ [s²|s bình phương]: giọng đọc "chữ đọc",
phụ đề hiện "chữ hiện" và tô sáng cả cụm.
"""

import re

CUM = re.compile(r"\[([^\[\]|]+)\|([^\[\]|]+)\]([^\s\[]*)")

# trong chữ hiện, ngoặc vuông viết ［ ］ (ví dụ nửa khoảng), đổi lại khi lên phụ đề
_NGOAC = str.maketrans("［］", "[]")


def tach(van):
    """Trả (chữ để đọc, [(chữ hiện, vị trí đầu, vị trí cuối) trong chữ đọc])."""
    doc, tu, dau = "", [], 0

    def thuong(doan):
        nonlocal doc
        for m in re.finditer(r"\S+|\s+", doan):
            if not m[0].isspace():
                tu.append((m[0], len(doc), len(doc) + len(m[0])))
            doc += m[0]

    for m in CUM.finditer(van):
        thuong(van[dau:m.start()])
        tu.append((m[1].translate(_NGOAC) + m[3], len(doc), len(doc) + len(m[2])))
        doc += m[2] + m[3]
        dau = m.end()
    thuong(van[dau:])
    return doc, tu


def ghep(doc, tu, moc, dai):
    """moc = [(giây đầu, giây cuối, từ giọng đọc trả về)]. Trả [[đầu, cuối, chữ hiện]]."""
    gio = [None] * len(tu)
    thap, con_tro = doc.lower(), 0
    for a, b, w in moc:
        vt = thap.find(w.lower(), con_tro)
        if vt < 0 or vt - con_tro > 60:
            continue
        cuoi = vt + len(w)
        for i, (_, x, y) in enumerate(tu):
            if x < cuoi and vt < y:
                gio[i] = [min(a, gio[i][0]), max(b, gio[i][1])] if gio[i] else [a, b]
        con_tro = cuoi
    # từ không khớp (hiếm): chia đều khoảng giữa hai từ đã khớp
    i = 0
    while i < len(tu):
        if gio[i]:
            i += 1
            continue
        j = i
        while j < len(tu) and not gio[j]:
            j += 1
        a = gio[i - 1][1] if i else 0.0
        b = gio[j][0] if j < len(tu) else dai
        buoc = max(b - a, 0) / (j - i)
        for k in range(i, j):
            gio[k] = [a + (k - i) * buoc, a + (k - i + 1) * buoc]
        i = j
    return [[round(a, 3), round(b, 3), t[0]] for (a, b), t in zip(gio, tu)]
