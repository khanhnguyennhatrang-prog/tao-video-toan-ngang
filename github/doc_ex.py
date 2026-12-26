"""Đọc đề dạng ex_test (\\begin{ex}, \\choice, \\choiceTF, \\shortans, \\loigiai).

Mỗi câu thành hai đoạn video: đề bài, rồi đáp án và lời giải. Không cần gói ex_test.
"""

import re
import sys

from doc_so import doc_so, nhom
from doc_tex import dich

KHAI = r"""\documentclass[12pt]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb,xcolor,tikz}
\usetikzlibrary{calc,angles,quotes,intersections,patterns,arrows.meta}
\usepackage[paperwidth=15cm,paperheight=80cm,margin=1cm]{geometry}
\definecolor{dung}{RGB}{0,128,55}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
"""
CHU = "ABCD"


def la_ex_test(van):
    return "\\begin{ex}" in van and not re.search(r"^\s*%\s*doc:", van, re.M)


def lay(than, lenh, so_doi):
    """Tìm \\lenh và các đối số; trả về (đối số, thân đã bỏ lệnh)."""
    m = re.search(rf"\\{lenh}(?![a-zA-Z])(\[[^\]]*\])?", than)
    if not m:
        return None, than
    doi, j = [], m.end()
    for _ in range(so_doi):
        noi, j = nhom(than, j)
        doi.append(noi.strip())
    return doi, than[:m.start()] + than[j:]


def tach_cau(van):
    van = "\n".join(re.sub(r"(?<!\\)%.*", "", d) for d in van.split("\n"))
    phan, so, ra = "", 0, []
    for m in re.finditer(r"PHẦN\s+([IVX]+)|\\begin\{ex\}(.*?)\\end\{ex\}", van, re.S):
        if m[1]:
            phan, so = f"Phần {m[1]}", 0
            continue
        so += 1
        than = m[2]
        cau = {"phan": phan, "so": so, "giai": "", "loai": "tl", "y": [], "dap": ""}
        giai, than = lay(than, "loigiai", 1)
        if giai:
            cau["giai"] = giai[0]
        for loai, lenh, so_doi in (("ds", "choiceTFt?", 4), ("tn", "choice", 4), ("ngan", "shortans", 1)):
            doi, than = lay(than, lenh, so_doi)
            if doi:
                cau["loai"] = loai
                if loai == "ngan":
                    cau["dap"] = doi[0]
                else:
                    cau["y"] = [(y.replace("\\True", "").strip(), "\\True" in y) for y in doi]
                break
        cau["de"] = than.strip()
        ra.append(cau)
    return ra


def trang_de(c, dau):
    ma = f"{dau}\n\n{c['de']}\n\n"
    for i, (y, _) in enumerate(c["y"]):
        ma += f"\\textbf{{{(CHU if c['loai'] == 'tn' else 'abcd')[i]}{'.' if c['loai'] == 'tn' else ')'}}} {y}\n\n"
    loi = [dau_doc(c), cau_cuoi(doc_so(c["de"]))]
    for i, (y, _) in enumerate(c["y"]):
        chu = CHU[i] if c["loai"] == "tn" else f"Ý {'abcd'[i]}"
        loi.append(f"{chu}. {cau_cuoi(doc_so(y))}")
    return ma, " ".join(loi)


def cau_cuoi(s):
    return s if s.endswith((".", "?", ":")) else s + "."


def dau_doc(c):
    la_ma = {"I": "một", "II": "hai", "III": "ba", "IV": "bốn"}
    phan = c["phan"].split()
    return (f"Phần {la_ma.get(phan[1], phan[1])}, " if phan else "") + f"câu {c['so']}."


def trang_giai(c, dau):
    ma, loi = f"{dau}\n\n", []
    giai = c["giai"]
    if c["loai"] == "tn":
        for i, (y, dung) in enumerate(c["y"]):
            dong = f"\\textbf{{{CHU[i]}.}} {y}"
            ma += (f"\\textcolor{{dung}}{{{dong} \\quad $\\checkmark$}}" if dung else dong) + "\n\n"
            if dung:
                loi.append(f"Đáp án đúng là {CHU[i]}: {doc_so(y)}.")
        if giai:
            ma += f"\\medskip\\textbf{{Lời giải.}} {giai}\n"
            loi.append(doc_so(giai))
    elif c["loai"] == "ds":
        y_giai = []
        m = re.search(r"\\begin\{itemchoice\}(.*?)\\end\{itemchoice\}", giai, re.S)
        if m:
            y_giai = [g.strip() for g in re.split(r"\\itemch(?![a-zA-Z])", m[1])[1:]]
        for i, (y, dung) in enumerate(c["y"]):
            kq = "Đúng" if dung else "Sai"
            # lời giải từng ý thường đã mở đầu bằng "Đúng." / "Sai."
            g = re.sub(r"^(Đúng|Sai)\s*[.:]\s*", "", y_giai[i]) if i < len(y_giai) else ""
            mau = "dung" if dung else "red"
            ma += f"\\textbf{{{'abcd'[i]})}} {y} \\quad\\textcolor{{{mau}}}{{\\textbf{{{kq}}}}}\n\n{g}\n\n\\medskip\n"
            loi.append(f"Ý {'abcd'[i]}: {kq}. {doc_so(g)}")
        if not y_giai and giai:
            ma += giai
            loi.append(doc_so(giai))
    else:
        if c["dap"]:
            ma += f"\\textcolor{{dung}}{{\\textbf{{Đáp án: {c['dap']}}}}}\n\n"
            loi.append(f"Đáp án là {doc_so(c['dap'])}.")
        if giai:
            ma += f"\\textbf{{Lời giải.}} {giai}\n"
            loi.append(doc_so(giai))
    return ma, " ".join(loi)


def doc_ex(van, thu_muc, noi_tim):
    doan = []
    for i, c in enumerate(tach_cau(van), 1):
        dau = f"{{\\color{{blue!70!black}}\\bfseries {c['phan'] + ' -- ' if c['phan'] else ''}Câu {c['so']}}}"
        de, giai = trang_de(c, dau), trang_giai(c, dau)
        for j, (ma, loi) in enumerate((de, giai)):
            if not loi:
                continue
            anh = dich(KHAI, ma, thu_muc, f"cau{i:03d}_{j}", noi_tim)
            doan.append({"loi": loi, "hien": [("anh", a) for a in anh]})
            if j == 0 and giai[1]:  # đề bài: nghỉ 2 giây rồi mới sang lời giải
                doan[-1]["nghi"] = 2
    if not doan:
        sys.exit("Không đọc được câu hỏi nào trong các môi trường ex.")
    return "", doan
