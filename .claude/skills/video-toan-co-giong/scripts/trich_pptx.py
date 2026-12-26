"""Trích PPTX bài giảng thành văn bản gọn: chữ, công thức, ô (x, y, rộng, cao) tính bằng pt, bảng, ảnh.

Dùng: python trich_pptx.py bai.pptx thu_muc_anh
Bỏ nét vẽ (chỉ đếm), chân trang và tên bài chạy lặp lại. Công thức in giữa $...$ (căn √( ), mũ ^, chỉ số _).
Dạng lạ (hệ, ma trận, tích phân) có thể mất cấu trúc: đối chiếu ảnh slide.
"""

import sys
from collections import Counter
from pathlib import Path

from pptx import Presentation

prs = Presentation(sys.argv[1])
ra = Path(sys.argv[2])
ra.mkdir(parents=True, exist_ok=True)
BO = ("Tiêu đề chạy", "Chân trang", "Số trang", "Nét", "Dải màu")


def toan_cua(e):
    """Công thức OMML -> chữ một dòng, giữ căn, mũ, chỉ số, phân số, ngoặc."""
    ten = e.tag.rsplit("}", 1)[-1]
    if ten == "t":
        return e.text or ""
    if ten.endswith("Pr"):
        return ""
    con = {c.tag.rsplit("}", 1)[-1]: c for c in e}
    lay = lambda k: toan_cua(con[k]) if k in con else ""
    boc = lambda x: x if len(x) <= 1 or x.isalnum() else f"({x})"
    if ten == "rad":
        bac = lay("deg")
        return (f"căn bậc {bac} " if bac else "√") + f"({lay('e')})"
    if ten == "sSup":
        return f"{lay('e')}^{boc(lay('sup'))}"
    if ten == "sSub":
        return f"{lay('e')}_{boc(lay('sub'))}"
    if ten == "sSubSup":
        return f"{lay('e')}_{boc(lay('sub'))}^{boc(lay('sup'))}"
    if ten == "f":
        return f"{boc(lay('num'))}/{boc(lay('den'))}"
    if ten == "d":  # cặp ngoặc
        pr = {c.tag.rsplit("}", 1)[-1]: next((v for k, v in c.attrib.items() if k.endswith("}val")), "")
              for c in (con["dPr"] if "dPr" in con else [])}
        trong = pr.get("sepChr", "|").join(toan_cua(c) for c in e if c.tag.endswith("}e"))
        return pr.get("begChr", "(") + trong + pr.get("endChr", ")")
    return "".join(toan_cua(c) for c in e)


def chu_cua(el):
    """Chữ của một khối, gồm cả công thức; bỏ bản dự phòng để không lặp."""
    dong = []
    for p in el.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}p"):
        if any(x.tag.endswith("}Fallback") for x in p.iterancestors()):
            continue
        s = ""
        for c in p:
            ten = c.tag.rsplit("}", 1)[-1]
            if ten in ("r", "fld"):
                s += "".join(t.text or "" for t in c if t.tag.endswith("}t"))
            elif ten == "br":
                s += " "
            elif ten in ("m", "AlternateContent", "oMath", "oMathPara"):
                cong_thuc = [m for m in c.iter() if m.tag.endswith("/math}oMath")
                             and not any(x.tag.endswith("}Fallback") for x in m.iterancestors())]
                s += "".join(f"${toan_cua(m)}$" for m in cong_thuc)
        if s.strip():
            dong.append(s)
    return " / ".join(dong)


def duyet(shapes, dem):
    for s in shapes:
        if s.shape_type == 6:
            duyet(s.shapes, dem)
        elif s.name.startswith(BO):
            dem["nét/lặp"] += 1
        else:
            yield s


for i, slide in enumerate(prs.slides, 1):
    print(f"## {i}")
    dem = Counter()
    nhom = [s for s in slide.shapes if s.shape_type == 6]
    for s in nhom:
        print(f"  [hình vẽ {round(s.left / 12700)},{round(s.top / 12700)},{round(s.width / 12700)},{round(s.height / 12700)}]",
              " ".join(chu_cua(x._element) for x in s.shapes if x.has_text_frame).strip())
    goc = slide.shapes._spTree
    thay = set()
    for el in goc.iter():  # gồm cả khối nằm trong mc:AlternateContent (khối có công thức)
        if not el.tag.endswith(("}sp", "}pic", "}graphicFrame")):
            continue
        if any(x.tag.endswith(("}Fallback", "}grpSp")) for x in el.iterancestors()):
            continue
        ten = next((x.get("name") for x in el.iter() if x.tag.endswith("}cNvPr")), "")
        if ten.startswith(BO) or ten in thay:
            continue
        thay.add(ten)
        xfrm = next((x for x in el.iter() if x.tag.endswith("}xfrm")), None)
        o = ""
        if xfrm is not None:
            off, ext = xfrm[0], xfrm[1]
            o = ",".join(str(round(int(v) / 12700)) for v in (off.get("x"), off.get("y"), ext.get("cx"), ext.get("cy")))
        hang = [x for x in el.iter() if x.tag.endswith("}tr")]
        if hang:
            print(f"  [bảng {o}]")
            for h in hang:
                print("    | " + " | ".join(chu_cua(c) for c in h if c.tag.endswith("}tc")))
        elif el.tag.endswith("}pic"):
            rid = next(x for x in el.iter() if x.tag.endswith("}blip")).get(
                "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed")
            anh = slide.part.related_part(rid)
            tep = ra / f"s{i}_{Path(str(anh.partname)).name}"
            tep.write_bytes(anh.blob)
            print(f"  [ảnh {o}] {tep}")
        else:
            chu = chu_cua(el)
            if chu or ten.startswith(("Thẻ", "Khung")):
                print(f"  {o} {ten.rsplit(' ', 1)[0]}: {chu}")
    if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
        print("  Ghi chú:", slide.notes_slide.notes_text_frame.text.strip())
