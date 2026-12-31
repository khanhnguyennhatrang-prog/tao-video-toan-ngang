"""Điền mốc thời gian thật vào mô tả YouTube, ghi ra tệp gửi kèm video.

Dùng (trong bai_hoc, sau ghep_clip.py): python ../github/mo_ta.py mo_ta/<video>.txt mo_ta_<video>.txt
Trong tệp mô tả, {{3}} là lúc màn hình thứ 3 (khoá trong moc_slide.json) bắt đầu; màn hình đầu là 0:00.
Tệp không có {{...}} thì chép nguyên văn. Biến CLIP khác rỗng: video đã ghép intro và đoạn chuyển.
"""

import json
import os
import re
import sys
from pathlib import Path

from ghep_clip import CLIP, SAU_MOC, hoi


def dai(tep):
    return float(hoi(CLIP / tep, "format=duration")[-1])


def bat_dau():
    """{số màn hình: giây bắt đầu trong video cuối}."""
    moc = {int(k): float(v) for k, v in json.loads(Path("moc_slide.json").read_text()).items()}
    ds = sorted(moc)
    intro, chuyen, cat = 0.0, 0.0, None
    if os.environ.get("CLIP"):
        intro = dai("intro.mp4")
        tep = Path("chuyen_cat.json")  # do ghep_clip.py ghi
        cat = json.loads(tep.read_text()) if tep.is_file() else None
        if cat:
            chuyen = dai("chuyen.mp4")
    ra = {ds[0]: 0.0}
    for truoc, so in zip(ds, ds[1:]):
        t = moc[truoc] + SAU_MOC
        ra[so] = t + intro + (chuyen if cat and t >= cat - 0.01 else 0)
    return ra


def main():
    vao, ra = Path(sys.argv[1]), Path(sys.argv[2])
    van = vao.read_text(encoding="utf-8")
    if "{{" in van:
        moc = bat_dau()

        def thay(m):
            so = int(m.group(1))
            if so not in moc:
                sys.exit(f"::error::{vao}: không có màn hình {so} (có {min(moc)}–{max(moc)})")
            giay = int(moc[so])  # làm tròn xuống: bấm mốc không lọt mất đầu màn hình
            return f"{giay // 60}:{giay % 60:02d}"

        van = re.sub(r"\{\{(\d+)\}\}", thay, van)
    if len(van) > 5000 or "<" in van or ">" in van:
        sys.exit(f"::error::{vao}: mô tả dài hơn 5000 ký tự hoặc có dấu < >, YouTube không nhận")
    ra.write_text(van, encoding="utf-8")
    print(f"Đã ghi {ra} ({len(van)} ký tự)")


if __name__ == "__main__":
    main()
