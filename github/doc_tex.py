"""Đọc tệp .tex: lời đọc ở các dòng %doc:, màn hình là trang LaTeX dựng thành ảnh.

Tệp beamer: mỗi frame có %doc: là một đoạn (các overlay hiện lần lượt).
Tệp khác: mỗi cụm dòng %doc: mở một đoạn, phần LaTeX sau đó được hiện khi đọc.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageOps

LOI_DOC = re.compile(r"^\s*%\s*doc:(.*)$")
MAC_DINH = "\\documentclass[12pt]{article}\n\\usepackage[utf8]{vietnam}\n\\usepackage{amsmath,amssymb}\n"


def tach(van):
    """Trả về (phần khai báo, [(lời đọc, mã LaTeX)])."""
    if "\\begin{document}" in van:
        khai, _, than = van.partition("\\begin{document}")
        than = than.partition("\\end{document}")[0]
    else:
        khai, than = MAC_DINH, van
    # bỏ các dòng đã bị chú thích, trừ %doc:
    than = "\n".join(d for d in than.split("\n") if LOI_DOC.match(d) or not d.lstrip().startswith("%"))
    khung = re.findall(r"\\begin\{frame\}.*?\\end\{frame\}", than, re.S)
    if "{beamer}" in khai and khung:
        cap = []
        for k in khung:
            loi = [m[1].strip() for d in k.split("\n") if (m := LOI_DOC.match(d))]
            if loi:
                cap.append((" ".join(loi).strip(), k))
    else:
        cap, truoc_la_loi = [], False
        for dong in than.split("\n"):
            m = LOI_DOC.match(dong)
            if m:
                if not truoc_la_loi:
                    cap.append(["", ""])
                cap[-1][0] = f"{cap[-1][0]} {m[1].strip()}".strip()
            elif cap:
                cap[-1][1] += dong + "\n"
            truoc_la_loi = bool(m)
    return khai, [(loi, ma.strip()) for loi, ma in cap if loi]


def dich(khai, ma, thu_muc, ten, noi_tim):
    """Dịch một đoạn LaTeX, trả về danh sách ảnh các trang."""
    beamer = "{beamer}" in khai
    dau = "" if beamer else "\\pagestyle{empty}\n"
    (thu_muc / f"{ten}.tex").write_text(
        f"{khai}\\begin{{document}}\n{dau}{ma}\n\\end{{document}}\n", encoding="utf-8")
    may = "xelatex" if re.search(r"fontspec|polyglossia|xeCJK", khai) else "pdflatex"
    # không đưa token Telegram vào tiến trình dịch LaTeX
    moi_truong = {k: v for k, v in os.environ.items() if k not in ("BOT_TOKEN", "CHAT_ID")}
    moi_truong["TEXINPUTS"] = f".:{noi_tim}//:"
    kq = subprocess.run([may, "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error", f"{ten}.tex"],
                        cwd=thu_muc, env=moi_truong, capture_output=True, text=True, errors="replace")
    if kq.returncode:
        loi = kq.stdout[kq.stdout.find("\n!"):] if "\n!" in kq.stdout else kq.stdout
        sys.exit(f"LaTeX lỗi ở {ten}: {loi.strip()[:350]}")
    subprocess.run(["pdftoppm", "-png", "-r", "300" if beamer else "220", f"{ten}.pdf", ten],
                   cwd=thu_muc, check=True)
    anh = sorted(thu_muc.glob(f"{ten}-*.png"))
    if not beamer:  # cắt lề trắng
        for tep in anh:
            hinh = Image.open(tep).convert("RGB")
            hop = ImageOps.invert(hinh).getbbox()
            if hop:
                hinh = hinh.crop(hop)
                # rộng tối thiểu 1100 px để dòng ngắn không bị phóng quá to
                nen = Image.new("RGB", (max(hinh.width + 80, 1100), hinh.height + 80), "white")
                nen.paste(hinh, ((nen.width - hinh.width) // 2, 40))
                nen.save(tep)
    return [str(a) for a in anh]


def doc_tex(tep, thu_muc):
    van = Path(tep).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    from doc_ex import doc_ex, la_ex_test  # nhập tại đây vì doc_ex dùng lại dich()

    if la_ex_test(van):
        return doc_ex(van, thu_muc, Path(tep).resolve().parent)
    khai, cap = tach(van)
    if not cap:
        sys.exit("Tệp .tex chưa có dòng %doc: nào (lời đọc).")
    beamer = "{beamer}" in khai
    t = re.search(r"\\title(?:\[[^\]]*\])?\{([^{}]*)\}", khai)
    tieu_de = "" if beamer else (t[1] if t else Path(tep).stem.replace("_", " "))
    doan = []
    for i, (loi, ma) in enumerate(cap, 1):
        anh = dich(khai, ma, thu_muc, f"trang{i:02d}", Path(tep).resolve().parent) if ma else []
        doan.append({"loi": loi, "hien": [("anh", a) for a in anh] or [("chu", loi)]})
    return tieu_de, doan
